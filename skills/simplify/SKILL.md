---
name: simplify
description: Audit complexity and propose concrete deletions when triggered by AGENTS.md.
---

# Simplify

- Identify the constraint driving the most complexity. If relaxing it could halve the code, surface the trade-off before building.
- Look for duplicate schemas, paths and adapters. Can callers migrate to one contract? Can a native capability replace custom infrastructure?
- Account for ongoing service costs, manual steps, failure impact and planned migrations.
- After review fixes, reread the whole module. If several guards compensate for one flawed boundary, fix the boundary.
- If an earlier design forces workarounds, compare the cost of staying with it against the scope and migration risk of replacing it. Stay within the existing architecture unless the user chooses the redesign.

Report what to keep, what to cut (with file and line references), and the recommended change with estimated savings and trade-offs.
