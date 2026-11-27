---
name: theory/g0_cycles/L8669_admissible_interval_exclusion
desc: "L8669: One admissible height-one slot interval cannot support a positive unit integer cycle with minimum five, using the stated effective logarithm bound."
id: L8669
statement: >-
  Let K>=2, gcd(K,E)=1 and K<E<2K. Let a positive exponent word
  have total E and caps KS_j<=jE. Write d_j=jE-KS_j=r_j+K k_(r_j),
  r_j=jE mod K. Suppose k_r is the indicator of a single nonempty
  interval [a,b), 1<=a<b<=K. Such a profile has all word letters
  positive iff b<=E-K. On the effective estimate
  |log_2(3)-p/q|>1/(360 q^(143/10)) of L328 with its stated
  published-source qualification, no such word is the exponent word
  of a positive integer cycle 3x_j+1=2^e_j x_(j+1) with min_j x_j>=5.
status: proved
tier: 0
depends_on: [L328, L8668]
created: 2026-10-28T08:32:06Z
updated: 2026-10-28T08:32:06Z
---

# theory/g0_cycles/L8669_admissible_interval_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8669_admissible_interval_exclusion/_proof|_proof]]: Successor admissibility, an orthogonal conjugate estimate, the effective gap, and a complete exact finite reduction.

***

The [proof](_proof.md) uses the actual successor constraint. The
putative endpoint case $b=K$ is inadmissible, so its exponential equation
is not a missing case of this theorem. No identification with temporal
one-cycle or circuit-word classes is used.

**Dependency roles.** [[theory/g0_cycles/L8668_full_cyclic_shared_algebra/_index|L8668
supplies the faithful coprime norm-divisibility condition]].
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies only
the stated effective lower bound for the logarithm gap]], retaining its
published-source qualification. The argument here has tier 0, not the
independent tier of that input.

## How to verify

Read the admissibility and norm estimates, then run the
[[research/g0_cycles/shared_integer_values/cyclic_algebra/evidence/_index|exact
finite comparisons and four residual profiles]].

## Roadmap

The stated conditional class exclusion has no remaining gap. Multiple
intervals and higher levels remain in the
[[research/g0_cycles/shared_integer_values/cyclic_algebra/algebra|open additive
selection problem]].
