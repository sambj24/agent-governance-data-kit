# Data Dictionary

Canonical entities for agent governance engagements. JSON Schema files in `schemas/` match this document. Sensitivity uses the data-classifications taxonomy.

## organization

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| org_id | string | yes | Stable ID for the company. | CRM or manual | internal |
| legal_name | string | yes | Legal entity name. | Contracts | internal |
| industry | string | no | Primary industry. | Intake | internal |
| regulations | array | no | Regulations that apply, such as HIPAA or SOC 2. | Compliance | internal |
| engagement_sponsor | string | no | Executive sponsor name. | Kickoff | internal |

## business-unit

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| unit_id | string | yes | Stable ID for the unit. | HRIS or org chart | internal |
| org_id | string | yes | Parent organization ID. | Manual | internal |
| name | string | yes | Unit name. | HRIS | internal |
| leader | string | no | Unit leader. | HRIS | internal |
| cost_center | string | no | Finance cost center. | ERP | confidential |

## agent

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| agent_id | string | yes | Stable ID, never reused. | Inventory | internal |
| name | string | yes | Agent name as users know it. | Inventory | internal |
| agent_type | string | yes | Taxonomy ID from agent-types. | Intake | internal |
| autonomy_level | string | yes | Taxonomy ID from autonomy-levels. | Intake | internal |
| owner | string | yes | Named accountable person and team. | Intake | internal |
| business_unit_id | string | no | Owning unit. | HRIS | internal |
| purpose | string | yes | One or two sentences on the job. | Intake | internal |
| environment | string | yes | production, pilot, or development. | CMDB | internal |
| risk_tier | string | yes | low, medium, high, or critical. | Assessment | internal |
| human_gate_type | string | yes | Taxonomy ID from human-gate-types. | Design review | internal |
| logging_enabled | boolean | yes | Audit logging on or off. | Platform config | internal |
| audit_log_retention_days | integer | no | Days logs are kept. | Platform config | internal |
| approval_record_id | string | no | Link to approval evidence. | GRC tool | internal |
| last_recertified | string | no | Date of last access recertification. | GRC tool | internal |
| kill_switch_tested | string | no | Date kill switch was last tested. | Test record | internal |

## model

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| model_id | string | yes | Stable ID. | Vendor register | internal |
| provider | string | yes | Model provider. | Contract | internal |
| model_name | string | yes | Model name and version. | Platform config | internal |
| hosting | string | no | Vendor cloud, private cloud, or on premises. | Architecture | internal |
| baa_signed | boolean | yes | BAA in place before PHI use. | Contracts | internal |
| training_use_allowed | boolean | no | Whether vendor may train on your data. | Contract | confidential |
| review_date | string | no | Next vendor review date. | GRC tool | internal |

## prompt

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| prompt_id | string | yes | Stable ID. | Prompt repo | internal |
| agent_id | string | yes | Agent that uses it. | Inventory | internal |
| version | string | yes | Prompt version or hash. | Git | internal |
| owner | string | no | Prompt owner. | Git | internal |
| last_reviewed | string | no | Last security review date. | Review record | internal |
| contains_phi_examples | boolean | no | Whether examples in the prompt include PHI. | Review | restricted |

## tool

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| tool_id | string | yes | Stable ID. | Tool inventory | internal |
| agent_id | string | yes | Agent that can call it. | Inventory | internal |
| name | string | yes | Tool name as configured. | MCP server or API | internal |
| scope | string | yes | Named permission scope. | Identity platform | internal |
| access | string | yes | read or write. | Design review | internal |
| risk_tier | string | yes | Taxonomy ID from tool-risk-tiers. | Assessment | internal |
| system_of_record_id | string | no | System the tool acts on. | CMDB | internal |

## data-source

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| source_id | string | yes | Stable ID. | CMDB | internal |
| name | string | yes | System or dataset name. | CMDB | internal |
| owner | string | no | Data owner. | Data catalog | internal |
| classification | string | yes | Highest taxonomy ID from data-classifications. | Data catalog | internal |
| location | string | no | Where data lives. | Architecture | confidential |
| retention | string | no | Retention rule. | Policy | internal |

## data-element

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| element_id | string | yes | Stable ID. | Data dictionary | internal |
| name | string | yes | Field or element name. | Source schema | internal |
| source_id | string | yes | Source system ID. | CMDB | internal |
| classification | string | yes | Taxonomy ID from data-classifications. | Classification review | internal |
| definition | string | yes | Plain meaning of the element. | Data owner | internal |
| example_format | string | no | Format example with fake data only. | Schema | internal |
| agent_access | string | no | Which agents read or write it. | Inventory | internal |
| masking_rule | string | no | How it is masked in logs and prompts. | Design review | internal |

## control

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| control_id | string | yes | AG-01 to AG-14 or local ID. | Control catalog | internal |
| family | string | yes | Taxonomy ID from control-families. | Catalog | internal |
| statement | string | yes | Control statement in plain words. | Catalog | internal |
| evidence_types | array | yes | Taxonomy IDs from evidence-types. | Catalog | internal |
| test_method | string | no | How the control is tested. | Assessment plan | internal |

## evidence

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| evidence_id | string | yes | Stable ID. | GRC tool | internal |
| control_id | string | yes | Control it supports. | GRC tool | internal |
| agent_id | string | no | Agent it covers, if specific. | Inventory | internal |
| evidence_type | string | yes | Taxonomy ID from evidence-types. | GRC tool | internal |
| location | string | yes | Link or path where it lives. | GRC tool | internal |
| collected_date | string | yes | Date collected. | GRC tool | internal |
| expiry_date | string | no | Date it goes stale. | Policy | internal |
| collector | string | no | Who collected it. | GRC tool | internal |

## finding

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| finding_id | string | yes | Stable ID. | Assessment | internal |
| agent_id | string | no | Agent affected. | Inventory | internal |
| control_id | string | yes | Control that failed. | Catalog | internal |
| severity | string | yes | Taxonomy ID from finding-severity. | Assessment | internal |
| description | string | yes | What is wrong, with facts. | Assessment | confidential |
| owner | string | yes | Fix owner. | Kickoff | internal |
| due_date | string | no | Fix due date. | Plan | internal |
| status | string | yes | open, in progress, closed, or accepted. | Tracker | internal |

## risk-acceptance

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| acceptance_id | string | yes | Stable ID. | GRC tool | internal |
| finding_id | string | yes | Finding accepted. | Assessment | internal |
| accepted_by | string | yes | Executive who accepted. | Approval record | internal |
| rationale | string | yes | Why the risk is accepted. | Approval record | confidential |
| expiry_date | string | yes | Date acceptance expires. | Policy | internal |
| compensating_controls | string | no | What reduces the risk meanwhile. | Design review | internal |

## engagement

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| engagement_id | string | yes | Stable ID. | CRM | internal |
| org_id | string | yes | Client organization ID. | CRM | internal |
| sponsor | string | yes | Executive sponsor. | Kickoff | internal |
| scope | string | yes | Agents, units, and systems in scope. | SOW | confidential |
| start_date | string | yes | Start date. | SOW | internal |
| end_date | string | no | Planned end date. | SOW | internal |
| deliverables | array | no | Agreed deliverables. | SOW | internal |

## stakeholder

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| stakeholder_id | string | yes | Stable ID. | Kickoff | internal |
| name | string | yes | Person name. | HRIS | internal |
| role | string | yes | Job role. | HRIS | internal |
| unit_id | string | no | Business unit. | HRIS | internal |
| engagement_role | string | yes | sponsor, owner, reviewer, approver, or informed. | RACI | internal |
| contact | string | no | Work email. | Directory | internal |

## system-of-record

| Field | Type | Required | Definition | Source examples | Sensitivity |
| --- | --- | --- | --- | --- | --- |
| system_id | string | yes | Stable ID. | CMDB | internal |
| name | string | yes | System name. | CMDB | internal |
| vendor | string | no | Vendor. | Contracts | internal |
| owner | string | no | System owner. | CMDB | internal |
| data_classification | string | yes | Highest classification held. | Data catalog | internal |
| agent_access_path | string | no | API, MCP server, database, or file. | Architecture | confidential |
