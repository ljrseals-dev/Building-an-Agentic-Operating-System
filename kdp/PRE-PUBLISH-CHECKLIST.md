# Pre-publish checklist

The files are built and validated. These items need a decision or input from the authors; none can be settled by the build.

## Set before building the final files
- [ ] **Agentic-OS v1.1 tag or commit.** Chapter 16A and the Preface now cite it, and the printed text currently reads "[v1.1 tag or commit: set before release]". Put the value in `V11_REF` at the top of the revision block in `scripts/assemble_manuscript.py`, update the README line, then run `scripts/build_all.sh`. I did not invent one.

## Blockers the book itself names
- [ ] **Name one owner** (invariant I8). The self-audit in Chapter 21 scores A7 as FAIL because the owner is unassigned, and the Conclusion and open question 1 say so. Name one person, then update Chapter 21 (A7 to PASS, the tally to 11 PASS / 0 FAIL / 2 PARTIAL), the Conclusion paragraph on status, and open question 1.
- [ ] **Real-model pass rate.** The book states plainly that no real-model pass rate is recorded. That is accurate and is left as written. If you record one before release, update the Conclusion and Chapter 8 notes.

## Approvals for edits made to draft 005
- [ ] Review `CHANGES.md` (39 edits). Highlights: draft banner and **[NEW DRAFT]** tags removed; end of Chapter 9, Chapters 10-14, start of Chapter 15 and Appendices B-E restored from your earlier full text; Chapter 21 audit rows A1, A3, A8, A9, A10 re-scored now that the evidence exists (A9 scored PARTIAL).
- [ ] **16A / Preface revision draft** (`16A-revision-draft.md`) is applied, with four deviations to approve: (1) its "About this edition" note said the edition "is still a draft by the kernel's own definition"; I kept its accurate points (owner unassigned, no real-agent pass rate, Chapter 20 leaves CircuitForge open, Appendices C and D brief) but dropped the word "draft" because you asked for a non-draft edition; (2) steps 5 and 6 in "The Order of Checks" now say reserve and commit, which the draft did not touch but the new section requires; (3) the anchor checklist line keeps the original "authenticated and chained" clause; (4) the Preface's pinned-commit sentence now notes that 16A also describes the later repository. The draft's parenthetical reviewer note about the symlink test is not book text and was left out.
- [ ] **Chapter 25 is stale**, as the revision draft's own notes say: it reviews hierarchical-memory-agent, which the kernel now replaces with its own memory store. It needs the same provenance treatment. Not drafted.
- [ ] The Preface still says Chapters 16A and 25 describe repositories reviewed statically. 16A now cites a suite that runs 47 tests; confirm that sentence still holds.
- [ ] **Preface corrections** you mentioned earlier were not supplied separately; the revision draft's Preface items are the only ones applied.

## Content held back
- [ ] Diagrams **K3, K4, K8 and K9** are not in the book. **K3** (gate: order of checks) is held back because its step 5 and footnote still say consume-then-act, which the revised 16A replaces: redraw it with reserve and commit, then restore the `fig_in` line in the script. K4 and K8 describe material the text does not cover. K9's own footnotes say "Reconcile before publishing" (23 vs 22 code-graded cases). Figures K1, K2, K5, K6 and K7 are placed.
- [ ] Figures are 1000 px wide (about 165 dpi at full width). The source PDF holds the same rasters, so higher resolution needs a re-export from the original files.
- [ ] Front and back matter lines removed because they were placeholders or promises the book does not keep: ISBN and Library of Congress numbers, publisher name and address, "Printed in the United States" line, personal acknowledgments (both), typeface and contact lines, and the index (the incidentals promised one; none exists).

## KDP steps
- [ ] Choose license wording for `LICENSE` and, if you archive on Zenodo, set `license` in `.zenodo.json`.
- [ ] AI disclosure: the cover art was produced with Claude. Answer KDP's questions honestly for the text and the diagrams too.
- [ ] Upload the interior and cover wrap, run KDP's previewer, and **order a proof copy** to check the spine, margins and figures.
- [ ] Set price, categories and the early-2027 release date; confirm preorder rules in KDP before choosing a date.
- [ ] After release: add the DOI to `CITATION.cff`, set `date-released`, and tag `v1.0.0` on GitHub.

## Authors' billing
Both authors appear with the same size, format and bio length on the cover, back cover, README, citation file and About the Authors. Order follows the title page (Lewis, then Laila).
