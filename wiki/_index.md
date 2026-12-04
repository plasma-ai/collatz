---
name: wiki
desc: |
  The mathematics wiki of the Collatz corpus: research approaches and precise
  claims with proofs, refutations, evidence, and explicit verification
  standing; the sources live in the library beside it.
tags: []
sources: []
created: 2026-09-04T00:00:00Z
updated: 2026-12-04T02:15:00Z
---

# wiki

[[lemmas|lemmas]]: The claim ledger: one generated row per claim (id, statement,
area, status, tier, lean, link). Regenerated only by `collatz ledger`; hand
edits are overwritten.

[[problems/_index|problems/]]: The problems this corpus tracks, one folder per
problem under an area, each page recording the statement, the derived standing,
the project's claims and leads that bear on it, its sources and the results
claimed about it.

[[research/_index|research/]]: Collatz research by subject: cycle exclusion
(g0_cycles), the deep-tower horn of divergence (g1_tower), the bounded-depth
horn and the bad-set structure (g2_divergence), machine models of the iteration
(models_computation), potential certificates and the three kill fronts
(spine_potential), the sign wall of methods that cannot decide the conjecture
(wall), and collections that each hold one route. Approaches, experiments,
obstructions, and open gaps, each linked to the precise claim it concerns.

[[standing|standing]]: The compact claim standing table: one generated row per
claim with a readable name, area, status, tier and Lean declaration. Regenerated
only by `collatz ledger`; hand edits are overwritten.

[[theory/_index|theory/]]: Precise Collatz claims across six mathematical areas,
retaining immutable claim identities, statements, proofs, refutations, evidence,
and verification standing.

***

The conjecture remains open. This mathematics wiki has three branches, and the
library is a second wiki beside it:

- [[problems/_index|Problems]] records the problems the corpus tracks, their
  derived standing and the results claimed about them from outside the project.
- [[research/_index|Research]] records approaches, experiments, obstructions,
  and useful ways forward.
- [[theory/_index|Theory]] records precise propositions at every status, with
  their proofs, refutations, evidence, and verification standing.
- [[../library/_index|Library]] records source literature and its reusable
  results.

The [[lemmas|claim ledger]] is generated from claim metadata by
`collatz ledger`. The repository conventions are in
[docs/anatomy.md](../docs/anatomy.md). No campaign or agent harness is required
to read, extend, or verify this record.
