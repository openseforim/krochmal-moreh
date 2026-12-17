"""Build the Moreh Nevukhei ha-Zeman reader: docs/part-NN.html for each translated part, docs/index.html,
docs/background.html (if BACKGROUND.md is there), docs/work.json. The work's settings are in scripts/config.py.

  py -3.13 -I scripts/build_site.py            # the whole reader
  py -3.13 -I scripts/build_site.py --show N   # the Hebrew rows of part N, numbered, as the build reads them
  py -3.13 -I scripts/build_site.py --check N  # counts, ⚠ notes and note calls of part N; writes only its page

Hebrew: data/he/part-NN.he.txt, one row per block (blank line between): '# ' heading, '> ' motto, '+ ' a row that
continues the print paragraph of the row before, [^N] the call of note N of the edition (text in part-NN.fn.he.txt,
blocks 'N) text'), **bold**.
English: data/en/part-NN.en.txt, one block per Hebrew row; data/en/part-NN.fn.en.txt, one block 'N) text' per note;
⚠n marks an uncertain rendering, explained in data/en/part-NN.notes.json ({"row:n": {"he": ..., "note": ...}}).
"""
import html
import csv
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import config as C  # noqa: E402
from oskit import cite, oslib  # noqa: E402  (the shared build kit, openseforim/kit)

DOCS = ROOT / "docs"
e = html.escape
read_blocks, italics = oslib.read_blocks, oslib.italics
CALL = re.compile(r"\[\^(\d+)\]")


def he_rows(num):
    """[(kind, text)]: kind 'h' heading, 'm' motto, 'c' continuation, 'p' paragraph."""
    rows = []
    for b in read_blocks(ROOT / "data" / "he" / f"part-{num:02d}.he.txt"):
        for mark, kind in (("# ", "h"), ("> ", "m"), ("+ ", "c")):
            if b.startswith(mark):
                rows.append((kind, b[len(mark):])); break
        else:
            rows.append(("p", b))
    return rows


def _loose(text):
    """(letters only, [index in text of each letter]): points, accents, punctuation and spaces are left out."""
    keep = [(c, k) for k, c in enumerate(text) if "\u05d0" <= c <= "\u05ea" or c.isascii() and c.isalnum()]
    return "".join(c for c, _ in keep), [k for _, k in keep]


def page_marks(num):
    """{row: [(offset in the row's Hebrew, printed page, scan page, scan URL)]} from data/he/pages.tsv: the place
    where each printed page starts. The first words of the page are looked for in the row without points and
    punctuation; when they are not found the mark goes to the start of the row, and the build says so."""
    f = ROOT / "data" / "he" / "pages.tsv"
    out = {}
    if not f.exists():
        return out
    he = he_rows(num)
    table = list(csv.DictReader(f.open(encoding="utf-8"), delimiter="\t"))
    mine = [r for r in table if int(r["part"]) == num]
    for r in mine:
        i = int(r["row"])
        h = he[i - 1][1]
        letters, at = _loose(h)
        k = letters.find(_loose(r["first words on the page"])[0])
        if k < 0:
            print(f"part {num}: page {r['printed page']}: its first words are not in row {i}; mark at the row's start")
        off = at[k] if k > 0 else 0
        while off and h[off - 1] != " ":      # to the start of the word (a mark of bold type before it stays with it)
            off -= 1
        out.setdefault(i, []).append((off, r["printed page"], r["scan page"], r["scan URL"]))
    # a part that begins in the middle of a page gets, at its start, the mark of the page that goes on from the
    # part before it (so the Scan panel shows the right page from the first row)
    before = [r for r in table if int(r["part"]) < num]
    if mine and before and not any(m[0] == 0 for m in out.get(1, [])):
        r = before[-1]
        out.setdefault(1, []).insert(0, (0, r["printed page"], r["scan page"], r["scan URL"]))
    return out


def page_box(printed, stem, url):
    img = f' data-scan-img="scans/{stem}.jpg"' if (ROOT / "docs" / "scans" / f"{stem}.jpg").exists() else ""
    return (f'<a class="scanlink" href="{e(url)}"{img} data-scan-label="p. {printed}" '
            f'title="Page {printed} of the print ({C.EDITION}): the scan">p. {printed}</a> ')


def he_html(text, start, marks):
    """fmt_he of a piece of a row that begins at offset `start` of the row, with the page marks that fall in it."""
    out, done = "", 0
    for off, printed, stem, url in marks:
        k = off - start
        if not (0 <= k < len(text) or (k == 0 and not text)):
            continue
        if text[:k].count("**") % 2:           # inside bold type: before it
            k = text.rfind("**", 0, k)
        out += fmt_he(text[done:k]) + page_box(printed, stem, url)
        done = k
    return out + fmt_he(text[done:])


def he_notes(num):
    f = ROOT / "data" / "he" / f"part-{num:02d}.fn.he.txt"
    out = []
    for b in (read_blocks(f) if f.exists() else []):
        m = re.match(r"(\d+)\)\s*(.*)", b)
        out.append((m.group(1), m.group(2)))
    return out


def en_notes(num):
    f = ROOT / "data" / "en" / f"part-{num:02d}.fn.en.txt"
    out = []
    for b in (read_blocks(f) if f.exists() else []):
        m = re.match(r"(\d+)\)\s*(.*)", b)
        out.append((m.group(1), m.group(2)))
    return out


def warn_notes(num):
    f = ROOT / "data" / "en" / f"part-{num:02d}.notes.json"
    return json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}


def bold_across(parts):
    """A **bold** phrase that runs over the cut between two sentence pairs: each piece then holds one lone '**'.
    Give each piece its own <b>…</b>, so that no asterisks are left on the page."""
    out, is_open = [], False
    for h in parts:
        while "**" in h:
            if is_open:
                h = "<b>" + h.replace("**", "</b>", 1) if not h.startswith("<b>\x00") else h.replace("**", "</b>", 1)
                is_open = False
            else:
                h = h.replace("**", "<b>\x00", 1)
                is_open = True
        if is_open:
            h = (h if "<b>\x00" in h else "<b>" + h) + "</b>"
        out.append(h.replace("\x00", ""))
    return out


def fmt_he(text):
    out = e(text, quote=False)
    out = re.sub(r"\*\*((?:[^*]|\*[^*]+\*)+?)\*\*(?!\*)", r"<b>\1</b>", out)
    return CALL.sub(lambda m: f'<sup class="fn"><a href="#fn-{m.group(1)}">{m.group(1)}</a></sup>', out)


def fmt_en(text, row):
    """English: italics, citations as Sefaria links, [translator's references], note calls, ⚠ marks (ids per row)."""
    text = re.sub(r"\*\*((?:[^*]|\*[^*]+\*)+?)\*\*(?!\*)", "\x01\\1\x02", e(text, quote=False))   # **bold** (section letters)
    text = cite.link_outside_osv(italics(text)).replace("\x01", "<b>").replace("\x02", "</b>")
    text = CALL.sub(lambda m: f'<sup class="fn" id="fnref-{m.group(1)}"><a href="#fn-{m.group(1)}">{m.group(1)}</a></sup>',
                    text)
    text = re.sub(r"\[([^\]^][^\]]*)\]", r'<span class="ref">[\1]</span>', text)
    return re.sub(r"\s*⚠(\d+)", lambda m: f' <a class="warn" href="#n{row}-{m.group(1)}" id="r{row}-{m.group(1)}" '
                  f'title="uncertain rendering">⚠</a>', text)


def en_text(kind, x):
    """The English block of a row without its mark ('# ', '> ', and '+ ' where the translator repeated it)."""
    if kind in "hm" or (kind == "c" and x.startswith("+ ")):
        return x[2:]
    return x


def check(num):
    """The faults of part num, as a list of strings (empty: all well)."""
    he, en = he_rows(num), read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    hn, enn, warn = he_notes(num), en_notes(num), warn_notes(num)
    bad = []
    if len(he) != len(en):
        bad.append(f"Hebrew {len(he)} rows, English {len(en)}")
    for i, ((kind, h), x) in enumerate(zip(he, en), 1):
        if CALL.findall(h) != CALL.findall(x):
            bad.append(f"row {i}: note calls {CALL.findall(h)} in the Hebrew, {CALL.findall(x)} in the English")
        if kind == "h" and not x.startswith("# "):
            bad.append(f"row {i}: the Hebrew is a heading; start the English block with '# '")
        if kind == "m" and not x.startswith("> "):
            bad.append(f"row {i}: the Hebrew is a motto; start the English block with '> '")
        for n in re.findall(r"⚠(\d+)", x):
            if f"{i}:{n}" not in warn:
                bad.append(f"row {i}: ⚠{n} has no note '{i}:{n}' in part-{num:02d}.notes.json")
    marks = {f"{i}:{n}" for i, x in enumerate(en, 1) for n in re.findall(r"⚠(\d+)", x)}
    bad += [f"note {k} has no ⚠ in the English" for k in warn if k not in marks]
    if [n for n, _ in hn] != [n for n, _ in enn]:
        bad.append(f"notes of the edition: Hebrew {[n for n, _ in hn]}, English {[n for n, _ in enn]}")
    for i, x in enumerate(en, 1):
        for m in re.finditer(r"\b(year|years|in) (\d{3,4})\b(?![^.;\[]{0,50}\[)", x):
            bad.append(f"row {i}: '{m.group(0)}' with no [CE] bracket after it (NEW_READER.md §5)?")
    return bad


def part_page(num):
    title, sub, _, _ = C.PARTS[num]
    he, en = he_rows(num), read_blocks(ROOT / "data" / "en" / f"part-{num:02d}.en.txt")
    hn, enn, warn = he_notes(num), en_notes(num), warn_notes(num)
    bad = check(num)
    if bad:
        sys.exit(f"part {num}:\n  " + "\n  ".join(bad))
    rows, para, segs, pages = [], 0, oslib.seg_rows(ROOT, num), page_marks(num)
    checked = ("it was compared with the scan of that printing; a mark such as <span class=\"scanlink\">p. 4</span> "
               "stands where a page of the print starts, and it opens the scan of that page" if num in C.SCAN_CHECKED else "it has not yet been checked against a scan")
    for i, ((kind, h), x) in enumerate(zip(he, en), 1):
        if kind == "p":
            para += 1
        cls = {"h": "row head", "m": "row motto", "c": "row cont", "p": "row"}[kind]
        x = en_text(kind, x)
        lab = f"row {i}" + (f", paragraph {para}" if kind in "pc" else "")
        # Sentence pairs (data/seg, scripts/seg_align.py): each pair is a span.s with the same data-s on both sides;
        # the site's Display option "Sentences" shows the pairs of a row with class segd one under the other.
        sg, pm = segs.get(f"u{i}"), pages.get(i, [])
        if sg and (sg["he"] != oslib.seg_hash(h) or sg["en"] != oslib.seg_hash(x)):
            print(f"part {num}: row u{i} changed since it was aligned; shown as one paragraph "
                  f"(run scripts/seg_align.py apply {num})")
            sg = None
        if sg:
            hp, ep = oslib.seg_split(h, sg["he_cuts"]), oslib.seg_split(x, sg["en_cuts"])
            at = [0] + list(sg["he_cuts"])
            he_out = " ".join(f'<span class="s" data-s="{k}">{t}</span>'
                              for k, t in enumerate(bold_across([he_html(t, at[k - 1], pm) for k, t in enumerate(hp, 1)]), 1))
            en_html = " ".join(f'<span class="s" data-s="{k}">{t}</span>'
                               for k, t in enumerate(bold_across([fmt_en(t, i) for t in ep]), 1))
            cls += " segd"
        else:
            he_out, en_html = he_html(h, 0, pm), fmt_en(x, i)
        rows.append(f'<div class="{cls}" id="u{i}" data-label="{lab}"><a class="ln" href="#u{i}">{i}</a>'
                    f'<p class="en">{en_html}</p><p class="he" lang="he" dir="rtl">{he_out}</p></div>')
    fnrows = []
    for (n, h), (_, x) in zip(hn, enn):
        fnrows.append(f'<div class="row fnrow" id="fn-{n}" data-label="note {n}"><a class="ln back" href="#fnref-{n}" '
                      f'title="Back to the text">{n}<span aria-hidden="true"> ↩</span></a>'
                      f'<p class="en">{fmt_en(x, "fn" + n)} <a class="fnback" href="#fnref-{n}">↩ back to the text</a></p>'
                      f'<p class="he" lang="he" dir="rtl">{fmt_he(h)}</p></div>')

    def wkey(k):
        a, b = k.split(":")
        return (int(a) if a.isdigit() else 10 ** 6, int(b))
    warn_rows = "\n".join(
        f'<li id="n{k.replace(":", "-")}" data-label="row {k.split(":")[0]}, note ⚠{k.split(":")[1]}">'
        f'<a href="#r{k.replace(":", "-")}">row {k.split(":")[0]} ⚠</a> '
        f'<span lang="he" dir="rtl" class="he-inline">{e(v["he"]).replace("**", "")}</span> — {cite.link(italics(e(v["note"], quote=False)))}</li>'
        for k, v in sorted(warn.items(), key=lambda kv: wkey(kv[0])))
    gate_link = f'<a class="self" href="{C.BY_URL}">Project Ben-Yehuda</a>'
    page = oslib.HEAD_OWN_CSS.format(title=f"{e(title)} — {C.SHORT}") + f"""<header class="chapter">
<nav class="crumb" aria-label="Parts"><span><a href="index.html">All parts</a> · Part {num}</span></nav>
<p class="title-he" lang="he" dir="rtl">{C.TITLE_HE}</p>
<h1>{e(title)}</h1>
{f'<p class="sub">{e(sub)}</p>' if sub else ''}
<details class="about"><summary>About this text</summary>
<p class="meta">The Hebrew is the text of the {C.EDITION} printing as typed by {gate_link};
{checked}. One row is one heading or one paragraph of the print; a long paragraph is cut into several rows at the
end of a sentence, and a row that goes on with the paragraph above it is not indented. Notes of the edition follow
the text. References in <span class="ref">[gray brackets]</span> are the translator's.
<a class="warn" href="#notes">⚠</a> marks an uncertain rendering.{' The Display option "Sentences" shows each paragraph as pairs of sentences or clauses, the Hebrew beside its English.' if segs else ''}</p>
</details>
</header>
<main class="prose">
{chr(10).join(rows)}
{(chr(10) + '<h2 class="fnhead">' + C.NOTES_HEAD + '</h2>' + chr(10) + chr(10).join(fnrows)) if fnrows else ""}
</main>
<footer id="notes">
{('<h2>Uncertain renderings</h2>' + chr(10) + '<ul class="notes">' + chr(10) + warn_rows + chr(10) + '</ul>') if warn_rows else ''}
</footer>
</body>
</html>
"""
    (DOCS / f"part-{num:02d}.html").write_text(page, encoding="utf-8")
    print(f"wrote docs/part-{num:02d}.html: {len(he)} rows, {len(hn)} notes of the edition, {len(warn)} ⚠")


def main():
    if "--show" in sys.argv:
        num = int(sys.argv[sys.argv.index("--show") + 1])
        for i, (kind, h) in enumerate(he_rows(num), 1):
            print(f"[{i}] ({kind}) {h}\n")
        for n, h in he_notes(num):
            print(f"[note {n}] {h}\n")
        return
    if "--check" in sys.argv:
        num = int(sys.argv[sys.argv.index("--check") + 1])
        bad = check(num)
        print("\n".join(bad) if bad else f"part {num}: all well")
        if not bad:
            DOCS.mkdir(exist_ok=True); part_page(num)
        return
    DOCS.mkdir(exist_ok=True)
    for k in C.DONE:
        part_page(k)
    oslib.index_page(ROOT, DOCS, C, oslib.toc_parts({k: C.PARTS[k] for k in C.DONE}, C.REST))
    oslib.background_page(ROOT, DOCS, C)
    oslib.work_json(DOCS, C.WORK)
    oslib.postbuild(C.WORK["slug"], DOCS)


if __name__ == "__main__":
    main()
