---
name: theory/models_computation/tao_power_rate/L14424_agreement_at_two_ternary_depths
desc: |
  On one unfiltered list the overlap of two ternary histograms
  tends to the weight reaching one. Using the same draw attains
  the limit. A single isometry preserves every multiset of
  quotient bin counts with unit denominators but can make both
  the overlap and the scaled product tend to zero.
tags: []
sources: []
id: L14424
statement: |
  On positive odd rationals of odd denominator put g(x)=v_2(3x+1),
  Sx=(3x+1)/2^(g(x)), G_s(x)=sum_(0<=i<s) g(S^i x).
  With f of L13786 put w_z=2f(z) on positive odd integers and
  P=sum_(z hitting 1 under S) w_z, allowing time zero.
  For integer m>=1 draw a uniformly among odd integers in
  (3^(2m),2*3^(2m)), u=a/3^(2m). For integers s>=0 set
  b_s=-4^s 2^(-G_(2m+s)(u)) a mod 3^m
  and L_s(t)=3^m Pr(b_s=t). A second experiment uses all
  positive odd a with mass 2f(u)/3^(2m) instead. For each
  experiment Pr(b_r=b_(4r)) on the same draw tends to P for
  integer r=r(m) tending to infinity with r=o(3^m).
  For r=o(sqrt(m)) tending to infinity, with integrals against
  uniform probability mod 3^m and K=4 sqrt(2/pi), both
  integral min(L_r,L_(4r)) and integral L_r L_(4r)/(K sqrt(m))
  tend to P. The first integral is the maximum equality probability
  over couplings. Each integral L_s^2/(K sqrt(m)) tends to 1
  for s=r,4r. For any such r, integers j=j(m) tending to infinity
  with j=o(m) and any fixed precision there is one bijective
  isometry Phi of Z_3 preserving valuations, fixing all units,
  identical modulo that precision, with Phi(t)/t tending to 1
  at zero. Applied to each raw residue t_s=3^s 4^(-s) b_s mod
  3^(m+s) before rescaling by 4^s/3^s, it preserves both
  normalized addresses mod 3^j on a subsequence but makes the
  common mass and scaled product tend to zero there in both
  experiments.
  It commutes with unit multiplication, so at every precision
  every list of raw quotients with unit denominators keeps its
  bin count multiset within each valuation shell on recoding
  both entries. Phi fails to commute with t -> 3t/4.
  [map: odd return S]
status: proved
tier: 0
depends_on: [L13786, L14135]
created: 2026-12-23T03:05:28Z
updated: 2026-12-23T03:18:23Z
---

# theory/models_computation/tao_power_rate/L14424_agreement_at_two_ternary_depths

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14424_agreement_at_two_ternary_depths/_proof|_proof]]: Group ternary counts by the difference of two durations.
Compare two delayed paths on successive parts of a rational
grid, retaining their final integer records. Average a unit
rotation on separated shells before dividing out powers of
three.

***

**One change of ternary addresses preserves the quotient
histograms up to permutation at every precision and destroys
the limiting agreement between two depths.** With the actual
addresses that agreement measures the entire basin of one.

## Statement

On positive rationals with odd numerator and denominator write
$$
 g(x)=v_2(3x+1),\qquad Sx=(3x+1)2^{-g(x)},\qquad
 G_s(x)=\sum_{i=0}^{s-1}g(S^ix).
$$
Write $f$ for the density in
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]].
On positive odd integers use weights $w_z=2f(z)$ and put
$$
 P=\sum_{z:\ S^i z=1\text{ for some }i\ge0} w_z,\qquad
 K=4\sqrt{2/\pi}.
$$

For each integer $m\ge1$ draw $a$ uniformly from all odd
integers in $(3^{2m},2\cdot3^{2m})$. Put $u=a/3^{2m}$. The
same assertions hold separately when drawing among **all**
positive odd $a$ with probabilities $2f(u)/3^{2m}$.
For each nonnegative integer $s$ record
$$
 b_s=-4^s2^{-G_{2m+s}(u)}a\bmod 3^m,\qquad
 L_s(v)=3^m\Pr(b_s=v).
$$
Negative powers use modular inverses. Integrate against
additive Haar probability $\lambda$ on $\mathbb Z_3$, so a
function of $m$ digits is averaged over $3^m$ cells.

Let $r=r(m)$ be an integer tending to infinity. On the same draw,
$$
 \Pr(b_r=b_{4r})\longrightarrow P\qquad(r=o(3^m)).             \tag{1}
$$
For $r=o(\sqrt m)$ we have in addition
$$
 \begin{aligned}
 \int\min(L_r,L_{4r})\,d\lambda&\longrightarrow P,\\
 \frac{\int L_r L_{4r}\,d\lambda}{K\sqrt m}&\longrightarrow P,\\
 \frac{\int L_s^2\,d\lambda}{K\sqrt m}&\longrightarrow 1
                         &&(s=r,4r).
 \end{aligned}                                                 \tag{2}
$$
Thus the same draw asymptotically attains the greatest equality
probability among all couplings in this smaller range.

Keep this smaller range and prescribe integers $j=j(m)\to\infty$,
$j=o(m)$, and any fixed initial precision. There is one
valuation-preserving bijective isometry $\Phi$ of $\mathbb Z_3$
fixing all units and identical modulo that fixed precision,
with $\Phi(t)/t\to1$ as $0\ne t\to0$. Recode by
$$
 t_s=3^s4^{-s} b_s\bmod3^{m+s},\qquad
 \widetilde b_s=4^s\Phi(t_s)/3^s\bmod3^m.                     \tag{3}
$$
On one subsequence $\widetilde b_s\equiv b_s\bmod3^j$ for
**every** draw at $s=r,4r$, yet the first two integrals
in (2), with the indicated normalization, tend to zero
for the recoded laws in both experiments.

For every $t$ and unit $v$ one has
$\Phi(t)/\Phi(v)=\Phi(t/v)$. Thus at every precision all lists
of raw quotients with unit denominators keep their bin counts
up to permutation within each valuation shell. This includes
every choice of terminal labels or weights on the samples.
The same holds for integrals of functions of a quotient density
on each shell when the density exists. The map fails to commute
with $t\mapsto3t/4$, the branch associated with $S1=1$.

## What it says

All $w_z$ are strictly positive. Hence $P=1$ is equivalent to
convergence of every positive integer, since even starts first
reach odd ones. Total variation tends to $1-P$ for the actual
laws in (2). The product integral compares independent draws.
The first integral compares the same two laws under an optimal
coupling. Both require identifying the addresses across depths.

## What it does not give

No lower bound forcing $P=1$ follows. The recoding changes
the exact arithmetic update at one. It can change specified
bin labels and integrals with weights depending on the address.
No marginal limit in (2) is asserted here
for the larger range in (1).

## What was on file and what is new

[[theory/models_computation/tao_power_rate/L14330_odd_return_prediction_with_retained_trits/_index|L14330]]
predicts the date and site on a larger rational grid given
retained trits. Its single zero class detects misses.
[[theory/models_computation/tao_power_rate/L14365_filtered_histograms_at_two_odd_depths/_index|L14365]]
compares reciprocal masses after removing early returns.
Here one list retains every terminal and uses the actual
total duration twice. A common permutation of the raw trits
can separate the resulting laws after the two rescalings.

## Standing

Recorded at tier 0. The statement and shell construction come
from working notes on ternary quotients. Two Astra readers
independent of the writers and the card author checked the
comparison and construction subject to the clock and overlap
estimates used there. The [proof](_proof.md) derives the
needed estimates on the grid, including the conditional pair
limit. It obtains separation for the powers of two used here
from the same computation as the diagonal constant. The prior
readings do not verify this derivation.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13786_real_offset_density/_index|L13786]]
supplies the density, its fixed point identity and the
convergence for continuous starting densities.
[[theory/models_computation/tao_power_rate/L14135_coalescence_with_a_moving_count_offset/_index|L14135]]
supplies the finite upper bound for two paths with an integral
intercept and adjusted counts. Both results are used at tier 0
without rederiving them.

## How to verify

Check the inversion with unreduced denominators, then the
clock displacement in the product of two counts. Check that
a second draw conditional on the retained trits gives two
independent pairs in the limit. Check the passage from nearby
clock values to exact integer agreement and the placement of
the rotation before division in (3). No finite search is needed.

## Roadmap

A vanishing total variation distance on a single subsequence
in (2) would suffice. The shell construction shows why a proof
from quotient bin multisets alone would need further arithmetic
information.
