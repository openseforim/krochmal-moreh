"""Sentence alignment of a part: the reader can show each paragraph row as sentence pairs, the Hebrew beside the
English that translates it (the Display option "Sentences" of the site).

  py -3.13 -I scripts/seg_align.py auto N    -> data/seg/part-NN.anchors.txt, a first proposal: both sides are cut
                                                at the end of a sentence or clause (. ; : ? ! and a dash between
                                                spaces) and paired by length (it does not overwrite an existing
                                                file without --force)
  py -3.13 -I scripts/seg_align.py apply N   -> reads data/seg/part-NN.anchors.txt, checks it, writes
                                                data/seg/part-NN.seg.json (read by scripts/build_site.py) and
                                                data/seg/part-NN.pairs.txt (the pairs side by side, for review)

anchors.txt is the source. A line `uK` names a row; each line after it starts one more pair of that row:

  u4
  אחר תקטן בעיניו || Then even rational apprehension

The Hebrew words before `||` are the first words of the pair in the Hebrew row, the English words after it the
first words of the pair in the English block, copied exactly. Each is looked for after the start of the pair
before it, at the start of a word; the first place found is the cut. The first pair of a row starts at the start
of the row and has no line. A row that is not listed, or has no line, stays one paragraph. A pair can start at
any word (also after a comma): Krochmal's sentences are long.
seg.json keeps the cut positions (characters) in the Hebrew row and in the English block, with a hash of each.
When a text fix changes a row later, its hash no longer matches and the build shows that row as one paragraph
(and says so) until `apply N` is run again.
The proposal of `auto` is only a start: the pairs of parts 2-6 were read and corrected by hand (17-Dec-2026).
"""
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
SEG = ROOT / "data" / "seg"
sys.path.insert(0, str(Path(__file__).parent))
import build_site as B  # noqa: E402
from oskit import oslib  # noqa: E402

OPEN, CLOSE = "([", ")]"
ABBR = {"r", "cf", "p", "pp", "ch", "vol", "e.g", "i.e", "etc", "st", "no"}
DASH = "–—"


def cuts(text, lang):
    """Character offsets where a new piece starts."""
    out, depth, n = [], 0, len(text)
    for i, c in enumerate(text):
        if c in OPEN:
            depth += 1
        elif c in CLOSE:
            depth = max(0, depth - 1)
        elif depth:
            continue
        elif c in ".;:?!":
            j = i + 1
            while j < n and text[j] in "\"'”’)]*":
                j += 1
            if j >= n or text[j] != " ":
                continue
            if c == "." and lang == "en":
                w = re.search(r"([A-Za-z.]+)$", text[:i])
                if w and (w.group(1).lower() in ABBR or len(w.group(1)) == 1):
                    continue
            if lang == "en" and c in ";:" and text[j + 1:j + 2].islower() and False:
                continue
            out.append(j + 1)
        elif c in DASH and text[i - 1:i] == " " and text[i + 1:i + 2] == " " and i > 1:
            # the dash opens the next piece; a full stop just before it has made the cut already
            if not out or out[-1] != i:
                out.append(i)
    return [k for k in sorted(set(out)) if text[:k].strip() and text[k:].strip(" –—")]


def rows(num):
    """[(row number, Hebrew, English)] of the paragraph rows of part num, as the build shows them."""
    he = B.he_rows(num)
    en = B.read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    return [(i, h, B.en_text(kind, x)) for i, ((kind, h), x) in enumerate(zip(he, en), 1) if kind in "pc"]


def pieces(text, lang):
    return oslib.seg_split(text, cuts(text, lang))


def weight(s):
    return max(1, len(re.sub(r"\[[^\]]*\]|[*⚠\d]", "", s)))


def propose(hp, ep):
    """Monotone grouping of the pieces by length (dynamic programme); [(h0, h1, e0, e1)] with ends exclusive."""
    hw, ew = [weight(s) for s in hp], [weight(s) for s in ep]
    r = sum(ew) / sum(hw)
    n, m, INF = len(hp), len(ep), float("inf")
    best = [[INF] * (m + 1) for _ in range(n + 1)]
    back = [[None] * (m + 1) for _ in range(n + 1)]
    best[0][0] = 0
    for i in range(n + 1):
        for j in range(m + 1):
            if best[i][j] == INF:
                continue
            for a in range(1, 6):
                for b in range(1, 6):
                    if i + a > n or j + b > m:
                        continue
                    x, y = sum(hw[i:i + a]) * r, sum(ew[j:j + b])
                    c = best[i][j] + (x - y) ** 2 / (x + y) + 6 * (a + b - 2) + 3
                    if c < best[i + a][j + b]:
                        best[i + a][j + b], back[i + a][j + b] = c, (i, j)
    if best[n][m] == INF:
        return [(0, n, 0, m)]
    out, i, j = [], n, m
    while (i, j) != (0, 0):
        pi, pj = back[i][j]
        out.append((pi, i, pj, j)); i, j = pi, pj
    return out[::-1]


def find(text, words, start):
    """The offset of `words` in text at or after `start`, at the start of a word; -1 if not there."""
    k = text.find(words, start)
    while k > 0 and text[k - 1] != " ":
        k = text.find(words, k + 1)
    return k


def anchor(text, cut, prev):
    """The shortest run of words at `cut` (at least 3) that find() meets first there when it starts after `prev`."""
    w = text[cut:].split()
    for n in range(3, len(w) + 1):
        a = " ".join(w[:n])
        if find(text, a, prev + 1) == cut:
            return a
    return " ".join(w)


def auto(num, force):
    f = SEG / f"part-{num:02d}.anchors.txt"
    if f.exists() and not force:
        sys.exit(f"{f.name} is there; --force to write it again")
    SEG.mkdir(parents=True, exist_ok=True)
    out = []
    for i, h, x in rows(num):
        hc, ec = cuts(h, "he"), cuts(x, "en")
        g = propose(oslib.seg_split(h, hc), oslib.seg_split(x, ec))
        out.append(f"u{i}")
        ph = pe = 0
        for a, b, c, d in g[:-1]:
            out.append(f"{anchor(h, hc[b - 1], ph)} || {anchor(x, ec[d - 1], pe)}")
            ph, pe = hc[b - 1], ec[d - 1]
    f.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote data/seg/{f.name}")


def apply(num):
    want, key = {}, None
    for n, line in enumerate((SEG / f"part-{num:02d}.anchors.txt").read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if re.fullmatch(r"u\d+", line):
            key = line; want[key] = []
        elif line and not line.startswith("#"):
            if "||" not in line or key is None:
                sys.exit(f"line {n}: cannot read '{line}'")
            want[key].append([s.strip() for s in line.split("||", 1)] + [n])
    res, pairs, total, bad = {}, [], 0, []
    for i, h, x in rows(num):
        key = f"u{i}"
        marks = want.pop(key, [])
        if not marks:
            continue
        hcut, ecut, ph, pe = [], [], 0, 0
        for a, b, n in marks:
            ph, pe = find(h, a, ph + 1), find(x, b, pe + 1)
            if ph < 0 or pe < 0:
                bad.append(f"line {n} ({key}): not found after the pair before: " + (a if ph < 0 else b)); break
            hcut.append(ph); ecut.append(pe)
        else:
            res[key] = {"he": oslib.seg_hash(h), "en": oslib.seg_hash(x), "he_cuts": hcut, "en_cuts": ecut}
            hp, ep = oslib.seg_split(h, hcut), oslib.seg_split(x, ecut)
            total += len(hp)
            pairs.append(f"=== {key}")
            for k, (a, b) in enumerate(zip(hp, ep), 1):
                pairs += [f"{k}  {a}", f"   {b}", ""]
    bad += [f"{k}: no such paragraph row" for k in want]
    if bad:
        sys.exit("\n".join(bad))
    (SEG / f"part-{num:02d}.seg.json").write_text(
        json.dumps({"part": num, "rows": res}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8", newline="\n")
    (SEG / f"part-{num:02d}.pairs.txt").write_text("\n".join(pairs), encoding="utf-8", newline="\n")
    print(f"part {num}: {len(res)} rows aligned, {total} pairs")


if __name__ == "__main__":
    cmd, num = sys.argv[1], int(sys.argv[2])
    apply(num) if cmd == "apply" else auto(num, "--force" in sys.argv)
