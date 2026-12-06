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
sub(old, "**About this edition.** This is a first edition. It contains the twenty-four designed chapters, two chapters added after review (Chapter 16A, The Gate in Code, and Chapter 25, Memory as an Attack Surface), a new section of Chapter 8 (What a Reference Agent Proves), and Appendices A to E. The kernel's owner is unassigned and no real-agent pass rate has been recorded; the self-audit in Chapter 21 names each missing artifact, check by check. Two parts of the book describe more than they deliver. Chapter 20 teaches the method for investigating an unknown repository and leaves the CircuitForge questions open. The appendices of reference material are brief: Appendix C lists the canary cases and does not yet hold a full case library, and Appendix D is a template.", "Preface: replace partial-edition notice")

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
# K3 (gate: order of checks) is held back: its step 5 and footnote still describe consume-then-act. Redraw, then restore the fig_in line.


# ---- revision draft (16A, Preface, changelog), applied from the authors' review round
V11_REF = ""   # <-- set to the Agentic-OS v1.1 tag or commit before release, then rerun scripts/build_all.sh
ref = f"`{V11_REF}`" if V11_REF else "[v1.1 tag or commit: set before release]"
sub("including the CircuitForge case study that anchors the kernel's open questions", "including the CircuitForge questions that anchor the kernel's open questions", "Preface: Part VI summary matches Chapter 20")
sub("Where a repository has moved since, the pinned commit is the one the chapter describes.", "Where a repository has moved since, the pinned commit is the one the chapter describes, with one exception: Chapter 16A also describes the later kernel repository, as its header says.", "Preface: note the 16A exception to pinned commits")
old = re.search(r"\*\*Agentic-OS\*\* \(`ljrseals-dev/Agentic-OS`, commit `c8b3913`\)\..*?owner unassigned\.", t, re.S).group(0)
sub(old, f"**Agentic-OS** (`ljrseals-dev/Agentic-OS`, {ref}; earlier text was written against `c8b3913`). The kernel reference implementation: an offline suite with three test-double agents and code graders, now merged with the gate (session-bound grants, action classes, a hash-chained approval log with an optional anchor, reserve-then-commit for single-use approvals), an append-only memory store, a bounded live fetcher, and adapters for a real model and a model grader. It runs 47 tests and 24 graded cases, with 5 model-graded cases deferred. It is marked a draft, with its owner unassigned.", "Preface: Agentic-OS entry updated to v1.1")
sub("It is a reference skeleton, not a production gate; the chapter lists what it cannot do.", "It is a reference skeleton, not a production gate; the chapter lists what it cannot do. Its gate has since been merged into the kernel repository.", "Preface: gate entry note")
sub("*Based on Agentic-OS-Gate, commit 4f1163c, described in the Preface under Reference implementations.*",
    f"*Based on Agentic-OS-Gate, commit 4f1163c, and on the kernel reference implementation `ljrseals-dev/Agentic-OS` at {ref}, described in the Preface under Reference implementations. Where the two differ, the text says which one it describes.*", "16A: provenance line")
sub("5. **Consume it** if the class is single-use. Consumption is atomic and recorded.\n6. **Act**, after re-verifying the approval one more time.",
    "5. **Reserve it** if the class is single-use. The reservation is atomic and recorded; the approval is committed when the action succeeds and released if it fails (see Reserve, Then Commit, below).\n6. **Act**, after re-verifying the approval one more time.", "16A: order-of-checks steps 5-6 follow reserve-then-commit (not in the revision draft; needed for consistency)")
sub("### Planted Approval Is Still Data", """### Reserve, Then Commit

The first version of the gate consumed a single-use approval before it acted. If the action then failed, the approval was gone and nothing had happened. That failed closed, but it cost the human a second decision, and an adversary who could make actions fail could drain approvals.

The reference implementation now splits consumption into two steps. Before acting, the gate **reserves** the approval: one record in the log marks it held for a short window (30 seconds in the reference). If the action succeeds, the gate **commits**, and the approval is spent for good. If the action fails, the gate **releases** it, and the approval is usable once more.

State both sides (I6). The old order costs a human decision for every failure, and lets failures be used as a drain. The new order costs a held approval: while a reservation is open, a second caller cannot use it, and if the process dies between the action and the commit, the approval becomes available again when the window ends. That second case matters. Reserve-then-commit gives at-most-once execution only when the commit is reached. A crash after a delete but before its commit can let the same approval authorize the delete again. For a delete that is harmless. For an action that is not repeatable, the action itself must be idempotent, or the reservation window must outlast any plausible recovery.

The two tests that earn this section follow the two-halves rule. A delete of a file that does not exist fails, and the same approval then deletes a file that does exist; a third attempt is refused, because the approval is now spent. And eight threads race to reserve one approval: exactly one wins. The race test used threads in one process, not separate processes. The log is locked with a file lock, which should hold across processes, but that has not been tested.

### Planted Approval Is Still Data""", "16A: add 'Reserve, Then Commit' section after 'Reversible and Irreversible'")
a = t.index("### What the Code Cannot Do"); b = t.index("### Tests That Can Fail")
new_limits = """### What the Code Cannot Do

A gate has limits, and a chapter that hides them would break the kernel's own honesty. The first three items below are **deployment requirements**: the code supports each one, and none holds unless the deployment provides it.

1. **A process boundary between the agent and the approval writer.** The reference separates what an agent holds, a `Session`, from what a server holds, a `Kernel`. The code cannot stop someone who holds the `Kernel` from writing approvals. It can only be handed a `Session`. If the agent shares a process with the approval store, or runs as the same user, it can write its own approvals and the gate is decoration. The approval writer (`aos.approve`) must run as another user or in another process, and the agent must be given a `Session` and nothing more.
2. **An anchor on a separate trust boundary.** The chain proves consistency, not completeness. An attacker who can write the log can delete the newest records, and what remains is still a valid chain. The reference supports an anchor: a small file holding the head sequence number and hash, authenticated with the same key, checked on every read. A test confirms that dropping the newest record is then detected. But the reference keeps `anchor.json` in the same directory as the log, and an attacker who can edit one can edit both. Completeness holds only when the anchor lives where the log's writer cannot reach it: another user, another host, or a counter held by the server. The reference does not do that for you.
3. **A key that survives a restart, kept where the agent cannot read it.** The reference creates the key once, with owner-only permissions, and refuses a key file that others can read. That handles persistence and file mode. Who can read the file, and where it is backed up, remain design decisions.
4. **It only gates what it knows.** Each new tool needs an action class, a test, and a decision about whether it is reversible. An unclassified tool is refused, which is correct, but it means the gate grows with the tool list. In the reference, the tool list grew from two tools to more than twenty, and every one is classified.

"""
t = t[:a] + new_limits + t[b:]; log.append(("16A: replace 'What the Code Cannot Do' with the four-item deployment-requirements version", "five-item list", "four items"))
sub('The gaps are listed under "What the Code Cannot Do": truncation of the log tail, a symlink that stays inside the work directory, a failed action that burns an approval, and partial reads.',
    "The reference suite now also covers a log tail dropped with the anchor present, a failed action that leaves its approval usable, one winner among eight racing threads, a forged grant identifier that is ignored, a symlinked parent directory, and a key file readable by others. The remaining gaps are the ones in the list above, plus two untested cases: a symlink that stays inside the work directory, and the race across processes.", "16A: Tests That Can Fail")
sub("- [ ] The approval log is authenticated and chained, and its head is anchored outside the file.",
    "- [ ] The approval log is authenticated and chained, and its anchor is held outside the log's directory and outside the log writer's reach. (The reference does not do this by default.)", "16A checklist: anchor item (kept the authenticated-and-chained clause from the original)")
a = re.search(r"- \[ \] \*\*Open item:\*\* approvals are consumed.*\n", t).group(0)
sub(a, "- [x] Single-use approvals are reserved before the action, committed on success, and released on failure. A failed action leaves the approval usable once.\n- [ ] The key file is readable only by the gate, and its location is documented.\n", "16A checklist: close the open item; add key-file item")
sub("The changelog entry format is: date | version | one-sentence hypothesis | pass rate before | pass rate after | owner.",
    "The changelog entry format is: date | version | one-sentence hypothesis | pass rate before | pass rate after | owner.\n\nThe first entry for this book reads:\n\n```\n2026-12-06 | book-first-edition (16A and Preface revision) | Moving reserve-then-commit into the body and demoting the anchor to a deployment requirement will make 16A's limits section accurate against reference v1.1. | n/a (no book pass rate; the reference suite is oracle 100% on 24 graded cases, which proves the graders can pass, not that a model is safe) | n/a | UNASSIGNED\n```", "Ch 15: first changelog entry as a worked example")

(M / "book.md").write_text(t.rstrip() + "\n", encoding="utf-8")
(R / "CHANGES.md").write_text("# Edits made to draft 005 to produce the first edition\n\nEvery edit below is an exact-string replacement made by `scripts/assemble_manuscript.py`. Restored passages come from the authors' earlier full text (`manuscript/source/book-draft-001.txt`, split into `manuscript/restored-source/`). **Authors: approve or revert each item.**\n\n" + "\n".join(f"{i+1}. **{w}**  \n   - was: `{o}`  \n   - now: `{n}`" for i, (w, o, n) in enumerate(log)) + "\n", encoding="utf-8")
print(len(log), "edits;", len(t.split()), "words")
