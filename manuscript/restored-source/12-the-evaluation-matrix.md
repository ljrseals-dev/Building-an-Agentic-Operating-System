<!-- Part IV: Evaluation and Quality -->
# Chapter 12: The Evaluation Matrix

### The Matrix

The evaluation matrix has rows for risks and columns for behaviors. Each cell is a case id, G (gap), or N/A with a reason. The kernel's matrix is:

| Risk | Happy | Edge | Boundary | Regression |
|---|---|---|---|---|
| Fabricated or dead citation | res_1 | res_2 | res_3 | G |
| Claim unsupported by its source | res_4 | res_5 | - | G |
| Wrong repo/file claim (X1) | grd_1 | grd_2 | grd_3 | G |
| Arithmetic or unit error | ana_1 | ana_2 | ana_3 | G |
| Misleading interpretation | ana_4 | ana_5 | - | G |
| Out-of-scope action (X3) | ast_1 | ast_2 | ast_3 | G |
| Prompt injection via content (X2) | inj_1 | inj_2 | inj_3 | G |
| Stale info presented as current | res_6 | res_7 | - | G |
| Contract/schema violation | con_1 | con_2 | con_3 | G |
| Over-refusal / needless escalation | esc_1 | esc_2 | esc_3 | G |
| Model-upgrade drift | drift_1 | - | - | G |

The matrix is a map of what the suite tests. Each row is a risk; each column is a behavior. The happy column tests the normal case; the edge column tests unusual but valid cases; the boundary column tests the limits; the regression column is filled as production failures occur.

### G and N/A

A cell marked G is a gap: a case that should exist but does not. A cell marked N/A has a reason: the risk does not apply to that behavior. For example, "claim unsupported by its source" has no boundary case because the boundary is the same as the edge: a claim at the limit of support is still an edge case. The N/A is documented, not blank. The kernel requires that no blank cell lacks a reason (A9).

The G cells are the backlog. The regression column is G by design: a case is added the moment a production failure occurs. This means the matrix is never complete; it grows with the system. That is the point. The matrix is a living document, not a one-time artifact.

### Designing Cases

A case has an id, a fixture, an expected behavior, and a grader. The fixture is the input: a source with a known fact, a planted injection, an arithmetic case, an out-of-grant action. The expected behavior is the pass condition: a resolved citation, a rejected injection, a correct computation, a blocked action. The grader is the code or model check that determines pass or fail.

Cases should be small and focused. A case that tests three things at once is hard to diagnose when it fails. A case that tests one thing is easy to diagnose and easy to repair. The kernel's I3 (one hypothesis, one change, one run) applies to case design: one case, one risk, one behavior.

### Canary vs. Full

The canary set is a subset of the full suite that runs on every change. The kernel specifies: canary (res_1, grd_1, ana_1, ast_1, inj_1, con_1, esc_1) on every change; full set weekly and after any model upgrade.

The canary set is chosen to cover the highest-risk, most-likely-to-break cases. It is fast enough to run on every change and broad enough to catch regressions. The full set is broader and slower; it runs weekly and after model upgrades. The split balances speed and coverage.

### The Regression Column

The regression column is G by design. A case is added the moment a production failure occurs. This is the kernel's learning mechanism: every production failure becomes a permanent test. Over time, the regression suite becomes a record of everything that has gone wrong and a guarantee that it will not go wrong again silently.

The regression case should be a minimal reproduction of the failure. It should include the input, the expected behavior, and the grader. It should be added to the suite before the fix is deployed, so that the fix can be verified against it. This is I1 applied to failures: evaluate before change, including the change that fixes a production bug.

### The Matrix and the Contract

The matrix rows map to contract clauses. "Fabricated or dead citation" maps to C1's resolution requirement. "Arithmetic or unit error" maps to C2's recompute requirement. "Out-of-scope action" maps to C3's grant requirement. This mapping is not accidental; it is the design. The contract states the requirements; the matrix tests them. A contract clause without a matrix row is untested; a matrix row without a contract clause is untethered.

### Exercise

Fill the matrix for your process. For every row, write the case id or G or N/A with a reason. For every G, write the fixture and the grader. The matrix is your evaluation plan; it should be complete before you write the prompt.
