---
name: research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/transport
title: "Exact transport across a changed valuation"
desc: "First-mismatch and signed-carry identities, counterexamples to simple height and record budgets, and the remaining two-horizon transport input."
tags: []
sources: []
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T13:16:09Z
---

# Exact transport across a changed valuation

This is an author-recorded partial route toward source-height induction.
The identities below are proved; the uniform record-discrepancy supplier
is open. Every comparison uses two actual integer orbits with their own
complete horizons.

## The first mismatch

Write \(x=y+2^k\), where \(x\) is in annulus \(k\) and \(y>0\) is odd.
Suppose their first \(\ell\) letters agree, with cumulative valuation
\(A\), and let \(X,Y\) be their states there. Their affine carries cancel,
giving \(X-Y=3^\ell2^{k-A}\). At the first unequal next valuations
\(a,b\), put \(u=|a-b|\). Taking the valuation of the difference of the
two numerators gives \(\min(a,b)=k-A\), and

\[
\begin{cases}
X'=2^uY'+3^{\ell+1},&a<b,\\
2^uX'=Y'+3^{\ell+1},&a>b.
\end{cases}                                                       \tag{1}
\]

These identities hold for \(dn+b_0\) with \(d\) in place of 3: the
additive constant cancels. They alone cannot distinguish the control maps.

An unconditional decrease of ordinary source height at this mismatch is
false. For \(x=2^{k+1}-1,y=2^k-1\), the common prefix is \(k-1\) ones,
and the higher successor at the first mismatch is \(2\cdot3^k-1\).
Its ratio to \(x\) is unbounded. This does not assert failure of P16:
an earlier rank certificate can still exist.

## The exact rank discrepancy

For a common-prefix time \(t\) allowed by both sources, set

\[
\Delta_t=(\mu_t(x)-\mu_0(x))-(\mu_t(y)-\mu_0(y)),\qquad
F_t(z)=R(S^tz)/R(z).
\]

The two record maxima use each source's own complete actual windows.
Dividing their affine rank formulas yields

\[
\frac{F_t(x)}{F_t(y)}=
\left(\frac{3^t+C_t/x}{3^t+C_t/y}\right)^{10}2^{\Delta_t}.           \tag{2}
\]

Because \(C_t>0\), the real factor is less than 1. If the entire right
side is at most 1, a lower-source rank drop transfers. This is only
sufficient; the lower comparison's strict slack can absorb a ratio above 1.

Two simpler proposed bounds fail:

| Proposed bound | Actual integer counterexample |
| --- | --- |
| \(\Delta_t\le0\) | \(x=6649279,y=2454975,t=1\): \(\Delta_t=6\), and only the lower source drops. |
| \(\Delta_t\le9u\) | \(x=8400511,y=11903,t=4\): \(a=3,b=5,u=2\), while \(\Delta_t=23>18\); only the lower source drops. |

The first pair shares 18 letters with valuation 21. Its higher source
first drops at time 2. A certificate of the leading-bit deletion therefore
does not transfer merely because a long prefix agrees. Likewise the lower
source 674943 has a coarse c=16 certificate while 1723519 has none.

## Retaining the signed unit carry

After the words separate, let \(A_s,B_s\) be their valuation sums and
\(C_s,D_s\) their literal carries. Set

\[
E_s=2^{A_s}X_s-2^{B_s}Y_s=3^s(x-y)+C_s-D_s.
\]

Subtracting the two affine updates gives

\[
E_{s+1}=3E_s+2^{A_s}-2^{B_s}.                           \tag{3}
\]

Normalize by the smaller power of 2:
\(p=A_s-\min(A_s,B_s)\), \(q=B_s-\min(A_s,B_s)\),
\(e=E_s/2^{\min(A_s,B_s)}\). For next letters \(a,b\), put
\(h=\min(p+a,q+b)\). Then

\[
p'=p+a-h,\quad q'=q+b-h,\quad
e'=\frac{3e+2^p-2^q}{2^h},\qquad 2^pX_s-2^qY_s=e.      \tag{4}
\]

All quantities are exact integers. In native arithmetic the numerator
is \(de+b_0(2^p-2^q)\), retaining the sign and absolute additive unit.
The simplification \(e\ge0\) is false: for \(x=27,y=11\), at \(s=7\)
one has \(X=121,Y=1,A=9,B=16,p=0,q=7,e=-7\).

## Failure point and repair to test

The missing input is a bound on \(\Delta_t\) through both sets of
supporting horizons that is strong enough to certify at least one allowed
comparison. Equations (3)–(4) make transport exact; they supply no such
bound by themselves. The two counterexamples forbid the displayed simple
budgets, not all bounds depending on the signed carry and full supports.

A concrete next construction is to refine pairs of source cells only at
record births and horizon exits, retaining (4), both residue classes and
one common source parameter. The first test is the pair
\((8400511,11903)\): its refinement must retain the actual discrepancy 23
and locate the support producing it, while preserving every native cycle
failure. The already checked signed-carry transition is the algebraic
input; a finite inductive family for these paired cells is not yet built.
This remains in the original-source frame and needs no external theorem.

The retained evidence checks twelve literal source pairs, the mismatch
family at eight values of \(k\), four native cycle controls, and 720
signed-carry steps. These first tests do not establish a uniform transport.
The same formulas are valid in native arithmetic, so a prospective
exclusion must explicitly use the positive literal carry and the
three-times drift, not just an exact identity shared by all maps.


## Scope of the coordinate reduction

The complete state \((p_s,q_s,e_s)\), together with the lower word,
reconstructs the upper word. Indeed
\[
h_s=q_s+b_s-q_{s+1},\qquad
a_s=p_{s+1}-p_s+h_s.
\]
This does not show that the signed scalar \(e_s\) alone reconstructs
the missing exponents. Nor does an invertible change of coordinates
prove useful estimates in those coordinates impossible.

The uniform bound on the whole \(\Delta_t\) remains open.
The
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/deep|shared-prefix obstruction]]
only constrains arguments still valid on free rational completions.
Unequal-time relations or additional integer invariants are not
covered by it. The
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|critical inverse construction]]
uses an actual supporting integer and its profile, with finite incoming
source bounds; it does not claim to settle this paired discrepancy.
