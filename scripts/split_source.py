"""Make the Hebrew part files from the Project Ben-Yehuda text (data/source/m47208.html, the public-domain dump of
https://benyehuda.org/read/47208, typed from the Warsaw 1894 printing).

  py -3.13 -I scripts/split_source.py            # writes data/he/part-NN.he.txt and part-NN.fn.he.txt
  py -3.13 -I scripts/split_source.py --stats    # words per part, rows per part; writes nothing

Run once. After the Hebrew has been checked against the scan, data/he/ is the text and this script must not be run
again (it would undo the corrections); it stays here as the record of how the files were made.

Format of data/he/part-NN.he.txt: one row per block, a blank line between rows.
  '# text'    a heading (the gate's title)
  '> text'    the motto under a gate's title, with its source (printed line by line, joined into one row)
  '+ text'    a row that continues the print paragraph of the row before (a paragraph of more than MAX words is
              cut at the end of a sentence into rows of about TARGET words, so the two columns stay side by side)
  [^N]        the call of Ben-Yehuda's footnote N; the note's text is in part-NN.fn.he.txt as 'N) text'
  **text**    bold in the print (the section letters, catchwords)
"""
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402

MAX, TARGET = 300, 180
# a short paragraph "סימן ח" or "סימן א (צד 40)" is a section heading of Gate 11
SIMAN = re.compile(r"^סימן [א-ת\"']+( \(צד \d+\))?\.?$")


class Parse(HTMLParser):
    def __init__(self):
        super().__init__()
        self.blocks, self.fns, self.cur, self.infn, self.skip, self.fnid = [], {}, None, False, False, None

    def handle_starttag(self, t, a):
        a = dict(a)
        if t == "div" and a.get("class") == "footnotes":
            self.infn = True
        if t == "li" and self.infn:
            self.fnid = a["id"].split(":")[1]; self.fns[self.fnid] = ""
        if t in ("p", "h2"):
            self.cur = []
        if t == "a" and a.get("class") == "footnote":
            self.cur.append(f"[^{a['href'].split(':')[1]}]"); self.skip = True
        if t == "a" and a.get("class") == "reversefootnote":
            self.skip = True
        if t == "strong" and self.cur is not None:
            self.cur.append("**")
        if t == "br" and self.cur is not None:
            self.cur.append(" ")

    def handle_endtag(self, t):
        if t == "a":
            self.skip = False
        if t == "strong" and self.cur is not None:
            self.cur.append("**")
        if t in ("p", "h2") and self.cur is not None:
            s = "".join(self.cur)
            s = re.sub(r"[\s\u00a0\u200e\u200f]+", " ", s).replace("****", "").strip()
            s = re.sub(r"\*\*\s*\*\*", " ", s)
            if self.infn:
                self.fns[self.fnid] = (self.fns[self.fnid] + " " + s).strip()
            elif s:
                self.blocks.append(("h" if t == "h2" else "p", s))
            self.cur = None

    def handle_data(self, d):
        if self.cur is not None and not self.skip:
            self.cur.append(d)


def cut(text):
    """A long paragraph -> pieces of about TARGET words, cut after '.', ':' or ';' (in that order of preference)."""
    words = len(text.split())
    if words <= MAX:
        return [text]
    n = round(words / TARGET)
    out, rest = [], text
    while len(rest.split()) > MAX and n > 1:
        goal = len(rest.split()) / n
        best = None
        for m in re.finditer(r"(?<=[.:;])\s+(?=\S)", rest):
            w = len(rest[:m.start()].split())
            if w < 60 or len(rest[m.end():].split()) < 60:
                continue
            ch = rest[m.start() - 1]
            score = abs(w - goal) * (1.0 if ch in ".:" else 1.6)
            if best is None or score < best[0]:
                best = (score, m)
        if best is None:
            break
        m = best[1]
        out.append(rest[:m.start()].strip()); rest = rest[m.end():]; n -= 1
    out.append(rest.strip())
    return out


def main():
    p = Parse()
    p.feed((ROOT / "data" / "source" / "m47208.html").read_text(encoding="utf-8"))
    blocks, fns = p.blocks, p.fns
    stats = "--stats" in sys.argv
    used = set()
    for num, (title, sub, a, b) in C.PARTS.items():
        rows, motto = [], None
        for kind, s in blocks[a:b]:
            if kind == "h" or SIMAN.match(s):
                rows.append("# " + s); motto = [] if kind == "h" else None
            elif motto is not None and len(s.split()) <= 15:
                motto.append(s)   # the motto under a gate's title, printed line by line: one row
            else:
                if motto:
                    rows.append("> " + " ".join(motto))
                motto = None
                pieces = cut(s)
                rows.append(pieces[0]); rows += ["+ " + x for x in pieces[1:]]
        text = "\n\n".join(rows) + "\n"
        calls = re.findall(r"\[\^(\d+)\]", text)
        used.update(calls)
        words = sum(len(s.split()) for _, s in blocks[a:b])
        print(f"part {num:2d}: blocks {a}-{b}, {len(rows):3d} rows, {words:6d} words, notes {calls}  {title}")
        if stats:
            continue
        (ROOT / "data" / "he" / f"part-{num:02d}.he.txt").write_text(text, encoding="utf-8")
        f = ROOT / "data" / "he" / f"part-{num:02d}.fn.he.txt"
        if calls:
            f.write_text("\n\n".join(f"{n}) {fns[n]}" for n in calls) + "\n", encoding="utf-8")
        elif f.exists():
            f.unlink()
    ends = sorted((a, b) for _, _, a, b in C.PARTS.values())
    gaps = [(x[1], y[0]) for x, y in zip(ends, ends[1:]) if x[1] != y[0]]
    print("blocks", len(blocks), "gaps between parts:", gaps, "notes not placed:", sorted(set(fns) - used, key=int))


if __name__ == "__main__":
    main()
