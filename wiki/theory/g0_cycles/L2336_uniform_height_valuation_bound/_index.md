---
name: theory/g0_cycles/L2336_uniform_height_valuation_bound
desc: "Open uniform bound on eligible valuations at the three-free height modulus."
tags: []
sources: []
id: L2336
statement: |
  For every H>=1, with S, Lambda and n_H as in L2330, Lambda(n_H)<=H.
  Equivalently, for every odd d>3 prime to three, Lambda(d)<=ord_d(2).
  No finiteness of a seed orbit is assumed.
status: open
depends_on: [L2330]
created: 2026-10-26T20:22:00Z
updated: 2026-10-26T23:03:59Z
---

# theory/g0_cycles/L2336_uniform_height_valuation_bound

[[theory/g0_cycles/_index|..]]

***

**Dependency role.** [[theory/g0_cycles/L2330_height_modulus_valuation_reduction/_index|L2330 proves the equivalence and the necessary ordinary-source inequality]].

**Standing.** Open. This is U. [[theory/g0_cycles/L2331_finite_joint_valuation_order/_index|The complete finite tests]]
verify the denominator formulation through $100000$ and the height
formulation through $38$; neither supplies a uniform theorem.
[[theory/g0_cycles/L2332_seed_return_comparison/_index|The stronger seed-return comparison SD]] would imply U.

The weaker proposed inequality $\Lambda(d)\le h_{\rm prop}(d)$
would remove proper height divisors. It would still leave the full
denominator at odd heights. Odd-scaling monotonicity alone does not
erase that distinction: the abstract function $F(d)=4$ when $7\mid d$,
and $F(d)=-1$ otherwise, is monotone under odd divisibility and obeys
$F(d)\le h_{\rm prop}(d)$, but $F(7)>\operatorname{ord}_7(2)$.
For multiples of $7$ other than $7$, the order is a multiple of $3$
greater than $3$, hence at least $6$. This is a logical countermodel,
not a statement that the actual $\Lambda$ has these values.

## Roadmap

A proof of U would exclude all positive ordinary even-even constant
nonzero height sources in the stated conductor convention, hence the
guarded globally least residual. Together with the complementary
changing-height step this covers globally least even-even sources only.
Odd-gcd and coprime primitive sources remain separate; no equivalence
with the full no-cycle target or strict-weaker classification is asserted.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/_index|The research sketch]] records the uniform
core gap and the alternative route using ordinary closure. The
[[theory/g0_cycles/L2338_reversal_unit_conductor_criterion/_index|closed reversal-unit criterion]]
retains both full conductors, but its divisibility and grid conditions are
not yet excluded on actual primitive sources. It supplies no proof of U.
