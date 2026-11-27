---
name: theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_postdip
title: "Unboxed safe prefixes and a sufficient post-dip observable"
desc: "The boxed author floor gives two unboxed conditional consumers with explicit thresholds; no selected later-hit upper bound follows."
created: 2026-10-27T18:55:49Z
updated: 2026-10-27T18:55:49Z
---

# Unboxed safe prefixes and a sufficient post-dip observable

These author-recorded supporting implications complement
[[theory/models_computation/moving_scale_hubs/L5299_first_entry_fibre_consumer/_index|L5299]].
They use exactly the plus boxed floor
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]],
with \(\theta=21/32\), \(c=2^{-46}\): for fertile odd \(b\) and
\(X\ge64b\), it constructs at least \(c(X/b)^\theta\) distinct
ordinary fertile odd predecessors, with all their paths to \(b\) at most
\(X\). This input retains author standing. It is not a uniform or boxed
version of the qualified published fixed-root exponent.

Let \(E(a)\) count distinct \(1\le n\le a\) eventually hitting
\(a\), with time zero included, and let \(M(n)=\sup_tT^t(n)\).
An unbounded positive integer orbit repeats no value and leaves each finite
set permanently. A crossing of \(A\) from below lands below \(2A\):
the shortcut step is at most \((3A-2)/2\). A fixed fertile earlier
point \(b\) retains all its predecessors at every such later crossing.
Thus, for sufficiently large \(A\), some \(a\in[A,2A)\) satisfies

\[
E(a)\ge c(A/b)^\theta.
\]

A cofinal upper bound \(\max_{A\le a<2A}E(a)\le CA^\rho\),
\(0\le\rho<\theta\), would therefore prove boundedness. It is open.

## Quantitative safe prefix at a supplied height

Normalize a source \(z\) to an odd point; if divisible by 3, take an
odd step and halve again. This reaches fertile odd \(b\le2z\) with
prefix height at most \((3z+1)/2\). If \(z\le A/256\) reaches
\(A\), the normalized point precedes its first crossing. At a height
where the proposed hub upper bound holds, the floor at \(X=A\) gives

\[
CA^\rho\ge c\left(\frac{A}{2z}\right)^\theta,
\qquad
z\ge\frac{(c/C)^{1/\theta}}2 A^{1-\rho/\theta}.
\tag{1}
\]

Set \(\delta=1-\rho/\theta\) and
\(\eta=\min\{1/512,(c/C)^{1/\theta}/4\}\). Then every ordinary
integer \(z\le\eta A^\delta\) has \(M(z)<A\). These constants
keep the prefix restriction and strict endpoint inequality explicit.
Cofinal supplied heights bound each fixed \(z\). They yield a
power-sized safe prefix at those heights, but a global polynomial maximum
also needs sufficiently well-spaced heights. No converse or impossibility
of a counting proof follows from (1).

## Restricting the observable to post-dip hits

For \(1<Y<a\), let \(h_a(n)\) be the first hit of \(a\), and
\(\sigma_Y(n)\) the first value below \(Y\), each possibly infinite.
The eventual hitters split disjointly into

- \(h_a<\sigma_Y<\infty\): pre-dip hits;
- \(h_a<\infty=\sigma_Y\): never-dipping hitters;
- \(\sigma_Y<h_a<\infty\): post-dip hits.

Equality of the finite times is impossible because \(Y<a\). Let
\(P_Y(a)\) count the last class. It counts each original source once,
with its complete later-hit flag; it is not the number of entry vertices.

Suppose \(1<Y(A)<A\) and \(Y(A)\to\infty\). On a hypothetical
unbounded orbit fix fertile odd \(b\). For sufficiently large \(A\),
\(b<Y(A)\) and \(A\ge128b\). Construct the predecessors of \(b\)
with ceiling \(X=A/2\), and take a later crossing \(a\in[A,2A)\).
Each constructed source lies below \(a\), reaches \(b<Y(A)\), and
cannot hit \(a\) before reaching \(b\), since its preceding path stays
at most \(A/2\). Hence

\[
P_{Y(A)}(a)\ge c_0(A/b)^\theta,\qquad c_0=2^{-46-\theta}.
\tag{2}
\]

It follows that the cofinal condition
\(\max_{A\le a<2A}P_{Y(A)}(a)=o(A^\theta)\) alone suffices for
boundedness. This is a replacement observable with its own lower count,
not an upper estimate for \(E\). The other two classes may be omitted
for this consumer, but not in a claimed bound on the entire \(E\).

For moving roots, the threshold changes. If a source
\(z<\min(Y/2,A/256)\) reaches \(a\ge A\), its fertile point
\(b\le2z<Y\) precedes that hit and (2) gives

\[
P_Y(a)\ge c_0\left(\frac{A}{2z}\right)^\theta.
\tag{3}
\]

A proposed upper power \(A^\rho\) excludes all such roots of order
\(Y=A^\epsilon\) only under \(\rho<\theta(1-\epsilon)\),
with the stated normalization margin. The weaker \(\rho<\theta\)
suffices for a fixed earlier root, not uniformly for the moving range.
Neither upper supplier is established here.

## Exact first tests and limitations

Complete repeat-detected paths for every start through 8191 give
\(E(4616)=1830\). At \(Y=28\), there are 8 post-dip hitters and
1822 pre-dip hitters; at \(Y=56\), the respective counts are 850 and
980. The only source below 28 hitting 4616 is the sterile odd source 27;
its eight predecessors at most 4616 are \(27\cdot2^j\), \(0\le j\le7\).
Its later fertile point 41 lies outside that first threshold. Replacing the
original entry fibre by all predecessors of 41 would change the count.

For plus, at dyadic windows \(A=256,512,1024,2048,4096\), the exact
maxima of \(E\) are 168, 331, 662, 1346, 1830, attained respectively
at 488, 911, 1822, 3644, 4616. A horizon of 16 counts only
5, 33, 44, 77, 82 at those same targets. These are finite comparisons,
not growth exponents. Both ternary censuses resolve every start through
8191. The quinary census through 512 leaves 400 starts unresolved under
its explicit 2000-step or \(2^{100}\) cap. In particular its count at
458 is in \([67,352]\), not an exact eventual count.

The retained [[research/models_computation/moving_scale_hubs/evidence/_index|evidence]]
recomputes these counts and records every unresolved quinary source.
A repeated value completes a path; it is never counted as a new starting
integer. The plus floor is not transferred to either control. Minus cycles
are compatible with boundedness, and the quinary crossing window is not
the ternary dyadic one. Finite unresolved paths do not prove divergence.

An upper-ceiling predecessor floor does not by itself supply a floor in a
tree trimmed to stay above a lower barrier. That additional ladder input
remains unproved. Separately, finiteness of the pre-strict-descent maximum
for every source is equivalent to boundedness by induction, allowing a
source with no descent when its whole orbit is bounded. Requiring every
source to descend would incorrectly exclude cycle minima. These observations
give no first-dip recurrence or upper estimate for (2).
