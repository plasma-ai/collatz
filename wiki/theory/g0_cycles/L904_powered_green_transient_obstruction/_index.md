---
name: theory/g0_cycles/L904_powered_green_transient_obstruction
desc: |
  Powers of a finite critical Green function have an exact branching
  gain. For every base exponent at least three, the actual positive
  transient at 3077 defeats the uniform factor needed by the cycle
  consumer, for every power greater than one.
tags: []
sources: []
id: L904
statement: |
  For s>1 define on positive odd integers
  T_s f(n)=sum_{a>=1, 3 divides 2^a n-1}
  (3/2^a)^s f((2^a n-1)/3), and V_s=sum_{j>=0} T_s^j 1.
  Then V_s is finite and T_s V_s=V_s-1. For every r>1,
  W=V_s^r is finite, T_(rs)W is finite, and, when 3 does not
  divide n, T_(rs)W(n)=(V_s(n)-1)^r sum_a pi_a(n)^r,
  where pi_a(n)=(3/2^a)^s V_s((2^a n-1)/3)/(V_s(n)-1)
  over the admissible exponents is a probability law. If 3 divides
  n the row is zero. Moreover, for every s>=3 and r>1,
  T_(rs)(V_s^r)(3077)/V_s(3077)^r
  >(999997/1000000)^r>exp(-rs/600000).
  Thus this powered-Green family, for s>=3, cannot satisfy the
  uniform pointwise contraction factor required by the density
  fence 1/(log_2 3+1/(600000 ln 2)) at every positive odd root.
status: proved
tier: 0
depends_on: [L902]
created: 2026-10-21T07:13:58Z
updated: 2026-10-21T07:13:58Z
---

# theory/g0_cycles/L904_powered_green_transient_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L904_powered_green_transient_obstruction/_proof|_proof]]: Convexity gives a finite powered Green function with a collision
credit. Four exceptional finite first arrivals and a summable
height tail prove that one positive transient has inadequate drift.

[[theory/g0_cycles/L904_powered_green_transient_obstruction/evidence/_index|evidence/]]: Literal forward iteration classifies every odd start at most
100000 by its first arrival at 3077. Four other incoming paths,
the path from 27, and exact infinite-tail constants are checked.

***

**Scope.** The functions use every actual positive integer inverse
branch and every length, including repeated visits. The witness is
the ordinary positive integer `3077`, which reaches one. It is a
transient, not a nontrivial cycle. This is an obstruction to a uniform
pointwise bound on this particular family of functions. It does not
refute fixed-root asymptotic growth with root-dependent constants,
the parameter range `1<s<3`, a restriction outside the verified
finite region, or a bound accumulated over longer excursions.

**Standing.** Plasma AI author work at tier 0, without independent
verification. The infinite tail bound is proved analytically. The
finite input identifying the other incoming branches is checked by
the retained exact evidence; a saved execution is not its warrant.

**Dependency roles.**
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902
constructs the finite critical Green function]]: take
`p=1-2^(-s)`, so its normalized operator is `T_s` and its
potential is `V_s`. The power identity and transient obstruction
are proved here.

**Significance.** The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_branching|nonlinear
inverse sketch]] uses the displayed collision factor as a possible
additional gain beyond critical drift. This claim supplies that
exact gain and disproves a uniform adequate supplier for `s>=3`.
It leaves the full-cycle quantitative estimate open.

**How to verify.** Read the [proof](_proof.md) and run the local
[[theory/g0_cycles/L904_powered_green_transient_obstruction/evidence/_index|evidence
entry point]]. It classifies all 50000 positive odd starts at most
100000 by literal forward iteration, checks the four exceptional
first-arrival words and the path from 27, then checks the rational
bounds used to control all larger starting integers.

## Roadmap

The powered-function identity and the stated transient obstruction
are proved at author standing. A lower base exponent or an amortized
branching estimate requires additional arithmetic information.
