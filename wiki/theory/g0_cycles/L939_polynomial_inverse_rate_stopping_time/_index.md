---
name: theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time
desc: |
  A strict inverse rate outside the verified set whose root constants
  grow at most like n^u is, on the basin of one, the same statement as
  a logarithmic bound on total odd stopping times with constant below
  600000. This applies to polynomially controlled all-time suppliers,
  including powers of the complete Green potential.
tags: []
sources: []
id: L939
statement: |
  Let U(z)=(3z+1)/2^(v_2(3z+1)) on positive odd integers, let
  F={1,3,...,199999}, for u>0 let T_u f(n)=sum_{a>=1, 3 divides 2^a n-1}
  (3/2^a)^u f((2^a n-1)/3), and for a positive odd z whose U-orbit reaches
  one let tau(z) be the least k>=0 with U^k(z)=1. (a) If u>0, d>0, h<=u
  and C<infinity satisfy T_u^m 1(n)<=C n^h e^(-dm) for every positive odd
  n outside F whose U-orbit reaches one and every m>=0, then for every
  K>u/d there is B<infinity with tau(z)<=K ln z+B for every positive odd
  z whose U-orbit reaches one. (b) Conversely, if K>0, B>=0 and
  tau(z)<=K ln z+B for every positive odd z whose U-orbit reaches one,
  then for every u>1, every positive odd n other than one whose U-orbit
  reaches one and every m>=0, T_u^m 1(n)<=(1+1/(2(u-1)))e^((u-1)B/K)
  n^u e^(-(u-1)m/K). (c) Consequently the following are equivalent:
  (i) for some u>0, d>u/600000 and C<infinity, T_u^m 1(n)<=C n^u e^(-dm)
  for every positive odd n outside F whose U-orbit reaches one and every
  m>=0; (ii) for some 0<K<600000 and B<infinity, tau(z)<=K ln z+B for every
  positive odd z whose U-orbit reaches one. (d) With p_*, sigma_*,
  alpha_* and f_m as in L933(e), if some epsilon<alpha_*, h<=sigma_* and
  C<infinity satisfy f_m(n)<=C n^h 3^(epsilon m) for every positive odd n
  outside F whose U-orbit reaches one and every m>=0, then (ii) holds.
status: proved
tier: 0
depends_on: [L933]
created: 2026-10-21T14:32:41Z
updated: 2026-10-21T14:33:05Z
---

# theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/_proof|_proof]]: The last value outside the verified set is a nonperiodic root whose
depth-m weight from the start is at least a power of the start's
reciprocal, so polynomial root constants bound the depth by a
logarithm. Conversely a stopping-time bound makes every ancestor grow.

[[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/evidence/_index|evidence/]]: The largest odd stopping time on the verified set, the last-exit
decomposition and the stopping-time identity on every odd start
below 400000, and the exponent identities of the converse and of
the fixed-geometric form.

***

**Scope.** As in L933, the operator retains every actual positive
integer inverse branch, every exponent and every length. The rate
hypotheses of (a), (c) and (d) concern only roots outside
`F={1,3,...,199999}` whose orbit reaches one, with one common
constant `C` and a root factor `n^h` of degree at most the power `u`.
The stopping-time bounds concern only integers whose orbit reaches
one; no orbit is assumed to reach one, and no statement is made
about roots on a nontrivial cycle or a divergent orbit.

**Standing.** Plasma AI author work at tier 0, without independent
verification. The proof is analytic; its only finite input is the
entry of every odd integer below `200000` into one, which
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933(f)]]
checks. None of the rates or stopping-time bounds is asserted.

**Dependency roles.**
[[theory/g0_cycles/L933_strict_inverse_rate_ancestor_growth/_index|L933
supplies the path identity with its polynomial positivity bound, the
tail bound turning ancestor growth into a rate, the identity between
the fixed-geometric and free-power operators, and the finite entry of
F]]: part (a) applies the first to the path from a start to its last
value outside `F`, part (b) applies the second, part (d) the third,
and part (a) uses the fourth for the finite stopping times inside
`F`.

**Significance.** The repetition consumer of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/balanced_phase_exclusion/actual_phase/inverse_branching|nonlinear
inverse argument]] needs a strict rate only at roots outside `F`,
with arbitrary finite root constants. That freedom was the reason the
weaker off-`F` form was not known to contain a stopping-time bound;
[[theory/g0_cycles/L934_inverse_rate_basin_stopping_time/_index|L934
derives the logarithmic stopping-time bound from the rate at the root
one]], which the off-`F` form does not evaluate. Part (a) closes that
gap whenever the root constants are at most `C n^u` on the basin of
one. The finite-exception construction gives
`T_(rs)^m 1(n)<=C V_s(n)^r qbar^m`, and at a nonperiodic root
[[theory/g0_cycles/L902_positive_inverse_green_potential/_index|L902's
Green bound]] gives `V_s(n)<=Z_s n^s`, so the root factor has degree
`rs`. A strict improvement of the held fixed-geometric estimate
`f_m(n)<=Lambda^m n^sigma Z_sigma` that keeps its root factor is
covered by (d), with `h=sigma`. Any potential `G>=1` with
`T_u G<=G` everywhere, `T_u G<=qG` outside `F`,
`q<exp(-u/600000)` and `G(n)<=C n^u` feeds the same
finite-exception lemma and is covered by (a). Had any
of these suppliers held, it would have proved the logarithmic
stopping-time bound (ii).

By (b) and (c), on the basin of one the polynomially controlled
strict rate is exactly that bound. In the notation of
[[../library/lagarias_weiss_1992_stochastic_models/_index|Lagarias
and Weiss, whose stopping constant gamma is the upper limit of depth
over the logarithm of the least label in the backward tree of one]],
(ii) is a finite upper bound on `gamma`: `K<600000` gives
`gamma<=600000 log_2 3+1/ln 2`, as in L934. The stochastic model of
that source predicts `gamma=41.677647...`, which corresponds to
`K=25.38...` odd steps, and the held theorems bound `gamma` only from
below, through the
[[../library/applegate_lagarias_2003_total_stopping_time/theorem_1_1|Applegate-Lagarias
lower bound]]. This additional consequence is not a predicted
failure of the rate: no upper bound on the stopping constant is held.
A strict rate whose root constants admit no common bound `C n^u`
does not meet (a)'s hypothesis. Conversely, (b) constructs some
parameters `u,d` with polynomial root constants if (ii) holds; it
does not bound the least root constants for an independently
prescribed pair `u,d`. Finite stopping policies that do not assert
an all-time rate also fall outside this equivalence.

**How to verify.** Read the [proof](_proof.md), then run the
[[theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/evidence/_index|evidence
entry point]] from the repository root with
`uv run --no-sync python wiki/theory/g0_cycles/L939_polynomial_inverse_rate_stopping_time/evidence/main.py`.
It computes the largest odd stopping time on `F`, checks the
last-exit decomposition used in (a) on every odd start below
`400000`, checks the ancestor bound used in (b) on the same window,
and checks the exponent identities of (c) and (d) at high precision.

## Roadmap

The implications are proved at author standing. Whether (ii) holds is
open; no upper bound on the stopping constant is held in the corpus.
