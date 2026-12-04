---
name: theory/spine_potential/L10505_ge_tail_inverse_bound/_refutation
title: "A proposed geometric inverse bound for binary Hankel blocks: refutation"
desc: "An exact seven-square binary Hankel witness refutes the relaxed 3/2 inverse estimate proposed to force degree twice the fit length."
tags: []
sources: []
created: 2026-10-28T20:06:14Z
updated: 2026-10-28T20:06:14Z
---

# A proposed geometric inverse bound for binary Hankel blocks: refutation

***

**Standing.** Complete author-recorded argument; no independent review.

Take $s=7$ and $w=1010110010100$. The leading matrix has determinant
1. For $t=3$, direct multiplication gives

$$B^{-1}b^{(3)}
=(-311/27,-58/9,-34/9,5/3,43/9,284/27,368/27),$$

$$b^{(3)}=(0,0,0,8/27,4/9,2/3,1).$$

The sum of the positive entries is

$$\frac{826}{27}>\frac{6561}{256}=(3/2)^8.$$

This exactly refutes the displayed bound. All arithmetic is replayed
by the shared evidence.

The intended use was to normalize $f_{s-1}=1$ in
[[theory/spine_potential/L10504_ge_normal_tail_cone/_index|the geometric separator argument]].
The closure of the constraints on the first $s$ values,
$0\le f_j\le\beta^{-1}f_{j+1}$, has these $b^{(t)}$ as vertices.
The maximum positive-coordinate sum of $B^{-1}f$ occurs at one of
them, and bounds any subsequent binary scalar product.
But this relaxes the constraints on all intermediate windows after
the first $s$ values. The counterexample refutes that relaxation's
proposed numerical bound; it does not construct a separator through
degree $2s$ and does not refute the actual degree-$2s$ cone supplier.
