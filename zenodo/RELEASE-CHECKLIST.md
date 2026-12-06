# Zenodo release checklist

Use this checklist only after both authors have approved the publication gate in [SUBMISSION-GATE.md](SUBMISSION-GATE.md).

## Metadata and rights

- [ ] Root `.zenodo.json` is valid JSON.
- [ ] `publication_date` is the actual approved publication date (YYYY-MM-DD).
- [ ] `license` is an approved SPDX identifier accepted by Zenodo, or access settings reflect the approved non-open model.
- [ ] `access_right` is consistent with the rights statement and actual file availability.
- [ ] Title, book resource type, description, creators, version, language, keywords, and related identifiers are approved.
- [ ] `CITATION.cff` is updated consistently; Zenodo will use `.zenodo.json` when both files exist.

## Payload and validation

- [ ] Final paperback PDF and cover wrap are present and author-proofed.
- [ ] Final EPUB passes EPUBCheck.
- [ ] Final DOCX and ebook cover are present.
- [ ] Manuscript, figures, and metadata match the approved edition.
- [ ] The final Git commit and release tag are recorded.
- [ ] Validation commands, versions, and exact results are retained.

## Zenodo account and release

- [ ] Repository is enabled in the authors' Zenodo account.
- [ ] GitHub authorization is current.
- [ ] Both authors explicitly approve the release.
- [ ] Create the approved GitHub release only after all preceding items pass.
- [ ] Verify the Zenodo record, files, access rights, metadata, and DOI.
- [ ] Add the DOI to citation metadata and README after it has been issued.

**Do not publish with unchecked author-approval items.**
