---
name: theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth
desc: |
  A strict decay rate for the positive inverse transfer at a root is
  equivalent, up to the power, to exponential growth of its least
  ancestor at each depth. The strict full-cycle inverse link is such a
  growth law above rate 1/600000; L526 is its rate-free form.
tags: []
sources: []
id: L933
statement: |
  Let U(z)=(3z+1)/2^(v_2(3z+1)) on positive odd integers, let
  F={1,3,...,199999}, and for u>0 let
  T_u f(n)=sum_{a>=1, 3 divides 2^a n-1} (3/2^a)^u f((2^a n-1)/3).
  For positive odd n and m>=0 let Pred_m(n) be the set of positive odd
  z with U^m(z)=n, and let omega_n(m) be its least element, or infinity
  if it is empty. (a) For every u>0, n and m,
  T_u^m 1(n)=sum_{z in Pred_m(n)} (n/z)^u prod_{i<m}(1+1/(3U^i(z)))^(-u),
  and if n is not U-periodic each product lies in
  [e^(-u/3)(2m+1)^(-u/6),1]. (b) If n is not U-periodic and
  T_u^m 1(n)<=C e^(-dm) for all m>=0, with 0<C<infinity and d real,
  then omega_n(m)>=n C^(-1/u) e^(-1/3)(2m+1)^(-1/6) e^(dm/u) for all
  m>=0. (c) If u>1, c>0, eta is real and omega_n(m)>=c e^(eta m) for all
  m>=0, then T_u^m 1(n)<=(1+1/(2(u-1))) n^u c^(1-u) e^(-(u-1)eta m) for
  all m>=0. (d) The following are equivalent: (i) for some u>0 and
  d>u/600000 there are finite C(n) with T_u^m 1(n)<=C(n)e^(-dm) for
  every positive odd n not in F and every m>=0; (ii) for some
  eta_0>1/600000 there are c(n)>0 with omega_n(m)>=c(n)e^(eta_0 m) for
  every positive odd n not in F and every m>=0. (e) Put
  p_*=ln 2/(ln 3+1/600000), sigma_*=-log_2(1-p_*),
  alpha_*=1+[p_* ln p_*+(1-p_*)ln(1-p_*)]/(p_* ln 3), and f_m=P^m 1 with
  P f(n)=sum_{a>=1, 3 divides 2^a n-1} 3p_*(1-p_*)^(a-1) f((2^a n-1)/3).
  If some epsilon<alpha_* and finite C(n) satisfy
  f_m(n)<=C(n)3^(epsilon m) for every positive odd n not in F and every
  m>=0, then (ii) holds; conversely, (ii) with
  eta_0>sigma_*/((sigma_*-1)600000) gives such epsilon and C(n).
  (f) Every positive odd integer at most 200000 reaches one under U, and
  L526 holds if and only if omega_n(m) tends to infinity as m tends to
  infinity for every positive odd n not in F; in particular (ii)
  implies L526.
status: proved
tier: 0
lean: Collatz.L933.claim
depends_on: [L526]
created: 2026-10-21T11:35:38Z
updated: 2026-11-11T18:08:17Z
---

# theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_proof|_proof]]: The inverse path weights telescope to root-to-ancestor ratios with a
positivity product that is only polynomial along distinct values.
Hence strict rates and exponential growth of least ancestors control
each other, at the cycle consumer's threshold and in both
normalizations.

[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/evidence/_index|evidence/]]: Literal finite entry through 200000, the exact path identity and the
distinct-value product bound on every actual path from small starts,
a periodic negative control, and the constants of the geometric form.

***

**Scope.** The operator uses every actual positive integer inverse
branch, every exponent and every length, including repeated visits.
The roots are positive odd integers; the root constants `C(n)` and
`c(n)` are arbitrary finite positive numbers, and only the exponent
is common. No convergence of an arbitrary orbit is assumed. Part (f)
uses only the finite entry of the integers at most `200000`, which
the local evidence checks by literal iteration.

**Standing.** Plasma AI author work at tier 0, without independent
verification. Parts (a)-(e) are proved analytically; part (f) adds
the finite entry check. None of the inverse rates is asserted: the
claim states what such a rate is, not that it holds. The declaration
named in the `lean:` field, `Collatz.L933.claim`, exists in the Lean
corpus and passes the axiom audit (propext, Classical.choice,
Quot.sound; no sorry, no native_decide); the finite entry of part (f)
is checked there by kernel evaluation. No `Fidelity.lean` pins and no
independent whole-statement fidelity audit of that declaration are
retained, so the tier stays as recorded (tier 0).

**Dependency roles.** [[theory/spine_potential/L526_no_nontrivial_t_cycles/_index|L526 supplies the statement that part (f) characterizes, as vocabulary only: L933's Lean statement names it, and no part assumes it]].

**Significance.** The full-cycle consumer of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_branching|nonlinear
inverse sketch]] asks for a common strict decay rate of `T_u^m 1`
at every positive root, and its fixed-geometric form asks for an
exponent below `alpha_*`. Part (d) shows that this link is exactly
an exponential lower bound, at a common rate above `1/600000`, on
the least ancestor of every root outside the verified set at each
depth; part (e) places the fixed-geometric form between the same
law at two explicit rates. The product in (a) is the only place the
sign of the root enters the telescoping identity of
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902's
positive Green bound, which is reproved here]], and along distinct
orbit values it is only polynomial in the depth. So no part of a
strict exponential rate can come from that positivity credit; it must
come from the growth of the least ancestors. By (f), L526 is the same
statement with "exponentially" replaced by "unboundedly". The
companion
[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_index|L934
shows that the rate can only fall along forward orbits]] and, at the
root one, is a logarithmic bound on total stopping times. The
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/positive_inverse_gain/_index|positive
inverse gain sketch]] uses these equivalences to locate its hard
link.

The bound on the product in (a) is the distinct-value harmonic
estimate that
[[theory/wall/drift/L111_superlog_crash_exclusion/_index|L111
applies to the prefix discrepancy of a non-eventually-periodic
orbit]]; here it is applied to an inverse path ending at a
nonperiodic root.

**How to verify.** Read the [proof](_proof.md), then run the
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/evidence/_index|evidence
entry point]] from the repository root with
`uv run --no-sync python wiki/theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/evidence/main.py`.
It follows every odd start at most `199999` to one, checks the exact
path identity and the product bound on every actual path from the
odd starts at most `4001`, checks that the periodic root one violates
the product bound, and checks the constants of (e) at high precision.

## Roadmap

The equivalences are proved at author standing. Whether the ancestor
law (ii) holds, at any positive rate, is open; it implies L526, and no
converse is known.
