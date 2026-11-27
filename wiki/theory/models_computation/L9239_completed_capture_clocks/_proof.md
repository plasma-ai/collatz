---
name: theory/models_computation/L9239_completed_capture_clocks/_proof
title: "Proof of the completed-clock criteria"
desc: "Zero padding gives exact necessary and sufficient count identities."
tags: []
sources: []
created: 2026-10-28T07:05:32Z
updated: 2026-10-28T07:05:32Z
---

# Proof of the completed-clock criteria

***

## Initial minus-one heads

Write \(n=2^k w-1\) with \(w\) odd. A companion coincidence from
[[theory/models_computation/L9238_zero_head_companions/_index|L9238]] supplies paths from \(n\) and
\(m=2^{k-e}w-1\) to a common endpoint with equal total ternary counts
and binary counts differing by \(e\). Appending their common continuation
to zero proves \(J(n)-J(m)=e\).

Conversely pad the two completed paths at zero until their total ternary
counts agree. The identity in (i) then makes their binary counts differ
by \(e\). Remove the initial odd runs of lengths \(k,k-e\): the
remaining paths have equal binary counts and ternary-count difference
\(e\). Their starting values plus one have ratio \(3^e\), so their
affine linear terms agree. Their common endpoint zero forces equality
of their numerators \(C\). Further zero padding makes both prefixes
nonempty when needed. L9238 supplies the zero head.

For 3 the completed counts are \((4,9)\), so \(J(3)=1\). The only
candidates are \(m=1,e=1\) and \(m=0,e=2\), with \(J(1)=1\) and
\(J(0)=0\). Neither required identity holds.

## Fixed minus-three heads

For a completed path \(F_z(z)=0\), its affine extension satisfies

\[
F_z(-3)=-(z+3)\frac{3^{a_z}}{2^{b_z}}.
\]

If two actual paths meet and have equal \(-3\) shadows, append their
common completed continuation. Equality of the resulting nonzero rational
magnitudes forces the same part \(q\) coprime to 6 in \(n+3,m+3\).
The exponents after zero padding \(t,u\ge0\) must obey

\[
A-b_n-2t=i-b_m-2u,\qquad
B+a_n+t=j+a_m+u.
\]

Eliminating \(t-u\) gives exactly (ii). Conversely that identity makes
the two equations compatible with an integer \(t-u\), and adding a
common sufficiently large integer makes both paddings nonnegative. The
two completed paths now agree at their actual endpoint zero and at their
\(-3\) shadows. Reversing the donor path gives a head guarded both on
the actual integer path and on its dyadic shadow path. This proves both
directions without a bound on the head length.

For 13, the completed counts are \((40,68)\), and
\(J(13)-v_2(16)=-16\). All smaller nonnegative candidates have
\(m+3=2^i3^j<16\):

| \(m\) | \((i,j)\) | \((a_m,b_m)\) | \(J(m)-i-2j\) |
| --- | --- | --- | --- |
| 0 | (0,1) | (0,0) | -2 |
| 1 | (2,0) | (1,3) | -1 |
| 3 | (1,1) | (4,9) | -2 |
| 5 | (3,0) | (3,8) | -1 |
| 6 | (0,2) | (1,5) | -1 |
| 9 | (2,1) | (5,12) | -2 |

None matches. Its initial \(-1\) donor is 6, for which
\(J(13)-J(6)=-15\ne1\). These failures do not refute unrestricted
capture: both integers complete to zero.

## Completed companion clocks

An excess-\(e\) coincidence has equal binary counts and a companion
ternary count larger by \(e\). Appending the common completed
continuation proves \(J(x)-J(x_e)=2e\). Conversely this even difference
allows zero padding until the completed binary counts agree. The ternary
counts then differ by \(e\); the starting relation
\(x+1=3^e(x_e+1)\) and common zero endpoint give equal \(C\).
L9238 completes (iii).

For example, \(x=4\) has \(J(4)=1\). For
\(e=1,2,3,4,6,7,9,10\), the rational companions \(5/3^e-1\) all
complete, with counts respectively
\((1,3),(2,3),(3,5),(4,5),(6,11),(7,15),(10,19),(11,19)\).
None satisfies (iii). Thus even a bounded, eventually contracting positive
trajectory need not have a coincidence in these eight excesses.
