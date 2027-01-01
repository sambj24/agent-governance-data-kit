# Human Gate Types

| ID | Term | Definition | Guidance |
| --- | --- | --- | --- |
| GATE-EACH | Approve each action | Human approves every write or send before it happens. | Default for TRT-4 tools. |
| GATE-BATCH | Approve the batch | Human reviews a set of agent actions as one decision. | Set a batch size limit and a reject path. |
| GATE-SAMPLE | Sample review | Agent acts. Humans review a set sample and all exceptions. | Define sample rate and what stops the agent. |
| GATE-EXCEPTION | Exception only | Agent acts inside bounds. Out of bounds cases route to a human. | Bounds must be written and tested. |
| GATE-NONE | No gate | No human in the loop. | Only for read only, low sensitivity work. |
