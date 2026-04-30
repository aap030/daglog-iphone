#!/usr/bin/env python3
"""
Geïsoleerde workflow: één of meerdere mappen `poging-NNN` (twee bronnen +
Premiere-export) om de difference-techniek te ontwikkelen zonder mozaïek.

PSNR gebruikt standaard **dezelfde** schaal/pad/gbrp-blend als
maak-oppervlak-video-difference.py en de exportresolutie van premiere-export.mp4
(niet een kleine downscale-preview).

Verwacht per map:
  bron-a.mp4, bron-b.mp4, premiere-export.mp4

Typisch: `--parent "/Volumes/sdKAARTJ/voorbeelden difference" --write-reconstruct`
"""
from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

PSNR = re.compile(r"average:([0-9.]+)")


def probe_wh(path: Path) -> tuple[int, int]:
    cmd = [
        "ffprobe",
        "-v",
        "error",
        "-select_streams",
        "v:0",
        "-show_entries",
        "stream=width,height",
        "-of",
        "csv=p=0:s=x",
        str(path),
    ]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not (r.stdout or "").strip():
        return 1920, 1080
    w, h = (r.stdout or "").strip().split("x")
    return int(w), int(h)


def _scale_pad_pair(w: int, h: int) -> str:
    return (
        f"[0:v]scale={w}:{h}:force_original_aspect_ratio=decrease,"
        f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1[va];"
        f"[1:v]scale={w}:{h}:force_original_aspect_ratio=decrease,"
        f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2,setsar=1[vb]"
    )


def gbrp_difference_graph(w: int, h: int, opacity: float) -> str:
    """Zelfde kern als maak-oppervlak-video-difference.py: schaal + pad, dan gbrp difference."""
    return (
        f"{_scale_pad_pair(w, h)};"
        f"[va]format=gbrp[ga];[vb]format=gbrp[gb];"
        f"[ga][gb]blend=all_mode=difference:all_opacity={opacity:.6f},format=yuv420p[outv]"
    )


def yuv_direct_difference_graph(w: int, h: int, opacity: float) -> str:
    """Zelfde geometrie, difference direct op YUV (fout t.o.v. Premiere; alleen ter vergelijking)."""
    return (
        f"{_scale_pad_pair(w, h)};"
        f"[va][vb]blend=all_mode=difference:all_opacity={opacity:.6f},format=yuv420p[outv]"
    )


def write_reconstruct(folder: Path, opacity: float) -> Path:
    a = folder / "bron-a.mp4"
    b = folder / "bron-b.mp4"
    ref = folder / "premiere-export.mp4"
    out = folder / "ffmpeg-reconstruct.mp4"
    w, h = probe_wh(ref)
    fc = gbrp_difference_graph(w, h, opacity) + ";[0:a][1:a]amix=inputs=2:normalize=1:duration=shortest[aout]"
    cmd = [
        "ffmpeg",
        "-y",
        "-hide_banner",
        "-i",
        str(a),
        "-i",
        str(b),
        "-filter_complex",
        fc,
        "-map",
        "[outv]",
        "-map",
        "[aout]",
        "-c:v",
        "libx264",
        "-pix_fmt",
        "yuv420p",
        "-c:a",
        "aac",
        "-b:a",
        "192k",
        "-shortest",
        str(out),
    ]
    subprocess.run(cmd, check=True)
    return out


def _require_poging_files(folder: Path) -> tuple[Path, Path, Path]:
    a = folder / "bron-a.mp4"
    b = folder / "bron-b.mp4"
    ref = folder / "premiere-export.mp4"
    for p in (a, b, ref):
        if not p.is_file():
            raise SystemExit(f"Ontbreekt: {p}")
    return a, b, ref


def avg_psnr_match_export(
    folder: Path, frames: int, ss: float, opacity: float, *, use_gbrp: bool
) -> float | None:
    """PSNR tussen (live difference) en premiere-export; geometrie = exportformaat."""
    a, b, ref = _require_poging_files(folder)
    w, h = probe_wh(ref)
    body = gbrp_difference_graph(w, h, opacity) if use_gbrp else yuv_direct_difference_graph(w, h, opacity)
    fc = f"{body};[outv][2:v]psnr"
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-v",
        "info",
        "-ss",
        str(ss),
        "-i",
        str(a),
        "-ss",
        str(ss),
        "-i",
        str(b),
        "-ss",
        str(ss),
        "-i",
        str(ref),
        "-filter_complex",
        fc,
        "-frames:v",
        str(frames),
        "-f",
        "null",
        "-",
    ]
    p = subprocess.run(cmd, capture_output=True, text=True)
    txt = p.stderr + p.stdout
    vals = [float(x) for x in PSNR.findall(txt)]
    return sum(vals) / len(vals) if vals else None


def avg_psnr_quick_preview(folder: Path, use_gbrp: bool, frames: int, ss: float) -> float | None:
    """Snelle 640×360-meting (niet hetzelfde als exportketen)."""
    a, b, ref = _require_poging_files(folder)
    if use_gbrp:
        graph = (
            "[0:v]format=gbrp[ga];[1:v]format=gbrp[gb];"
            "[ga][gb]blend=all_mode=difference:all_opacity=1,format=yuv420p[p]"
        )
    else:
        graph = "[0:v][1:v]blend=all_mode=difference:all_opacity=1[p]"
    fc = f"{graph};[p]scale=640:360[p2];[2:v]scale=640:360[rf];[p2][rf]psnr"
    cmd = [
        "ffmpeg",
        "-hide_banner",
        "-v",
        "info",
        "-ss",
        str(ss),
        "-i",
        str(a),
        "-ss",
        str(ss),
        "-i",
        str(b),
        "-ss",
        str(ss),
        "-i",
        str(ref),
        "-filter_complex",
        fc,
        "-frames:v",
        str(frames),
        "-f",
        "null",
        "-",
    ]
    p = subprocess.run(cmd, capture_output=True, text=True)
    txt = p.stderr + p.stdout
    vals = [float(x) for x in PSNR.findall(txt)]
    return sum(vals) / len(vals) if vals else None


def list_poging_dirs(parent: Path) -> list[Path]:
    out = sorted(p for p in parent.glob("poging-*") if p.is_dir())
    if not out:
        raise SystemExit(f"Geen mappen poging-* gevonden in {parent}")
    return out


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Geïsoleerde Premiere-difference check (poging-mappen). "
        "Gebruik --parent om alle poging-* in één keer te draaien."
    )
    ap.add_argument(
        "poging_dir",
        nargs="?",
        type=Path,
        default=None,
        help="bv. .../voorbeelden difference/poging-001 (optioneel als --parent)",
    )
    ap.add_argument(
        "--parent",
        type=Path,
        default=None,
        help="bovenmap; alle submappen poging-* worden verwerkt (aanbevolen voor de twee voorbeelden)",
    )
    ap.add_argument("--frames", type=int, default=60)
    ap.add_argument("--ss", type=float, default=0.5, help="start offset seconden")
    ap.add_argument(
        "--yuv",
        action="store_true",
        help="meet ook difference direct op YUV (zelfde schaal/pad als export)",
    )
    ap.add_argument(
        "--quick-preview",
        action="store_true",
        help="extra: oude 640×360 PSNR (los van exportketen)",
    )
    ap.add_argument(
        "--write-reconstruct",
        action="store_true",
        help="schrijf ffmpeg-reconstruct.mp4 per map",
    )
    ap.add_argument(
        "--opacity",
        type=float,
        default=1.0,
        help="difference-opacity (default 1 = volle difference)",
    )
    args = ap.parse_args()
    if args.parent is not None:
        dirs = list_poging_dirs(args.parent.resolve())
    elif args.poging_dir is not None:
        dirs = [args.poging_dir.resolve()]
    else:
        ap.error("geef poging_dir of --parent")

    for d in dirs:
        g = avg_psnr_match_export(d, args.frames, args.ss, args.opacity, use_gbrp=True)
        print(
            f"{d.name}: gbrp (exportketen) gem. PSNR vs premiere-export ≈ {g:.2f} dB"
            if g
            else f"{d.name}: geen PSNR (gbrp)"
        )
        if args.yuv:
            y = avg_psnr_match_export(d, args.frames, args.ss, args.opacity, use_gbrp=False)
            print(
                f"{d.name}: yuv-direct (zelfde geometrie) gem. PSNR ≈ {y:.2f} dB"
                if y
                else f"{d.name}: geen PSNR (yuv)"
            )
        if args.quick_preview:
            qg = avg_psnr_quick_preview(d, True, args.frames, args.ss)
            print(
                f"{d.name}: quick 640×360 gbrp ≈ {qg:.2f} dB" if qg else f"{d.name}: geen quick PSNR"
            )
        if args.write_reconstruct:
            path = write_reconstruct(d, args.opacity)
            print(f"{d.name}: geschreven {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
