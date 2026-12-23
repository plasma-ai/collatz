---
name: theory/models_computation/tao_power_rate/L14182_cubes_at_a_given_date/_proof
desc: |
  Use agreement of two paths to bound each frequency
  band. Select four vertices and group the cube by three
  coordinates to gain a power of the original norm.
tags: []
sources:
  - "A. Vael, All-order Gowers dissipation, rStation 386, version 1, Theorems 2 and 3 and section 7"
  - "W. T. Gowers, A new proof of Szemeredi's theorem (2001)"
created: 2026-12-22T21:34:47Z
updated: 2026-12-22T21:34:47Z
---

# theory/models_computation/tao_power_rate/L14182_cubes_at_a_given_date/_proof

***

For [[theory/models_computation/tao_power_rate/L14182_cubes_at_a_given_date/_index|L14182]]
the full argument appears under `cube_given_date` in
`paper/parts/p02_two_starts/uniformity.tex`.

## Fourier bands

First let $g$ read $r$ digits, increasing $r$ as needed.
Put $M=2^{k+r}\ge16$ and $f=g\circ T^k$ on $\mathbb Z/M\mathbb Z$.
Use normalized counting measure. Apply `eng_pair_lemma` of
`paper/parts/p07_machinery/two_paths_common_bits.tex` to the
two pairs $(x,x+1)$ and $(x,3x)$. These are the upper
bounds of [[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
with $(d,I)=(0,1),(1,0)$ on complete residue systems. Joint
agreement depends only on the first $k$ bits. Thus
$$
 \|f(\cdot+1)-f\|_2^2+\|f(3\cdot)-f\|_1\ll k^{-1/2}.
$$
The first bound controls the sum of squares of Fourier
coefficients on $|a|\ge M/8$ by Parseval. For a dyadic integer
$1\le L\le M/16$ put $w(a)=(1-|a|/(3L))_+$, using centered
representatives. The Fejér multiplier $P$ with symbol $w$
contracts the supremum norm. Comparing $\langle f,Pf\rangle$
with the corresponding form for $f(3\cdot)$ gives
$$
 \left|\sum_a(w(a)-w(3a))|\widehat f(a)|^2\right|\ll k^{-1/2}.
$$
For $|a|<M/8$ the difference is nonnegative and it is at least
$1/3$ for $L\le |a|<2L$. The high end was already bounded.
The zero coefficient vanishes. Let $Q_j$ project onto
$2^j\le|a|<2^{j+1}$, including zero for $j=0$. Thus
$$
 \sum_j\|Q_j f\|_2^4\le\max_j\|Q_j f\|_2^2\|f\|_2^2
          \ll k^{-1/2}.
$$

## Cubes

The estimate `cube_band_power` in the paper is
$$
 \|f\|_{U^s}^{\max(4,2^{s-1})}\ll_s\sum_j\|Q_j f\|_2^4.
$$
In the expansion by successive smooth cutoffs, four frequencies
are comparable to the largest one by the frequency equations
of `cube_four_frequencies`. At order two use the fourth powers
of Fourier coefficients. For $s\ge3$ at most three coordinates
distinguish these four vertices, by splitting a nonsingleton
class at each step. Group by three such coordinates, adding
coordinates if needed. For fixed remaining increments apply
the cube inequality in those three directions. Each of the four
selected groups pays one second norm because $U^3$ is bounded
by the second norm, by splitting the three-cube into opposite
vertices with their respective neighbors.

For each other group, averaging the eighth power of its $U^3$
norm over the remaining increments gives a full $s$-cube.
The cube inequality bounds this by $O_s(\|f\|_{U^s}^{2^s})$
since each smooth cutoff has bounded first kernel norm.
The four groups together give $O_s(\|f\|_{U^s}^{2^{s-1}})$
by Hölder. Sum the fourth powers of the selected bands and
cancel this common factor from $\|f\|_{U^s}^{2^s}$ if nonzero.
This proves the estimate and hence the asserted power. For
general $g$ use convergence in first norm of its conditional
averages and telescope the bounded cube product.

## Lower bound and affine forms

With $J=\lfloor\sqrt k\rfloor$ set
$$
 P(y)=\sum_{j=0}^{J-1}\sum_{v=0}^k 2^{-k}\binom{k}{v}
           \exp(-2\pi i\,3^{k+j-v}y/2^r).
$$
At least $3J/4$ of the coefficient mass lies on $O(\sqrt k)$
frequencies by the binomial variance. For large $r$ at fixed
$k$ the pair sums are distinct apart from order by ternary
expansion. Thus $\|P\|_4^4\le2\|P\|_2^4$ and
$\|P\|_1\gg J k^{-1/4}$. Take $g=\overline P/|P|$ off the
zeros and zero there. A half period negates $g$. The endpoint
calculation in the paper gives
$\sum_{0\le j<J}\widehat f(3^{k+j})=\|P\|_1+O(J3^{k+J}2^{-r})$.
Hölder gives $\|f\|_{U^2}^4\gg J/k$, and $U^3$ dominates $U^2$.

For the affine forms the proof of `cube_dyadic_forms` expands
around the means. Keep two centered factors and difference
away each other form in a direction killing its linear part
and neither retained row. The two remaining base points are
conditionally independent given their residues modulo a fixed
power of two, by a nonzero minor. Cauchy–Schwarz in the shared
increments gives the product of two norms of order $l-1$.
Restrictions to cosets cost a fixed constant by expanding
their densities into finitely many characters. The two norm
bounds give the exponent $2\eta_{l-1}$.
