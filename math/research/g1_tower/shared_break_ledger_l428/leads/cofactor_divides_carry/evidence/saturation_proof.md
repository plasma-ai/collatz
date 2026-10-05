---
name: research/g1_tower/shared_break_ledger_l428/leads/cofactor_divides_carry/evidence/saturation_proof
title: Exact local saturation family (tier-0 lead audit)
desc: |
  Euclidean proof that the family (d,g,d') = (1,2,2),
  m = 3(5+32t), m' = 3(1+6t) attains gcd(m, m') = 2^g - 1 = 3 for
  every t: the cofactor law is exactly saturated at every height.
tags: []
sources: []
created: 2026-07-29T20:30:01Z
updated: 2026-07-29T20:30:01Z
---

# Exact local saturation family (tier-0 lead audit)

***

For every integer \(t\ge0\), put
\[
a=5+32t,\qquad b=1+6t,\qquad
(d,g,d')=(1,2,2),\qquad (m,m')=(3a,3b).
\]
The first anchor is
\[
x=2m-1=29+192t.
\]
Its even exit and next odd anchor are
\[
3m-1=9a-1=4(11+72t),\qquad x'=11+72t.
\]
The factor in parentheses is odd, so \(g=2\).  Moreover
\[
x'+1=12+72t=4\cdot3b,
\]
and \(b\) is odd, so \(d'=2\) and the next mantissa is \(m'=3b\).
Consequently the exact hop law is
\[
m'2^{d'+g}=3b\cdot16
=48+288t
=9a+3
=3^dm+(2^g-1).
\]

The carry is \(2^g-1=3\), and it is exactly the full common endpoint
factor.  Indeed,
\[
a-5b=2t,\qquad \gcd(b,t)=\gcd(1+6t,t)=1,
\]
while \(b\) is odd.  Hence \(\gcd(a,b)=\gcd(b,2t)=1\), and therefore
\[
\gcd(m,m')=3=2^g-1.
\]

Thus the local cofactor-divides-carry law has no height-driven strict
separation: it is saturated for an unbounded exact family.  This does
**not** by itself falsify the financed-window/H1 idea, because pd status is
a suffix condition depending on the future orbit.  `saturation_family.py`
separately checks pd status only on its explicitly bounded convergent
sample; no infinitude claim is inferred from that scan.
