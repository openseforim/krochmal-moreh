"""Cut the page images of the scan into strips that can be read at full size, one time for all agents.

  py -3.13 -I scripts/scan_strips.py            every page image that has no strips yet
  py -3.13 -I scripts/scan_strips.py 31 45      only printed pages 31-45 (PA31..PA45)

Source: <scans>/google-VK665EXNdUwC/<pid>.png (about 1,600 x 2,500 px). Output: <scans>/strips/<pid>_1.png ...
<pid>_5.png, from the top of the page down, each with 45 px of the strip before and after it, so that no line is
cut in two without being whole in one strip. The folder is outside this repository (drive D, by the junction).
A scan-check agent reads these files; it does not cut its own.
"""
import sys
from pathlib import Path

from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
SCANS = ROOT.parent / "openseforim-scans" / "scans" / "krochmal-moreh-nevukhe-ha-zeman"
SRC, OUT = SCANS / "google-VK665EXNdUwC", SCANS / "strips"
N, OVER = 5, 45

if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    args = [int(a) for a in sys.argv[1:] if a.isdigit()]
    pages = sorted(SRC.glob("*.png"))
    if len(args) == 2:
        want = {f"PA{n}" for n in range(args[0], args[1] + 1)}
        pages = [p for p in pages if p.stem in want]
    made = 0
    for p in pages:
        if (OUT / f"{p.stem}_{N}.png").exists():
            continue
        im = Image.open(p)
        h = im.height
        for i in range(N):
            top, bottom = max(0, i * h // N - OVER), min(h, (i + 1) * h // N + OVER)
            im.crop((0, top, im.width, bottom)).save(OUT / f"{p.stem}_{i + 1}.png")
        made += 1
    print(f"strips made for {made} pages; {len(list(OUT.glob('*_1.png')))} pages have strips in {OUT}")
