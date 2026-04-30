#!/usr/bin/env python3
"""
Bereken videovlakken op een scherm (standaard 4K: 3840x2160).

Voorbeeld:
  python3 data/videovertaling-4k-layout.py --cols 3 --rows 2 --margin 80 --gap 24
  python3 data/videovertaling-4k-layout.py --cols 4 --rows 3 --format csv
"""
from __future__ import annotations

import argparse
import csv
import json
import sys
from dataclasses import asdict, dataclass


@dataclass
class Rect:
    idx: int
    col: int
    row: int
    x: int
    y: int
    width: int
    height: int


def parse_screen(s: str) -> tuple[int, int]:
    raw = (s or "").lower().replace(" ", "")
    if "x" not in raw:
        raise ValueError("Gebruik schermformaat als WxH, bv 3840x2160")
    w, h = raw.split("x", 1)
    sw = int(w)
    sh = int(h)
    if sw <= 0 or sh <= 0:
        raise ValueError("Schermbreedte/hoogte moeten > 0 zijn")
    return sw, sh


def build_layout(
    screen_w: int,
    screen_h: int,
    cols: int,
    rows: int,
    margin: int,
    gap: int,
) -> list[Rect]:
    if cols <= 0 or rows <= 0:
        raise ValueError("cols en rows moeten > 0 zijn")
    if margin < 0 or gap < 0:
        raise ValueError("margin en gap moeten >= 0 zijn")

    usable_w = screen_w - 2 * margin - (cols - 1) * gap
    usable_h = screen_h - 2 * margin - (rows - 1) * gap
    if usable_w <= 0 or usable_h <= 0:
        raise ValueError("Te weinig ruimte: verlaag margin/gap of cols/rows")

    cell_w = usable_w // cols
    cell_h = usable_h // rows
    if cell_w <= 0 or cell_h <= 0:
        raise ValueError("Vlakken vallen op 0 pixels; pas instellingen aan")

    rects: list[Rect] = []
    idx = 1
    for r in range(rows):
        for c in range(cols):
            x = margin + c * (cell_w + gap)
            y = margin + r * (cell_h + gap)

            # Restpixels in de laatste kolom/rij zodat exact op schermmaat eindigt.
            w = cell_w
            h = cell_h
            if c == cols - 1:
                right_target = screen_w - margin
                w = right_target - x
            if r == rows - 1:
                bottom_target = screen_h - margin
                h = bottom_target - y

            rects.append(Rect(idx=idx, col=c + 1, row=r + 1, x=x, y=y, width=w, height=h))
            idx += 1
    return rects


def print_csv(rects: list[Rect]) -> None:
    w = csv.writer(sys.stdout)
    w.writerow(["idx", "col", "row", "x", "y", "width", "height"])
    for r in rects:
        w.writerow([r.idx, r.col, r.row, r.x, r.y, r.width, r.height])


def main() -> int:
    ap = argparse.ArgumentParser(description="Bereken 4K videovlak posities")
    ap.add_argument("--screen", default="3840x2160", help="Schermformaat, bv 3840x2160")
    ap.add_argument("--cols", type=int, required=True, help="Aantal kolommen")
    ap.add_argument("--rows", type=int, required=True, help="Aantal rijen")
    ap.add_argument("--margin", type=int, default=0, help="Buitenmarge in pixels")
    ap.add_argument("--gap", type=int, default=0, help="Ruimte tussen vlakken in pixels")
    ap.add_argument("--format", choices=("json", "csv"), default="json")
    args = ap.parse_args()

    sw, sh = parse_screen(args.screen)
    rects = build_layout(
        screen_w=sw,
        screen_h=sh,
        cols=args.cols,
        rows=args.rows,
        margin=args.margin,
        gap=args.gap,
    )

    if args.format == "csv":
        print_csv(rects)
    else:
        out = {
            "screen": {"width": sw, "height": sh},
            "grid": {"cols": args.cols, "rows": args.rows, "margin": args.margin, "gap": args.gap},
            "rects": [asdict(r) for r in rects],
        }
        print(json.dumps(out, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
