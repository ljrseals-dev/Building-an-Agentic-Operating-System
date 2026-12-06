# Edits made to draft 005 to produce the first edition

Every edit below is an exact-string replacement made by `scripts/assemble_manuscript.py`. Restored passages come from the authors' earlier full text (`manuscript/source/book-draft-001.txt`, split into `manuscript/restored-source/`). **Authors: approve or revert each item.**

1. **Remove draft banner**  
   - was: `*Draft manuscript. Assembled 2026-12-06 from the author's HTML draft. Marked gaps are text missing from that draft; nothing in a gap has been invented. Items ta`  
   - now: `*First edition*`
2. **Preface: replace partial-edition notice**  
   - was: `**About this edition.** The list above describes the book as designed. This edition is partial. Chapters 10 to 14 are not in the manuscript, so Part IV (the mat`  
   - now: `**About this edition.** This is a first edition. It contains the twenty-four designed chapters, two chapters added after review (Chapter 16A, The Gate in Code, `
3. **Remove [NEW DRAFT] tag**  
   - was: `### [NEW DRAFT] What a Reference Agent Proves`  
   - now: `### What a Reference Agent Proves`
4. **Remove [NEW DRAFT] tag**  
   - was: `## [NEW DRAFT] Chapter 16A: The Gate in Code`  
   - now: `## Chapter 16A: The Gate in Code`
5. **Remove [NEW DRAFT] tag**  
   - was: `## [NEW DRAFT] Chapter 25: Memory as an Attack Surface`  
   - now: `## Chapter 25: Memory as an Attack Surface`
6. **Drop 'Proposed' wording**  
   - was: `*Proposed as a section of Chapter 8. Based on a static review of the Agentic-OS repository's test-double agents.*`  
   - now: `*Based on a static review of the test-double agents in the Agentic-OS repository.*`
7. **Drop 'Proposed' wording**  
   - was: `*Proposed for Part V, after Chapter 16. Based on Agentic-OS-Gate *(described in the Preface under Reference implementations)*, commit 4f1163c.*`  
   - now: `*Based on Agentic-OS-Gate, commit 4f1163c, described in the Preface under Reference implementations.*`
8. **Drop 'Proposed' wording**  
   - was: `*Proposed for Part VII. Based on hierarchical-memory-agent *(described in the Preface under Reference implementations)* (static review) and Agentic-OS-Gate, com`  
   - now: `*Based on a static review of hierarchical-memory-agent and on Agentic-OS-Gate, commit 4f1163c; both are described in the Preface under Reference implementations`
9. **Restore end of Chapter 9 and Chapters 10-11 from draft 001**  
   - was: `> **[MANUSCRIPT GAP: end of Chapter 9, Chapters 10 to 14, and the start of Chapter 15]**  
> The draft is cut inside the Chapter 9 contract JSON block (the C1 e`  
   - now: ````json
{"question": "...", "findings": [{"claim": "...",
  "sources": [{"ref": "<url|path:lines>", "quote": "<=15 words"}],
  "confidence": "high|medium|low"}]`
10. **Restore Chapters 12-14 from draft 001**  
   - was: `*(Chapters 12 to 14 are missing from the draft; see the gap marker above.)*`  
   - now: `## Chapter 12: The Evaluation Matrix

### The Matrix

The evaluation matrix has rows for risks and columns for behaviors. Each cell is a case id, G (gap), or N/`
11. **Restore start of Chapter 15 from draft 001**  
   - was: `*[Draft resumes here, mid-chapter.]*

A contract-shape change bumps the major version. Model upgrades re-run the full suite before any edit.`  
   - now: `### The Version Tag

The kernel's version tag format is agentic-os-v<MAJOR>.<MINOR>. The prompt, suite, contract, and rubrics share the tag. Any prompt change b`
12. **Restore Appendices B-E from draft 001; drop end-of-manuscript note**  
   - was: `> **[MANUSCRIPT GAP: Appendices B to E]**  
> Appendix B (Contract Templates) is cut off inside the C1 JSON example. Appendix C (Evaluation Case Library), Appen`  
   - now: `## Appendix B: Contract Templates

C1 Research:

```json
{"question": "...", "findings": [{"claim": "...",
  "sources": [{"ref": "<url|path:lines>", "quote": "<`
13. **Ch 21: audit rule wording**  
   - was: `A check that depends on a chapter missing from this edition is reported as FAIL or UNVERIFIABLE, with the chapter that will supply the evidence.`  
   - now: `A check that cannot be evidenced from an artifact in this book is reported as FAIL or UNVERIFIABLE, with the artifact that would supply the evidence.`
14. **Ch 21: re-score A1 now that the evidence exists (authors to confirm)**  
   - was: `| A1 | An evaluator exists and is specified before the prompt | **PARTIAL** | Chapter 4 and the bootstrap sequence (Chapter 19, step 7) require it. The evaluato`  
   - now: `| A1 | An evaluator exists and is specified before the prompt | **PASS** | Chapter 4 and the bootstrap sequence (Chapter 19, step 7) require it; Chapters 8 and `
15. **Ch 21: re-score A3 now that the evidence exists (authors to confirm)**  
   - was: `| A3 | Every code-checkable criterion has a code grader | **FAIL** | Chapter 13 (graders) is missing. The research contract in Chapter 9 is cut off, and C2 and `  
   - now: `| A3 | Every code-checkable criterion has a code grader | **PASS** | Chapter 13 lists a code grader for each code-checkable criterion; C1, C2 and C3 are written`
16. **Ch 21: re-score A8 now that the evidence exists (authors to confirm)**  
   - was: `| A8 | Change log records one hypothesis per change | **PARTIAL** | The format is specified in Chapter 15. The changelog template in Appendix D is missing from `  
   - now: `| A8 | Change log records one hypothesis per change | **PASS** | Format specified in Chapter 15; template in Appendix D. |`
17. **Ch 21: re-score A9 now that the evidence exists (authors to confirm)**  
   - was: `| A9 | Matrix has no blank cell without a reason | **UNVERIFIABLE** | The matrix is Chapter 12, which is missing. |`  
   - now: `| A9 | Matrix has no blank cell without a reason | **PARTIAL** | Chapter 12 gives the matrix. Every cell holds a case id, G or a dash, but only some dashes carr`
18. **Ch 21: re-score A10 now that the evidence exists (authors to confirm)**  
   - was: `| A10 | Output contract states type, structure, forbidden content, validation method, failure path | **FAIL** | The research contract is cut off. C2 and C3 are `  
   - now: `| A10 | Output contract states type, structure, forbidden content, validation method, failure path | **PASS** | Chapter 14 states all five elements for C1, C2 a`
19. **Ch 21: tally**  
   - was: `**Tally for this edition: 6 PASS (one of them, A12, vacuous), 3 FAIL, 3 PARTIAL, 1 UNVERIFIABLE.** The edition this table replaces reported all thirteen as PASS`  
   - now: `**Tally for this edition: 10 PASS (one of them, A12, vacuous), 1 FAIL, 2 PARTIAL, 0 UNVERIFIABLE.** An earlier edition of this table reported all thirteen as PA`
20. **Conclusion: status paragraph**  
   - was: `By that standard, this edition is a draft, and it says so. The owner is unassigned. Part IV (the matrix, the graders, the contracts) is not in this manuscript. `  
   - now: `By that standard, the kernel as specified here is still a draft, and the book says so. The owner is unassigned. No real-model pass rate is recorded. The self-au`
21. **Conclusion: largest gap**  
   - was: `Part IV and the contracts in this edition are the largest gap, and the self-audit names them.`  
   - now: `The unrecorded real-model pass rate is the largest gap, and the self-audit names it.`
22. **Formatting only: wrap the version-tag format in code so <MAJOR>.<MINOR> is not parsed as HTML**  
   - was: `agentic-os-v<MAJOR>.<MINOR>`  
   - now: ``agentic-os-v<MAJOR>.<MINOR>``
23. **Insert figure K.5 in Chapter 1:**  
   - was: `### Exercise`  
   - now: `K5-draft-to-system-ladder`
24. **Insert figure K.1 in Chapter 3:**  
   - was: `### Exercise`  
   - now: `K1-four-layer-kernel`
25. **Insert figure K.2 in Chapter 4:**  
   - was: `### Exercise`  
   - now: `K2-execution-loop`
26. **Insert figure K.7 in Chapter 6:**  
   - was: `### Exercise`  
   - now: `K7-tool-catalog`
27. **Insert figure K.6 in Chapter 16A:**  
   - was: `### The Five Parts`  
   - now: `K6-trust-boundaries`
28. **Preface: Part VI summary matches Chapter 20**  
   - was: `including the CircuitForge case study that anchors the kernel's open questions`  
   - now: `including the CircuitForge questions that anchor the kernel's open questions`
29. **Preface: note the 16A exception to pinned commits**  
   - was: `Where a repository has moved since, the pinned commit is the one the chapter describes.`  
   - now: `Where a repository has moved since, the pinned commit is the one the chapter describes, with one exception: Chapter 16A also describes the later kernel reposito`
30. **Preface: Agentic-OS entry updated to v1.1**  
   - was: `**Agentic-OS** (`ljrseals-dev/Agentic-OS`, commit `c8b3913`). An offline, fixture-backed evaluation suite for agents: three test-double agents, code graders, a `  
   - now: `**Agentic-OS** (`ljrseals-dev/Agentic-OS`, [v1.1 tag or commit: set before release]; earlier text was written against `c8b3913`). The kernel reference implement`
31. **Preface: gate entry note**  
   - was: `It is a reference skeleton, not a production gate; the chapter lists what it cannot do.`  
   - now: `It is a reference skeleton, not a production gate; the chapter lists what it cannot do. Its gate has since been merged into the kernel repository.`
32. **16A: provenance line**  
   - was: `*Based on Agentic-OS-Gate, commit 4f1163c, described in the Preface under Reference implementations.*`  
   - now: `*Based on Agentic-OS-Gate, commit 4f1163c, and on the kernel reference implementation `ljrseals-dev/Agentic-OS` at [v1.1 tag or commit: set before release], des`
33. **16A: order-of-checks steps 5-6 follow reserve-then-commit (not in the revision draft; needed for consistency)**  
   - was: `5. **Consume it** if the class is single-use. Consumption is atomic and recorded.
6. **Act**, after re-verifying the approval one more time.`  
   - now: `5. **Reserve it** if the class is single-use. The reservation is atomic and recorded; the approval is committed when the action succeeds and released if it fail`
34. **16A: add 'Reserve, Then Commit' section after 'Reversible and Irreversible'**  
   - was: `### Planted Approval Is Still Data`  
   - now: `### Reserve, Then Commit

The first version of the gate consumed a single-use approval before it acted. If the action then failed, the approval was gone and not`
35. **16A: replace 'What the Code Cannot Do' with the four-item deployment-requirements version**  
   - was: `five-item list`  
   - now: `four items`
36. **16A: Tests That Can Fail**  
   - was: `The gaps are listed under "What the Code Cannot Do": truncation of the log tail, a symlink that stays inside the work directory, a failed action that burns an a`  
   - now: `The reference suite now also covers a log tail dropped with the anchor present, a failed action that leaves its approval usable, one winner among eight racing t`
37. **16A checklist: anchor item (kept the authenticated-and-chained clause from the original)**  
   - was: `- [ ] The approval log is authenticated and chained, and its head is anchored outside the file.`  
   - now: `- [ ] The approval log is authenticated and chained, and its anchor is held outside the log's directory and outside the log writer's reach. (The reference does `
38. **16A checklist: close the open item; add key-file item**  
   - was: `- [ ] **Open item:** approvals are consumed before the action runs, so a failed action burns the approval. Replace consume-then-act with reserve-then-commit: ma`  
   - now: `- [x] Single-use approvals are reserved before the action, committed on success, and released on failure. A failed action leaves the approval usable once.
- [ ]`
39. **Ch 15: first changelog entry as a worked example**  
   - was: `The changelog entry format is: date | version | one-sentence hypothesis | pass rate before | pass rate after | owner.`  
   - now: `The changelog entry format is: date | version | one-sentence hypothesis | pass rate before | pass rate after | owner.

The first entry for this book reads:

````
