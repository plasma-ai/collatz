---
name: theory/g1_tower/L12292_formal_h1_native_allowance_counterexample/_proof
title: "Formal deep checkpoints and full rank do not give a uniform native price: proof"
desc: "Nonrational literal words with finite real mass and full native image rank can have arbitrarily small source-free coefficient allowances."
tags: []
sources: []
created: 2026-10-29T15:55:00Z
updated: 2026-10-29T15:55:00Z
---

# Formal deep checkpoints and full rank do not give a uniform native price: proof

***

This proves [[theory/g1_tower/L12292_formal_h1_native_allowance_counterexample/_index|L12292]] at author standing.

Fix \(V\ge1\), let \(d=10V\), \(k=n-1>4d\), and put
\(N=2k\). Choose an integer \(R\ge1\) and then \(D>N\) so large
that \(3D-2R>5V\). Use successive odd-run lengths
\[
d,\quad k-d,\quad D,D+1,D+2,\ldots
\]
and intervening even gaps \(1,R,1,1,\ldots\). Its literal series is
\[
F=z^d+A z^k+O(z^{k+D}),\qquad A=2(2^R-1).
\tag{1}
\]
The coefficients after the second burst have odd indices growing
quadratically and preceding even counts growing linearly. Consequently
\(\sum c_\ell(2/3)^\ell<\infty\) for each fixed \(R,D\).
The arbitrarily long strings of zero coefficients followed by nonzero
coefficients exclude rationality: an eventual fixed-order recurrence
would propagate any sufficiently long zero string forever.

To check the formal H1 condition, consider a point of remaining depth
\(h\) in a run with even exit \(e\). Its score is \(5h-2e\).
The following anchor, at gap \(g\) and depth \(d'\), has score
\(3d'-2g-2e\). It strictly beats every point with \(h\le V\)
when \(3d'-2g>5V\). The first two comparisons hold because
\[
3(k-d)-2>5V,\qquad 3D-2R>5V.
\]
All later comparisons hold with lower bounds \(3(D+j+1)-2\),
which tend to infinity. The same bound beats the intervening even
points. Scores tend to minus infinity since elapsed time grows
quadratically and depth linearly, so suffix maxima are attained.
Every pd depth exceeds \(V\), and these depths tend to infinity.

The Hankel matrix \(H_k=(c_{i+j+1})_{0\le i,j<k}\) is
anti-triangular with anti-diagonal \(A\). Therefore
\[
\det H_k=(-1)^{k(k-1)/2}A^k\ne0.
\]
Since \(k\ge2\operatorname{ord}F=2d\),
[[theory/g1_tower/L12285_native_contact_cofinal_image_rank/_index|the finite normal-order criterion]]
gives image rank five at this very \(n\).

For the profile, all pure terms \(z^{jd}\), \(1\le j\le4\),
are below \(n\). Terms involving \(A\) have valuation at least one.
The coefficient of \(z^{k+2d}\) in \(F^3\) is \(3A\), of
valuation exactly one, and \(n\le k+2d<N\). Hence
\[
\mu_n=\min_{j,\ell\ge n}
 \bigl(\max(N,\ell)+v_2([z^\ell]F^j)\bigr)=N+1.
\]
Future coefficients start after \(k+D>N+1\) and cannot lower this.
On the other hand \(S_{n-1}\ge A(2/3)^k\), so the coefficient allowance
\(T_n=2^{\mu_n}/(3^kM_2(n))\) satisfies
\[
T_n\le \frac{2(27/4)^k}{A^4}\longrightarrow0
\quad\text{as }R\longrightarrow\infty\text{ with }n\text{ fixed}.
\]
For \(T_n<1\), no nonzero integer coefficient vector has norm below
\(T_n\), although every stated formal hypothesis holds.

The finite checks use \((V,n,R)=(1,42,42),(2,82,82),(4,162,162)\)
and \(D=2R+N+10V\). They verify the exact determinants, profile
minima and strict rational inequalities. The proof supplies the entire
infinite tail. No value at candidate 2 is asserted to be the actual
two-adic source value of any of these words.
