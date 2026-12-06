<!-- Part V: Operations and Governance -->
# Chapter 15: Versioning Everything

### The Version Tag

The kernel's version tag format is agentic-os-v<MAJOR>.<MINOR>. The prompt, suite, contract, and rubrics share the tag. Any prompt change bumps the minor version and requires a suite update. A contract-shape change bumps the major version. Model upgrades re-run the full suite before any edit.

The tag is the kernel's identity mechanism. It says: these four artifacts were tested together. A pass rate without a tag is a number without a context. A tag without matching artifacts is a claim without evidence. The tag is how the system knows what it is.

### Matching Tags

The prompt, suite, contract, and rubrics must carry matching tags. This is I7. The reason is comparability: a pass rate measured with prompt v1.3, suite v1.1, and contract v1.2 is not comparable to a pass rate measured with prompt v1.3, suite v1.3, and contract v1.3. The tags must match so that the pass rate reflects a single, coherent system.

When a prompt changes, the minor version bumps and the suite must be updated. The suite update may be a new case, a revised case, or a retired case. The suite version bumps to match. The contract version bumps if the contract shape changed. The rubrics bump if the grading method changed. All four move together.

### The Changelog

The changelog entry format is: date | version | one-sentence hypothesis | pass rate before | pass rate after | owner.

The changelog is the kernel's memory. It records what was changed, why, and what happened. The hypothesis is one sentence (I3). The pass rates are numbers. The owner is a person (I8). A changelog without a hypothesis is a log of changes, not a record of learning. A changelog without pass rates is a claim without evidence.

The changelog is also the input to the quarterly audit (I9). The audit reviews the changelog for defensive patches that no longer do work, and for changes that did not move the pass rate. A change that did not move the pass rate is a candidate for reversion or for a different hypothesis.

### Major vs. Minor

A minor version bump is a prompt change that does not change the contract shape. A major version bump is a contract-shape change. The distinction matters because contract-shape changes are breaking: a downstream consumer that expects C1 will break if C1's shape changes. The major bump signals the break.

Model upgrades are not version bumps in the same sense; they are events that trigger a full suite re-run. The re-run establishes a new baseline. If the baseline changes, the changelog records the drift (drift_1). The version tag may or may not bump, depending on whether the prompt or contract changed in response to the drift.

### Versioning and the Invariants

Versioning enforces I1 (evaluate before change), I3 (one hypothesis, one change), I7 (matching tags), and I9 (audit on schedule). It is the mechanism by which the kernel's history is auditable. A system with a changelog and matching tags can be reconstructed at any point; a system without them cannot.

### Exercise

Create a changelog for your process. Write the first entry: the current version, the hypothesis for the current state, the pass rate (or "no suite" if there is none), and the owner. If the pass rate is "no suite," the first entry's hypothesis is "build the suite." That is I1.
