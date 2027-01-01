# Agent Types

| ID | Term | Definition | Guidance |
| --- | --- | --- | --- |
| AGT-COPILOT | Copilot assistant | Agent that drafts or suggests while a human does the work and owns the output. | Lowest autonomy. Still needs owner, logging, and data boundary rules. |
| AGT-WORKFLOW | Workflow agent | Agent that runs a defined multi-step process with set tools and gates. | Map every tool and gate. Change control matters most here. |
| AGT-AUTONOMOUS | Autonomous agent | Agent that plans its own steps and acts within a goal and budget. | Highest review bar. Require kill switch test and tight scopes. |
| AGT-VENDOR | Vendor embedded agent | Agent inside a vendor product that touches your data. | Treat as your agent for inventory. BAA and data terms decide. |
| AGT-CHAT | Member or customer facing chat | Agent that talks directly to patients, members, or customers. | Output review and labeling rules apply. Log every conversation. |
| AGT-OPS | Operations agent | Agent that changes systems, tickets, code, or infrastructure. | Write access means human gates and recertification every 90 days. |
