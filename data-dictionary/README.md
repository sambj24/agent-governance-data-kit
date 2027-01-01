# Data Dictionary

Start with [data-dictionary.md](data-dictionary.md). Machine readable schemas live in `../schemas/`. Naming rules: snake_case fields, stable IDs with a short prefix, dates as YYYY-MM-DD, taxonomy IDs instead of free text wherever a taxonomy exists.

Join keys: agent_id joins tools, prompts, evidence, and findings. control_id joins evidence and findings to the AG catalog. source_id joins data elements to sources. org_id and unit_id join people and agents to the business.
