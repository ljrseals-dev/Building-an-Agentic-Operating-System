#!/usr/bin/env python3
"""Assemble manuscript/book.md (first edition) from draft 005 plus the authors' earlier
full text (draft 001) for the passages draft 005 marks as gaps. Every substantive edit is
an exact-string replacement that must match, and is recorded in CHANGES.md."""
import re, pathlib
R = pathlib.Path(__file__).resolve().parent.parent
M = R / "manuscript"
t = (M / "source/book-005.md").read_text(encoding="utf-8")
log = []

def sub(old, new, why):
    global t
    assert t.count(old) == 1, f"expected exactly one match for: {old[:70]!r} (found {t.count(old)})"
    t = t.replace(old, new); log.append((why, old.strip()[:160], new.strip()[:160]))

def restored(prefix):
    p = next((M / "restored-source").glob(prefix + "-*.md"))
    s = p.read_text(encoding="utf-8")
    s = re.sub(r"^<!--.*?-->\n", "", s)
    return re.sub(r"^# ", "## ", s, count=1, flags=re.M).strip() + "\n"

def after(s, marker):
    return s.split(marker, 1)[1].lstrip("\n")

# ---- title block
sub(re.search(r"\*Draft manuscript\..*?\*\n", t, re.S).group(0), "*First edition*\n", "Remove draft banner")

# ---- preface
old = re.search(r"\*\*About this edition\.\*\*.*?need the authors' approval\.", t, re.S).group(0)
sub(old, "**About this edition.** This first edition contains the twenty-four designed chapters, two chapters added after review (Chapter 16A, The Gate in Code, and Chapter 25, Memory as an Attack Surface), a new section of Chapter 8 (What a Reference Agent Proves), and Appendices A to E. The self-audit in Chapter 21 records, check by check, what the kernel itself does and does not yet satisfy.", "Preface: replace partial-edition notice")

# ---- NEW DRAFT tags and 'Proposed' lines
sub("### [NEW DRAFT] What a Reference Agent Proves", "### What a Reference Agent Proves", "Remove [NEW DRAFT] tag")
sub("## [NEW DRAFT] Chapter 16A: The Gate in Code", "## Chapter 16A: The Gate in Code", "Remove [NEW DRAFT] tag")
sub("## [NEW DRAFT] Chapter 25: Memory as an Attack Surface", "## Chapter 25: Memory as an Attack Surface", "Remove [NEW DRAFT] tag")
sub("*Proposed as a section of Chapter 8. Based on a static review of the Agentic-OS repository's test-double agents.*", "*Based on a static review of the test-double agents in the Agentic-OS repository.*", "Drop 'Proposed' wording")
l = re.search(r"\*Proposed for Part V, after Chapter 16\..*\n", t).group(0)
sub(l, "*Based on Agentic-OS-Gate, commit 4f1163c, described in the Preface under Reference implementations.*\n", "Drop 'Proposed' wording")
l = re.search(r"\*Proposed for Part VII\..*\n", t).group(0)
sub(l, "*Based on a static review of hierarchical-memory-agent and on Agentic-OS-Gate, commit 4f1163c; both are described in the Preface under Reference implementations.*\n", "Drop 'Proposed' wording")

# ---- gap 1: end of ch 9, ch 10, ch 11
gap1 = re.search(r"> \*\*\[MANUSCRIPT GAP: end of Chapter 9.*?\n\n", t, re.S).group(0)
ch9 = after(restored("09"), "The research output is JSON:")
sub(gap1, ch9 + "\n" + restored("10") + "\n" + restored("11") + "\n", "Restore end of Chapter 9 and Chapters 10-11 from draft 001")
# ---- gap 2: chapters 12-14
sub("*(Chapters 12 to 14 are missing from the draft; see the gap marker above.)*", restored("12") + "\n" + restored("13") + "\n" + restored("14"), "Restore Chapters 12-14 from draft 001")
# ---- gap 3: start of ch 15
m = re.search(r"\*\[Draft resumes here, mid-chapter\.\]\*\n\nA contract-shape change bumps the major version\. Model upgrades re-run the full suite before any edit\.\n", t)
c15 = restored("15"); head = c15.split("### Matching Tags")[0].split("\n\n", 1)[1].strip() + "\n"
sub(m.group(0), head, "Restore start of Chapter 15 from draft 001")
# ---- gap 4: appendices B-E
gap4 = re.search(r"> \*\*\[MANUSCRIPT GAP: Appendices B to E\]\*\*.*", t, re.S).group(0)
apps = "\n".join(restored(p) for p in ("92", "93", "94", "95"))
sub(gap4, apps, "Restore Appendices B-E from draft 001; drop end-of-manuscript note")

# ---- Appendix A bullets (formatting only)
a0 = t.index("## Appendix A"); a1 = t.index("## Appendix B")
seg = re.sub(r"^· ", "- ", t[a0:a1], flags=re.M)
seg = re.sub(r"\n\n- (Input|Output|Error)", r"\n\n- \1", seg)
seg = re.sub(r"(\n- Error:[^\n]*|\n- Output:[^\n]*|\n- Input:[^\n]*)\n(- )", r"\1\n\2", seg)
t = t[:a0] + seg + t[a1:]

# ---- statements made false by the restoration
sub("A check that depends on a chapter missing from this edition is reported as FAIL or UNVERIFIABLE, with the chapter that will supply the evidence.",
    "A check that cannot be evidenced from an artifact in this book is reported as FAIL or UNVERIFIABLE, with the artifact that would supply the evidence.", "Ch 21: audit rule wording")
rows = {
 "| A1 |": "| A1 | An evaluator exists and is specified before the prompt | **PASS** | Chapter 4 and the bootstrap sequence (Chapter 19, step 7) require it; Chapters 8 and 12 to 14 specify the evaluator: graders, matrix and contracts. |",
 "| A3 |": "| A3 | Every code-checkable criterion has a code grader | **PASS** | Chapter 13 lists a code grader for each code-checkable criterion; C1, C2 and C3 are written in Chapter 14 and Appendix B. |",
 "| A8 |": "| A8 | Change log records one hypothesis per change | **PASS** | Format specified in Chapter 15; template in Appendix D. |",
 "| A9 |": "| A9 | Matrix has no blank cell without a reason | **PARTIAL** | Chapter 12 gives the matrix. Every cell holds a case id, G or a dash, but only some dashes carry a stated reason in the text. Add a reason to each. |",
 "| A10 |": "| A10 | Output contract states type, structure, forbidden content, validation method, failure path | **PASS** | Chapter 14 states all five elements for C1, C2 and C3; Appendix B holds the templates. |",
}
for k, v in rows.items():
    line = re.search(r"^" + re.escape(k) + r".*$", t, re.M).group(0)
    sub(line, v, f"Ch 21: re-score {k.strip('| ')} now that the evidence exists (authors to confirm)")
sub("**Tally for this edition: 6 PASS (one of them, A12, vacuous), 3 FAIL, 3 PARTIAL, 1 UNVERIFIABLE.** The edition this table replaces reported all thirteen as PASS.",
    "**Tally for this edition: 10 PASS (one of them, A12, vacuous), 1 FAIL, 2 PARTIAL, 0 UNVERIFIABLE.** An earlier edition of this table reported all thirteen as PASS.", "Ch 21: tally")
sub("By that standard, this edition is a draft, and it says so. The owner is unassigned. Part IV (the matrix, the graders, the contracts) is not in this manuscript. The research contract is cut off, and the analysis and assistance contracts are not written. No real-model pass rate is recorded. The self-audit in Chapter 21 reports six passes, three failures, three partials, and one unverifiable check, with the missing artifact named for every one that does not pass.",
    "By that standard, the kernel as specified here is still a draft, and the book says so. The owner is unassigned. No real-model pass rate is recorded. The self-audit in Chapter 21 reports ten passes (one of them vacuous), one failure and two partials, with the missing artifact named for every one that does not pass.", "Conclusion: status paragraph")
sub("Part IV and the contracts in this edition are the largest gap, and the self-audit names them.", "The unrecorded real-model pass rate is the largest gap, and the self-audit names it.", "Conclusion: largest gap")

sub("agentic-os-v<MAJOR>.<MINOR>", "`agentic-os-v<MAJOR>.<MINOR>`", "Formatting only: wrap the version-tag format in code so <MAJOR>.<MINOR> is not parsed as HTML")
t = t.replace("# Part I: Foundations\n\n\n# Part I: Foundations","# Part I: Foundations")
t = re.sub(r"\n---\n\n\*End of assembled manuscript\.\*\n?", "\n", t)

# ---- figures: placed only where the diagram matches the chapter text
def fig(before_heading, n, name, caption, nth=0):
    global t
    idxs = [m.start() for m in re.finditer(re.escape(before_heading), t)]
    assert len(idxs) > nth, before_heading
    i = idxs[nth]
    md = f"![](figures/{name}.png){{width=100% fig-alt=\"Figure {n}. {caption}\"}}\n\n"
    t = t[:i] + md + t[i:]; log.append(("Insert figure " + n, before_heading, name))
def after_chapter(ch, heading):
    a = t.index(ch); return a + t[a:].index(heading)
def fig_in(ch, heading, n, name, caption):
    global t
    i = after_chapter(ch, heading)
    t = t[:i] + f"![](figures/{name}.png){{width=100% fig-alt=\"Figure {n}. {caption}\"}}\n\n" + t[i:]
    log.append(("Insert figure " + n + " in " + ch.strip("# "), heading, name))
fig_in("## Chapter 1:", "### Exercise", "K.5", "K5-draft-to-system-ladder", "The draft-to-system ladder.")
fig_in("## Chapter 3:", "### Exercise", "K.1", "K1-four-layer-kernel", "The four-layer kernel.")
fig_in("## Chapter 4:", "### Exercise", "K.2", "K2-execution-loop", "The execution loop.")
fig_in("## Chapter 6:", "### Exercise", "K.7", "K7-tool-catalog", "The tool catalog.")
fig_in("## Chapter 16A:", "### The Five Parts", "K.6", "K6-trust-boundaries", "Trust boundaries.")
fig_in("## Chapter 16A:", "### Reversible and Irreversible, Stated in Code", "K.3", "K3-gate-order-of-checks", "The gate: order of checks.")

(M / "book.md").write_text(t.rstrip() + "\n", encoding="utf-8")
(R / "CHANGES.md").write_text("# Edits made to draft 005 to produce the first edition\n\nEvery edit below is an exact-string replacement made by `scripts/assemble_manuscript.py`. Restored passages come from the authors' earlier full text (`manuscript/source/book-draft-001.txt`, split into `manuscript/restored-source/`). **Authors: approve or revert each item.**\n\n" + "\n".join(f"{i+1}. **{w}**  \n   - was: `{o}`  \n   - now: `{n}`" for i, (w, o, n) in enumerate(log)) + "\n", encoding="utf-8")
print(len(log), "edits;", len(t.split()), "words")
