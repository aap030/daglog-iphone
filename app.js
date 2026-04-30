(function () {
  "use strict";

  var STORAGE_KNOWN = "daglog_iphone_activities_v1";
  var STORAGE_USE = "daglog_iphone_use_count_v1";
  var STORAGE_PREFIX = "daglog_iphone_day_v1_";
  var PLACEHOLDER_FLOOR = 261;

  var dayEl = document.getElementById("day");
  var activityEl = document.getElementById("activity");
  var timeendEl = document.getElementById("timeend");
  var saveActivityEl = document.getElementById("saveActivity");
  var btnAdd = document.getElementById("btnAdd");
  var btnNow = document.getElementById("btnNow");
  var btnToday = document.getElementById("btnToday");
  var btnCopy = document.getElementById("btnCopy");
  var btnDownloadTxt = document.getElementById("btnDownloadTxt");
  var btnSelect = document.getElementById("btnSelect");
  var btnClearDay = document.getElementById("btnClearDay");
  var linesEl = document.getElementById("lines");
  var emptyEl = document.getElementById("empty");
  var knownList = document.getElementById("known-list");
  var knownPreview = document.getElementById("knownPreview");
  var suggestEl = document.getElementById("suggest");
  var exportBox = document.getElementById("exportBox");
  var msgEl = document.getElementById("msg");
  var importPlaceholder = document.getElementById("importPlaceholder");
  var btnImportPlaceholders = document.getElementById("btnImportPlaceholders");
  var predictChipsEl = document.getElementById("predictChips");
  var predictHintEl = document.getElementById("predictHint");
  var btnNewPlaceholderTitle = document.getElementById("btnNewPlaceholderTitle");

  /**
   * Lijst in de stijl "8. Seks  9. Bus" (meestal 2+ spaties tussen items) → strings "8. Seks" voor autocomplete.
   */
  function parsePlaceholderImportBlob(raw) {
    var s = String(raw)
      .replace(/^\s*placeholder\s*lijst\s*[:.\s-]*/i, "")
      .replace(/[\s`]+$/g, " ")
      .replace(/\n/g, " ");
    s = s.replace(
      /([0-9A-Za-zÀ-ÿ%])\s+(\d{1,3}\.)\s*/g,
      function (_, a, n) { return a + "  " + n + " "; }
    );
    s = s.replace(/\s{2,}/g, "  ");
    var parts = s.split(/\s{2,}/);
    var out = [];
    for (var i = 0; i < parts.length; i++) {
      var p = (parts[i] && parts[i].trim().replace(/,+\s*$/g, "")) || "";
      if (!p) continue;
      var m = p.match(/^(\d{1,3})[.\s,]?\s*(.+)$/i);
      if (m) {
        var n = m[1];
        var r = m[2].replace(/\s+/g, " ").replace(/,+\s*$/g, "").trim();
        if (r) out.push(n + ". " + r);
      }
    }
    return out;
  }

  function importPlaceholdersFromTextarea() {
    var t = (importPlaceholder && importPlaceholder.value) || "";
    if (!t || !t.trim()) {
      showMsg("Plak eerst de placeholderlijst in het vak erboven.");
      return;
    }
    var parsed = parsePlaceholderImportBlob(t);
    if (!parsed.length) {
      showMsg("Geen regels herkend. Controleer: nummers en tussen items minstens twee spaties, bv. 8. Seks<spatie><spatie>9. ");
      return;
    }
    var have = readKnown();
    for (var i = 0; i < parsed.length; i++) {
      have.push(parsed[i]);
    }
    writeKnown(have);
    if (importPlaceholder) importPlaceholder.value = "";
    renderAll();
    showMsg(parsed.length + " regels in autocomplete (merge) gezet.");
  }

  /**
   * iOS 12 WebKit geeft niet overal betrouwbaar ev.key; vang Enter/space af via keyCode.
   */
  function isEnterKey(ev) {
    if (ev && ev.key === "Enter") return true;
    var c = (ev && (ev.keyCode != null ? ev.keyCode : ev.which)) || 0;
    return c === 13;
  }
  function isSpaceKey(ev) {
    if (ev && ev.key === " ") return true;
    var c = (ev && (ev.keyCode != null ? ev.keyCode : ev.which)) || 0;
    return c === 32;
  }

  function pad2(n) {
    return n < 10 ? "0" + n : String(n);
  }

  /** 24h tijd als 9:05 of 14:12 (korter leesbaar) */
  function formatTimeHMM(d) {
    return d.getHours() + ":" + pad2(d.getMinutes());
  }

  function timeInputValueFromDate(d) {
    return pad2(d.getHours()) + ":" + pad2(d.getMinutes());
  }

  function parseISODay(str) {
    if (!str || str.length < 8) return null;
    var p = str.split("-");
    if (p.length !== 3) return null;
    var y = parseInt(p[0], 10);
    var mo = parseInt(p[1], 10) - 1;
    var day = parseInt(p[2], 10);
    if (isNaN(y) || isNaN(mo) || isNaN(day)) return null;
    return new Date(y, mo, day, 0, 0, 0, 0);
  }

  var MONTHS_NL = [
    "januari", "februari", "maart", "april", "mei", "juni",
    "juli", "augustus", "september", "oktober", "november", "december"
  ];

  function dayHeaderText(iso) {
    var d = parseISODay(iso);
    if (!d) return iso;
    return d.getDate() + " " + MONTHS_NL[d.getMonth()] + " " + d.getFullYear();
  }

  function getDayKey() {
    return dayEl.value;
  }

  function storageKeyDay() {
    return STORAGE_PREFIX + getDayKey();
  }

  function readKnown() {
    try {
      var raw = localStorage.getItem(STORAGE_KNOWN);
      if (!raw) return [];
      var a = JSON.parse(raw);
      return Array.isArray(a) ? a.filter(function (s) { return typeof s === "string" && s.length; }) : [];
    } catch (e) {
      return [];
    }
  }

  function writeKnown(arr) {
    var u = uniqueSortedStrings(arr, 2000);
    localStorage.setItem(STORAGE_KNOWN, JSON.stringify(u));
  }

  /** Uit triggers-bundle.js: optionele korte treffers (alleen goedgekeurd) voor suggesties. */
  function extraSuggestPool() {
    if (typeof window.DAGLOG_TRIGGER_SUGGEST_EXTRA === "undefined" || !window.DAGLOG_TRIGGER_SUGGEST_EXTRA) {
      return [];
    }
    var a = window.DAGLOG_TRIGGER_SUGGEST_EXTRA;
    return Array.isArray(a) ? a : [];
  }

  function allForSuggest() {
    return uniqueSortedStrings(readKnown().concat(extraSuggestPool()), 2000);
  }

  /** Eenmalige alias-lookup (niet op halve woorden) — bij opslaan: canonieke titel. */
  function resolveCanonicalActivity(s) {
    if (!s) return s;
    var lo = s.toLowerCase().trim();
    var m = (typeof window.DAGLOG_TRIGGER_ALIASES !== "undefined" && window.DAGLOG_TRIGGER_ALIASES) || null;
    if (m && m[lo]) {
      return m[lo];
    }
    return s;
  }

  function readUseMap() {
    try {
      var raw = localStorage.getItem(STORAGE_USE);
      if (!raw) return {};
      var a = JSON.parse(raw);
      return a && typeof a === "object" && a !== null ? a : {};
    } catch (e) {
      return {};
    }
  }

  function writeUseMap(o) {
    try {
      localStorage.setItem(STORAGE_USE, JSON.stringify(o));
    } catch (e) { /* weg */ }
  }

  function bumpUseCount(savedLine) {
    if (!savedLine) return;
    var key = String(resolveCanonicalActivity(String(savedLine))).toLowerCase().trim();
    if (!key) return;
    var o = readUseMap();
    o[key] = (o[key] || 0) + 1;
    if (o[key] > 1000000) {
      o[key] = 1000000;
    }
    writeUseMap(o);
  }

  function maxPlaceholderNInStrings(arr) {
    var maxN = 0;
    for (var i = 0; i < arr.length; i++) {
      var s = String(arr[i]);
      var m = s.match(/^(\d{1,4})\s*\.\s/);
      if (m) {
        var n = parseInt(m[1], 10);
        if (!isNaN(n) && n > maxN) {
          maxN = n;
        }
      }
    }
    return maxN;
  }

  function nextNewPlaceholderNumber() {
    var m = maxPlaceholderNInStrings(readKnown());
    if (m < PLACEHOLDER_FLOOR) {
      return PLACEHOLDER_FLOOR;
    }
    return m + 1;
  }

  function getTop3Predictions(q) {
    var qq = (q && q.trim().toLowerCase()) || "";
    if (!qq) {
      return [];
    }
    var all = allForSuggest();
    var use = readUseMap();
    var prefix = [];
    var other = [];
    for (var i = 0; i < all.length; i++) {
      var a = all[i];
      var lo = a.toLowerCase();
      if (lo.indexOf(qq) === 0) {
        prefix.push(a);
      } else if (qq.length >= 2 && lo.indexOf(qq) !== -1) {
        other.push(a);
      }
    }
    function sc(arr) {
      arr.sort(function (x, y) {
        var cx = use[x.toLowerCase()] || 0;
        var cy = use[y.toLowerCase()] || 0;
        if (cy !== cx) {
          return cy - cx;
        }
        return x.length - y.length;
      });
    }
    sc(prefix);
    var out = prefix.slice(0, 3);
    if (out.length < 3) {
      sc(other);
      for (var j = 0; j < other.length && out.length < 3; j++) {
        if (out.indexOf(other[j]) === -1) {
          out.push(other[j]);
        }
      }
    }
    return out.slice(0, 3);
  }

  function renderPredictChips() {
    if (!predictChipsEl) {
      return;
    }
    var q = (activityEl.value && activityEl.value.trim()) || "";
    var top = getTop3Predictions(q);
    predictChipsEl.innerHTML = "";
    if (top.length === 0) {
      predictChipsEl.hidden = true;
      if (predictHintEl) {
        predictHintEl.hidden = true;
      }
      return;
    }
    predictChipsEl.hidden = false;
    if (predictHintEl) {
      predictHintEl.hidden = false;
    }
    for (var k = 0; k < top.length; k++) {
      (function (label) {
        var b = document.createElement("button");
        b.type = "button";
        b.className = "predict-chip";
        b.setAttribute("aria-label", "Kies " + label);
        b.textContent = label.length > 45 ? label.substring(0, 43) + "…" : label;
        b.addEventListener("mousedown", function (ev) {
          ev.preventDefault();
          activityEl.value = label;
          showSuggestions();
          renderPredictChips();
          if (timeendEl) {
            timeendEl.focus();
          }
        });
        predictChipsEl.appendChild(b);
      })(top[k]);
    }
  }

  function onNewPlaceholderTitle() {
    var d = (activityEl.value && activityEl.value.trim()) || "";
    if (!d) {
      showMsg("Vul eerst de beschrijving in het bezigheidsveld in.");
      activityEl.focus();
      return;
    }
    if (d.match(/^\d{1,4}\s*\.\s+/)) {
      showMsg("Zonder nummer: de app geeft de volgende vrije placeholder (≥" + PLACEHOLDER_FLOOR + ").");
      return;
    }
    var n = nextNewPlaceholderNumber();
    var newTitle = n + ". " + d;
    var k = readKnown();
    var klow = newTitle.toLowerCase();
    for (var i2 = 0; i2 < k.length; i2++) {
      if (k[i2].toLowerCase() === klow) {
        showMsg("Die titel zit al in de lijst.");
        return;
      }
    }
    k.push(newTitle);
    writeKnown(k);
    renderAll();
    showMsg("Hoofd titel in lijst: " + newTitle);
  }

  function uniqueSortedStrings(arr, max) {
    var seen = {};
    var out = [];
    for (var i = 0; i < arr.length; i++) {
      var t = (arr[i] && String(arr[i]).trim()) || "";
      if (!t) continue;
      var k = t.toLowerCase();
      if (seen[k]) continue;
      seen[k] = true;
      out.push(t);
      if (out.length >= max) break;
    }
    out.sort(function (a, b) {
      return a.toLowerCase().localeCompare(b.toLowerCase());
    });
    return out;
  }

  function readDayLines() {
    try {
      var raw = localStorage.getItem(storageKeyDay());
      if (!raw) return [];
      var a = JSON.parse(raw);
      return Array.isArray(a) ? a : [];
    } catch (e) {
      return [];
    }
  }

  function writeDayLines(lines) {
    localStorage.setItem(storageKeyDay(), JSON.stringify(lines));
  }

  function setNowTime() {
    timeendEl.value = timeInputValueFromDate(new Date());
  }

  function refreshDatalist() {
    var known = allForSuggest();
    knownList.innerHTML = "";
    for (var i = 0; i < known.length; i++) {
      var o = document.createElement("option");
      o.value = known[i];
      knownList.appendChild(o);
    }
  }

  function renderKnownPreview() {
    var known = readKnown();
    knownPreview.innerHTML = "";
    for (var i = 0; i < known.length; i++) {
      var li = document.createElement("li");
      li.textContent = known[i];
      knownPreview.appendChild(li);
    }
  }

  function renderLines() {
    var lines = readDayLines();
    linesEl.innerHTML = "";
    if (lines.length === 0) {
      emptyEl.style.display = "block";
      return;
    }
    emptyEl.style.display = "none";
    for (var i = 0; i < lines.length; i++) {
      (function (idx) {
        var li = document.createElement("li");
        var t = lines[idx].t;
        var b = lines[idx].b;
        li.appendChild(document.createTextNode(t + "  " + b));

        var wrap = document.createElement("div");
        wrap.className = "line-actions";

        var re = document.createElement("button");
        re.type = "button";
        re.className = "btn-mini";
        re.textContent = "Gebruik als tekst in invoer";
        re.addEventListener("click", function () {
          activityEl.value = b;
          activityEl.focus();
          showSuggestions();
        });

        var rm = document.createElement("button");
        rm.type = "button";
        rm.className = "btn-mini";
        rm.textContent = "Wis regel";
        rm.addEventListener("click", function () {
          var n = readDayLines();
          n.splice(idx, 1);
          writeDayLines(n);
          renderAll();
        });

        wrap.appendChild(re);
        wrap.appendChild(rm);
        li.appendChild(wrap);
        linesEl.appendChild(li);
      })(i);
    }
  }

  function buildExport() {
    var k = getDayKey();
    var lines = readDayLines();
    var h = dayHeaderText(k);
    var parts = [h];
    for (var i = 0; i < lines.length; i++) {
      parts.push(lines[i].t + " " + String(lines[i].b).trim());
    }
    return parts.join("\n");
  }

  function updateExport() {
    exportBox.value = buildExport();
  }

  function showMsg(text) {
    msgEl.textContent = text || "";
    if (text) {
      setTimeout(function () { msgEl.textContent = ""; }, 3500);
    }
  }

  function addLine() {
    var raw = (activityEl.value && activityEl.value.trim()) || "";
    if (!raw) {
      showMsg("Vul een bezigheid in.");
      activityEl.focus();
      return;
    }
    raw = resolveCanonicalActivity(raw);

    var tVal = (timeendEl && timeendEl.value) || "";
    var tDisplay;
    if (tVal && tVal.indexOf(":") !== -1) {
      var ps = tVal.split(":");
      var hh = parseInt(ps[0], 10);
      var mm = parseInt(ps[1], 10) || 0;
      tDisplay = hh + ":" + pad2(mm);
    } else {
      tDisplay = formatTimeHMM(new Date());
    }

    var list = readDayLines();
    list.push({ t: tDisplay, b: raw, added: Date.now() });
    writeDayLines(list);

    if (saveActivityEl.checked) {
      var k = readKnown();
      k.push(raw);
      writeKnown(k);
    }
    bumpUseCount(raw);

    activityEl.value = "";
    setNowTime();
    renderAll();
  }

  function onDayChange() {
    setNowTime();
    renderAll();
  }

  function onActivityInput() {
    showSuggestions();
    renderPredictChips();
  }

  function showSuggestions() {
    var q = (activityEl.value && activityEl.value.trim().toLowerCase()) || "";
    var known = allForSuggest();
    suggestEl.innerHTML = "";
    if (!q) {
      suggestEl.hidden = true;
      return;
    }
    var n = 0;
    for (var i = 0; i < known.length; i++) {
      if (known[i].toLowerCase().indexOf(q) === -1) continue;
      var li = document.createElement("li");
      li.textContent = known[i];
      li.setAttribute("role", "button");
      li.setAttribute("tabindex", "0");
      (function (label) {
        function pick() {
          activityEl.value = label;
          suggestEl.innerHTML = "";
          suggestEl.hidden = true;
          timeendEl.focus();
        }
        li.addEventListener("click", pick);
        li.addEventListener("keydown", function (ev) {
          if (isEnterKey(ev) || isSpaceKey(ev)) {
            ev.preventDefault();
            pick();
          }
        });
      })(known[i]);
      suggestEl.appendChild(li);
      n++;
      if (n >= 12) break;
    }
    if (n === 0) {
      suggestEl.hidden = true;
      return;
    }
    suggestEl.hidden = false;
  }

  function onActivityBlur() {
    setTimeout(function () {
      suggestEl.hidden = true;
    }, 200);
    setTimeout(function () {
      if (document.activeElement === activityEl) {
        return;
      }
      if (predictChipsEl) {
        predictChipsEl.hidden = true;
        predictChipsEl.innerHTML = "";
      }
      if (predictHintEl) {
        predictHintEl.hidden = true;
      }
    }, 300);
  }

  function tryCopy() {
    exportBox.value = buildExport();
    /* iOS 12: navigator.clipboard ontbreekt meestal; geen Promise-nodig */
    if (typeof navigator !== "undefined" && navigator.clipboard && typeof navigator.clipboard.writeText === "function") {
      try {
        var p = navigator.clipboard.writeText(exportBox.value);
        if (p && typeof p.then === "function") {
          p.then(
            function () { showMsg("Gekopieerd."); },
            function () { fallbackSelectCopy(); }
          );
        } else {
          fallbackSelectCopy();
        }
      } catch (e) {
        fallbackSelectCopy();
      }
      return;
    }
    fallbackSelectCopy();
  }

  function fallbackSelectCopy() {
    exportBox.removeAttribute("readonly");
    exportBox.select();
    exportBox.setSelectionRange(0, 99999);
    try {
      if (document.execCommand("copy")) {
        showMsg("Gekopieerd (oude weg).");
      } else {
        showMsg("Selectie voorbereid: tik nogmaals of gebruik deelt-venster iOS.");
      }
    } catch (e) {
      showMsg("Kopie mislukt; kies alles in het veld en kies “kopiëer”.");
    } finally {
      exportBox.setAttribute("readonly", "readonly");
    }
  }

  function onSelectAll() {
    exportBox.value = buildExport();
    exportBox.removeAttribute("readonly");
    exportBox.select();
    exportBox.setSelectionRange(0, exportBox.value.length);
  }

  /** Slaat de export van de gekozen dag op als .txt (iOS: soms geen echt "bestand" en dan Kopieer of Delen-veld). */
  function downloadDayAsTxt() {
    if (!getDayKey()) {
      showMsg("Kies eerst een dag.");
      return;
    }
    var text = buildExport();
    var name = "daglog-" + getDayKey() + ".txt";
    try {
      if (typeof window.Blob === "undefined") {
        showMsg("Kopieer de tekst en bewaar in Bestanden als “" + name + "”.");
        return;
      }
      var blob = new Blob([text], { type: "text/plain;charset=utf-8" });
      var URLapi = (window.URL && window.URL.createObjectURL && window.URL) || (window.webkitURL && window.webkitURL.createObjectURL && window.webkitURL) || null;
      if (!URLapi) {
        showMsg("Kopieer de tekst en bewaar in Bestanden als “" + name + "”.");
        return;
      }
      var href = URLapi.createObjectURL(blob);
      var a = document.createElement("a");
      a.href = href;
      a.download = name;
      a.style.display = "none";
      document.body.appendChild(a);
      a.click();
      setTimeout(function () {
        try {
          if (a.parentNode) a.parentNode.removeChild(a);
          if (URLapi.revokeObjectURL) URLapi.revokeObjectURL(href);
        } catch (e2) { /* weg */ }
      }, 1000);
      showMsg("Download/opslaan gestart. Zie je niets, tik dan Kopieer (iOS-verschillen).");
    } catch (e) {
      showMsg("Kopieer de tekst en bewaar in Bestanden als “" + name + "”.");
    }
  }

  function onClearDay() {
    if (!getDayKey()) {
      showMsg("Kies eerst een dag.");
      return;
    }
    if (!readDayLines().length) {
      showMsg("Geen regels om te wissen.");
      return;
    }
    if (typeof window.confirm === "function" && !window.confirm("Wiss alleen de regels van " + getDayKey() + " op dit toestel?")) {
      return;
    }
    localStorage.removeItem(storageKeyDay());
    renderAll();
    showMsg("Dag leeggemaakt (bekende bezigheden staan er nog).");
  }

  function setTodayDate() {
    var d = new Date();
    var s = d.getFullYear() + "-" + pad2(d.getMonth() + 1) + "-" + pad2(d.getDate());
    dayEl.value = s;
  }

  function initDayField() {
    if (!dayEl.value) {
      setTodayDate();
    }
  }

  function renderAll() {
    refreshDatalist();
    renderKnownPreview();
    renderLines();
    updateExport();
    renderPredictChips();
  }

  if (dayEl) {
    initDayField();
    setNowTime();
  }

  btnAdd.addEventListener("click", addLine);
  btnNow.addEventListener("click", function () {
    setNowTime();
    timeendEl.focus();
  });
  btnToday.addEventListener("click", function () {
    setTodayDate();
    onDayChange();
  });
  dayEl.addEventListener("change", onDayChange);
  dayEl.addEventListener("input", onDayChange);

  activityEl.addEventListener("input", onActivityInput);
  activityEl.addEventListener("focus", onActivityInput);
  activityEl.addEventListener("blur", onActivityBlur);
  document.addEventListener("keydown", function (ev) {
    if (isEnterKey(ev) && (ev.target === activityEl) && (ev.metaKey || ev.ctrlKey)) {
      addLine();
    }
  });

  btnCopy.addEventListener("click", tryCopy);
  if (btnDownloadTxt) {
    btnDownloadTxt.addEventListener("click", downloadDayAsTxt);
  }
  if (btnImportPlaceholders) {
    btnImportPlaceholders.addEventListener("click", importPlaceholdersFromTextarea);
  }
  if (btnNewPlaceholderTitle) {
    btnNewPlaceholderTitle.addEventListener("click", onNewPlaceholderTitle);
  }
  btnSelect.addEventListener("click", onSelectAll);
  btnClearDay.addEventListener("click", onClearDay);

  /* Command/Ctrl+Enter op tijd-veld ook toevoegen */
  timeendEl.addEventListener("keydown", function (ev) {
    if (isEnterKey(ev)) {
      addLine();
    }
  });
  activityEl.addEventListener("keydown", function (ev) {
    if (isEnterKey(ev) && !ev.shiftKey) {
      ev.preventDefault();
      addLine();
    }
  });

  renderAll();
})();
