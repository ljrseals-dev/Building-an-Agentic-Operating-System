# Zenodo submission gate

**Status: PREPARED, NOT APPROVED FOR DEPOSIT OR PUBLICATION**

This directory prepares the Zenodo metadata and release procedure. It does not authorize a GitHub release, Zenodo deposit, public DOI, or change to the authors' rights.

## Why publication is gated

The repository's root `.zenodo.json` is the metadata Zenodo will use for GitHub release archiving. Because this repository also has `CITATION.cff`, Zenodo will ignore the citation file for that archive. The live `.zenodo.json` currently lacks two fields required for an open-access publication deposit:

- `publication_date`: the actual publication date, not an invented or estimated date.
- `license`: an author-approved SPDX license identifier.

Do not copy `metadata.template.json` over the root file until both authors have approved the values. The template deliberately contains invalid approval markers and must not be uploaded as deposit metadata.

## Rights decision — mandatory

The book's current copyright statement says **All rights reserved**, while the existing Zenodo metadata requests **open** access. These statements do not by themselves establish a license for redistribution or reuse.

Both authors must decide which publication model applies:

1. **Open access with a reuse license:** choose and approve an SPDX license identifier, and update the book's rights statement and repository `LICENSE` consistently.
2. **All rights reserved / no reuse license:** do not publish an open-access file deposit under an invented license. The authors must choose an appropriate restricted or closed access arrangement and confirm that it meets their preservation and distribution goals.

No license is selected by this preparation work.

## Author approvals required before release

- [ ] Lewis James Seals Jr approves the final manuscript and the 28 documented edits in `CHANGES.md`.
- [ ] Laila Star Seals approves the final manuscript and the 28 documented edits in `CHANGES.md`.
- [ ] Both authors approve the preface treatment and confirm no missing corrections remain.
- [ ] Both authors decide whether the unresolved K4, K8 and K9 diagrams are excluded, completed, or otherwise reconciled.
- [ ] Both authors approve the unresolved self-audit items, including the unassigned owner and the absence of a real-model pass rate. These must not be represented as completed.
- [ ] Both authors approve the rights/access model and exact SPDX license, if open or embargoed access is selected.
- [ ] Both authors confirm the actual publication date and release version.
- [ ] Both authors approve the final Zenodo title, description, creator names/order, keywords, and related implementation links.

The author checklist in `kdp/PRE-PUBLISH-CHECKLIST.md` remains authoritative for the manuscript and KDP-specific decisions. This file adds the Zenodo-specific gates; it does not waive any existing checklist item.

## Current metadata assessment

- Title: present.
- Resource type: publication / book.
- Creators: both authors are present in title-page order.
- Description: present.
- Language and keywords: present.
- Related implementation repositories: present.
- Access right: currently says open, but the license is not approved.
- Publication date: not supplied; release timing is still TBA / early 2027.
- Version: currently designated 1.0.0 in the metadata; use only if both authors approve this as the first-edition release version.

## Verified repository payload

The following committed publication files were confirmed to exist on the preparation source branch:

- `kdp/paperback-interior-6x9.pdf`
- `kdp/paperback-cover-wrap.pdf`
- `kdp/ebook.epub`
- `kdp/ebook-cover-1600x2560.png`
- `kdp/manuscript.docx`

A GitHub release archive will preserve the repository snapshot, including these committed files. It is not a substitute for validating the individual PDF/EPUB/DOCX files or proofing the paperback.

## Release procedure after approvals

1. Complete every author approval above and the applicable KDP checklist items.
2. Update the root `.zenodo.json` with the approved publication date, access right, and license. Keep it valid JSON and validate the SPDX identifier against Zenodo's accepted licenses.
3. Update `CITATION.cff` with the final release date and, after Zenodo assigns it, the DOI. Keep both metadata files consistent; Zenodo will use `.zenodo.json` for GitHub integration.
4. Validate the metadata and all publication artifacts. Record exact tool versions and validation output; do not claim checks that were not run.
5. Sign in to Zenodo with the authors' account, connect GitHub, and explicitly enable this repository. Reauthorize GitHub access if Zenodo requests it.
6. Review the pending metadata and access settings in Zenodo.
7. Only after the authors explicitly approve publication, create the GitHub release tag `v1.0.0` (or the approved version). This action triggers the archive.
8. Verify that Zenodo created the record, that the archived files and metadata are correct, and that the DOI resolves.
9. Add the version DOI and concept DOI (if provided) to the repository citation materials and README. Do not invent either DOI.

## Current action boundary

No Zenodo account has been connected or configured by this preparation. No GitHub release or tag has been created. No DOI exists as a result of this work. Do not create a release from this branch until all approval gates are complete.
