---
name: research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/calibrations
desc: "Exact finite scopes for value splitting, prefix realizers, determinant identities, retained-prefix lifts and filtered full-tail recovery."
tags: []
sources: []
created: 2026-10-28T04:10:04Z
updated: 2026-10-28T04:10:04Z
---

# research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/calibrations

***

The executable suites reconstruct all inputs from their seeds or stated
gap sequences. The all-order propositions are in L3890--L3894.
These finite observations are not asymptotic evidence about an actual
orbit's future.

## Full bank and scalar determinant tests

The geometry suite applies the complete index, value split and shear
calculation to the balanced formal word
[[theory/g1_tower/L3375_balanced_formal_h1/_index|of L3375]]
and to the distinct word \(d_j=2+\lfloor\log_2(j+1)\rfloor\),
with one even between odd runs. It compares a fixed formal bank with
the least admissible integer bank for each full finite prefix.
Every normal tested formal row has odd value factor \(s=1\);
this does not imply that actual-source \(s\) is always one.
L3890's actual witnesses disprove that extension.

In the balanced-three example at \(n=32\), the same selected nonroot
works at both compared banks, but \(v_2(G)\) is \(6\) versus
\(89\), against \(E=86\). Similar odd factors do not make their
precision tests indistinguishable.
At word lengths \(32,64,128,256,512\), the balanced-three
least-realizer bit lengths are \(32,59,128,256,512\); the
one-even-gap example gives \(30,64,128,255,508\).
Monotonicity and every parity residue are checked. These finite
values are not an all-order realizer-growth theorem.

For \(H_m^{(s)}=\det(f_{s+i+j})_{0\le i,j<m}\), the
Desnanot--Jacobi identity is
\[
 H_{n+1}^{(1)}H_{n-1}^{(3)}
 =H_n^{(1)}H_n^{(3)}-(H_n^{(2)})^2.
\]
The 116 instances at \(n=2,\ldots,30\), seeds \(27,6171\),
five's seed \(7\) and signed-three seed \(17\), pass exactly.
The scalar determinants do not determine the coefficient Gram
matrix, the bank or its value gcd. A root-norm telescoping estimate
does not follow from this identity alone.

## A separately priced old-prefix ray

In L3891's separated packet let \(n\ge2r\), \(z\ne0\),
\[
 A(q)=\sum_{k=1}^rA_kq^k,\quad
 H=B+\sum_{k=1}^rkA_kz^{n-k}\ne0,\quad x=2/a,
\]
and let \(R\) be a scalar. The unique contact lift of
\(2^nR(1,A_0+A(x))\) has
\[
 W=z^rA(x)-\sum_{k=1}^rA_kz^{r-k},\quad
 P_r=RW/H,\quad P_n=R+\frac{z^{n-r}P_r}{1-zx},
\]
\[
 T(x)=\sum_{k=1}^r A_k\sum_{l=1}^{k-1}z^{l-k}x^l,\quad
 P_0=\frac{P_nA(x)+P_rz^{n-r}T(x)}B,
\]
\[
 P_l=z^lP_0-\frac1B\left[
 P_n\sum_{k\le l}A_kz^{l-k}
 +P_r\sum_{k=2}^r\min(l,k-1)A_kz^{n+l-k-r}\right]
 \quad(1\le l\le r),
\]
and \(P_l=z^{l-r}P_r\) for \(r<l<n\).
These formulas assume \(1-zx\ne0\), as in the negative-\(z\)
orbit packets.
They follow by solving the contact recurrence (L3891, equation 2),
then imposing the two evaluations. Substitution checks every contact
coefficient and the full image, so normality gives uniqueness.

The finite test takes \(R=Ba^r\), retains prefixes of seeds \(9,27\)
at \((r,n)=(3,12),(8,16),(12,24),(16,32),(24,48)\),
and uses \(z=-2,-30\). Every remaining even denominator is cleared
and paid in the norm. At seed-\(27\) prefix \(r=24,n=48,z=-2\),
the normalized one-norm logarithm is about \(30.28\), exceeding
\(2n/5=19.2\). The optimized nonroot is much cheaper; this
particular old-prefix ray does not bound the complete minimum.

The separated derivative search ranges over \(1\le r\le7\),
gap tuples in \(\{0,1,2\}^r\) with last gap nonzero, and
the next even gap \(g=1,2,3\). It has 6558 cases and 27 zeros.
The infinite zero-derivative witness and sparse repair are proved
in L3891; that proof does not depend on exhaustion of this search.

The overlapping tests at \(r=3n/4\), \(n=16,24,32,48\),
retain every original coefficient through \(r\) and modify the
continuation. The exact full-metric mismatch test succeeds for
both seeds. For seed \(27\), the Schur ranks are \(6,12,15,24\)
and the normalized nonroot logarithms are approximately
\(-5.26,-6.60,-9.32,-16.05\). These are changed words, not
the actual futures of those seeds.

## Full-tail and filter checks

The actual-tail suite has 35 normal, nonzero-pivot cases:
nine at seed \(27\), ten at seed \(6171\), fourteen at five's
seed \(7\), and two at signed-three seed \(17\), among
\(4\le n\le32\). The matrix can retain full prefix rank:
seed \(27,n=17\) has \(r=13\) and rank \(13\).
The weighted inverse logarithms there and at \(n=18\) are
about \(32.2945\) and \(2.0006\); no rate follows.

The paired inverse tests retain 64 formal anchor transitions and
eight pivots. At \(n=28\), the fixed word's inverse-price logarithm
is about \(54.4150\), while its normalized nonroot logarithm is
\(-16.5156\) and an exact mismatch certificate holds.
The fixed-factor image change is tested on both kernel basis
vectors in all three charts. The alternating word's complete
nonroot check also succeeds at \(n=28,50,72\), even though
its deflated inverse has exponential growth.

L3894's four formal phase cuts have odd Hankel bit lengths
\(32,110,301,674\), boundary ranks \(9,10,11,12\), and
invertible base ranks \(9,29,73,169\).
The actual minimal-filter tests use seed \(27\) at
\(n=8,13,17,23,29\), seed \(6171\) at \(8,16,24\),
five's seed \(7\) at \(16,31,32\), and signed-three seed
\(17\) at \(4,7\).
For seed \(27\), the least balanced filter degrees are
\(3,6,8,11,13\), with weighted filter logarithms approximately
\(1.31,2.12,7.07,13.65,10.86\). Each smaller candidate degree
is tested for inconsistency. This establishes neither sublinear
degree nor a cofinal actual-source price law.

The useful consequence is the exact recovery interface with all
costs visible. The remaining joint estimate and zero-pivot issue
are stated in the
[[research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/sketch|whole proof sketch]].
