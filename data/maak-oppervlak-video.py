#!/usr/bin/env python3
"""
Maak een mozaiek-video op basis van oppervlak (niet segmentduur).

- Elke hoofdtitel krijgt een tegel met oppervlak ~ aandeel van 24 uur
  (voorkeur: `premiere_waarde_som` uit programma2 JSON).
- Elke tegel toont een (loopende) videobron uit de SD video-map.
- Geen handmatige kleuren; inhoud is de video zelf.

Input JSON (default):
  /Volumes/sdKAARTJ/gegenereerde-videos/video-programma2-YYYY-MM-DD.json

Output video (default):
  /Volumes/sdKAARTJ/gegenereerde-videos-mp4/video-oppervlak-YYYY-MM-DD.mp4
"""
from __future__ import annotations

import argparse
import json
import math
import re
import subprocess
from dataclasses import dataclass
from pathlib import Path


SD_ROOT = Path("/Volumes/sdKAARTJ")
IN_DIR = SD_ROOT / "gegenereerde-videos"
OUT_DIR = SD_ROOT / "gegenereerde-videos-mp4"
VIDEO_BASE = SD_ROOT / "tijdvideografiek project" / "time stamp vertaalvideos"
VIDEO_EXTS = {".mp4", ".mov", ".m4v", ".MP4", ".MOV", ".M4V"}


@dataclass
class Tile:
    title: str
    value: float
    x: int
    y: int
    w: int
    h: int
    src: Path | None


def newest_json(in_dir: Path) -> Path:
    files = sorted(in_dir.glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not files:
        raise FileNotFoundError(f"Geen JSON in {in_dir}")
    return files[0]


def date_tag(name: str) -> str:
    m = re.search(r"(20\d{2}-\d{2}-\d{2})", name)
    return m.group(1) if m else "onbekende-datum"


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", (s or "").strip().lower())


def core_title(s: str) -> str:
    t = norm(s)
    t = re.sub(r"\(\d{1,4}\)\s*$", "", t).strip()
    return t


def title_number(s: str) -> str | None:
    m = re.search(r"\((\d{1,4})\)\s*$", s)
    return m.group(1) if m else None


def list_videos(base: Path) -> list[Path]:
    out: list[Path] = []
    if not base.is_dir():
        return out
    for p in base.rglob("*"):
        if not p.is_file() or p.suffix not in VIDEO_EXTS:
            continue
        if p.name.startswith("._"):
            continue
        if "beginprocesresultaat" in [x.lower() for x in p.parts]:
            continue
        out.append(p)
    return sorted(out, key=lambda p: p.name.lower())


def pick_video_for_title(title: str, videos: list[Path]) -> Path | None:
    c = core_title(title)
    num = title_number(title)
    if not videos:
        return None

    # 1) Eerst nummermatch op bestandsstem
    if num:
        for p in videos:
            stem = p.stem.lower()
            if stem == num or stem.startswith(num + ".") or stem.endswith(" " + num):
                return p

    words = [w for w in re.findall(r"[a-zà-ÿ0-9]{3,}", c) if w not in {"algemeen"}]
    if not words:
        return None

    best: tuple[float, Path] | None = None
    for p in videos:
        stem = p.stem.lower()
        score = 0.0
        for w in words:
            if w in stem:
                score += 1.0
        if c and c in stem:
            score += 2.0
        if score <= 0:
            continue
        cand = (score, p)
        if best is None or cand[0] > best[0]:
            best = cand
    return best[1] if best else None


def split_rect(values: list[tuple[str, float]], x: int, y: int, w: int, h: int) -> list[tuple[str, float, int, int, int, int]]:
    """Simpel slice-and-dice treemap."""
    if not values:
        return []
    if len(values) == 1:
        t, v = values[0]
        return [(t, v, x, y, w, h)]

    total = sum(v for _, v in values)
    half = total / 2.0
    acc = 0.0
    split_idx = 0
    for i, (_, v) in enumerate(values):
        acc += v
        split_idx = i + 1
        if acc >= half:
            break
    left = values[:split_idx]
    right = values[split_idx:]
    if not right:  # safety
        left = values[:-1]
        right = values[-1:]

    sum_left = sum(v for _, v in left)
    ratio = sum_left / total if total > 0 else 0.5

    if w >= h:
        w_left = max(1, int(round(w * ratio)))
        w_right = max(1, w - w_left)
        return split_rect(left, x, y, w_left, h) + split_rect(right, x + w_left, y, w_right, h)
    else:
        h_top = max(1, int(round(h * ratio)))
        h_bottom = max(1, h - h_top)
        return split_rect(left, x, y, w, h_top) + split_rect(right, x, y + h_top, w, h_bottom)


def fit_16_9_in_rect(x: int, y: int, w: int, h: int) -> tuple[int, int, int, int]:
    """
    Maak binnen elk vak een exact 16:9-vlak (centered).
    Zo blijven alle videovlakken altijd dezelfde verhouding.
    """
    if w <= 0 or h <= 0:
        return x, y, max(2, w), max(2, h)
    target = 16.0 / 9.0
    cur = w / h
    if cur > target:
        # te breed: hoogte bepaalt
        nw = int(h * target)
        nh = h
    else:
        # te hoog: breedte bepaalt
        nw = w
        nh = int(w / target)
    nw = max(2, nw)
    nh = max(2, nh)
    nx = x + (w - nw) // 2
    ny = y + (h - nh) // 2
    return nx, ny, nw, nh


def build_tiles(
    items: list[dict],
    screen_w: int,
    screen_h: int,
    gap: int,
    videos: list[Path],
    target_total: float = 100.0,  # 24u = 100%
) -> list[Tile]:
    vals: list[tuple[str, float]] = []
    for it in items:
        t = str(it.get("hoofdtitel", "")).strip()
        # Leidend: aandeel van 24h uit Premiere-kolom (opgeteld per hoofdtitel)
        # Fallback: totaal_minuten.
        v = float(it.get("premiere_waarde_som", 0) or 0.0)
        if v <= 0:
            v = float(it.get("totaal_minuten", 0) or 0.0)
        if not t or v <= 0:
            continue
        vals.append((t, v))
    vals.sort(key=lambda x: x[1], reverse=True)
    if not vals:
        return []

    vals_sum = sum(v for _, v in vals)
    # Normaliseer op vaste 24u-basis (100%): als data boven 100 zit, schaal terug.
    if vals_sum > target_total and vals_sum > 0:
        scale = target_total / vals_sum
        vals = [(t, v * scale) for t, v in vals]
        vals_sum = target_total
    # Voeg lege ruimte toe als niet alles van de dag gekoppeld is.
    rest = max(0.0, target_total - vals_sum)
    if rest > 0:
        vals.append(("__LEEG__", rest))
    raw = split_rect(vals, 0, 0, screen_w, screen_h)
    tiles: list[Tile] = []
    for title, value, x, y, w, h in raw:
        gx = x + gap
        gy = y + gap
        gw = max(2, w - 2 * gap)
        gh = max(2, h - 2 * gap)
        gx, gy, gw, gh = fit_16_9_in_rect(gx, gy, gw, gh)
        src = None if title == "__LEEG__" else pick_video_for_title(title, videos)
        tiles.append(Tile(title=title, value=value, x=gx, y=gy, w=gw, h=gh, src=src))
    return tiles


def render_video(tiles: list[Tile], out_file: Path, width: int, height: int, fps: int, duration: float) -> None:
    cmd = [
        "ffmpeg",
        "-y",
        "-f",
        "lavfi",
        "-i",
        f"color=c=black:s={width}x{height}:r={fps}:d={duration:.3f}",
    ]

    input_idx = 1
    source_tiles: list[tuple[Tile, int]] = []
    for t in tiles:
        if t.src is None:
            continue
        cmd += ["-stream_loop", "-1", "-t", f"{duration:.3f}", "-i", str(t.src)]
        source_tiles.append((t, input_idx))
        input_idx += 1

    filter_parts: list[str] = []
    current = "[0:v]"
    for i, (t, idx) in enumerate(source_tiles):
        vid = f"[v{i}]"
        nxt = f"[c{i}]"
        filter_parts.append(
            f"[{idx}:v]scale={t.w}:{t.h}:force_original_aspect_ratio=increase,crop={t.w}:{t.h},setsar=1{vid}"
        )
        filter_parts.append(f"{current}{vid}overlay={t.x}:{t.y}:shortest=1{nxt}")
        current = nxt

    if filter_parts:
        cmd += ["-filter_complex", ";".join(filter_parts), "-map", current]
    else:
        cmd += ["-map", "0:v"]

    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p", "-r", str(fps), str(out_file)]
    subprocess.run(cmd, check=True)


def main() -> int:
    ap = argparse.ArgumentParser(description="Render oppervlak-video uit programma2 JSON")
    ap.add_argument("--input-json", default="", help="Input JSON pad (leeg = nieuwste in SD map)")
    ap.add_argument("--width", type=int, default=3840)
    ap.add_argument("--height", type=int, default=2160)
    ap.add_argument("--fps", type=int, default=15)
    ap.add_argument("--duration", type=float, default=14.0)
    ap.add_argument("--gap", type=int, default=8)
    args = ap.parse_args()

    src = Path(args.input_json) if args.input_json.strip() else newest_json(IN_DIR)
    out_tag = date_tag(src.name)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    out_file = OUT_DIR / f"video-oppervlak-{out_tag}.mp4"

    d = json.loads(src.read_text(encoding="utf-8"))
    items = d.get("items") or []
    if not isinstance(items, list) or not items:
        raise SystemExit("Geen items in input JSON")

    vids = list_videos(VIDEO_BASE)
    tiles = build_tiles(items, args.width, args.height, args.gap, vids)
    render_video(tiles, out_file, args.width, args.height, args.fps, args.duration)

    matched = sum(1 for t in tiles if t.src is not None)
    print("OK video:", out_file)
    print(f"Tegels: {len(tiles)} | Met videobron: {matched} | Zonder videobron: {len(tiles) - matched}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
