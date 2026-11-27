---
name: theory/g1_tower/L3992_integral_four_mode_inverse/_refutation
desc: "Exact Smith witnesses give weighted inverse loss four at two TM windows."
tags: []
sources: []
created: 2026-10-29T07:45:00Z
updated: 2026-10-29T07:45:00Z
---

# theory/g1_tower/L3992_integral_four_mode_inverse/_refutation

***

Use the precise m_k,M,S,A and mu of L3991. At (d,b)=(128,129), L=8450 and the largest Smith valuation of B=3^L A is 8454. Thus mu=4 and A^-1 is not integral. At (192,257), L=14082 and the largest valuation is 14086, giving the same loss. Both determinants are nonzero.

The finite certificate is the complete ordered list of Smith valuations, retained with its parameters under `evidence/assets/witnesses.json`. The checker reconstructs every matrix entry from the exact four modes, runs least-valuation elimination at precision L+32, and checks the entire list and the last valuation. All pivots are determined below that precision. The first witness is also replayed by the version that does not shrink the modulus. L3991 proves why these pivots are exact invariant valuations and why their maximum measures the inverse loss.

This refutes only universal inverse integrality. The weaker sufficient condition mu<10b-3 has margins 1283 and 2563 at these witnesses and still proves complete coefficient replacement there. Neither witness is a positive integer divergent orbit or a refutation of L527.
