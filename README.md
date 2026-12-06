<p align="center">
  <img src="cover/cover-800.png" alt="Cover of Building an Agentic Operating System: four nested layers (Evaluator, Harness, Tools, Prompt) around a checked core" width="360">
</p>

<h1 align="center">Building an Agentic Operating System</h1>
<p align="center"><em>A Kernel for Reliable AI Agents</em></p>
<p align="center"><strong>Lewis James Seals Jr</strong> &nbsp;·&nbsp; <strong>Laila Star Seals</strong></p>
<p align="center">A father–daughter collaboration &nbsp;·&nbsp; Draft 005 &nbsp;·&nbsp; 2026-12-06</p>

---

## What this is

A book that expands the **agentic-os-v1** kernel: a specification that turns agent development from craft into engineering. Its test for trust is four artifacts: a **named owner**, a **versioned prompt**, a **runnable eval suite**, and a **recorded pass rate**. Without all four, an agent is a draft.

The book covers the ten invariants, the four-layer architecture (Prompt, Tools, Harness, Evaluator), the research / analysis / assistance process types, contracts, escalation, a code-enforced approval gate, and agent memory.

## Status: draft, and it says so

This is **draft 005**, not v1.0. The manuscript itself is marked partial:

- Chapters 10–14, the end of Chapter 9 and the start of Chapter 15 are not in this draft (see the gap markers in the text).
- Appendices B–E are missing.
- Sections tagged **[NEW DRAFT]** were written during review and await the authors' approval.
- The kernel's owner is still unassigned, and no real-model pass rate is recorded. Every pass rate in the book comes from test doubles.

The book holds itself to its own standard, so the repo does too.

## Repository layout

| Path | Contents |
|---|---|
| `manuscript/building-an-agentic-operating-system-draft-005.md` | The assembled manuscript (canonical) |
| `manuscript/outline.txt` | Book outline |
| `manuscript/front-and-back-matter-incidentals.txt` | Copyright page, dedication, epigraph, acknowledgments, author notes, colophon |
| `figures/` | Kernel diagrams K1–K9 (PNG) and the combined PDF |
| `cover/` | Cover art: `cover.svg` (source), `cover.png` (1600×2560) |
| `CITATION.cff`, `.zenodo.json` | Citation and Zenodo release metadata |

## Figures

| | |
|---|---|
| K1 | [Four-layer kernel](figures/K1-four-layer-kernel.png) |
| K2 | [Execution loop](figures/K2-execution-loop.png) |
| K3 | [Gate: order of checks](figures/K3-gate-order-of-checks.png) |
| K4 | [Elevation state machine](figures/K4-elevation-state-machine.png) |
| K5 | [Draft-to-system ladder](figures/K5-draft-to-system-ladder.png) |
| K6 | [Trust boundaries](figures/K6-trust-boundaries.png) |
| K7 | [Tool catalog](figures/K7-tool-catalog.png) |
| K8 | [MCP-1 blocks](figures/K8-mcp1-blocks.png) |
| K9 | [Evaluation matrix](figures/K9-evaluation-matrix.png) |

## Reference implementations

Pinned to the commits the text was written against (from the manuscript's preface):

- [`ljrseals-dev/Agentic-OS`](https://github.com/ljrseals-dev/Agentic-OS), commit `c8b3913`: offline, fixture-backed evaluation suite.
- [`ljrseals-dev/Agentic-OS-Gate`](https://github.com/ljrseals-dev/Agentic-OS-Gate), commit `4f1163c`: code-enforced approval gate.
- [`ljrseals-dev/hierarchical-memory-agent`](https://github.com/ljrseals-dev/hierarchical-memory-agent), commit `c5dfa1e`: three-operator memory system.

## Authors

**Lewis James Seals Jr** writes about agent systems, evaluation, and the engineering discipline that makes AI outputs governable. He is concerned with the gap between what agents appear to do and what they can be shown to do.

**Laila Star Seals** writes about verification, governance, and the design of systems that know their own limits. Her work centres on the deterministic-first principle: what can be checked by code must be checked by code.

Together they wrote the kernel and this book.

## How to cite

See [`CITATION.cff`](CITATION.cff); GitHub's "Cite this repository" button uses it. Releases are archived on [Zenodo](https://zenodo.org) once the repository is connected (see below).

## Credits and vendor citations

This repository was assembled with the following third-party products and services. Each remains the property of its owner and is credited for identification.

| Vendor / project | Used for | Link |
|---|---|---|
| Anthropic, Claude | Assistance with repository assembly, cover art, and metadata drafting. Authors review and own all content. | <https://www.anthropic.com> · prompting guidance: <https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview> |
| GitHub | Hosting, release tagging, "Cite this repository" | <https://github.com> |
| Zenodo (CERN) | Archiving and DOI minting for tagged releases | <https://zenodo.org> |
| Citation File Format | `CITATION.cff` specification | <https://citation-file-format.github.io> |
| Inter (Rasmus Andersson) | Typeface in the cover art; SIL Open Font License | <https://rsms.me/inter/> |
| librsvg (GNOME) | Rendering `cover.svg` to PNG | <https://gitlab.gnome.org/GNOME/librsvg> |

## Publishing to GitHub and Zenodo

1. Create an empty repository on github.com and upload the contents of this folder.
2. Sign in at zenodo.org with GitHub and switch this repository **on** under *GitHub* settings.
3. On GitHub, create a release tagged `v0.5.0`. Zenodo archives it and issues a DOI.
4. Add the DOI to `CITATION.cff` and this README, then commit.

Before the first release, decide the **license** (see `LICENSE`) and add ORCID iDs for both authors if you want them in the record.

© 2026 Lewis James Seals Jr and Laila Star Seals. All rights reserved unless a license is added.
