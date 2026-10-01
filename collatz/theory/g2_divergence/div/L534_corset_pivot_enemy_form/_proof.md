---
name: theory/g2_divergence/div/L534_corset_pivot_enemy_form/_proof
desc: |
  Proof of L534: nonnegative channel partition with the hover channel
  discharged by the dwell cap, arbitrary fixed-slope enemy form,
  log-weighted consequence, logarithmic closing cap, and the
  capacity-honesty calculation.
tags: []
sources: []
created: 2026-07-26T00:00:00Z
updated: 2026-07-26T08:12:12Z
---

# theory/g2_divergence/div/L534_corset_pivot_enemy_form/_proof

[[theory/g2_divergence/div/L534_corset_pivot_enemy_form/_index|..]]

***

All series have nonnegative terms, and every partition below is disjoint.

## 1. The enemy form

Fix \(a\in(0,2/3)\).  Partition the run mass in blocks \(j\ge2\) into
\[
 M=M_{\rm short}(a)+M_{\rm mid}(a)+M_{\rm hov}.
\]
By hypothesis \(M=\infty\).  The hover channel is closed unconditionally on
pairwise-distinct-values orbits:
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](a) caps every run's
dwell at \(2L^*(j)-1\), and L343(b)'s per-block ledger
\(\sum_{\text{hover runs in }B_j}\operatorname{dwell}\le L^*(j)^2\) gives
\[
 M_{\rm hov}\le\sum_{j\ge2}L^*(j)^2\,2^{-j}=\frac{787}{98}<9 .
\]
Clause (a) of
[[theory/g2_divergence/div/L533_corset_pivot_partial_floor/_index|L533]] gives
\(M_{\rm mid}(a)\le C(a)<\infty\).  Hence
\[
 M_{\rm short}(a)=\infty.                                             \tag{1}
\]
This is the exact arbitrary-fixed-slope assertion: the *actual* mass below
\(L_0(j)\) diverges.

Every short \(j\)-run has integer dwell at most \(L_0(j)-1\).  If
\(L_0(j)>2\), this is at most \(\lceil aj\rceil-1\le aj\); if
\(L_0(j)=2\), it is at most \(1\).  In both cases it is at most \(aj+2\).
There are \(R_j\) runs in total, so
\[
 M_{\rm short}(a)\le
 \sum_{j\ge2}(aj+2)R_j2^{-j}.                                        \tag{2}
\]
Equations (1)-(2) prove clause (a), for every fixed \(a\) separately.

## 2. The slope-independent log-weighted consequence

Removing the finite hover channel from infinite total mass leaves infinite
non-hover mass.  A non-hover \(j\)-run has
\[
\operatorname{dwell}<L^*(j),\qquad
L^*(j)-1=\left\lceil\frac{2(j+1)}3\right\rceil\le j\quad(j\ge2).       \tag{3}
\]
Thus
\[
\infty=M_{\rm nonhov}
\le\sum_{j\ge2}(L^*(j)-1)R_j2^{-j}
\le\sum_{j\ge2}jR_j2^{-j},                                           \tag{4}
\]
which proves clause (b).  Formula (3) records the exact cap whose leading
coefficient is \(2/3\); the last inequality handles its bounded rounding term
without an asymptotic inference.  Through the run-mass identity
[[theory/g2_divergence/div/L330_entry_crossing_run_ledger/_index|L330]](a), clause
(b) is the contrapositive of
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](c)'s single-residual
reduction; the partition above re-derives it and adds nothing beyond it.

## 3. Closing cap

Assume that for some \(\varepsilon>0\), constants \(K,J\), and all \(j\ge J\),
\[
R_j\le K\frac{2^j}{j^2(\log j)^{1+\varepsilon}}.
\]
Then
\[
jR_j2^{-j}\le
\frac{K}{j(\log j)^{1+\varepsilon}}.
\]
The series on the right converges by the integral test.  Equivalently, using
base-2 logarithms and grouping \(2^k\le j<2^{k+1}\),
\[
\sum_{2^k\le j<2^{k+1}}\frac1{j(\log_2j)^{1+\varepsilon}}
\le\frac1{k^{1+\varepsilon}},
\]
and the last series converges.  Changing the logarithm base changes only a
constant.  Therefore \(\sum jR_j2^{-j}<\infty\), and
[[theory/g2_divergence/div/L343_dwell_cap_theorem/_index|L343]](c) yields the
reciprocal-sum floor.

## 4. Capacity honesty

L330(b) gives the lifetime count ceiling
\[
U_j\le\frac{2^{j-1}}3+4
\]
for entries into \(B_j\) from below.  Dividing by \(2^j\), and inserting the
fixed slope \(a=1/3\) into the entry envelope, gives
\[
\begin{aligned}
\left(\frac j3+2\right)\left(\frac16+\frac4{2^j}\right)
&=\frac j{18}+\frac13+
  \left(\frac{4j}{3}+8\right)2^{-j}\\
&\ge\frac j{18}.                                                       \tag{5}
\end{aligned}
\]
The sum of this *upper majorant* diverges.  Therefore the ceiling cannot prove
that the up-entry contribution is summable.  This direction is deliberately
one-sided: (5) does not construct an orbit attaining the ceiling.  It is the
claimed capacity-honesty obstruction, not a capacity-realization theorem.

## 5. Sign-site and scope

The only non-elementary inputs here are L533's finiteness of
\(M_{\rm mid}(a)\) and L343's closure of \(M_{\rm hov}\).  L533's contraction
consumes the \(+1\) through L329's affine no-\(11\)/no-\(222\) exclusions and
\(E_{\min}\).  Removing that sign-site invalidates (1).  Finally, because
\(a\) was fixed before applying L533, nothing above supplies a uniform
\(a\downarrow0\) limit or says that all large dwells are \(o(j)\).
