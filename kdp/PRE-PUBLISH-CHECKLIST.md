# Pre-publish checklist

The files are built and validated. These items need a decision or input from the authors; none can be settled by the build.

## Blockers the book itself names
- [ ] **Name one owner** (invariant I8). The self-audit in Chapter 21 scores A7 as FAIL because the owner is unassigned, and the Conclusion and open question 1 say so. Name one person, then update Chapter 21 (A7 to PASS, the tally to 11 PASS / 0 FAIL / 2 PARTIAL), the Conclusion paragraph on status, and open question 1.
- [ ] **Real-model pass rate.** The book states plainly that no real-model pass rate is recorded. That is accurate and is left as written. If you record one before release, update the Conclusion and Chapter 8 notes.

## Approvals for edits made to draft 005
- [ ] Review `CHANGES.md` (28 edits). Highlights: draft banner and **[NEW DRAFT]** tags removed; end of Chapter 9, Chapters 10-14, start of Chapter 15 and Appendices B-E restored from your earlier full text; Chapter 21 audit rows A1, A3, A8, A9, A10 re-scored now that the evidence exists (A9 scored PARTIAL).
- [ ] **Preface corrections.** You mentioned corrections to the second preface. They were not supplied, so the preface is draft 005's text with only the "About this edition" paragraph replaced.

## Content held back
- [ ] Diagrams **K4** (elevation state machine), **K8** (MCP-1 nine blocks) and **K9** (evaluation matrix) are not in the book. K4 and K8 describe material the text does not cover. K9's own footnotes say "Reconcile before publishing" (23 vs 22 code-graded cases). Resolve, or write the supporting text, then place them. Figures K1, K2, K3, K5, K6 and K7 are placed.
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
