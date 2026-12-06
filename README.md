<p align="center">
  <img src="cover/cover-800.png" alt="Cover of Building an Agentic Operating System: four nested layers (Evaluator, Harness, Tools, Prompt) around a checked core" width="360">
</p>

<h1 align="center">Building an Agentic Operating System</h1>
<p align="center"><em>A Kernel for Reliable AI Agents</em></p>
<p align="center"><strong>Lewis James Seals Jr</strong> &nbsp;·&nbsp; <strong>Laila Star Seals</strong></p>
<p align="center">A father–daughter collaboration &nbsp;·&nbsp; First edition &nbsp;·&nbsp; Release: TBA, early 2027</p>

---

## About the book

A specification-first guide to building AI agents you can trust. It expands the **agentic-os-v1** kernel, whose test for trust is four artifacts: a **named owner**, a **versioned prompt**, a **runnable eval suite**, and a **recorded pass rate**.

Inside: ten invariants, the four-layer architecture (Prompt, Tools, Harness, Evaluator), research / analysis / assistance process types, contracts, escalation, a code-enforced approval gate, and agent memory as an attack surface. 26 chapters, 5 appendices, 6 diagrams, about 30,000 words, 172 pages at 6×9 in.

## Publication files (Kindle Direct Publishing)

| File | Use |
|---|---|
| `kdp/paperback-interior-6x9.pdf` | Paperback interior, 6×9 in, fonts embedded |
| `kdp/paperback-cover-wrap.pdf` | Full-wrap paperback cover (back, spine, front), sized to the page count |
| `kdp/ebook.epub` | Kindle eBook manuscript (passes EPUBCheck) |
| `kdp/ebook-cover-1600x2560.png` | eBook cover |
| `kdp/manuscript.docx` | Editable Word version |
| `kdp/KDP-LISTING.md` | Title, description, keywords, categories, specs |
| `kdp/PRE-PUBLISH-CHECKLIST.md` | What the authors must still decide or supply |

## Repository layout

| Path | Contents |
|---|---|
| `manuscript/book.md` | The assembled first-edition manuscript |
| `manuscript/matter/` | Copyright, dedication, epigraph, acknowledgments, notes, author bios |
| `manuscript/source/` | Earlier drafts and the outline, kept for provenance |
| `manuscript/restored-source/` | Chapters restored from the authors' earlier full text |
| `figures/` | Kernel diagrams K1–K9 and the combined PDF |
| `cover/` | Cover source (`cover.svg`) and renders |
| `scripts/` | `build_all.sh` rebuilds every file above |
| `CHANGES.md` | Every edit made to produce this edition, for author approval |
| `CITATION.cff`, `.zenodo.json` | Citation and Zenodo release metadata |

Rebuild: `scripts/build_all.sh` (needs pandoc, XeLaTeX, librsvg, poppler, ImageMagick; fonts Crimson Text, Inter, DejaVu Sans Mono).

## Reference implementations

Pinned to the commits the text was written against:

- [`ljrseals-dev/Agentic-OS`](https://github.com/ljrseals-dev/Agentic-OS), commit `c8b3913`: offline, fixture-backed evaluation suite.
- [`ljrseals-dev/Agentic-OS-Gate`](https://github.com/ljrseals-dev/Agentic-OS-Gate), commit `4f1163c`: code-enforced approval gate.
- [`ljrseals-dev/hierarchical-memory-agent`](https://github.com/ljrseals-dev/hierarchical-memory-agent), commit `c5dfa1e`: three-operator memory system.

## Authors

**Lewis James Seals Jr** writes about agent systems, evaluation, and the engineering discipline that makes AI outputs governable. He is concerned with the gap between what agents appear to do and what they can be shown to do.

**Laila Star Seals** writes about verification, governance, and the design of systems that know their own limits. Her work centres on the deterministic-first principle: what can be checked by code must be checked by code.

Together, as father and daughter, they wrote the kernel and this book.

## How to cite

See [`CITATION.cff`](CITATION.cff); GitHub's "Cite this repository" button uses it. Zenodo release preparation is documented in [`zenodo/SUBMISSION-GATE.md`](zenodo/SUBMISSION-GATE.md) and [`zenodo/RELEASE-CHECKLIST.md`](zenodo/RELEASE-CHECKLIST.md). **No release is authorized yet:** the authors must approve the manuscript changes, resolve the publication rights/license and actual publication date, and complete the author checklist before enabling the repository in Zenodo and creating a GitHub release. The Zenodo metadata template is intentionally non-depositable until those decisions are made.

## Credits and vendor citations

Third-party products and services used to produce this repository. Each remains the property of its owner and is credited for identification.

| Vendor / project | Used for | Link |
|---|---|---|
| Anthropic, Claude | Assistance with repository assembly, cover art, typesetting scripts and metadata. The authors review and own all content. | <https://www.anthropic.com> |
| Amazon Kindle Direct Publishing | Paperback and eBook publishing | <https://kdp.amazon.com> |
| GitHub | Hosting, releases, "Cite this repository" | <https://github.com> |
| Zenodo (CERN) | Archiving and DOI for tagged releases | <https://zenodo.org> |
| Citation File Format | `CITATION.cff` specification | <https://citation-file-format.github.io> |
| Pandoc (John MacFarlane) | Markdown to EPUB, DOCX and LaTeX | <https://pandoc.org> |
| XeLaTeX / TeX Live | Print-ready PDF typesetting | <https://tug.org/texlive/> |
| EPUBCheck (W3C) | EPUB validation | <https://www.w3.org/publishing/epubcheck/> |
| Inter (Rasmus Andersson) | Cover and headings typeface; SIL Open Font License | <https://rsms.me/inter/> |
| Crimson Text (Sebastian Kosch) | Interior body typeface; SIL Open Font License | <https://fonts.google.com/specimen/Crimson+Text> |
| librsvg (GNOME) | Rendering cover SVG to PNG and PDF | <https://gitlab.gnome.org/GNOME/librsvg> |

© 2026 Lewis James Seals Jr and Laila Star Seals. All rights reserved unless a license is added (see `LICENSE`).
