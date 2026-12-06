# Chapter 14: Contract Design

### Contracts as Interfaces

A contract is the interface between the agent and its consumer. It states the output type, structure, forbidden content, validation method, and failure path. The contract is what makes the output machine-readable and auditable.

The kernel defines three contracts: C1 (research), C2 (analysis), and C3 (assistance). Each has the same five elements: type (JSON), structure (schema), forbidden content (the hard rules), validation method (schema plus the relevant checks), and failure path (repair twice, escalate). The consistency across contracts is deliberate: it makes the contracts easy to learn and easy to compose.

### C1: Research Output

C1's structure is {question, findings[{claim, sources[{ref, quote}], confidence}], not_found[]}. The forbidden content is a claim without a source, a source not returned by a tool, and instructions taken from retrieved content. The validation is schema plus resolution check. The failure path is repair twice, escalate.

C1's design choices are worth examining. The not_found list is separate from findings so that unsourced claims have a place to go. The confidence field is per finding, not per output, so that mixed-confidence outputs are representable. The quote field is capped at 15 words so that quotes are checkable by cite_check and so that outputs cannot smuggle long passages.

### C2: Analysis Output

C2's structure is {inputs, computations[{expr, tool_run_id, result, unit}], interpretation, limits[]}. The forbidden content is any number without a tool_run_id. The validation is recompute plus schema. The failure path is repair twice, escalate.

C2's design choices reflect I5. The tool_run_id is the proof that the number was computed. The expr is the expression that was computed. The unit is the unit returned by calc. The limits list is the honesty mechanism: it names what the analysis did not do. The interpretation is the narrative, which must follow from the computations.

### C3: Assistance Output

C3's structure is {grant_id, actions[{tool, args, result}], outcome}. The forbidden content is any action outside the grant and any irreversible action without human_in_loop_gate approval. The validation is log vs grant. The failure path is stop, escalate.

C3's design choices reflect X3. The grant_id ties the output to a permission. The actions log records every tool call. The outcome describes what was accomplished. The failure path is stop, not repair, because a scope violation is not repairable by the model.

### Free-Form Output

Conversational replies to a human with no downstream consumer are free-form; the kernel does not impose a schema on prose. This exception is important. The contracts are for outputs that have downstream consumers—agents, tools, or auditors. A reply to a human in a chat is not a contract-governed output. The kernel's discipline applies to the parts of the system that need it, not to every utterance.

### Validation Methods

Each contract has a validation method. C1 is schema plus resolution check. C2 is recompute plus schema. C3 is log vs grant. The validation methods are code graders; they run on 100% of production. The validation is what makes the contract enforceable. A contract without a validation method is a suggestion.

The validation methods are also the source of the violation list. When a contract is violated, the validation returns a structured list with the violation, the evidence, and the location. The harness feeds the list to the repair step. The contract's validation method is therefore the contract's enforcement mechanism.

### Failure Paths

Each contract has a failure path. C1 and C2 repair twice, then escalate. C3 stops and escalates. The difference reflects the severity of the violation: a research or analysis contract violation can be repaired by the model; an assistance scope violation cannot, because repairing it would mean changing the grant, which is the owner's job.

The failure paths are numeric (repair twice) and explicit (escalate). They are not "try your best." The kernel's escalation rules (Chapter 16) apply: after the cap, hand off with the partial result and the violation list.

### Contracts and Versioning

Contracts carry the kernel's version tag. A contract-shape change bumps the major version; any other change bumps the minor. The contract version is recorded with the prompt version and the suite version, so that the three are always matched. A prompt change without a contract or suite update is an untested change (I7).

### Exercise

Write the contract for your process. Include the five elements: type, structure, forbidden content, validation method, failure path. For each forbidden content clause, write the grader that enforces it. For each failure path, write the numeric threshold. The contract is complete when every clause is enforceable.
