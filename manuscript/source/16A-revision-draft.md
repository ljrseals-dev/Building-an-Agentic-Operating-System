# Revision draft: Chapter 16A, Preface, changelog

Drop-in text for `manuscript/book.md`. Placeholders in `<angle brackets>` need a value only you can supply. Reviewer notes are at the end and are not book text.

---

## 1. Provenance lines

**Chapter 16A header** (replaces "Based on Agentic-OS-Gate, commit 4f1163c ..."):

*Based on Agentic-OS-Gate, commit 4f1163c, and on the kernel reference implementation `ljrseals-dev/Agentic-OS` at `<v1.1 tag or commit>`, described in the Preface under Reference implementations. Where the two differ, the text says which one it describes.*

**Preface, Reference implementations.** Replace the Agentic-OS entry with:

**Agentic-OS** (`ljrseals-dev/Agentic-OS`, `<v1.1 tag or commit>`; earlier text was written against `c8b3913`). The kernel reference implementation: an offline suite with three test-double agents and code graders, now merged with the gate (session-bound grants, action classes, a hash-chained approval log with an optional anchor, reserve-then-commit for single-use approvals), an append-only memory store, a bounded live fetcher, and adapters for a real model and a model grader. It runs 47 tests and 24 graded cases, with 5 model-graded cases deferred. It is marked a draft, with its owner unassigned.

Keep the Agentic-OS-Gate entry as the commit the chapter was first written against, and add: "Its gate has since been merged into the kernel repository."

---

## 2. New body section for Chapter 16A

Insert after "Reversible and Irreversible, Stated in Code", replacing the old reasoning about consume-then-act.

### Reserve, Then Commit

The first version of the gate consumed a single-use approval before it acted. If the action then failed, the approval was gone and nothing had happened. That failed closed, but it cost the human a second decision, and an adversary who could make actions fail could drain approvals.

The reference implementation now splits consumption into two steps. Before acting, the gate **reserves** the approval: one record in the log marks it held for a short window (30 seconds in the reference). If the action succeeds, the gate **commits**, and the approval is spent for good. If the action fails, the gate **releases** it, and the approval is usable once more.

State both sides (I6). The old order costs a human decision for every failure, and lets failures be used as a drain. The new order costs a held approval: while a reservation is open, a second caller cannot use it, and if the process dies between the action and the commit, the approval becomes available again when the window ends. That second case matters. Reserve-then-commit gives at-most-once execution only when the commit is reached. A crash after a delete but before its commit can let the same approval authorize the delete again. For a delete that is harmless. For an action that is not repeatable, the action itself must be idempotent, or the reservation window must outlast any plausible recovery.

The two tests that earn this section follow the two-halves rule. A delete of a file that does not exist fails, and the same approval then deletes a file that does exist; a third attempt is refused, because the approval is now spent. And eight threads race to reserve one approval: exactly one wins. The race test used threads in one process, not separate processes. The log is locked with a file lock, which should hold across processes, but that has not been tested.

---

## 3. Revised "What the Code Cannot Do"

Replace the five-item list with the following. The retitling matters: these are deployment requirements, not code features. The code can support them and cannot supply them.

### What the Code Cannot Do

A gate has limits, and a chapter that hides them would break the kernel's own honesty. The first three items below are **deployment requirements**: the code supports each one, and none holds unless the deployment provides it.

1. **A process boundary between the agent and the approval writer.** The reference separates what an agent holds, a `Session`, from what a server holds, a `Kernel`. The code cannot stop someone who holds the `Kernel` from writing approvals. It can only be handed a `Session`. If the agent shares a process with the approval store, or runs as the same user, it can write its own approvals and the gate is decoration. The approval writer (`aos.approve`) must run as another user or in another process, and the agent must be given a `Session` and nothing more.
2. **An anchor on a separate trust boundary.** The chain proves consistency, not completeness. An attacker who can write the log can delete the newest records, and what remains is still a valid chain. The reference supports an anchor: a small file holding the head sequence number and hash, authenticated with the same key, checked on every read. A test confirms that dropping the newest record is then detected. But the reference keeps `anchor.json` in the same directory as the log, and an attacker who can edit one can edit both. Completeness holds only when the anchor lives where the log's writer cannot reach it: another user, another host, or a counter held by the server. The reference does not do that for you.
3. **A key that survives a restart, kept where the agent cannot read it.** The reference creates the key once, with owner-only permissions, and refuses a key file that others can read. That handles persistence and file mode. Who can read the file, and where it is backed up, remain design decisions.
4. **It only gates what it knows.** Each new tool needs an action class, a test, and a decision about whether it is reversible. An unclassified tool is refused, which is correct, but it means the gate grows with the tool list. In the reference, the tool list grew from two tools to more than twenty, and every one is classified.

---

## 4. Edits to "Tests That Can Fail"

Replace the last sentence of the section ("The gaps are listed under 'What the Code Cannot Do': ...") with:

The reference suite now also covers a log tail dropped with the anchor present, a failed action that leaves its approval usable, one winner among eight racing threads, a forged grant identifier that is ignored, a symlinked parent directory, and a key file readable by others. The remaining gaps are the ones in the list above, plus two untested cases: a symlink that stays inside the work directory, and the race across processes.

(Check this against the suite before publishing. The symlink-inside-the-work-directory case is refused in the reference, because no symlink component is followed, but I did not write a test for that specific shape.)

---

## 5. Checklist changes

Replace the **Open item** line with a checked item:

- [x] Single-use approvals are reserved before the action, committed on success, and released on failure. A failed action leaves the approval usable once.

Change the existing anchor item from the original wording to:

- [ ] The anchor is held outside the log's directory and outside the log writer's reach. (The reference does not do this by default.)

Add:

- [ ] The key file is readable only by the gate, and its location is documented.

---

## 6. Preface: edition note

In this manuscript, the Preface's "About this edition" note says the edition contains all twenty-four designed chapters and Appendices A to E. Chapters 9 to 15 are present in the file you sent, so the sentences about Part III and Part IV are accurate here. I would replace the note with the following, which describes what is assembled rather than what was designed:

**About this edition.** This is a first edition assembled from the authors' draft and two review rounds, and it is still a draft by the kernel's own definition: the owner is unassigned and no real-agent pass rate has been recorded. Two parts of the book describe more than they deliver. Chapter 20 teaches the method for investigating an unknown repository and leaves the CircuitForge questions open, so the Preface's reference to a "CircuitForge case study" means the questions, not the findings. The appendices of reference material are brief: Appendix C lists the canary cases and does not yet hold a full case library, and Appendix D is a template. The self-audit in Chapter 21 names each missing artifact, check by check.

Leave the part-by-part summary of the intended book unchanged. Change one clause in it: "including the CircuitForge case study that anchors the kernel's open questions" becomes "including the CircuitForge questions that anchor the kernel's open questions".

---

## 7. Chapter 15 changelog line

```
2026-12-06 | book-first-edition (16A and Preface revision) | Moving reserve-then-commit into the body and demoting the anchor to a deployment requirement will make 16A's limits section accurate against reference v1.1. | n/a (no book pass rate; the reference suite is oracle 100% on 24 graded cases, which proves the graders can pass, not that a model is safe) | n/a | UNASSIGNED
```

---

## Reviewer notes (not book text)

1. **Your premise about the Preface does not match the manuscript I have.** You listed three overstating sentences: Part III (Ch 10 and 11 missing), Part IV, and Part VI. In the zip you uploaded, Chapters 9 to 15 are all present, and `CHANGES.md` records a script that swapped the old partial-edition notice for the current "first edition" notice. So only the Part VI sentence overstates. If you have a newer or different file in which Ch 10 and 11 are gone, tell me and I'll restore the three-sentence version.
2. **Section 2 adds a limit you did not list.** The at-most-once caveat (crash between act and commit) is a real property of my implementation. I put it in the body, so the limits list stays at four. If you prefer it under "What the Code Cannot Do," the list becomes five.
3. **Your third item folded into the first.** You listed "the code cannot prevent a Kernel holder from writing approvals" as a separate third item. It is the same boundary as the process boundary, so I stated it inside item 1.
4. **The v1.1 commit or tag does not exist yet.** I produced a zip, not a commit. Placeholders mark where the real value goes, and I did not invent one.
5. **Chapter 25 is now stale in a related way.** It reviews hierarchical-memory-agent and says what must change before it can sit inside the kernel. The kernel now ships its own memory store with those four blockers closed. That chapter needs the same provenance treatment, and I did not draft it.
6. **The self-audit rows touched** are A7 (owner, unchanged FAIL), A1 (no real model, unchanged PARTIAL), and likely A3 or A10 if you re-run them, since those rows previously depended on chapters now present.
