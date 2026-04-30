#!/usr/bin/env python3
"""
Render 4K mozaiekvideo op basis van timestamp-blokken.

Belangrijk:
- Oppervlak per tegel = waarde van het *blok* (Premiere waarde -> aandeel 24u)
- Als een blok meerdere hoofdtitels heeft, liggen die videos exact op dezelfde plek
  en worden ze gecombineerd met **Difference in RGB** (ffmpeg: format=gbrp, daarna blend).
  Premiere rekent difference per kanaal in lineaire/RGB-achtige ruimte; difference direct
  op yuv420p geeft verkeerde kleuren (o.a. groen bij “geen verschil”) en lijkt niet op Premiere.
- Alle videovlakken blijven exact 16:9.
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import subprocess
from functools import lru_cache
from dataclasses import dataclass
from pathlib import Path

SD_ROOT = Path("/Volumes/sdKAARTJ")
IN_JSON_DIR = SD_ROOT / "gegenereerde-videos"
OUT_DIR = SD_ROOT / "gegenereerde-videos-mp4"
VIDEO_BASE = SD_ROOT / "tijdvideografiek project" / "time stamp vertaalvideos"
MAP_JSON = Path("/Users/jup/Projects/daglog-iphone/data/ongekoppeld-segment-mapping.json")
TITLES_TXT = Path("/Users/jup/Projects/daglog-iphone/data/time-stamp-hoofdtitels-flattened.txt")
VIDEO_EXTS = {".mp4", ".mov", ".m4v", ".MP4", ".MOV", ".M4V"}


@dataclass
class Block:
    beschrijving: str
    eindtijd: str
    value: float
    titles: list[str]
    x: int = 0
    y: int = 0
    w: int = 0
    h: int = 0


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def core_title(s: str) -> str:
    t = norm(s)
    return re.sub(r"\(\d{1,4}\)\s*$", "", t).strip()


def newest_json(in_dir: Path) -> Path:
    files = sorted(in_dir.glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not files:
        raise FileNotFoundError(f"Geen JSON in {in_dir}")
    return files[0]


def date_tag(name: str) -> str:
    m = re.search(r"(20\d{2}-\d{2}-\d{2})", name)
    return m.group(1) if m else "onbekende-datum"


def parse_num(s: str) -> float | None:
    t = (s or "").strip().replace(",", ".")
    if not t or t == "-":
        return None
    try:
        return float(t)
    except ValueError:
        return None


def load_titles() -> list[str]:
    out: list[str] = []
    for line in TITLES_TXT.read_text(encoding="utf-8", errors="replace").splitlines():
        s = line.strip()
        if s and not s.startswith("#"):
            out.append(s)
    return out


def load_mapping() -> dict[str, dict]:
    if not MAP_JSON.is_file():
        return {}
    d = json.loads(MAP_JSON.read_text(encoding="utf-8"))
    items = d.get("items") if isinstance(d, dict) else None
    if not isinstance(items, dict):
        return {}
    out: dict[str, dict] = {}
    for k, v in items.items():
        if isinstance(v, dict):
            out[norm(k)] = v
    return out


def resolve_titles_for_desc(desc: str, titles: list[str], mapping: dict[str, dict]) -> list[str]:
    key = norm(desc)
    m = mapping.get(key)
    if m and m.get("status") == "mapped":
        out: list[str] = []
        for x in m.get("mappings") or []:
            if isinstance(x, dict):
                t = str(x.get("hoofdtitel", "")).strip()
                if t and t not in out:
                    out.append(t)
        if out:
            return out
    # fallback: eenvoudige kern-match
    b = norm(desc)
    found: list[str] = []
    for t in titles:
        c = core_title(t)
        if len(c) >= 3 and re.search(rf"(?<!\w){re.escape(c)}(?!\w)", b):
            found.append(t)
    # langste eerst, max 2 om overdrive te voorkomen
    found.sort(key=lambda x: -len(core_title(x)))
    uniq: list[str] = []
    for t in found:
        if t not in uniq:
            uniq.append(t)
    return uniq[:2]


def load_blocks_from_csv(csv_path: Path, titles: list[str], mapping: dict[str, dict]) -> list[Block]:
    txt = csv_path.read_text(encoding="utf-8", errors="replace")
    if txt.startswith("\ufeff"):
        txt = txt[1:]
    r = csv.reader(txt.splitlines(), delimiter=";")
    _header = next(r, [])
    out: list[Block] = []
    for row in r:
        if len(row) < 5:
            continue
        eindtijd = (row[0] or "").strip()
        desc = (row[1] or "").strip()
        mins = parse_num(row[2]) or 0.0
        prem = parse_num(row[4])
        if not re.fullmatch(r"\d{1,2}:\d{2}", eindtijd):
            continue
        if not desc or desc == "-" or re.fullmatch(r"\d+([.,]\d+)?", desc):
            continue
        val = prem if prem is not None else (mins * 100.0 / 1440.0)
        if val <= 0:
            continue
        ts = resolve_titles_for_desc(desc, titles, mapping)
        if not ts:
            continue
        out.append(Block(beschrijving=desc, eindtijd=eindtijd, value=float(val), titles=ts))
    return out


def split_rect(values: list[tuple[int, float]], x: int, y: int, w: int, h: int) -> list[tuple[int, float, int, int, int, int]]:
    if not values:
        return []
    if len(values) == 1:
        i, v = values[0]
        return [(i, v, x, y, w, h)]
    total = sum(v for _, v in values)
    half = total / 2.0
    acc = 0.0
    split_idx = 0
    for j, (_, v) in enumerate(values):
        acc += v
        split_idx = j + 1
        if acc >= half:
            break
    a = values[:split_idx]
    b = values[split_idx:] or values[-1:]
    if not values[split_idx:]:
        a = values[:-1]
    sum_a = sum(v for _, v in a)
    ratio = sum_a / total if total > 0 else 0.5
    if w >= h:
        wa = max(1, int(round(w * ratio)))
        wb = max(1, w - wa)
        return split_rect(a, x, y, wa, h) + split_rect(b, x + wa, y, wb, h)
    ha = max(1, int(round(h * ratio)))
    hb = max(1, h - ha)
    return split_rect(a, x, y, w, ha) + split_rect(b, x, y + ha, w, hb)


def fit_16_9(x: int, y: int, w: int, h: int) -> tuple[int, int, int, int]:
    target = 16.0 / 9.0
    if w / max(1, h) > target:
        nw = int(h * target)
        nh = h
    else:
        nw = w
        nh = int(w / target)
    # yuv420 en diverse filters werken stabieler met even afmetingen
    if nw % 2:
        nw -= 1
    if nh % 2:
        nh -= 1
    nw = max(2, nw)
    nh = max(2, nh)
    nx = x + (w - nw) // 2
    ny = y + (h - nh) // 2
    if nx % 2:
        nx += 1
    if ny % 2:
        ny += 1
    return nx, ny, nw, nh


def layout_blocks(blocks: list[Block], width: int, height: int, gap: int) -> list[Block]:
    vals = [(i, b.value) for i, b in enumerate(blocks)]
    vals.sort(key=lambda x: x[1], reverse=True)
    total = sum(v for _, v in vals)
    if total > 100.0 and total > 0:
        s = 100.0 / total
        for i, b in enumerate(blocks):
            blocks[i].value = b.value * s
    vals = [(i, blocks[i].value) for i, _ in vals]
    total2 = sum(v for _, v in vals)
    if total2 < 100.0:
        vals.append((-1, 100.0 - total2))  # lege ruimte
    rects = split_rect(vals, 0, 0, width, height)
    for i, _v, x, y, w, h in rects:
        if i < 0:
            continue
        x += gap
        y += gap
        w = max(2, w - 2 * gap)
        h = max(2, h - 2 * gap)
        x, y, w, h = fit_16_9(x, y, w, h)
        blocks[i].x, blocks[i].y, blocks[i].w, blocks[i].h = x, y, w, h
    return blocks


def list_videos(base: Path) -> list[Path]:
    out: list[Path] = []
    for p in base.rglob("*"):
        if not p.is_file() or p.suffix not in VIDEO_EXTS:
            continue
        if p.name.startswith("._"):
            continue
        if "beginprocesresultaat" in [q.lower() for q in p.parts]:
            continue
        out.append(p)
    return sorted(out, key=lambda p: p.name.lower())


def pick_video(title: str, vids: list[Path]) -> Path | None:
    c = core_title(title)
    m = re.search(r"\((\d{1,4})\)\s*$", title)
    if m:
        n = m.group(1)
        for p in vids:
            stem = p.stem.lower()
            if stem == n or stem.startswith(n + ".") or stem.endswith(" " + n):
                return p
    words = [w for w in re.findall(r"[a-zà-ÿ0-9]{3,}", c)]
    best: tuple[float, Path] | None = None
    for p in vids:
        s = p.stem.lower()
        sc = 2.0 if c and c in s else 0.0
        for w in words:
            if w in s:
                sc += 1.0
        if sc <= 0:
            continue
        if best is None or sc > best[0]:
            best = (sc, p)
    return best[1] if best else None


@lru_cache(maxsize=1024)
def has_audio_stream(p: str) -> bool:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "a:0",
        "-show_entries",
        "stream=index",
        "-of",
        "csv=p=0",
        p,
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.returncode == 0 and bool((r.stdout or "").strip())


def render(blocks: list[Block], vids: list[Path], out_file: Path, width: int, height: int, fps: int, duration: float, diff_opacity: float) -> None:
    src_to_idx: dict[Path, int] = {}
    cmd = ["ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=black:s={width}x{height}:r={fps}:d={duration:.3f}"]
    next_idx = 1

    # verzamel bronnen
    block_srcs: list[list[Path]] = []
    for b in blocks:
        lst: list[Path] = []
        for t in b.titles:
            p = pick_video(t, vids)
            if p and p not in lst:
                lst.append(p)
        block_srcs.append(lst)
        for p in lst:
            if p not in src_to_idx:
                src_to_idx[p] = next_idx
                cmd += ["-stream_loop", "-1", "-t", f"{duration:.3f}", "-i", str(p)]
                next_idx += 1

    filters: list[str] = []
    canvas = "[0:v]"
    ci = 0
    bi = 0
    method = getattr(render, "_method", "premiere_like")

    for b, srcs in zip(blocks, block_srcs):
        if not srcs or b.w <= 2 or b.h <= 2:
            bi += 1
            continue
        scaled_labels: list[str] = []
        for si, p in enumerate(srcs):
            idx = src_to_idx[p]
            sl = f"[s{bi}_{si}]"
            filters.append(
                f"[{idx}:v]scale={b.w}:{b.h}:force_original_aspect_ratio=decrease,"
                f"pad={b.w}:{b.h}:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1{sl}"
            )
            scaled_labels.append(sl)

        if len(scaled_labels) == 1:
            comp = scaled_labels[0]
        else:
            comp = scaled_labels[0]
            for j in range(1, len(scaled_labels)):
                g0 = f"[g0_{bi}_{j}]"
                g1 = f"[g1_{bi}_{j}]"
                out = f"[m{bi}_{j}]"
                if method == "premiere_like":
                    # Zelfde kern als geëxporteerde Premiere-clips (difference in gbrp).
                    filters.append(f"{comp}format=gbrp{g0}")
                    filters.append(f"{scaled_labels[j]}format=gbrp{g1}")
                    filters.append(
                        f"{g0}{g1}blend=all_mode=difference:all_opacity={diff_opacity:.6f},format=yuv420p{out}"
                    )
                    comp = out
                elif method == "difference_full_rgb":
                    # Alias: identiek aan premiere_like; naam blijft voor oude scripts.
                    filters.append(f"{comp}format=gbrp{g0}")
                    filters.append(f"{scaled_labels[j]}format=gbrp{g1}")
                    filters.append(
                        f"{g0}{g1}blend=all_mode=difference:all_opacity={diff_opacity:.6f},format=yuv420p{out}"
                    )
                    comp = out
                elif method == "exclusion_like":
                    filters.append(f"{comp}format=gbrp{g0}")
                    filters.append(f"{scaled_labels[j]}format=gbrp{g1}")
                    filters.append(
                        f"{g0}{g1}blend=all_mode=exclusion:all_opacity={diff_opacity:.6f},format=yuv420p{out}"
                    )
                    comp = out
                elif method == "difference_yuv":
                    # Alleen ter vergelijking: difference op yuv420p (niet Premiere).
                    filters.append(
                        f"{comp}{scaled_labels[j]}blend=all_mode=difference:all_opacity={diff_opacity:.6f}{out}"
                    )
                    comp = out
                else:
                    raise RuntimeError(f"Onbekende methode: {method}")

        nxt = f"[c{ci}]"
        filters.append(f"{canvas}{comp}overlay={b.x}:{b.y}:shortest=1{nxt}")
        canvas = nxt
        ci += 1
        bi += 1

    if filters:
        # Audio: mix van alle gebruikte bronclips die audio hebben
        audio_inputs = [idx for p, idx in src_to_idx.items() if has_audio_stream(str(p))]
        if audio_inputs:
            alabels: list[str] = []
            for j, idx in enumerate(audio_inputs):
                al = f"[a{j}]"
                filters.append(
                    f"[{idx}:a]aresample=async=1:first_pts=0,atrim=0:{duration:.3f},asetpts=N/SR/TB{al}"
                )
                alabels.append(al)
            amix_out = "[am]"
            filters.append("".join(alabels) + f"amix=inputs={len(alabels)}:normalize=1:duration=longest{amix_out}")
            cmd += ["-filter_complex", ";".join(filters), "-map", canvas, "-map", amix_out, "-c:a", "aac", "-b:a", "192k"]
        else:
            cmd += ["-filter_complex", ";".join(filters), "-map", canvas]
    else:
        cmd += ["-map", "0:v"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(fps), str(out_file)]
    subprocess.run(cmd, check=True)


def main() -> int:
    ap = argparse.ArgumentParser(description="4K oppervlak-video met difference-overlap per multi-titel-blok")
    ap.add_argument("--input-json", default="", help="programma2 JSON (leeg=nieuwste in SD map)")
    ap.add_argument("--duration", type=float, default=8.0)
    ap.add_argument("--fps", type=int, default=15)
    ap.add_argument("--width", type=int, default=3840)
    ap.add_argument("--height", type=int, default=2160)
    ap.add_argument("--gap", type=int, default=8)
    ap.add_argument(
        "--difference-opacity",
        type=float,
        default=1.0,
        help="1.0 = volle difference (zoals jouw Premiere-export met opacity 100%%)",
    )
    ap.add_argument(
        "--method",
        choices=("premiere_like", "difference_full_rgb", "exclusion_like", "difference_yuv"),
        default="premiere_like",
    )
    ap.add_argument("--out-dir", default=str(OUT_DIR))
    args = ap.parse_args()

    src_json = Path(args.input_json) if args.input_json.strip() else newest_json(IN_JSON_DIR)
    d = json.loads(src_json.read_text(encoding="utf-8"))
    csv_path = Path(str(d.get("bron_csv", "")).strip())
    if not csv_path.is_file():
        raise SystemExit(f"bron_csv niet gevonden: {csv_path}")

    titles = load_titles()
    mapping = load_mapping()
    blocks = load_blocks_from_csv(csv_path, titles, mapping)
    if not blocks:
        raise SystemExit("Geen bruikbare blokken gevonden")
    blocks = layout_blocks(blocks, args.width, args.height, args.gap)
    vids = list_videos(VIDEO_BASE)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    out_file = out_dir / f"video-oppervlak-{args.method}-{date_tag(src_json.name)}.mp4"
    render._method = args.method
    render(
        blocks=blocks,
        vids=vids,
        out_file=out_file,
        width=args.width,
        height=args.height,
        fps=args.fps,
        duration=args.duration,
        diff_opacity=args.difference_opacity,
    )

    n_multi = sum(1 for b in blocks if len(b.titles) >= 2)
    print("OK video:", out_file)
    print("Methode:", args.method)
    print(f"Blokken: {len(blocks)} | Multi-titel-blokken (difference overlap): {n_multi}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
