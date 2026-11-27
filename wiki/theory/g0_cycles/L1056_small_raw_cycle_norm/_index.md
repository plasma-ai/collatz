---
name: theory/g0_cycles/L1056_small_raw_cycle_norm
desc: "A small raw odd norm supplier for all primitive coprime rational cycles."
tags: []
sources: []
id: L1056
statement: "For every primitive word w with e_i>=1, K=len(w), A=sum(e_i), gcd(A,K)=1, 0<Delta=2^A-3^K<3^K, positive rational periodic orbit with spread<16 and all block quotients (x_i+1)/2^k_i>=1, the odd part of |Norm(sum_i alpha^(K E_i-Ai))| is less than Delta, where alpha^K=2 and E_i=sum_{j<i}e_j."
status: refuted
tier: 0
depends_on: ["L1053"]
created: 2026-10-24T10:53:50Z
updated: 2026-10-24T10:53:50Z
---

# theory/g0_cycles/L1056_small_raw_cycle_norm

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L1056_small_raw_cycle_norm/_refutation|_refutation]]: Argument and exact scope for L1056.

[[theory/g0_cycles/L1056_small_raw_cycle_norm/evidence/_index|evidence/]]: Exact executable author evidence for L1056.

***

**Refuted, tier 0.** The explicit word in [_refutation.md](_refutation.md)
has $(K,A)=(61,97)$, minimum greater than 56, spread below 16, and all
block quotients greater than one, but its odd norm exceeds the conductor.
Its conductor gcd is one, so it is a rational control rather than an integer cycle.

**Dependency role.** [[theory/g0_cycles/L1053_coprime_cycle_norm_interface/_index|L1053 defines the norm interface and normalization]]
supplies the exact ring and odd norm. Multiplicativity shows that further
multiplication by any nonzero element of that ring cannot fix this example.
A support bound also defeats at most six additive coefficients after the
specified unit transform. Arbitrary additive correction or division by a
nonunit factor is not ruled out.

Run [the retained exact witness](evidence/_index.md). Its full word is input
data in the checker, and its norm is recomputed by integer determinants.

## Roadmap

The stated all-word supplier is false. [[research/g0_cycles/uniform_gcd_cycle_exclusion/_index|the uniform cycle-exclusion sketch]] retains the separate open
question of a rule available only under full integer solutionhood.
