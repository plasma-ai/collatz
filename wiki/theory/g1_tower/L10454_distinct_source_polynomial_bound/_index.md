---
name: theory/g1_tower/L10454_distinct_source_polynomial_bound
title: A polynomial literal-source bound from distinct positive inputs
desc: Distinct odd inputs bound every complete source prefix by an explicit sixth-root factor, without a convergence assumption.
id: L10454
statement: |
  For a positive 3x+1 shortcut trajectory x_0,...,x_t with distinct inputs x_0,...,x_(t-1), let O,E count its odd and even steps, C=x_0+1, and F_t(z)=sum_even-before-t 2^(E_j) z^(O_j). Then C+F_t(2/3)=2^(O+E)(x_t+1)/3^O=C product_even (1+1/(x_j+1))=x_0 product_odd (1+1/(3x_j)) (1+1/x_t). It is at most C sqrt(E+1) and at most (8/3)x_0 max(O,1)^(1/6). For a divergent positive integer orbit, its full literal series F=sum c_l z^l therefore satisfies sum_(l<m) c_l(2/3)^l <= (8/3)x_0(m+1)^(1/6), with every even letter retained.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# A polynomial literal-source bound from distinct positive inputs

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10454_distinct_source_polynomial_bound/_proof|_proof]]: Distinct odd inputs bound every complete source prefix by an explicit sixth-root factor, without a convergence assumption.

***

The [_proof.md](_proof.md) gives the argument at author standing.
No independent review or Lean construction is claimed.

**Application and limits.** [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/normal_contact_forms|The complete source-price sketch]]
states the paid selection and actual-H1 coverage still required for L527.

**How to verify.** Read the written proof for the universal statement.
The [[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/_index|exact evidence and its finite scopes]]
are replayed from the repository root with
`uv run --no-sync python -O wiki/research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/normal/main.py`.
The tests do not prove a cofinal height bound or an infinite integer realizer.

## Roadmap

The stated result is proved at tier 0. Its limitations in the application
remain explicit in the linked research sketch; it does not settle L527.
