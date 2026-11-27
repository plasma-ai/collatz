---
name: theory/g2_divergence/L4250_p5_translation_energy_criterion/_proof
title: Proof of the P5 translation-energy criterion
desc: Exact diagonal subtraction bounds the scale sum through ordered collisions at a common integer translation.
tags: []
sources: []
created: 2026-10-26T07:07:59Z
updated: 2026-10-26T07:07:59Z
---

# Proof of the P5 translation-energy criterion

***

Use the finite sets in
[[theory/g2_divergence/L4250_p5_translation_energy_criterion/_index|L4250]].
Let H_B be the disjoint union of the labeled products
`{b} x F_b x P_b`, for 3<=b<=B. The map

```text
h(b,a,p)=a-p
```

has fiber sizes R_B(t). Thus

```text
|H_B| = M_B = sum_t R_B(t),
sum_t R_B(t)^2 = #{(u,v) in H_B^2:h(u)=h(v)}.
```

There are exactly M_B identical pairs u=v. Removing them leaves

```text
C_B = sum_t R_B(t)(R_B(t)-1) >= 0.                  (1)
```

All windows and positivity conditions are already imposed in F_b and
P_b. Equality a=p means that one ordinary integer passes both windows,
so `R_B(0)=S_B`. Its ordered distinct pairs contribute
`S_B(S_B-1)` to (1). Dropping all the other nonnegative contributions
proves the inequality. Solving its quadratic gives the stated bound.
Also `sqrt(1+4C)<=1+2sqrt(C)` for C>=0, which proves the quantitative
consequence and the little-o implication. L1016 says an infinite
positive P5 orbit would give `S_B>=B-O(1)`, a contradiction when the
sublinear bound holds. The argument applies unchanged to any finite
set of band labels. ∎

For clarity, the exact expansion is

```text
C_B = sum_b [sum_t r_b(t)^2-|F_b||P_b|]
      + 2 sum_(b<c) sum_t r_b(t)r_c(t).              (2)
```

The second sum is essential. Separate optimal single-band energies
give no estimate for it. For the bookkeeping example F_3=P_3={12},
F_4=P_4={20}, each single-band energy and diagonal equal one, but
S=2 and C=2. These sets are not asserted to be P5 window sets; the
example refutes only deletion of the cross-scale terms.
