---
name: theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_proof
desc: "Proof of L7794, including the bridge to every horizon and the precise remaining scale boundary."
tags: []
sources: []
created: 2026-10-28T06:20:00Z
updated: 2026-10-28T06:20:00Z
---

# theory/models_computation/pair_trace/L7794_six_weight_bounded_scale/_proof

Let $M=32768=32^3$. The finite evidence is recomputed by the
[[research/spine_potential/fixed_source_phase_discrepancy/six_weight/source_payment/evidence/_index|exact entry point]].
It uses only integer arithmetic and rational comparisons. The claims
about unbounded horizons below follow from the stated reductions.

## Finite obligations

For each original source $m=1,\ldots,M$, the checker records
$x_t(m)=T^t(m)$, $o_t(m)$ and its first entrance into $\{1,2\}$.
All sources enter by $T=193$; source $26623$ is the last.
For every child horizon $N=11,\ldots,202$ and every admissible window
with $j\le32$, it computes the explicit price of
[[theory/models_computation/pair_trace/L7792_ordered_source_slot_price/_index|L7792]]
on exactly the sources $m\le j^3$.

There are 3539 such windows. A rational upper tail is
$5b/(16\cdot10^6)$, where $b$ is the least positive integer satisfying
$jb^5\ge10^{30}$. The largest price plus this tail is
$$
\frac{6702840603371}{15305500800000}<\frac12
$$
at $(N,h,j)=(11,9,4)$. Equal endpoint/count pairs are grouped only by
adding their original source multiplicities. No orbit is replaced by
another realizer.

A separate calculation handles every window with $1\le n\le10$.
It generates all positive endpoint progressions by their exact even
and odd recurrences and sums every positive lift below $R$.
Thus the short-horizon bases cover the complete source set, independently
of the cubic-head restriction.

## Every later horizon in the price sector

For $N\ge195$ put
$$
b_N=\min\{h\ge0:3^h>2^N\},\qquad
S_t=\sum_{m=1}^{M}6^{o_t(m)},\qquad
Q_N=\frac{36S_{N-2}}{6^{b_N}}.
$$
Each candidate in the source price is at most $36\,6^{o_{N-2}(m)}R$.
Since $h\ge b_N$ in every window,
$\mathcal U_{N,h}(j^3)\le Q_N$ whenever $j\le32$.

After time 193 each of these same sources follows $1\to2\to1$, so
$S_{t+8}=6^4S_t$. By minimality, $3^{b_N-1}\le2^N$, and therefore
$$
3^{b_N+4}\le3^5 2^N<2^{N+8},
\qquad b_{N+8}\ge b_N+5,
\qquad Q_{N+8}\le Q_N/6. \tag{1}
$$
The integer comparison is $3^5=243<256=2^8$.
The eight computed bases $195\le N\le202$ have maximum
$$
\frac{648205975088061659}{3979330554973200442195968}<\frac3{16}.
$$
Equation (1) proves $Q_N<3/16$ at every later horizon.
The source tail in
[[theory/models_computation/pair_trace/L7787_six_weight_source_tail/_index|L7787]]
is at most $5/16$ on this sector. Thus the price plus the tail is strictly
less than $1/2$ for every $N\ge195$, and the finite obligations cover
$11\le N<195$. This proves the all-horizon price statement at $j\le32$,
and consequently the actual S6 bound there. The short-horizon bases
supply $n<11$.

## Extending the actual bound to scales 33 through 64

For each $m\le M$, let $A_m=\max_{t\ge0}\lambda_t(m)$. Every maximum is
in the checked finite prefix and its first two cycle phases, because
$\lambda_{t+2}=(3/4)\lambda_t$ after entrance into the cycle.
The exact finite calculation gives
$$
B=\sum_{m=1}^M\lceil A_m^2\rceil=32363514. \tag{2}
$$
Since $\lambda_0=1$ and $3/2<\alpha=\log_3 6<2$,
$$
\sum_{m\le M}\lambda_n(m)^\alpha\le B
$$
at every horizon. The actual normalized head is at most $B/U^\alpha$.
For $j\ge33$, $U>2^{j-1}$ makes it strictly less than $B/2^{48}$.

When $j\le M$, the complementary tail satisfies
$$
\text{tail}
<\frac5{16}j^\alpha M^{1-\alpha}
=\frac5{16}j(j/M)^{\alpha-1}
\le\frac5{16}j(j/M)^{3/5}.
$$
For $j\le64$ and $M=32768$, the last expression is at most
$20(1/512)^{3/5}<12/25$.
The rational comparison follows from $3^5\,512^3>125^5$.
Hence for all windows with $33\le j\le64$,
$$
N_n(h)<\frac{B}{2^{48}}+\frac{12}{25}
=\frac{1688850264807861}{3518437208883200}<\frac12.
$$
No source larger than $32768$ is subjected to a convergence test.

The proof gives the actual S6 inequality through scale 64 and the
stronger price inequality only through scale 32. It does not replace
either range by an assertion about arbitrary scale. The finite evidence
uses one ordinary orbit per fixed positive source; its cycle identity
and the integer height comparison are the infinite-horizon bridge.
No no-divergence premise or typicality assertion is involved.
