# Mappings

How messy intake data becomes canonical data.

- `intake-to-canonical.csv`: spreadsheet columns from a client intake form to canonical fields, with transforms.
- `source-systems.csv`: field mapping examples for ServiceNow, Jira, Okta or Entra, AWS, GitHub, HRIS, and CMDB.
- `classification-rules.csv`: keyword rules that propose a data classification. Rules propose, the data owner decides.

Working rules: map once, write it down, reuse it every refresh. Keep the source value next to the canonical value during cleanup so disputes are easy to settle. Unknown values go to a review queue, never silently dropped. Taxonomy IDs are the target for every coded field.
