---
name: theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts
desc: |
  Under normal smoothing and a cube estimate, one component
  label separates from two prescribed translates jointly.
  Three samples from one residue class give a third moment
  for every modulus.
tags: []
sources: []
id: L14121
statement: |
  For T(2n)=n, T(2n+1)=3n+2 let C(x) be the meeting
  component with density law mu. Assume the finite-place
  rational Subspace Theorem and estimates (S),(U) below
  for centered component indicators. Take uniform x among
  the integers in XI for a fixed compact positive interval I
  of positive length. Uniformly for integer shifts h,k with
  aX<=|h|<=AX and aX<=|k|<=AX, all three scaled ranges
  inside a fixed compact positive interval, 0<a<A fixed,
  C(x) separates in total variation up to o(1) from the
  joint law of C(x+h),C(x+k), with first marginal mu.
  If |h-k|>=aX the comparison is with three independent
  labels. For every modulus take the class of x in XI,
  of size M. For three uniform draws with replacement,
  the joint record of M, labels, equality of sites and
  the full ordered label list when M<=3 has o(1) total
  variation error using independent mu labels per site,
  uniformly in the modulus. For any union of components
  of density p the third moment of its class fraction
  centered at p is p(1-p)(1-2p) E[1/M^2]+o(1).
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L13744, L13778, L14102]
created: 2026-12-19T14:52:13Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14121_three_sites_at_prescribed_shifts/_proof|_proof]]: Use a projected pair of counts when the other
two scales are close and a cube estimate at first entry.

***

**One component label separates from two other labels
jointly under the hypotheses below.** Their mutual
distance can be zero.

## Hypotheses

Use $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers.
Two starts have the same label $C$ when their forward
paths meet, allowing different times. Let $\mu$ be
the natural density law of these labels. Assume the
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|finite-place rational Subspace Theorem]].
For each fixed label $D$ put
$f(n)=1_{\{C(n)=D\}}-\mu(D)$ on positive integers
and zero elsewhere. Assume the following two estimates.

* **(S) Normal smoothing.** Use $\theta=\log_2 3$,
  $\gamma=1-\theta/2$ and a centered normal $Z$ with
  variance $1/(4\gamma)$. On every fixed compact positive
  interval $J$, for real $M$ with $M/w\to\delta$ at each
  fixed $\delta>0$, assume
$$
 \lim_{\delta\downarrow0}\limsup_{w\to\infty}
 \left\|\mathbb E_Z f(\lfloor 2^M3^{\lfloor Z\sqrt w\rfloor}z\rfloor)
                  \right\|_{L^2(J,dz)}=0 .
$$
* **(U) Integer cubes.** For $D_L=f\,1_{[1,L]}$ on the
  integers assume
$$
 \sum_{n\in\mathbb Z,\ h\in\mathbb Z^3}
        \prod_{\omega\in\{0,1\}^3}D_L(n+\omega\cdot h)=o(L^4).
$$

## Statement

Fix $0<a<A$ and a nondegenerate compact interval
$I\subset(0,\infty)$. Sample $x$ uniformly on
$S=XI\cap\mathbb Z$. Take integer $h,k$ with
$aX\le |h|\le AX$, $aX\le |k|\le AX$, keeping
$I,I+h/X,I+k/X$ in a fixed compact positive interval.
Uniformly as $X\to\infty$,
$$
 \begin{aligned}
 d_{\rm TV}\big(&\mathcal L(C(x),C(x+h),C(x+k)),\\
                &\mu\otimes\mathcal L(C(x+h),C(x+k))\big)=o(1).
 \end{aligned}                                                    \tag{1a}
$$
If $|h-k|\ge aX$, the comparison law can be replaced by
$\mu^{\otimes3}$. This includes each prescribed progression
$x,x+h,x+2h$ in the indicated ranges.

For every integer $Q\ge1$, let $M$ count the members of
$S$ congruent to $x$ modulo $Q$. Draw three sites independently
and uniformly from that class. Record $M$, the three labels,
which draws chose the same site, and for $M\le3$ the whole
label list in increasing site order. The record has error
$o(1)$ in total variation if, given $M$, we first fill $M$
slots with independent labels of law $\mu$ and then draw
the three indices with replacement. This is uniform in $Q$.

For a union of components of density $p$, let $\eta$ be its
fraction in the class. In particular,
$$
 \mathbb E(\eta-p)^3=p(1-p)(1-2p)\,\mathbb E M^{-2}+o(1).
$$
The observation weights a class by size. This gives no
guarantee for a prescribed residue. If $Q\ge |S|/3$ it
gives the full list law averaged over the observed class.

## Comparison and standing

Plasma AI, *Collatz components at prescribed additive shifts*
(Spacing), Theorem 1.1, treats a prescribed pair and yields
the class variance. Pairwise independence alone would allow
a third fair bit equal to the sum of the first two modulo
two. The new step in §4 separates one row even when the
other two counts remain close. In §5 only a third-order
cube estimate on the distinguished factor is needed.

The implication is proved at tier 0, recorded by Plasma AI.
Its two analytic hypotheses are working inputs. Estimate
(S) is the case used here of *Joint component laws for
polynomial samples of the Collatz map*, Proposition 6.1.
Estimate (U) uses the order-three instance of *All fixed
Gowers norms of a Collatz mark*, (1) and (2). An invariant
indicator has zero edge differences. Replacing its prefix
mean by the density changes the cube sum by $o(L^4)$.
The proof below includes the variants of the Spacing
argument needed for both two and three sites.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
bounds failure of a common-bit meeting,
[[theory/models_computation/tao_power_rate/L13778_the_law_of_tilted_minima/_index|L13778(a)]]
gives the probability law $\mu$ by projecting the limiting
head to its component, and
[[theory/models_computation/tao_power_rate/L14102_affine_correlations_of_one_parity_bit/_index|L14102(1)]]
bounds the off-diagonal terms in the count comparison.

## Roadmap

Check the common lifts in §§1 and 2, the removal of the
gap selection before taking a normal limit in §4 and the
uniformity as $h-k$ vanishes in §5. Section 6 samples
sites with replacement. A split into two close pairs has
no isolated row for §4. The law is compatible with more
than one component.
