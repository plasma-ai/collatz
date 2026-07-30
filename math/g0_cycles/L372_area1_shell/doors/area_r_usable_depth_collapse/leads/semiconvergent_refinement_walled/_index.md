---
name: g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/leads/semiconvergent_refinement_walled
title: "Walled: consecutive semiconvergent refinement shrinks no demand"
desc: |
  Walled lead (tier 0). The precisely defined consecutive-refinement
  variant -- insert intermediate-fraction depths inside a {1,2}-run
  with the same activation law N(P,P') = P' - 3P - 21 -- adds no
  W1-active depth (both refined budgets are negative symbolically,
  from P_- < P alone), and the sign-uniform outer extension to
  semiconvergent cells is FALSE: the (11,7) cell is Delta-negative
  (2^11 - 3^7 = -139) and carries the realized 3n-1 seven-cycle of 17
  (rho = 2363 = 17*139). Walling brick: prose judgment plus the exact
  twin witness (the transportability doctrine), not a theorem
  citation. Reopening condition: a semiconvergent program that is
  Delta>0-scoped or exception-classifying (the filed semiconvergent
  shell route), never a DE(b) demand shrink. Evidence: the door's
  evidence/depth_free/demand_set_output.json, key
  semiconvergent_variant_verdict.
tags: []
sources: []
status: dead
created: 2026-07-30T21:20:00Z
updated: 2026-07-30T21:15:53Z
---

# Walled: consecutive semiconvergent refinement shrinks no demand

[[g0_cycles/L372_area1_shell/doors/area_r_usable_depth_collapse/leads/_index|..]]

***

**Ladder label:** candidate proof awaiting adversarial audit.

**Verdict:** the precisely defined consecutive-refinement variant does not
shrink the corrected demand set.  Refining the inner depth ladder adds no
W1-active depth on a \(\{1,2\}\)-run; extending the outer exclusion
sign-uniformly to semiconvergent cells is false at the real \(3n-1\)
17-cycle.  A surviving semiconvergent program must instead be
\(\Delta>0\)-scoped or exception-classifying, which is the already filed
semiconvergent shell route rather than a new DE(b) demand shrink.

## The priced variant

Replace each convergent interval by its ordered intermediate fractions and
apply the same consecutive-pair activation architecture: for consecutive
refined numerators \(P<P'\), the W1 budget is

\[
N(P,P')=P'-3P-21.
\]

This is the most literal version of “insert semiconvergent depths inside the
low run.”  It is deliberately precise: no conclusion is claimed about a
different semiconvergent identity with a newly invented activation law.

## Inner-depth obstruction

Suppose a low digit is \(1\).  There is no nontrivial intermediate fraction,
and the next numerator is
\[
P'=P+P_-<2P,
\]
so \(N(P,P')<0\).

Suppose the low digit is \(2\).  The sole intermediate numerator is
\[
S=P+P_-,
\qquad
P'=2P+P_-=S+P.
\]
Both refined steps fail W1:
\[
\begin{aligned}
S-3P-21&=P_--2P-21<0,\\
P'-3S-21&=-P-2P_--21<0.
\end{aligned}
\]

Both negative budgets follow from \(P_-<P\) alone — the symbolic form,
verified numerically at every \(r\le117\) (2.10 chain, RESOLVE [V7f]).
Thus a refined ladder creates no active depth anywhere inside a
\(\{1,2\}\)-run.  On the beta all-\(2\) tail it leaves only finitely many
prefix activations, and all their (W) intervals still expire.  The
beta-exclusion certificate therefore remains intact.

This also corrects the motivating density statement: regular
semiconvergents between successive convergents are counted by
\(a_{n+1}-1\).  The ladder is sparsest, not densest, at digit \(1\), the
sharp heavy-run adversary.

## Mandatory twin control

The first relevant nonconvergent standard cell is itself a real obstruction.
From

\[
\frac{p_3}{q_3}=\frac85,\qquad
\frac{p_2}{q_2}=\frac32,
\]
the intermediate fraction at \(a_4=2\) is
\[
\frac{p_3+p_2}{q_3+q_2}=\frac{11}{7}.
\]

Its semiconvergent standard word is
\[
s_3s_2=(2,1,2,1,2,2,1).
\]
The \(3n-1\) word
\[
w=(1,1,1,2,1,1,4)
\]
has total height \(11\), seven odd steps, and
\[
D=2^{11}-3^7=-139,\qquad
\rho(w)=2363=17\cdot139.
\]
It realizes the exact odd cycle
\[
17\to25\to37\to55\to41\to61\to91\to17
\]
under \((3x-1)/2^{v_2(3x-1)}\).

The cyclic metric-area check is also explicit.  Rotating the standard word
once and \(w\) twice gives

\[
\begin{aligned}
s&=(1,2,1,2,2,1,2),\\
w'&=(1,2,1,1,4,1,1),
\end{aligned}
\]
whose six prefix-height differences are
\[
(0,0,0,-1,1,1).
\]
Thus it is exactly a three-distinct-unit-seam configuration in that
fixed-cut semiconvergent necklace.  Any sign-uniform claim
\(D\nmid\rho\) on this extended three-unit shell is false.

`demand_set_check.py` reconstructs the semiconvergent, all 49 cyclic cut
pairs (minimum metric area 3), \(\rho\), \(D\), and the entire twin orbit.
The `twin_ignore` planted control must exit nonzero.

## Scope of the wall

This verdict does **not** wall every conceivable use of intermediate
fractions.  It walls the demand-shrinking variant posed here:

- inner consecutive refinement cannot renew W1 on the low run;
- outer sign-uniform extension is killed by the twin; and
- a \(\Delta>0\)-only or explicit-exception theorem is not a DE(b)
  demand shrink and already belongs to the live semiconvergent shell route.

The \(+1\) sign-site remains downstream in the Böhm--Sontacchi equation.
The bare divisibility target \(D_j\nmid\rho\) is formally unchanged when
\(\rho\) is negated; what changes with the sign is whether the quotient is a
positive orbit.  At this cell the \(-1\) equation is
\((-139)\cdot17=-2363\), so the same divisibility target is false while a
positive twin orbit is realized.  A transported exclusion must therefore
identify its \(+1\)-specific input rather than assert a sign-uniform shell
statement.
