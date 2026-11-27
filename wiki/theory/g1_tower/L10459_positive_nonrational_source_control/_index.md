---
name: theory/g1_tower/L10459_positive_nonrational_source_control
title: A positive nonrational series with a fixed negative dyadic value
desc: Bounded positive digits and nonrational ternary reduction coexist with exact source capture, forcing the full escaping-price exponent.
id: L10459
statement: |
  Let y_0=-3 and, recursively, c_l=1 when y_l is odd and c_l=2 when y_l is even, y_(l+1)=3(y_l-c_l)/2. Then y_l are integers, F=sum c_l z^l has F(2/3)=-3 in Q_2, has positive real value at most 6 there, and F mod3 is nonrational. For integer polynomials Q_1,...,Q_4 of degree at most n-2, put Q_0=-[sum Q_j F^j]_<n and suppose [sum Q_j F^j]_l=0 for n<=l<N. If I=3^(n-1)sum_(j=0..4)Q_j(2/3)(-3)^j is nonzero, then sum_(j=1..4)||Q_j||_1 >= 2^N/((6^4+3^4)3^(n-1)). Thus bounded positive coefficients plus nonrational primitive reduction cannot supply a strict escaping-price margin at either N=2n-2 or N=floor(7n/3).
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:55:00Z
updated: 2026-10-29T02:05:24Z
---

# A positive nonrational series with a fixed negative dyadic value

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10459_positive_nonrational_source_control/_proof|_proof]]: Bounded positive digits and nonrational ternary reduction coexist with exact source capture, forcing the full escaping-price exponent.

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
