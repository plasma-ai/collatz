---
name: theory/g0_cycles/L2017_first_large_event_valuation
desc: "A full ordinary constant-height source must encounter a high-valuation large output in an explicitly defined normal magnitude orbit."
tags: []
sources: []
id: L2017
statement: |
  Let a positive ordinary integer 3x+1 cycle have word length 2t,
  exponent total 2a, D=2^a-3^t>0, and constant nonzero absolute
  half-window height H. Put B=2^H, W=l-B*sigma at each oriented
  half-pair, and d=den(W/(B-1)), independent of phase.
  Suppose d>3. For every odd seed v with 0<3v<d, start at
  oddpart(d-3v) and iterate Y -> oddpart(3Y+d); let S(d) be the
  union of these positive orbits. Define Lambda(d) as the extended
  supremum of v_2(3Y+d) over Y in S(d) whose odd output s satisfies
  3s>=d, with empty supremum -1. Then H<Lambda(d).
  No finiteness of S(d) is assumed. The finite exact computation for
  odd 5<=d<=100000 prime to 3 has finite S(d) and maximum Lambda(d)=16,
  first attained at d=26777. Hence no such source with H>=16 has
  actual difference denominator in that range.
status: proved
tier: 0
depends_on: [L1069, L1084]
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T15:20:05Z
---

# theory/g0_cycles/L2017_first_large_event_valuation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2017_first_large_event_valuation/_proof|_proof]]: Before the first large positive reversal output, the twisted walk repeatedly enters the same seed-generated normal magnitude orbits.

***

**Conventions.** If the literal word is $(e_i)$, its half-window height
is $h_i=\sum_{j<t}e_{i+j}-a$, with cyclic indices. The oriented pair
is $(l,\sigma)=(x_i,x_{i+t})$ when $h_i=H$ and the opposite ordering
when $h_i=-H$. Here $\operatorname{oddpart}(n)=n/2^{\nu_2(n)}$ for
positive $n$. The numerator and denominator of a rational are reduced.

**Dependency roles.**
[[theory/g0_cycles/L1069_half_arc_conductor_split/_index|The half-conductor coordinates]]
supply the integral difference, its exact recurrence and antiperiodicity.
[[theory/g0_cycles/L1084_constant_height_small_return_exclusion/_index|The small-return theorem]]
supplies a positive large reversal output using an actual ordinary source
value. The [proof](_proof.md) places its first occurrence in $S(d)$.

**Standing.** Author-recorded, tier 0. The infinite statement is a
conditional necessary-event theorem. Its finite corollary uses the
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/evidence/_index|complete denominator-orbit evidence]],
which checks closure and fails on an exhausted cap. A finite terminating
check supplies no bound at larger $d$.

## Roadmap

The necessary event and stated finite range are established at author
standing. A uniform bound on $\Lambda(d)$ compatible with
$d\mid2^H-1$ is open. The H37 residual denominator $616318177$ lies
outside the computed range. Increasing the finite range does not by itself
address the unbounded full-return sum-integrality gap.
