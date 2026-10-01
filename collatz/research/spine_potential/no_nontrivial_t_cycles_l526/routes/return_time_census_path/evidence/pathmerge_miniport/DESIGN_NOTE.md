---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/return_time_census_path/evidence/pathmerge_miniport/DESIGN_NOTE
title: P5 — exact classwise path-merging invariant
desc: |
  Tier-0 implementation note for the pathmerge mini-port: why
  Angeltveit's path-merging prune lifts exactly from a class
  representative to its whole low-bit class — the affine class form
  T^k(n_0 + 2^k a) = m + 3^f a with the asserted margin
  2*3^(f-1) <= 2^k keeps the merge residue and the below-start
  comparison uniform over the class — and how the independent direct
  engine's bitvector agreement serves as the implementation
  cross-check.
tags: []
sources: []
created: 2026-07-30T03:12:41Z
updated: 2026-07-30T03:12:41Z
---

# P5 — exact classwise path-merging invariant

***

Tier-0 implementation note.

The port follows Angeltveit's path-merging condition from
[arXiv:2602.10466v1](https://arxiv.org/html/2602.10466v1): if
\(m=T^k(n)\equiv2\pmod3\), then the current path joins the path from
\((2m-1)/3\), and it may be discarded when that predecessor is below
the starting value.

The shared-low-bit recursion represents the class
\[
n(a)=n_0+2^ka,\qquad
T^k(n(a))=m+3^fa.
\]
At every path-merge prune the program checks \(f>0\),
\(m\equiv2\pmod3\), and \(r_0=(2m-1)/3<n_0\).  It also asserts
\[
2\,3^{f-1}\leq2^k.
\]
Consequently every class lift has the same merge residue and
\[
\frac{2(m+3^fa)-1}{3}
 =r_0+2\,3^{f-1}a
 <n_0+2^ka=n(a).
\]
Thus the entire low-bit class, not merely its representative, is
eligible for the same exact prune.  This is what path merging adds to
the descent-only shared-prefix DP; it is not memoization of coincident
DP nodes.

The independent direct engine iterates each input and applies the same
individual path-joining predicate at every prefix.  Agreement of its
bitvector with the class recursion is the implementation cross-check.

