#!/usr/bin/env python3
"""
Maak een video van programma2 JSON-output.

Default flow:
- leest nieuwste JSON uit /Volumes/sdKAARTJ/gegenereerde-videos
- schrijft video naar /Volumes/sdKAARTJ/gegenereerde-videos-mp4

Elk item (hoofdtitel) wordt een videosegment met duur op basis van totaal_minuten.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path


SD_ROOT = Path("/Volumes/sdKAARTJ")
IN_DIR_DEFAULT = SD_ROOT / "gegenereerde-videos"
OUT_DIR_DEFAULT = SD_ROOT / "gegenereerde-videos-mp4"


def newest_json(in_dir: Path) -> Path:
    files = sorted(in_dir.glob("*.json"), key=lambda p: p.stat().st_mtime, reverse=True)
    if not files:
        raise FileNotFoundError(f"Geen JSON gevonden in {in_dir}")
    return files[0]


def date_tag_from_name(name: str) -> str:
    m = re.search(r"(20\d{2}-\d{2}-\d{2})", name)
    return m.group(1) if m else "onbekende-datum"


PALETTE = [
    "0x1f2937",  # donkerblauwgrijs
    "0x065f46",  # groen
    "0x7c2d12",  # bruinrood
    "0x312e81",  # paars
    "0x1e3a8a",  # blauw
    "0x3f3f46",  # grijs
    "0x3f6212",  # olijf
    "0x7f1d1d",  # donkerrood
]


def build_segments(items: list[dict], seconds_per_minute: float, min_seconds: float) -> list[tuple[str, float, float]]:
    out: list[tuple[str, float, float]] = []
    t = 0.0
    for it in items:
        title = str(it.get("hoofdtitel", "")).strip()
        mins = float(it.get("totaal_minuten", 0) or 0)
        if not title:
            continue
        dur = max(min_seconds, mins * seconds_per_minute)
        out.append((title, t, t + dur))
        t += dur
    return out


def main() -> int:
    ap = argparse.ArgumentParser(description="Maak video van video-programma2 JSON")
    ap.add_argument("--input-json", default="", help="Input JSON pad (leeg=nieuwste in SD map)")
    ap.add_argument("--in-dir", default=str(IN_DIR_DEFAULT), help="Map met JSON inputbestanden")
    ap.add_argument("--out-dir", default=str(OUT_DIR_DEFAULT), help="Map voor MP4 output")
    ap.add_argument("--format", choices=("mp4", "mov", "mkv"), default="mp4", help="Videoformaat/container")
    ap.add_argument("--resolution", default="3840x2160", help="Uitvoerresolutie, bv 3840x2160")
    ap.add_argument("--fps", type=int, default=30)
    ap.add_argument("--seconds-per-minute", type=float, default=0.9, help="Videoseconden per logminuut")
    ap.add_argument("--min-seconds-per-item", type=float, default=1.2)
    args = ap.parse_args()

    in_dir = Path(args.in_dir)
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    src = Path(args.input_json) if args.input_json.strip() else newest_json(in_dir)
    d = json.loads(src.read_text(encoding="utf-8"))
    items = d.get("items") or []
    if not isinstance(items, list) or not items:
        raise SystemExit(f"Geen items in {src}")

    segs = build_segments(items, args.seconds_per_minute, args.min_seconds_per_item)
    if not segs:
        raise SystemExit("Geen segmenten om te renderen")
    total_seconds = segs[-1][2]

    tag = date_tag_from_name(src.name)
    out_video = out_dir / f"video-overzicht-{tag}.{args.format}"

    with tempfile.TemporaryDirectory(prefix="daglog-mp4-") as td:
        tdir = Path(td)
        seg_files: list[Path] = []
        for idx, (_title, st, en) in enumerate(segs, start=1):
            dur = max(0.08, en - st)
            color = PALETTE[(idx - 1) % len(PALETTE)]
            seg = tdir / f"seg-{idx:04d}.mp4"
            cmd_seg = [
                "ffmpeg",
                "-y",
                "-f",
                "lavfi",
                "-i",
                f"color=c={color}:s={args.resolution}:r={args.fps}:d={dur:.3f}",
                "-c:v",
                "libx264",
                "-pix_fmt",
                "yuv420p",
                str(seg),
            ]
            subprocess.run(cmd_seg, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            seg_files.append(seg)

        concat_txt = tdir / "concat.txt"
        concat_txt.write_text(
            "".join(f"file '{p.as_posix()}'\n" for p in seg_files),
            encoding="utf-8",
        )
        cmd_join = [
            "ffmpeg",
            "-y",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(concat_txt),
            "-c",
            "copy",
            str(out_video),
        ]
        subprocess.run(cmd_join, check=True)

    print("OK video:", out_video)
    print(f"Segmenten: {len(segs)} | Totale videoduur: {total_seconds:.1f}s")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
