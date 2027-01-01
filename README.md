# Agent Governance Data Kit

Most agent governance work fails on data, not controls. The inventory lives in a spreadsheet, tools live in the identity platform, evidence lives in a shared drive, and none of the IDs match. This kit is the data design layer: taxonomies, a data dictionary with schemas, source mappings, intake templates, and an engagement playbook, so a consultant or internal team can stand up clean agent governance data in a two week sprint.

It complements two sibling repos:

- [AI Agent Governance Control Pack for Regulated Healthcare](https://github.com/sambj24/ai-agent-governance-healthcare) defines the 14 controls AG-01 to AG-14.
- [Agent Change Impact](https://github.com/sambj24/agent-change-impact) diffs agent manifests, finds invalidated controls, and maps controls across 12 frameworks.

This repo answers the question before both: what data do we collect, what do we call things, and how does it join together?

## What is inside

- `taxonomy/` controlled vocabularies: agent types, autonomy levels, data classifications, tool risk tiers, human gate types, evidence types, finding severity, control families. JSON for machines, markdown for people.
- `data-dictionary/` 15 canonical entities with fields, types, sources, and sensitivity. `schemas/` holds matching JSON Schema files.
- `mappings/` intake columns to canonical fields, source system field maps for ServiceNow, Jira, Okta or Entra, AWS, GitHub, HRIS, and CMDB, plus classification rules.
- `engagement/` playbook with discovery questions, data checklist, read only access requests, workshop agendas, a two week sprint plan, deliverables, and acceptance criteria. Stakeholder map and RACI templates included.
- `templates/` blank intake CSVs. `examples/` the same files filled with fictional Northbridge Health data.
- `validate_kit.py` checks intake files against schemas and taxonomy IDs. Stdlib only.

## Engagement flow

1. Send templates, collect raw exports where they exist.
2. Kickoff: scope, sponsor, deadlines, stakeholder map.
3. Data design workshop: entities, join keys, taxonomy choices, mappings.
4. Clean intake data into canonical form. Validate early, fix at the source.
5. Score agents against AG-01 to AG-14. Findings get severity, owner, due date.
6. Build the evidence register with expiry dates.
7. Readout and handover. The client keeps the templates and validator.

Full detail in `engagement/playbook.md`.

## Quickstart

You need Python 3. Nothing to install.

```bash
python3 validate_kit.py examples
python3 -m unittest discover -s tests
```

The validator checks required IDs, taxonomy references, dates, and booleans, and exits 1 with named errors when data is off. Point it at client intake files before the data design workshop, not after.

## Design choices

- IDs are stable and never reused. Taxonomy IDs replace free text wherever a list exists.
- Schemas allow extra fields. Client data always has local fields; the kit governs the shared core.
- Classification rules propose, data owners decide. Keyword rules never make the final call on PHI.
- Examples use fictional data only. No real member, patient, or company data belongs in this kit.
