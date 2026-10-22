---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_jumps
desc: |
  Consecutive pd runs force a bounded score drop and a contracting odd
  core across their gap. H1 supplies cofinal moving-anchor panels with
  this property. Within-run multiplication by three defeats the tested
  scalar amortization, even after granting a binary factor per pd row.
tags: []
sources: []
created: 2026-10-21T11:44:46Z
updated: 2026-10-21T11:44:46Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_jumps

***

This author-recorded argument by Plasma AI constructs an adaptive selection
for the [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/_index|positive-natural H1 norm problem]].
The new input is a real contraction between two actual odd cores. Its
transfer to the required integer norm is not proved. The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pointed_panels|pointed-panel calculation]]
keeps the same determinant and decides two proposed uses of that contraction.

## A canonical gap between pd runs

Write \(x_t=T^t(n)\), \(d_t=v_2(x_t+1)\), and \(s_t=3d_t-2t\),
on one positive natural shortcut orbit. The author-tier-0
[[theory/g1_tower/L825_pd_return_local_charge_obstruction/_proof|natural future-score bound]]
implies that every future maximum of \(s_t\) is attained and that there
are unbounded pd times. Within an odd run, pd points form an initial
segment, as proved on the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks|consecutive-block page]].

Let \(t\) be the last pd point in one odd run, and let \(s>t+1\)
be the next pd point. The state \(x_t\) is odd. Set

\[
A=d_t,\qquad E=d_s,\qquad G=s-t,\qquad L=G-A.
\]

The maximum over all times after \(t\) is \(s_s\). Indeed, an attained
maximum before \(s\) would itself be pd. Since \(t+1\) is not pd,

\[
s_t-5=s_{t+1}<s_s\leq s_t.
\]

For an even state at any time \(k>t+1\), its score is
\(-2k<-2t-2\leq s_{t+1}\), since \(A\geq1\). Thus \(x_s\)
is odd. The point \(s\) starts another odd run: any earlier point in
that run would also be pd. There are \(A\) odd steps from \(t\) to
its even exit, so \(L\geq1\). The actual bridge of length \(L\)
starts and ends with zero and can contain intervening runs with no pd point.

The integer score drop therefore satisfies

\[
\boxed{\quad
\delta=s_t-s_s\in\{0,1,2,3,4\},\qquad
3E=3A+2G-\delta=5A+2L-\delta.
\quad}
\tag{1}
\]

This uses consecutive pd points across different runs, not the
selected-return map's possibly later maximum.

Write \(x_t+1=2^A u\) and \(x_s+1=2^E v\), with positive odd
integers \(u,v\). Iterating \(T(x)+1\leq(3/2)(x+1)\) and using (1)
gives the exact rational inequality

\[
\boxed{\qquad
\left(\frac vu\right)^3\leq 2^\delta(27/32)^G.
\qquad}
\tag{2}
\]

No content factor has been divided out of a determinant in (2). It is
a real ratio of two ordinary integer cores. As \(A\to\infty\),
one has \(G\geq A+1\to\infty\), so \(v/u\to0\).

## The family really is forced by H1

H1 is the whole-tail statement that, for every \(V\), all sufficiently
late pd times have depth greater than \(V\). The
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/pd_blocks|pd-count argument]]
proves that H1 forces infinitely many runs of length \(E\) with more
than \(E/25\) initial pd points. Their lengths tend to infinity.

At each sufficiently late such run, take its first point \(s\) and
the preceding pd point \(t\). Both times go to infinity, and H1 gives
\(A=d_t\to\infty\). All sufficiently late pd times have odd states,
so (1)--(2) apply. Put

\[
q=\lceil E/25\rceil,\qquad B=E-q+1,\qquad h=B-A.
\tag{3}
\]

Equation (1), \(L\geq1\), and \(\delta\leq4\) give
\(A\leq(3E+2)/5\). Also \(B\geq(24E+1)/25\). Thus \(B>A\)
for \(E>1\). The state at \(t\), followed by the first \(q\) states
of the \(E\)-run in reverse order, is consequently a valid panel
with strictly increasing depths

\[
A,\ B,\ B+1,\ldots,E.
\tag{4}
\]

Every row is pd on the same actual orbit. The ranks \(q+1\), the
first depths \(A\), and the later depths tend to infinity. The first
anchor moves; no fixed-anchor estimate is used. The first block has
rank one, eliminating its reciprocal coefficients from the general
mixed-run formula. This supplies a concrete cofinal family and the
core contraction (2). It supplies no upper bound for its determinant.

## Trying to accumulate the contractions

Between the first and last pd points of a run, every odd step
multiplies the odd core by three. If that pd prefix has \(p\) points,
its last core is \(3^{p-1}u_{\mathrm{start}}\). Applying (2) across
the following gap therefore does not give a contraction of successive
run-start cores.

A changed scalar attempt grants one factor of two for each pd row
in the old block, as favorably as the panel's \(2^r\) normalization
could allow, and asks whether the resulting run-start core contracts.
The following actual finite natural families show that this accounting
still need not contract, through arbitrarily many consecutive gaps.
It is a test of that scalar accounting, not a formula for a determinant
containing all those rows.

Fix \(D\geq20\) and \(m\geq1\). Prescribe the finite word

\[
1^D0\,1^{D+1}0\,\cdots\,1^{D+m},
\tag{5}
\]

and use the author-tier-0
[[theory/g1_tower/L829_finite_pd_profile_completion/_index|finite-profile completion]]
to realize it by one positive natural seed, with three times its
one-count zeros appended. That result bounds the entire subsequent
future below the first appended zero. All pd assertions within (5)
are therefore decided by the finite scores, with no termination
assumption.

Let \(D_i=D+i\), let \(t_i\) be the start of run \(i\), and let
\(S_i=3D_i-2t_i\). For each \(i<m\),

\[
t_{i+1}-t_i=D_i+1,\qquad S_i-S_{i+1}=2D_i-1>0.
\]

All later run peaks are lower. The intervening even point is below
the next peak. Hence the pd prefix length, last pd depth, and gap
drop in run \(i<m\) are exactly

\[
p_i=\left\lfloor\frac{2D_i-1}{5}\right\rfloor+1,\qquad
A_i=D_i-p_i+1,\qquad
\delta_i=(2D_i-1)\bmod5.
\tag{6}
\]

The next pd point is \(t_{i+1}\), and its gap from the last pd
point is \(A_i+1\). Each jump satisfies (2). Its actual core ratio
is less than one: \(A_i\leq(3D_i+5)/5\) and \(3^3<2^5\) give
\((3^{A_i}+1)/2^{D_i+2}<1\), an upper bound for that ratio by
the exact transport below. In particular the last pd depths can
be made arbitrarily large through arbitrarily many contracting gaps.

For the run-start cores, literal transport instead gives

\[
3^{D_i}u_i+1=2^{D_i+2}u_{i+1},\qquad
\frac{u_{i+1}}{2^{p_i}u_i}
 >\frac{3^{D_i}}{2^{D_i+p_i+2}}>1.
\tag{7}
\]

To prove the final inequality for every \(D_i\geq20\), use
\(p_i\leq(2D_i+4)/5\), \(3^{100}>2^{154}\), and
\(3^5/2^7>1\). They give \(3^{5D_i}>2^{7D_i+14}\).
Thus, even after the optimistic binary rank allowance, the core
grows at every transition. Multiplying (7) retains that growth over
the whole finite chain.

The depth intervals of these runs overlap. A panel with distinct
depths cannot generally spend all \(p_i\) rows independently; granting
all of them in (7) makes the tested scalar saving more favorable.
This is not an unpaid construction of a larger panel. The family
has arbitrarily many certified jumps, but its seed depends on its
finite length. Neither an infinite natural realization of (5) nor
H1 for any completion is asserted.

**Post-mortem.** Bounded score loss supplies a useful moving-anchor
selection and real core descent. The first failed transfer ignores
the determinant's content; the pointed-panel page prices it and
finds saturation. Accumulating the gap contractions is a different
attempt, but it loses the factors \(3^{p_i-1}\) produced inside
the pd blocks. Even an optimistic factor \(2^{p_i}\) does not pay
them on (5). The failure concerns scalar core ratios and that
specified rank allowance. It does not rule out the signed inverse
coefficients cancelling those cores.

The surviving investigation is the literal signed coefficient
correlation on (4). The pointed-panel page gives a finite rank
recurrence with positive bridge weights and the actual later
reciprocal. That recurrence retains the boundary correction and
makes a more specific operation available than multiplying real
core contractions. A whole-H1 estimate for it remains open.

The [[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/literal_unit_norm/evidence/_index|exact evidence]]
checks natural completions, complete future-pd certificates, the
score phases and the core budget. The written arguments establish
the universal statements. All results here remain author-recorded.
