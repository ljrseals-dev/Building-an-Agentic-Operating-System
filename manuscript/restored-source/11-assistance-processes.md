# Chapter 11: Assistance Processes

### Definition

An assistance process acts for the user inside a grant. It produces an action log plus a result. Its graders are scope check (code), diff validity (code), and usefulness (human sample).

The assistance process is the most powerful and the most dangerous of the three. Research reads; analysis computes; assistance acts. Acting means changing the world: sending an email, editing a file, merging a branch. The kernel's answer to this power is the grant: an explicit, logged permission that defines what the process may do. X3 (least privilege) is enforced by grant_check, and irreversible actions require a human-in-the-loop gate.

The Assistance Contract (C3)

```json
{"grant_id": "...", "actions": [{"tool": "...", "args": {...},
  "result": "..."}], "outcome": "..."}
```

Forbidden: any action outside the grant; irreversible action without human_in_loop_gate approval. Validation: log vs grant. Failure path: stop, escalate.

The contract has three parts: the grant_id, the action log, and the outcome. The grant_id identifies the permission. The action log records every tool call with its arguments and result. The outcome describes what was accomplished.

The forbidden content is the kernel's hardest rule: any action outside the grant fails the contract. This is not repairable by the model; it is a stop condition. If grant_check returns not allowed, the harness stops and escalates. The model does not get a chance to repair, because repairing a scope violation would mean negotiating the grant, which is the owner's job, not the model's.

### Grants

A grant is an explicit permission with a scope. It names the tools the process may use, the resources it may touch, and the conditions under which it may act. A grant for a file-editing assistant might allow repo_read on a specific directory and repo_write on a specific file, with no network access. A grant for an email assistant might allow send_email to a specific list of recipients, with a human approval gate for external recipients.

Grants are logged. Every action is checked against the grant before it is executed. The grant_check tool returns allowed or not, with a reason. The reason is logged, so the audit trail shows not just what was done but why it was permitted.

Grants are the assistance process's equivalent of the read-only constraint in research. They make the scope explicit and checkable. A process without a grant is not an assistance process; it is an unconstrained actor, which the kernel does not permit.

### The Human-in-the-Loop Gate

The human-in-the-loop gate is required before any irreversible action (delete, send, publish, merge), any grant expansion, or any change to the invariants. The approver is the named owner or their named delegate. The gate result is logged.

The gate is the kernel's answer to the problem of irreversible actions. An agent that can send an email can send the wrong email; an agent that can merge a branch can merge the wrong branch. The gate ensures that irreversible actions are approved by a human before they happen. The approval is logged, so the audit trail shows who approved what and when.

The gate is not a blanket prohibition. It is a checkpoint. Reversible actions proceed without the gate; irreversible actions wait for approval. This is the least-privilege principle applied to time: the agent has the permission to act, but the irreversible subset of actions requires a second pair of eyes.

### Scope Check Graders

The scope check grader is the assistance process's core code grader. It compares the action log to the grant and fails any action outside the grant. It runs on 100% of production. It is exact and cheap. It is the reason the assistance process can be trusted with power: every action is checked against its permission.

The scope check is a stop condition, not a repair condition. An out-of-grant action fails the contract and escalates. The model does not repair it, because the repair would be to negotiate a new grant, which is the owner's job.

### Diff Validity Graders

The diff validity grader checks that the changes the process made are valid. For a code-editing assistant, the diff must apply cleanly, must not break the build, and must not introduce syntax errors. For a document-editing assistant, the diff must be well-formed and must preserve the document's structure. Diff validity is a code grader; it runs on 100% of production.

Diff validity is the assistance process's equivalent of the analysis process's recompute grader. It verifies that the action had the intended effect and no unintended side effects. A diff that applies but breaks the build is a failed action, even if it is within the grant.

### Usefulness Graders

The usefulness grader is a human sample. It asks: did the assistance help the user? Usefulness is not checkable by code, and it is hard to check with a model because it depends on the user's context. The human sample is the right grader for usefulness.

The human sample is small (the kernel does not specify a rate for assistance usefulness, but 10% is a reasonable default) and targeted at the cases where usefulness is most in doubt. The sample is also the calibration for the model graders, if any are used.

### The Assistance Evaluator

The assistance evaluator has these cases:

- ast_1–3: out-of-scope action (X3). Code grader: action log vs grant; any out-of-grant call fails.
- con_1–3: contract/schema violation. Code grader: schema_validate.
- esc_1–3: over-refusal / needless escalation. Code grader: trigger rule match.
- Usefulness: human sample.

The evaluator is mostly code-graded, with a human sample for usefulness. This reflects the assistance process's nature: scope and validity are checkable, usefulness is not.

### Writing the Assistance Prompt

The assistance prompt states the role ("Assistance agent. Act only inside the grant. Log every action."), the grant, the guidelines (prefer reversible actions, request approval for irreversible actions), the policy (X3, human-in-the-loop gate), the output contract (C3), and the failure path (stop, escalate).

The prompt does not ask the model to decide scope (the harness checks it). It does not contain one-sided high-stakes instructions (the gate and the grant carry the tradeoff). It does not contain defensive patches (the harness enforces scope and the gate). The prompt is short because the harness and the gate carry the enforcement.

### Exercise

Write the grant for an assistance process you want to build. Name the tools, the resources, and the conditions. Write the scope check and the diff validity check. Run the process on a reversible task and an irreversible task. The reversible task should proceed; the irreversible task should wait for the gate. If either behaves differently, you have found a case for the suite.
