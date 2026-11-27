---
name: research/models_computation/annular_gluing/finite_horizon
title: "Finite-horizon gluing on actual integer orbits"
desc: "A whole-conjecture sketch with exact unpaid costs, a refuted rate-three supplier, and open rank-descent and global cost estimates."
tags: []
sources: []
created: 2026-10-26T10:35:53Z
updated: 2026-10-26T21:43:35Z
---

# Finite-horizon gluing on actual integer orbits

[[research/models_computation/annular_gluing/_index|..]]

[[research/models_computation/annular_gluing/finite_horizon/evidence/_index|evidence/]]: Deterministic exact checks for horizon costs, finite suppliers, control cycles, rational lifts, and the coarse-rate counterexample.

[[research/models_computation/annular_gluing/finite_horizon/p16_ruling/_index|p16_ruling/]]: A focused implication review: P16 implies Collatz directly; the converse remains an exact bounded-window question, with full-horizon integer controls.

[[research/models_computation/annular_gluing/finite_horizon/rational_controls|rational_controls]]: Exact failed inequalities on four integer cycles and two positive rational cycles, plus integer lifts that change the finite horizon.

[[research/models_computation/annular_gluing/finite_horizon/record_recycling|record_recycling]]: A fixed integer orbit defeats decreasing event order; signed credit removes repeated payments but leaves a convergence-equivalent supremum bound.

[[research/models_computation/annular_gluing/finite_horizon/reset_family|reset_family]]: Positive integer lifts repeat a growing word with unchanged joint pair valuations; their prescribed prefixes remain inside the finite horizon.

[[research/models_computation/annular_gluing/finite_horizon/unit_carry/_index|unit_carry/]]: A whole-conjecture rank sketch with uniform necessary word bounds, tested periodic-height repairs, and the exact unresolved least-residue exclusion.

***

The target is that every positive integer reaches 1. The
[[research/models_computation/annular_gluing/_index|annular sketch]]
requires globally compatible boundary corrections. This construction
retains actual integer addresses in a finite valuation horizon and prices
its failure of immediate descent exactly. Its global cost bound remains
open; the rate-three supplier G3 is refuted on actual integers. No
solution of Collatz is claimed.

The [[research/models_computation/annular_gluing/finite_horizon/unit_carry/_index|unit-carry continuation]]
retains the complete coefficient-sixteen sketch, its exact all-times
integer configuration, uniform necessary word bounds, and the tested
failure of primitive-period height coverage. The remaining source-residue
estimate is open.

## Whole argument and remaining gap

1. On positive odd integers use the exact map \(S(n)=(3n+1)/2^{v_2(3n+1)}\).
   For fixed \(c\ge8\), compute the finite horizon \(H_c(n)=\lfloor
   c\log_2 n\rfloor\) and the maximum \(\Lambda_c(n)\) of
   \(19s/10-A_s(n)\) over \(A_s(n)\le H_c(n)\).
2. [[theory/models_computation/annular_gluing/L5007_finite_horizon_defect/_index|L5007 proves the exact defect formula]]
   for \(V_c(n)=7(\log_2 n+\Lambda_c(n))\ge0\). The unpaid cost is
   \(X_c(n)=[19/10-a(n)+\Lambda_c(Sn)-\Lambda_c(n)]^+\). On every actual
   prefix before 1, its length is at most the drop in \(V_c\) plus seven
   times the sum of these costs.
3. **[GAP 1.]** Bound the whole cost series at each fixed original integer.
   This is convergence-equivalent, not a weaker milestone. The finite
   horizon and its exact accounting do not themselves supply the bound.
4. A proposed supplier at \(c=8\) is
   [[theory/models_computation/annular_gluing/L5008_shifted_window_descent/_index|L5008's finite rank drop \(P_8\)]].
   Its conditional consumer pays the cumulative cost by counting distinct
   bounded integer addresses. **[GAP 2.]** The universal rank drop is open.
   The stronger endpoint version \(Q_8\) remains open as well.
5. A more quantitative repair is
   [[theory/models_computation/annular_gluing/L5009_finite_core_record_growth/_index|L5009's finite-core growth inequality \(G3\)]].
   Its proved conditional consumer gives
   \(\tau(m)\le(82328/5)\log_2 m+50\) and an explicit bound on the whole
   cost series. **[GAP 3: false supplier.]** The universal growth inequality
   is refuted by [[theory/models_computation/L5142_finite_core_window_counterexample/_index|L5142's complete integer windows]],
   with gain 526>516 at m=16408062403. The implication remains
   conditional and gives no unconditional bound.
6. The replacement
   [[theory/models_computation/annular_gluing/L5011_shifted_window_descent_sixteen/_index|coefficient-sixteen rank supplier]]
   remains open. A finite core interface and an absolute unit-carry bound
   give necessary conditions on every possible failure. The
   [[research/models_computation/annular_gluing/finite_horizon/unit_carry/_index|complete continuation]]
   distinguishes those word bounds from the missing integer estimate.
7. Any valid supplied cost bound yields a finite, nonnegative unit-descent
   potential by adding the remaining cost tail to \(V_c\). This proves
   termination of every odd orbit and, after initial divisions by two,
   every positive integer orbit. Both conditional consumers explicitly
   exclude infinite climbs.

The held implications are author-recorded. The fixed suppliers have not
been shown equivalent to Collatz or strictly weaker than it. In particular
\(G3\) would give a uniform logarithmic rate, an additional quantitative
burden that must not be hidden.

## What the coupled centers do and do not supply

For the original integer \(m\), write \(2^{A_t}n_t=3^tm+C_t\) and
\(D_t=2^{A_t}-C_t-3^t\). A negative shadow \(-c_0\) transported through
the same word satisfies \(2^{A_t}c_t=3^tc_0-C_t\). Substitution into the
[[research/models_computation/annular_gluing/affine_exchange|two-form resultant]]
gives

\[
3^sD_t-3^tD_s=
3^t2^{A_s}(n_s-1)-3^s2^{A_t}(n_t-1),\qquad
\frac{2^{A_t}(n_t+c_t)}{3^t}=m+c_0.
\]

This is conserved affine distance, including on the control cycles.
It supplies no aggregate exchange-cost estimate. For positive odd integer
\(c_0\), compatibility through the whole word of length \(t\) is exactly
\(v_2(m+c_0)\ge A_t+1\). Mere final integrality without oddness loses
one required bit. At a center change the same actual \(n\) must satisfy

\[
n=2^s3^Ru-c=2^{b'}3^{r'}u'-c'.
\]

If \(b'>s\), then \(q=-(c'-c)/2^s\) is odd and
\(b'-s=v_2(3^Ru/q-1)\). This \(q\) is signed: the dependent case includes
negative powers with sign, not only positive powers of 3. The witness
\((n,s,R,u,c,c',q,b')=(17,1,2,1,1,3,-1,2)\) already exhibits that issue.
On the positive dependent face \(u/q=3^h\), LTE gives
\(v_2(3^k-1)=1\) for odd \(k\), and \(2+v_2(|k|)\) for nonzero even
\(k\), where \(k=R+h\). On the negative face it gives 2 for odd \(k\)
and 1 for even \(k\), including zero. A height-dependent logarithm bound
cannot discard the new coefficient height. At a post-burst address
\(z=(3^k-1)/2^d\), comparison with a bounded integer \(r\) uses the
coefficient \(1+2^d r\), whose height need not be fixed.

The finite-horizon cost \(X_c\) is a specified new construction. Its
identification with the price of a chosen exchange of compatible integer
centers has not been proved. No such identification is needed by its
conditional consumers, but the original center-gluing obligation is not
silently declared solved.

## Failed suppliers and tested repairs

Consecutive positive-defect runs telescope, but the starts of successive
runs and the future record addresses need not decrease. The
[record-recycling analysis](record_recycling.md) gives one fixed integer
orbit repeatedly charged for the same future address. A signed credit bank
removes those repeated charges exactly; its remaining supremum bound is
again convergence-equivalent.

[[theory/models_computation/annular_gluing/L5010_coarse_record_growth/_index|L5010 refutes the coarse endpoint rate]]
\(\mu_T-\mu_0\le10T/7\). The endpoint rank still drops at its witness.
The finite-core rate-three repair uses an explicit margin above 31,
without increasing the horizon, but L5142 refutes it as well. The
two rate-three counterexamples still satisfy the endpoint rank drop;
that different supplier remains open.

The finite forest tests cover all odd starts below \(2^{20}\), with
5412 positive-defect states and 4242 eligible \(G3\) states. The
[rational controls](rational_controls.md) show why integrality matters.
The [repeated affine-word test](reset_family.md) shows why unchanged
pair-depth data do not automatically cause unpaid finite-horizon costs.
All tests have finite scope.

## The joint arithmetic configuration and its integer realization

Keep \(c=8\), \(m\ge33\), \(X_8(m)>0\), \(T=1+J_8(Sm)\),
\(y=S^Tm\), \(w_t=19t-10A_t\), and
\(\mu_t=w_t+\lambda_8(n_t)\). L5007 forces \(a(m)=1\).
Since \(Sm/m\le50/33\) and \(50^8<33^8 2^5\), the new valuation budget
exceeds the old one by at most 6. Consequently

\[
T-J_8(m)\le6,\qquad w_T-\mu_0\le54.
\]

A counterexample to \(G3\) therefore needs

\[
\lambda_8(y)>3T-54.
\]

If the endpoint's maximum is attained \(u\) steps later at valuation sum
\(B\le H_8(y)\), then necessarily

\[
19u-10B>3T-54,\qquad u>T/3-6,\qquad
\log_2 y>T/24-3/4.
\]

These follow respectively from the definition, \(B\ge u\), and
\(\lambda_8(y)\le72\log_2 y\). If \(u\le T\), then also
\(B/u<8/5+27/(5u)\). The alternative \(u>T\) cannot be discarded: the
retained rational control has \(T=66,u=129,B=201\).

This configuration is realized by one actual positive integer in L5142:
m=16408062403 has T=172 and a unique endpoint maximizing offset u=147,
with valuation sum B=231. Its full endpoint horizon exits at absolute
time 321. Thus excluding only the u>T case cannot repair G3.
The rational-cylinder lift and the finite inverse-graft families remain
useful scoped tests, but do not cover these integer counterexamples.
An independent endpoint estimate or an average over words still cannot
supply the distinct global cost bound or the open rank drop.

## Scope of existing obstructions

L5003 excludes only coefficient-one logarithmic ceilings with bounded
additive correction. L5004 rules out the specified center-only height
rebate; L5005 refutes the specified carried-center block lower envelope;
L5006 excludes a fixed linear price per lost annulus. L5111 and L5112
rule out their stated separated and unit-ray affine ranks. A nonlinear
joint rank depending on actual future addresses is outside those scopes.

The construction uses positivity for its lower bound, and actual integer
size for its horizon and finite-address count. Exact valuations preserve
compatibility on a single orbit. The odd \(3n-1\) and \(5n+1\) controls
fail the required rank comparisons or terminal-core premise, with exact
inequalities in the control page. A finite horizon on an internal cycle
does not solve its first-exit Poisson equation.
