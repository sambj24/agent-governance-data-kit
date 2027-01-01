# Engagement Playbook

A two week sprint to stand up agent governance data at a company: inventory, taxonomies, mappings, control gaps, and an evidence register the client can keep running.

## Before kickoff

- Send the intake templates in `templates/`. Ask for raw exports from identity, CMDB, and ticketing systems where they exist.
- Confirm sponsor, scope, and which agents are in or out. Pilots and vendor agents count.
- Agree where evidence will live: GRC tool, shared drive, or repo. One home, not three.
- Book the four workshops below before day one. Calendars are the long pole.

## Discovery questions

1. Which agents run today, including pilots and vendor features with your data?
2. Who owns each agent, and who can turn it off?
3. What data can each agent read, and where can it send data?
4. Which actions can an agent take without a human approving that action?
5. Which models and vendors touch PHI or PII, and where are the BAAs?
6. Where do logs live, who reads them, and how long are they kept?
7. How do prompt, model, and tool changes get reviewed today?
8. When did each agent last recertify its access?
9. What would an assessor or customer security review ask for first?
10. What is the next audit, renewal, or customer deadline driving this work?

## Data collection checklist

- Agent inventory export or completed template
- Identity export: agent accounts, service accounts, scopes
- Tool and MCP server list per agent
- Model and vendor register with BAA status
- Data catalog extract for systems agents touch
- Sample audit logs, 30 days
- Approval records and risk acceptances on file
- Change log for prompts, models, and tools, 90 days
- Incident plan and last tabletop record

## Access requests, read only

Ask for read only, time boxed to the engagement, removed at closeout:

- Identity platform: view apps, service accounts, and scopes
- Cloud console: view IAM roles and logging config
- GRC tool or evidence folder: view and comment
- Ticketing: view queues for findings and changes
- Code host: view prompt and agent repos
- Log platform: search agent logs

Never ask for production write access or shared human credentials. Your own named account, removed on the last day, with the removal confirmed in writing.

## Workshop agendas

### Kickoff, 60 minutes
Sponsor goals, scope, deadlines, stakeholder map, data requests, workshop dates, decision log.

### Data design, 90 minutes
Walk the data dictionary entity by entity. Confirm join keys, ID rules, taxonomy choices, and where each field comes from. Output: signed off field list and mapping table.

### Control mapping, 90 minutes
Score each agent against AG-01 to AG-14. Mark what evidence proves today. Output: findings register with severity and owners.

### Evidence, 60 minutes
Agree evidence types, locations, collectors, and expiry dates. Output: evidence register and collection calendar.

## Two week sprint plan

Week 1: kickoff, intake cleanup, taxonomy and mapping sign off, agent and tool inventory, data element classification.
Week 2: control scoring, findings and risk acceptances, evidence register, remediation plan, readout to sponsor, handover of templates and validator.

## Deliverables

- Canonical agent, tool, and data element inventories
- Taxonomy and mapping tables the client owns
- Control gap report against AG-01 to AG-14
- Findings register with owners and due dates
- Evidence register with expiry dates
- Remediation plan in fix order: owner and approval, scopes and gates, logging, recertification

## Acceptance criteria

- Every in scope agent has a named owner, type, autonomy level, and gate type
- Every tool has a scope, access level, and risk tier
- Every data element agents touch has a classification and owner
- Findings have severity, owner, and due date, or a signed risk acceptance with expiry
- Evidence register covers each control for each production agent, or a finding says why not
- Validator passes on the delivered files
