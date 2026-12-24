# Model the Domain

Represent real domain concepts explicitly in schemas, types, and data models instead of inferring them with fragile heuristics.

- Prefer a real database column, enum, or typed field over URL-sniffing, string matching, or scattered booleans.
- Make invalid states hard or impossible to represent.
- Keep one source of truth for each piece of state; do not duplicate derived flags across layers.
