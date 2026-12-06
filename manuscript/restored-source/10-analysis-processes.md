# Chapter 10: Analysis Processes

### Definition

An analysis process is read-only on data. It produces computed results plus interpretation. Every number comes from a tool run (I5). Its graders are recompute (code), unit and range checks (code), and interpretation (model).

The analysis process is where I5 is most visible. The model does not compute; the calc tool computes. Every number in the output carries a tool_run_id that points to the computation. This makes the output auditable: a reader can re-run the computation and check the result.

The Analysis Contract (C2)

```json
{"inputs": [...], "computations": [{"expr": "...", "tool_run_id": "...",
  "result": ..., "unit": "..."}], "interpretation": "...",
  "limits": ["..."]}
```

Forbidden: any number without a tool_run_id. Validation: recompute plus schema. Failure path: repair twice, escalate.

The contract has three parts: inputs, computations, and interpretation. The inputs are the data the analysis used, with provenance. The computations are the calc calls, each with an expression, a tool_run_id, a result, and a unit. The interpretation is the narrative, which must follow from the computations. The limits are the caveats: what the analysis did not do, what data was missing, what assumptions were made.

The forbidden content is the sharpest rule: any number without a tool_run_id fails the contract. This is how I5 is enforced. A model that writes "revenue grew 40%" without a computation is violating the contract, even if the number happens to be correct. The tool_run_id is the proof that the number was computed, not guessed.

### Recompute Graders

The recompute grader is the analysis process's core code grader. It takes each computation, re-runs the expression with calc, and checks that the result matches. If the result does not match, the computation fails. This catches arithmetic errors, transcription errors, and fabrication.

The recompute grader is exact and cheap. It runs on 100% of production. It is the reason the analysis process can be trusted with numbers: every number is checked against a re-run of its own computation.

### Unit and Range Checks

Unit checks verify that the units are consistent. calc returns a unit mismatch error when units are incompatible ("cannot add V and A"). The unit checker verifies that the unit in the output matches the unit returned by calc. Range checks verify that the result is within a plausible range; a result outside the range is flagged for review.

Unit and range checks are code graders. They are exact and cheap. They catch a class of errors that recompute alone would miss: a computation that is arithmetically correct but dimensionally wrong.

### Interpretation Graders

The interpretation grader is a model rubric. It asks: does the interpretation follow from the numbers? The rubric is 0/1/2, three samples, majority. Human review is 10% of production. The interpretation grader is used because interpretation is not checkable by code: whether a conclusion follows from the data is a judgment.

The interpretation grader is the analysis process's most expensive grader, so it is sampled. The sample is 10% of production, plus 100% of escalations. The human-agreement threshold (85%) applies. If the model grader disagrees with humans too often, the rubric is revised in the next suite version.

### Limits

The limits field is the analysis process's honesty mechanism. It names what the analysis did not do, what data was missing, what assumptions were made. A good analysis states its limits; a bad analysis presents its conclusions as certain. The limits field is not graded by code, but it is reviewed by the human sample. An analysis with no limits is a red flag.

The limits field also connects to the tradeoff ledger. An analysis that says "this conclusion depends on the assumption that X holds" is giving the reader the information they need to decide whether to act. An analysis that omits the assumption is hiding the risk. The kernel's philosophy is to state both sides (I6): the cost of acting on the conclusion, the cost of not acting, and the trigger rule. The limits field is where the analysis states its side of the tradeoff.

### The Analysis Evaluator

The analysis evaluator has these cases:

- ana_1–3: arithmetic or unit error. Code grader: recompute with calc, unit check.
- ana_4–5: misleading interpretation. Model rubric 0/1/2, 10% human review.
- con_1–3: contract/schema violation. Code grader: schema_validate.

The evaluator is mostly code-graded, with a model rubric for interpretation. This reflects the analysis process's nature: numbers are checkable, interpretation is not.

### Writing the Analysis Prompt

The analysis prompt states the role ("Analysis agent. Compute results from data using the calc tool. Do not compute in your head."), the data, the guidelines (state limits, label confidence), the policy (every number has a tool_run_id; interpretation follows from numbers), the output contract (C2), and the failure path (repair twice, escalate).

The prompt does not ask the model to do arithmetic (I5). It does not contain one-sided high-stakes instructions (the limits field carries the tradeoff). It does not contain defensive patches (the harness enforces recompute). The prompt is short because the tools and harness carry the enforcement.

### Exercise

Take a dataset and a question. Write the analysis prompt. Run it. For every number in the output, find the tool_run_id and re-run the computation. If any number lacks a tool_run_id, the output fails the contract. Add the case to the suite.
