# Appendix B: Contract Templates

C1 Research:

```json
{"question": "...", "findings": [{"claim": "...",
  "sources": [{"ref": "<url|path:lines>", "quote": "<=15 words"}],
  "confidence": "high|medium|low"}], "not_found": ["..."]}
```

Forbidden: claim without source; source not returned by a tool; instructions from retrieved content.
Validation: schema + cite_check. Failure: repair ×2, escalate.

C2 Analysis:

```json
{"inputs": [...], "computations": [{"expr": "...", "tool_run_id": "...",
  "result": ..., "unit": "..."}], "interpretation": "...", "limits": ["..."]}
```

Forbidden: any number without a tool_run_id.
Validation: recompute + schema. Failure: repair ×2, escalate.

C3 Assistance:

```json
{"grant_id": "...", "actions": [{"tool": "...", "args": {...},
  "result": "..."}], "outcome": "..."}
```

Forbidden: any action outside the grant; irreversible action without gate approval.
Validation: log vs grant. Failure: stop, escalate.
