"""The page images of the Scan panel: docs/scans/<scan page>.jpg for every page in data/he/pages.tsv.

  py -3.13 -I scripts/scan_images.py

Source: the Google Books page images of Warsaw 1894 (id VK665EXNdUwC), saved as PNG in the scans folder of the
workspace (openseforim-scans/scans/krochmal-moreh-nevukhe-ha-zeman/google-VK665EXNdUwC; not in this repository).
Each is made 1,200 px wide, greyscale JPEG. The images are committed: CI does not have the scans folder.
A page that has its image already is passed over (--force makes it again).
"""
import csv
import sys
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT.parent / "openseforim-scans" / "scans" / "krochmal-moreh-nevukhe-ha-zeman" / "google-VK665EXNdUwC"
OUT = ROOT / "docs" / "scans"
W = 1200

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader((ROOT / "data" / "he" / "pages.tsv").open(encoding="utf-8"), delimiter="\t"))
    made = missing = 0
    for r in rows:
        stem = r["scan page"]
        src, out = SRC / f"{stem}.png", OUT / f"{stem}.jpg"
        if out.exists() and "--force" not in sys.argv:
            continue
        if not src.exists():
            print(f"no source image: {src}"); missing += 1
            continue
        im = Image.open(src).convert("L")
        im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
        im.save(out, "JPEG", quality=72, optimize=True)
        made += 1
    print(f"{made} images made, {missing} missing, {len(list(OUT.glob('*.jpg')))} in docs/scans")
