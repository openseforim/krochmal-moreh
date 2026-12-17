"""Apply the report of a scan check to the Hebrew text: corrections, page starts, false paragraph breaks.

  py -3.13 -I scripts/scan_apply.py data/scan/part-10.tsv            a dry run: says what it would do
  py -3.13 -I scripts/scan_apply.py data/scan/part-10.tsv --apply    does it

The report is a tab-separated file that a scan-check agent writes (SCAN_BRIEF.md), one line for each finding;
`#` starts a comment line. The kinds of line:

  fix    PART  ROW  TYPED WORDS       PRINT WORDS        NOTE   the typed words (with enough words around them to be
                                                               found one time in the row) become the print words
  page   PART  ROW  FIRST WORDS       PRINTED PAGE       NOTE   a printed page starts with these words in the row
  join   PART  ROW                                       NOTE   the print has no paragraph break before this row:
                                                               the row becomes a `+ ` row (Hebrew and English)
  doubt  PART  ROW  TYPED WORDS       WHAT THE PRINT HAS NOTE   not applied: only printed, for a look at the image

What it checks before it writes anything: each `fix` is found exactly one time in its row; each page's first words
are in its row (after the fixes); a page is not in data/he/pages.tsv already. One fault stops the whole run.
After --apply it runs `seg_align.py apply N` when the part has anchors, and `build_site.py --check N` when the part
has English. A fix in a row that is translated already is listed at the end: read the English of that row again.
Run it before the part is translated, and nothing is left to read again.
"""
import csv
import re
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
HE, EN, SEG = ROOT / "data" / "he", ROOT / "data" / "en", ROOT / "data" / "seg"
BOOK = "VK665EXNdUwC"
POINTS = re.compile(r"[֑-ֽֿ-ׇ]")


def loose(s):
    """Letters only (no points, punctuation, bold marks or spaces): the way the build looks for a page start."""
    return re.sub(r"[^א-ת]", "", POINTS.sub("", s))


def blocks(path):
    """The rows of a part file: the text between blank lines, in order."""
    return re.split(r"\n\s*\n", path.read_text(encoding="utf-8").replace("\r\n", "\n").strip("\n"))


def save(path, rows):
    path.write_text("\n\n".join(rows) + "\n", encoding="utf-8", newline="\n")


def main():
    report = Path(sys.argv[1])
    apply = "--apply" in sys.argv
    lines = []
    for n, line in enumerate(report.read_text(encoding="utf-8-sig").splitlines(), 1):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        c = [x.strip() for x in line.split("\t")] + [""] * 6
        if c[0] not in ("fix", "page", "join", "doubt"):
            sys.exit(f"line {n}: unknown kind {c[0]!r}")
        lines.append((n, c[0], int(c[1]), int(c[2]), c[3], c[4], c[5]))
    parts = sorted({x[2] for x in lines})
    he = {p: blocks(HE / f"part-{p:02d}.he.txt") for p in parts}
    en = {p: blocks(EN / f"part-{p:02d}.en.txt") for p in parts if (EN / f"part-{p:02d}.en.txt").exists()}
    faults, reread, counts = [], [], {"fix": 0, "page": 0, "join": 0, "doubt": 0}

    for n, kind, p, row, a, b, note in lines:
        if not 1 <= row <= len(he[p]):
            faults.append(f"line {n}: part {p} has no row {row}")
            continue
        counts[kind] += 1
        if kind == "fix":
            k = he[p][row - 1].count(a)
            if k != 1:
                faults.append(f"line {n}: part {p} row {row}: the typed words are there {k} times: {a}")
                continue
            he[p][row - 1] = he[p][row - 1].replace(a, b)
            print(f"fix    {p}:{row}  {a}  ->  {b}")
            if p in en:
                reread.append(f"part {p} row {row}: {a} -> {b}")
        elif kind == "join":
            for name, rows in (("Hebrew", he[p]), ("English", en.get(p))):
                if rows is None:
                    continue
                r = rows[row - 1]
                if r.startswith(("# ", "> ")):
                    faults.append(f"line {n}: part {p} row {row} is a heading or a motto ({name})")
                elif not r.startswith("+ "):
                    rows[row - 1] = "+ " + r
            print(f"join   {p}:{row}")
        elif kind == "doubt":
            print(f"doubt  {p}:{row}  typed {a} | print {b} | {note}")

    table = ROOT / "data" / "he" / "pages.tsv"
    old = list(csv.DictReader(table.open(encoding="utf-8"), delimiter="\t"))
    have = {r["scan page"] for r in old}
    new = []
    for n, kind, p, row, a, b, note in lines:
        if kind != "page" or not 1 <= row <= len(he[p]):
            continue
        pid = b if b.startswith("P") else f"PA{b}"
        page = b[2:] if b.startswith("PA") else b
        if pid in have:
            faults.append(f"line {n}: page {pid} is in pages.tsv already")
        elif loose(a) not in loose(he[p][row - 1]):
            faults.append(f"line {n}: part {p} row {row}: the first words of page {page} are not in the row: {a}")
        else:
            have.add(pid)
            new.append((p, row, a, page, pid, f"https://books.google.com/books?id={BOOK}&pg={pid}", note))
            print(f"page   {p}:{row}  p. {page}  {a}")

    print(f"\n{counts['fix']} fixes, {counts['page']} page starts, {counts['join']} joins, {counts['doubt']} doubts"
          f" (not applied), in parts {parts}")
    if faults:
        print("\nFAULTS, nothing written:")
        for f in faults:
            print("  " + f)
        sys.exit(1)
    if not apply:
        print("dry run: nothing written (add --apply)")
        return

    for p in parts:
        save(HE / f"part-{p:02d}.he.txt", he[p])
        if p in en and counts["join"]:
            save(EN / f"part-{p:02d}.en.txt", en[p])
    if new:
        rows = [tuple(r.values()) for r in old] + new
        rows.sort(key=lambda r: (int(r[0]), int(r[1]), loose(he[int(r[0])][int(r[1]) - 1]).find(loose(r[2]))
                                 if int(r[0]) in he else 0))
        with table.open("w", encoding="utf-8", newline="") as f:
            # no quoting: the first words often hold gershayim (כ"א), and the file stays plain
            w = csv.writer(f, delimiter="\t", lineterminator="\n", quoting=csv.QUOTE_NONE, quotechar=None)
            w.writerow(old[0].keys())
            w.writerows(rows)
    print("written")
    for p in parts:
        if (SEG / f"part-{p:02d}.anchors.txt").exists():
            subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "seg_align.py"), "apply", str(p)])
        if p in en:
            subprocess.run([sys.executable, "-I", str(ROOT / "scripts" / "build_site.py"), "--check", str(p)])
    if reread:
        print("\nRows that are translated already and whose Hebrew changed: read their English again")
        for r in reread:
            print("  " + r)
    print("\nNext: py -3.13 -I scripts/scan_images.py ; add the parts to SCAN_CHECKED in scripts/config.py")


if __name__ == "__main__":
    main()
