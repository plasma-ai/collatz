---
name: theory/models_computation/moving_scale_hubs/L5972_short_cell_maximal_barrier/_proof
title: "Short contracting cells do not imply the complete maximal bound \u2014 proof"
desc: "An explicit positive integer map retains each prescribed finite parity depth and cell contraction but has a positive-density unbounded spine."
created: 2026-10-27T08:45:00Z
updated: 2026-10-27T08:45:00Z
---

# Short contracting cells do not imply the complete maximal bound — proof

***

Fix \(m\ge4\). Keep the even branch and define on odd inputs

\[
G_m(n)=\frac{3n+1}{2}
 -2^{m-1}\mathbf1_{\nu_2(n+1)=m}.
\]

This is positive and no larger than the usual odd branch. For every integer
\(z\ge1\), considering separately even and odd \(z\),

\[
G_m(2^mz-1)=2^m\lfloor3z/2\rfloor-1.
\]

The parameter \(z=1\) is fixed; every \(z\ge2\) increases strictly
forever. There are \(\lfloor R/2^m\rfloor-1\) such initial sources below
\(R\) when \(R\ge2^m\). Each reaches every finite ceiling. This proves
the count by an infinite formula, not by extrapolating a finite trace.

The odd branch remains injective. Unchanged images are 2 modulo 3. Changed
images are 0 modulo 3 when \(m\) is even, and 1 modulo 3 when \(m\) is
odd; within that class they increase strictly with the odd parameter \(z\).
The even branch is injective too, so total indegree is at most two.

Compare the usual and altered trajectories from the same start. At the first
step their difference is divisible by \(2^{m-1}\). As long as their current
parities agree, the next difference is divisible by one lower power of two:
the affine branch divides by two and any new subtraction is again a multiple
of \(2^{m-1}\). Induction gives identical first \(m\) parity bits. Since
an odd-spaced cell of \(2^b\) consecutive parameters is a full residue
system modulo \(2^b\), its altered words enumerate all words when \(b\le m\).
Along each word the altered path is no larger than the usual affine path.

Use the fixed upper virtual start and fair enumeration in
[[theory/models_computation/moving_scale_hubs/L5443_arithmetic_cell_contraction/_index|the cell proof]].
The altered path is bounded by this same comparator. If it falls below 2,
the actual integer is at 1, the minimum of its known 1,2 cycle, and is
killed. Additional cycle kills only decrease potential. The same upper
envelope prevents an upper exit under the original guard. Thus all the
cell bounds remain valid for \(b\le m\).

Apply the [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|same adaptive schedule]],
whose cells have \(b\le4\). Stopping at first upper hit or first internal
cycle minimum gives finite absorption and one contribution per source.
Every branch satisfies \(G_m(n)+1\le(3/2)(n+1)\). For \(R=2^k\) and
\(n<R\), its first-block values are at most \(3^k-1\), so for large
\(R\) the first block has no upper exit and

\[
Q_1\le R^{1+(\log_2 3)/4}=o(R^{45/32}).
\]

The strict exponent inequality follows from \(3^8<2^{13}\). At final
absorption,

\[
Q_{\rm final}\ge R^{3/4}(\lfloor R/2^m\rfloor-1).
\]

The maximum excess is at least \(Q_{\rm final}-Q_1\), which has order
\(R^{7/4}\) for fixed \(m\). It is therefore not little-o of either
claimed subcritical power. Positivity, the growth envelope, simple paths
before stopping and these short cell bounds do not close that estimate.

There is no claim that all ternary arithmetic survives. At depth \(m+1\),
the two different starts \(2^m-1\) and \(2^{m+1}-1\) have the same
all-odd word, so the parity code is not bijective. The changed odd images
also destroy the fixed modulo-3 progression used by the spatial count
identity. These missing hypotheses delimit the obstruction.
