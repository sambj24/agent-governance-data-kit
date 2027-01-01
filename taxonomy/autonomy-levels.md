# Autonomy Levels

| ID | Term | Definition | Guidance |
| --- | --- | --- | --- |
| AUT-0 | Suggest only | Agent proposes. Human does every action. | Gate: human does the write. |
| AUT-1 | Draft and queue | Agent prepares records or messages. Human approves each one before it counts. | Gate: approve each item. |
| AUT-2 | Act with approval | Agent acts after a human approves the specific action. | Gate: approve each write. |
| AUT-3 | Act within bounds | Agent acts alone inside set limits. Humans review samples and exceptions. | Gate: sampling plus exception queue. |
| AUT-4 | Act and report | Agent acts alone and reports after. Humans review logs and outcomes. | Only for low impact, reversible work. Kill switch required. |
