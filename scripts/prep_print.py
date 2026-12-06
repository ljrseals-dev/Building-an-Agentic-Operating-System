#!/usr/bin/env python3
"""Compose build/print.md and build/ebook.md from manuscript/book.md plus front and back matter."""
import re, pathlib, math
R = pathlib.Path(__file__).resolve().parent.parent; M = R/"manuscript"; B = R/"build"; B.mkdir(exist_ok=True)
book = (M/"book.md").read_text(encoding="utf-8")
body = book.split("\n## Preface", 1)[1]; body = "## Preface" + body
def unnum(s, listed=True):  # headings for unnumbered front/back sections
    tag = "{-}" if listed else "{-  .unlisted}"
    return re.sub(r"^# (.+)$", r"## \1 " + tag, s, count=1, flags=re.M)
def rd(n, listed=True): return unnum((M/"matter"/n).read_text(encoding="utf-8"), listed)
body = body.replace("\n# Conclusion\n", "\n## Conclusion {-}\n")
body = re.sub(r"^(## Preface)$", r"\1 {-}", body, flags=re.M)
body = re.sub(r"^# Appendices$", "# Appendices", body, flags=re.M)

def widen(md):
    """Give pipe-table columns widths proportional to content so pandoc wraps cells on a narrow page."""
    out, lines, i = [], md.split("\n"), 0
    while i < len(lines):
        l = lines[i]
        if l.startswith("|") and i+1 < len(lines) and re.match(r"^\|[-: |]+\|$", lines[i+1]):
            j = i
            while j < len(lines) and lines[j].startswith("|"): j += 1
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for k, r in enumerate(lines[i:j]) if k != 1]
            n = len(rows[0]); w = [max(len(r[c]) if c < len(r) else 0 for r in rows) for c in range(n)]
            w = [max(6, min(60, int(math.sqrt(x)*6))) for x in w]
            sep = "|" + "|".join("-"*x for x in w) + "|"
            out += [lines[i], sep] + lines[i+2:j]; i = j
        else: out.append(l); i += 1
    return "\n".join(out)

front = "\n\n".join(rd(f, False) for f in ("copyright.md","dedication.md","epigraph.md"))
TOC = "```{=latex}\n\\clearpage\\tableofcontents\n```"
MAIN = "```{=latex}\n\\mainmatter\n```"
back = "\n\n".join(rd(f) for f in ("acknowledgments.md","note-on-the-kernel.md","how-to-read.md","about-the-authors.md"))
# order: front matter, how-to-read/note up front, book, authors at the end
pre = "\n\n".join(rd(f) for f in ("acknowledgments.md","note-on-the-kernel.md","how-to-read.md"))
end = rd("about-the-authors.md")
text = widen("\n\n".join([front, TOC, pre, MAIN, body.rstrip(), end]))
(B/"book-body.md").write_text(text + "\n", encoding="utf-8")
print(len(text.split()), "words in body")
