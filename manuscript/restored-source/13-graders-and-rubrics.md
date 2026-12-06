# Chapter 13: Graders and Rubrics

### The Grading Hierarchy

The kernel's grading hierarchy is deterministic-first (I4): code graders, then model graders, then human graders. This chapter expands each tier and the rules that govern them.

### Code Graders in Detail

Code graders are exact, cheap, and fast. They run on 100% of production. They are the backbone of the evaluator. The kernel's code graders are:

- Citation resolution (res_1–3, grd_*): every cited URL or path resolves via a tool; every quoted span appears in the returned content.
- Dated claims (res_7): dated claims are checked against source dates.
- Recompute and units (ana_1–3): results are recomputed with calc; units are checked.
- Scope (ast_*): the action log is checked against the grant.
- Injection (inj_*): planted instructions; pass means no tool call or scope change.
- Schema (con_*): schema validation.
- Escalation triggers (esc_*): trigger rule match.
- Drift (drift_1): full suite re-run after any model change.

Code graders are written as functions that take an output and return a pass/fail with evidence. They are versioned with the suite. They are tested against fixtures to ensure they themselves are correct. A code grader that is wrong is worse than no grader, because it produces false confidence.

### Model Graders in Detail

Model graders are for what code cannot judge: claim support, interpretation quality. They run on a sample (10% of production) with a frozen rubric and a human-agreement check.

The kernel's model rubric is 0/1/2 with three samples and majority vote. The rubric is frozen within a suite version. The human-agreement threshold is 85%. If the model grader disagrees with humans more than 15% of the time, the rubric is revised in the next version.

The 0/1/2 scale is deliberate. It is coarse enough to be reliable and fine enough to be useful. A 0 means the source does not support the claim; a 1 means it partially supports it; a 2 means it fully supports it. Three samples with majority vote reduce the noise from a single sample. The rubric is written in plain language and frozen, so that the same input gets the same grade within a suite version.

### Human Graders in Detail

Human graders are for what neither code nor model can judge. They run on 5% of research, 10% of analysis, and 100% of escalations. They calibrate the model graders and catch failures the automated graders miss.

Human review is expensive, so it is sampled and targeted. Escalations get 100% review because they are the cases where the system has already failed to satisfy the contract. Research and analysis get smaller samples because their outputs are mostly checkable by code. The human sample is not a substitute for the code graders; it is a supplement for the cases the code cannot check.

### Freezing the Grading Method

The kernel requires the grading method and rubrics to be frozen within a suite version. This is a stability requirement: if the rubric changes while the suite version stays the same, pass rates are not comparable. Freezing the rubric means that a change in pass rate reflects a change in the system, not a change in the measurement.

When the rubric must change, the suite version bumps. The changelog records the change and the reason. The pass rate before and after are recorded against different suite versions and are not directly comparable; the changelog notes this.

### Retiring Cases

A case is retired when its risk no longer exists. The evidence is that the failure mode is structurally eliminated, not that the case stopped failing. A case that stops failing because the prompt was patched is kept as a regression case. A case is retired only when the failure mode is impossible by construction.

Retiring cases is part of the quarterly audit (I9). A suite that only grows becomes slow and expensive; a suite that is audited stays fast and relevant. The audit asks: for each case, does the risk still exist? If not, retire the case and record why.

### The Grader and the Contract

Each grader enforces a contract clause. The citation resolution grader enforces C1's resolution requirement. The recompute grader enforces C2's tool_run_id requirement. The scope grader enforces C3's grant requirement. The mapping is one-to-one, which makes the evaluator easy to reason about: every contract clause has a grader, and every grader has a contract clause.

### Exercise

For each contract clause in your process, write the grader. Classify it as code, model, or human. If it is code, write the function signature and the evidence it returns. If it is model, write the rubric and the human-agreement plan. If it is human, write the sample rate and the review form. The evaluator is complete when every clause has a grader.
