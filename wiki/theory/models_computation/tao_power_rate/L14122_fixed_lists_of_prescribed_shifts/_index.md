---
name: theory/models_computation/tao_power_rate/L14122_fixed_lists_of_prescribed_shifts
desc: |
  A product law at every fixed number of prescribed separated
  shifts gives the conditional entropy of the component label
  for every modulus, under smoothing and higher cube estimates.
tags: []
sources: []
id: L14122
statement: |
  For shortcut T(2n)=n, T(2n+1)=3n+2, write C for the meeting
  component and mu for its density law. Assume the finite-place
  rational Subspace Theorem, normal smoothing (S) of L14121 and
  the varying-function cube bound (V) below at each fixed order.
  Sample x uniformly on the integers in XI for a fixed nondegenerate
  compact interval I in (0,infinity). For any fixed number of integer
  translates with scaled intervals in a fixed compact positive range
  and all pair distances at least aX for fixed a>0, their component
  labels have joint law within o(1) of independent mu draws in total
  variation, uniformly. For every modulus Q let M be the size of
  the residue class of x in the sample. The conditional entropy
  H(C(x) | x mod Q) equals E h_M + o(1) uniformly in Q, where h_m
  is expected empirical entropy of m independent draws from mu.
  The limits at fixed class sizes recover all positive component
  densities with multiplicities.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13778, L13814, L14102, L14121]
created: 2026-12-19T15:34:33Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14122_fixed_lists_of_prescribed_shifts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14122_fixed_lists_of_prescribed_shifts/_proof|_proof]]: Separate two close pairs of count exponents by averaging
on rectangles, then induct on the number of positions.

***

**At any fixed number of prescribed sites separated on the
sampling scale, the labels become independent under the
hypotheses below.** The first new case has four sites. Two
pairs can have widely separated scales with neither member
of either pair isolated from its partner.

## Inputs

Use $T(2n)=n$, $T(2n+1)=3n+2$ and write $C(x)$ for the
meeting component. Write $\mu$ for the natural density law
of $C$ from [[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778]].
Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]]
and (S) of [[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_index|L14121]].

**(V) Varying functions.** Assume that whenever real functions
$u_N$ on the positive integers have $|u_N|\le1$ and
$$
 \sum_{n\le AN}|u_N(Tn)-u_N(n)|=o_A(N)
 \qquad\text{for every fixed } A>0,
$$
the functions $v_N=(u_N-\overline u_N)1_{[1,N]}$, extended
by zero on the integers, with $\overline u_N=N^{-1}\sum_{n=1}^N u_N(n)$,
satisfy for every fixed $s\ge2$
$$
 \sum_{n\in\mathbb Z,\ h\in\mathbb Z^s}
       \prod_{\omega\in\{0,1\}^s}v_N(n+\omega\cdot h)=o(N^{s+1}).
$$
For a component indicator this implies (U) of L14121 at
$s=3$ by density. The extra functions needed are products of
two centered indicators at $n$ and $3^d n$ with $d$ allowed
to vary. Section 1 of the proof checks the edge condition.

## Statement

Let $I$ be a compact interval of positive length in $(0,\infty)$,
$S=XI\cap\mathbb Z$ and $x$ uniform on $S$. Fix $r\ge1$,
$a>0$ and a compact subinterval of $(0,\infty)$. Uniformly
in integers $h_i$ for $0\le i<r$ with all $I+h_i/X$ inside
that interval and $|h_i-h_j|\ge aX$ when $i\ne j$,
$$
 d_{\rm TV}\left(\mathcal L((C(x+h_i))_{i<r}),\mu^{\otimes r}\right)
       =o(1)\qquad (X\to\infty).                                   \tag{1}
$$

Use natural logarithms for entropy. Let $h_m$ denote the
expected entropy of the empirical distribution of $m$
independent draws from $\mu$, with $h_0=0$. In the rest
of the statement the subscript on $h$ denotes a sample size.
For any integer $Q\ge1$, let $M$ be the number of sites in
$S$ congruent to $x$ modulo $Q$. Write $L=|S|=bQ+s$ with
$0\le s<Q$. Uniformly in $Q$,
$$
 \mathcal H(C(x)\mid x\bmod Q)=\mathbb E h_M+o(1)
 =\frac{b(Q-s)}L h_b+\frac{(b+1)s}L h_{b+1}+o(1).                 \tag{2}
$$
These limits determine the positive masses of $\mu$ with
their multiplicities. The expectation uses the class of
a uniform site. There is no assertion for an individual
prescribed residue or for a growing list in (1).

## Roadmap

Section 1 uses the common-bit comparison of
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
and the restart in L14121. Check the two projected counts
in §2 using [[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102]].
In §§3 to 6 keep the signed average until the rectangle
decomposition and follow the inherited heights through
duplication. Section 7 treats every fixed order. Section 8
uses [[theory/models_computation/tao_power_rate/L13814_strict_arrivals_in_progressions/_index|L13814]]
for the entropy tail. The conclusions allow several components.
