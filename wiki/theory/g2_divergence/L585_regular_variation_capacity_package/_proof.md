---
name: theory/g2_divergence/L585_regular_variation_capacity_package/_proof
desc: |
  Proof of the regular-variation floor, fenced second-order sign, resolvent
  corollary, and finite-antichain feasibility theorem.
tags: []
sources:
  - https://doi.org/10.1017/CBO9780511721434
created: 2026-07-29T00:00:00Z
updated: 2026-10-07T21:36:06Z
---

# theory/g2_divergence/L585_regular_variation_capacity_package/_proof

***

## 1. Regular-variation floor

Write \(w(x)=x^{-\rho}L(x)\), with \(L\) positive and slowly varying, and
\(y_x=(2x-1)/3\) on \(x\equiv2\pmod3\).

Here \(L\) is a positive measurable slowly varying function on
\([X,\infty)\) (BGT
[[../library/bingham_goldie_teugels_regular_variation/theorem_1_2_1|(1.2.1)]]),
and \(w\) is the restriction of \(x^{-\rho}L(x)\) to the integers; both
theorems below apply to \(L\) itself and are evaluated at integer points.
A weight given only on the integers is read through such an extension,
which for a slowly varying sequence is BGT § 1.9 (not held).

If \(\rho<1\), choose \(\eta>0\) with \(\rho+\eta<1\).  Potter's lower
bound (BGT
[[../library/bingham_goldie_teugels_regular_variation/theorem_1_5_6|Theorem 1.5.6(i)]],
the \(y = X\) instance of Potter's two-sided bound (i)) gives
\(L(x)\ge Cx^{-\eta}\) eventually for some \(C>0\).  Hence
\(w(x)\ge Cx^{-(\rho+\eta)}\) eventually, and the series of \(w\) diverges.

If \(\rho\ge1\), then \(y_x/x\to2/3\).  The uniform convergence theorem for
slow variation (BGT
[[../library/bingham_goldie_teugels_regular_variation/theorem_1_2_1|Theorem 1.2.1]]),
applied on a compact neighborhood of \(\{2,2/3\}\), gives

\[
\frac{w(2x)+w(y_x)}{w(x)}
\longrightarrow F(\rho):=2^{-\rho}+(3/2)^\rho.
\]

Now

\[
F''(\rho)=(\log2)^2\,2^{-\rho}
+(\log(3/2))^2(3/2)^\rho>0,
\]

\(F(0)=F(1)=2\), and
\(F'(1)=\frac12\log(27/16)>0\).  Strict convexity therefore gives
\(F(\rho)>2\) for \(\rho>1\), while \(F(1)=2\).  No \(\rho\ge1\) admits a
fixed eventual deficit below \(2\).  Together with the nonsummability for
\(\rho<1\), this proves 2a.

## 2. The fenced second-order sign

Let \(\delta(x)=-xL'(x)/L(x)>0\), with \(\delta(x)\to0\) and
\(\delta(cx)/\delta(x)\to1\) uniformly for \(c\in[2/3,2]\).  For each fixed
\(c\) in that interval,

\[
\log\frac{L(cx)}{L(x)}
=-\int_1^c\frac{\delta(tx)}t\,dt
=-\delta(x)\log c+o(\delta(x)),
\]

uniformly on the interval.  The fixed-\(2/3\) proxy for the gated ratio is
therefore

\[
2+\delta(x)\left(\frac32\log\frac32-\frac12\log2\right)
+o(\delta(x)).
\]

The coefficient is positive.  The unsigned \(O(1/x)\) in a direct expansion
need not be compared with \(\delta(x)\): since \(\delta>0\), \(L\) is
decreasing, and \(y_x<2x/3\).  Thus the exact odd-preimage term is strictly
larger than the fixed-\(2/3\) proxy, which is already \(>2\) eventually.

The local-ratio hypothesis cannot be replaced by normalized slow variation
alone.  For

\[
\delta(x)=\frac a{\log x}
\left(1+\frac12\cos(4\log x+\phi)\right),
\]

integration gives a smooth normalized slowly varying
\(L(x)\sim C(\log x)^{-a}\); for \(a>1\), \(x^{-1}L(x)\) is summable.
The first-order coefficient is a nonconstant periodic function of the
logarithmic phase, and the exact coefficient certificate in the evidence
has amplitude larger than its mean.  It therefore takes both signs; nearest
integers in the gate \(2\bmod3\) preserve the phase limit and yield infinite
subsequences on both sides of \(2\).  This proves 2b with its stated fence.

## 3. Resolvent corollary

Let \(P\) push nonnegative mass along the shortcut map.  Every domain point
has exactly one image, so Tonelli gives
\(\lVert P\nu\rVert_1=\lVert\nu\rVert_1\) for
\(\nu\in\ell^1_+\).  For \(1<\lambda<2\) and positive summable \(\mu\), the
positive series

\[
w=\sum_{k\ge0}\lambda^{-k}P^k\mu
\]

converges in \(\ell^1\), and

\[
\lVert w\rVert_1
=\lVert\mu\rVert_1\sum_{k\ge0}\lambda^{-k}
=\lVert\mu\rVert_1\frac{\lambda}{\lambda-1}.
\]

Termwise pushforward is legal by positivity and \(\ell^1\)-convergence:

\[
Pw
=\lambda\sum_{j\ge1}\lambda^{-j}P^j\mu
=\lambda(w-\mu)\le\lambda w.
\]

At a gated point, \((Pw)(x)=w(2x)+w((2x-1)/3)\), so the branch ratio is at
most \(\lambda=2-(2-\lambda)\).  Clause 2a excludes regular variation.
A regularly varying weight of positive index is not summable, since Theorem
1.5.6(i) bounds it below by a positive power of x.  This proves 2c.

## 4. Finite-antichain feasibility

Let \(\gamma=2^\theta\), let \(\mathcal P\) be an ancestor-closed family in
a binary rooted tree, and suppose a nonnegative content satisfies

\[
\sum_{v\in\operatorname{Ch}(u)}c(v)\le\lambda c(u),
\qquad
c(u)\ge c(r)(\lambda/\gamma)^{|u|}
\quad(u\in\mathcal P).
\]

Normalize

\[
g(u)=\frac{c(u)}{c(r)(\lambda/\gamma)^{|u|}},
\qquad m(u)=\gamma^{-|u|}g(u).
\]

Then \(g\ge1\) on \(\mathcal P\) and \(m\) is a tree supermeasure.  Pushing
any finite antichain to the root gives

\[
\sum_{u\in A}\gamma^{-|u|}\le m(r)=1.
\]

This necessity argument does not use ancestor-closure.

Conversely, assume every finite antichain has mass at most \(1\).  For a node
\(u\in\mathcal P\), define

\[
S(u)=\sup_A\sum_{v\in A}\gamma^{-(|v|-|u|)},
\]

where \(A\) ranges over finite antichains of \(\mathcal P\) below \(u\).
Ancestor-closure and finite branching give

\[
S(u)=\max\left(1,\gamma^{-1}
\sum_{v\in\operatorname{Ch}(u)}S(v)\right).
\]

The hypothesis gives \(S(r)=1\).  For any \(\lambda>0\), put

\[
c_\lambda(u)=(\lambda/\gamma)^{|u|}S(u)
\]

on \(\mathcal P\), and zero off it.  Since \(S\ge1\), the floor holds; the
recursion gives sub-duplication.  Thus existence for one \(\lambda\), for
every \(\lambda\), and the antichain inequality are equivalent.

Level slices are antichains, proving conservation of difficulty.  The three
finite strictness and separation claims are exact finite calculations
reproduced by `evidence/main.py`; they are not used to prove the universal
equivalence.  This proves 2d.
