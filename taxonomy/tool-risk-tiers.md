# Tool Risk Tiers

| ID | Term | Definition | Guidance |
| --- | --- | --- | --- |
| TRT-1 | Read, low sensitivity | Reads public or internal data. No writes. | Standard logging. |
| TRT-2 | Read, sensitive | Reads PHI, PII, or confidential data. | Named scope, access logs, recertify. |
| TRT-3 | Write, reversible | Writes drafts or records a human can undo. | Human gate or sampling review. |
| TRT-4 | Write, member affecting | Sends, submits, pays, deletes, or changes a record of consequence. | Human approval for each action. Kill switch tested. |
| TRT-5 | Admin or destructive | Changes access, config, or deletes at scale. | Rare for agents. Separate approval and short lived credentials. |
