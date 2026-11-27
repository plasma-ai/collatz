---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/source_tests
desc: "Entropy cycles and exact toll lattices expose the missing estimate for one unchanged source."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/source_tests

***

These tests concern alternatives to [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/_index|the center supplier]].
They retain their declared generalized or actual-word domains.

## Entropy cost and its cycle obligation

The coefficient-one assertion

\[
 \mathrm{Ex}\le(1+o(1))\sum_i\log_2(2+K_i+D_i)
       +\epsilon\log_2X+B
\]

is false on all positive staircase paths when the limit is path length.
Repeat 2^8*1=3^5*1+13. It has positive banks and toll prime to six,
13^1000<=2^(951*8), the local phase-window inequality and bank envelope
c=0. After n repeats, Ex=n(8-log2 13), entropy=n log2 15 and
log2 X=8n. At epsilon=1/100 the per-repeat surplus is
198/25-log2(195)>0, verified exactly by 195^25<2^198. A fixed B
and o(1) times entropy cannot pay it. This is a generalized repeated
floor cycle, not a growing-clock or actual divergent Collatz orbit.

An arbitrary coefficient A_epsilon before entropy, or a law restricted
to a single qualified growing-clock actual history, is not refuted.
For any positive floor cycle of period r, totals N,S satisfy aS<N.
Repetition of an arbitrary-coefficient estimate would imply

\[
 (\rho-\epsilon)N\le A_\epsilon r
 \log_2\left(2+(1+1/a)N/r\right).
\]

Thus it would bound the mean clock uniformly at arbitrary period when
epsilon<rho. That cycle theorem remains unproved. An entropy estimate
with unspecified A_epsilon implies linear term-count loss by
log(2+t)<=eta t+C_eta and N+aS<=2log2 X. The reverse deduction
allows a coefficient depending on the linear-loss constant, not necessarily
one. The coefficient-one formulation cannot be declared equivalent.

For K>=3 the order of 3 modulo 2^K is 2^(K-2): successive squaring
gives v2(3^(2^t)-1)=t+2 and v2(3^(2^t)+1)=1 for t>=1, and the
order follows by excluding the next smaller power of two. Tests cover
K=3,...,40 and t=1,...,12. Adding a full order consumes an exponential
D; it is not a free hit inside the actual O(K) phase window. The plus-one
expression does not inherit the minus-one valuation.

A four-edge toll-lattice test uses base K=16,32,64,128,256 with flat,
ramp and alternating clocks and D_i=floor(4K_i/5). It reduces the exact
source/toll lattice, weighting the source at N/40 bits and the tolls at
floor(951K_i/1000) bits, then checks all nonzero coefficients in
[-2,2]^5 of that chosen basis. Among 46860 candidates, 1735 are
positive and six have six-unit banks and tolls; none satisfies every floor.
This exhausts only those specified basis boxes, not the positive cone,
all clocks, or the proposed entropy law. Every candidate pays its source.

## Actual-word residue ranks

For each edge after the first, rank C_i among
(-3^D m_i modulo 2^K_i), with
min(2,D_i)<=D<=K_(i-1)+K_i-3. The D=1 boundary is retained.
The first edge is omitted because no K_(-1) bound was supplied. Every
actual exponent is in its window and its least residue equals C_i.

| Word | Edges ranked | Rank-one tolls |
| --- | ---: | ---: |
| regular ramp | 32 | 32 |
| shallow burst | 7 | 7 |
| phase-four K6 | 29 | 7 |
| phase-four K8 | 44 | 15 |
| source 2^25-1 | 11 | 6 |
| seven | 0 | 0 |
| 27 | 4 | 3 |
| 379 | 3 | 1 |
| 4099 | 4 | 4 |
| 507 | 1 | 1 |

The ramp and burst are finite words whose original sources already have
heights comparable to their clocks. These repeated rank-one hits show
why independent-trial reasoning would discard the source price. The
source-one word has only twelve edges. No rank statistic establishes a
deterministic bound along an infinite unchanged source.

## Exact source density and dual test

For fixed clocks define a_i=2^N_i 3^(-S_(i+1)) modulo 2^N. The
source congruence is M=-sum a_i C_i modulo 2^N. If each allowed
set A_i lies in an interval of diameter less than 2^K_i, the map from
toll tuples to source classes is injective. At the first differing
coordinate, divide by 2^N_i and reduce modulo 2^K_i; its odd
coefficient is a unit and all later terms vanish. A nonzero toll
difference cannot be divisible by that modulus. Induction finishes.

The exact density is product |A_i|/2^N, at most 2^(-rho N) for
floor boxes. A final odd bank fixes an additional binary lift. Source
coprimality to three is a separate condition, not an independent
factor modulo 2^N. For a fixed M the successive small tolls, when they
exist, are determined; shrinking measure does not exclude that M.

The dual test uses the first min(4,length) edges of every retained
word. Normalize the frequency vector by a_0^(-1); its numerator lattice
has rows (1,a_1/a_0,...) and 2^N times the other coordinate vectors.
Scale coordinate i by 2^ceil(951K_i/1000), an outer floor box. LLL
chooses a basis; a separate exact bound exhausts the shortest vector.
For row basis B and a known squared-length bound R2, Cauchy gives

\[
 |z_i|^2\le R2\sum_j(B^{-1})_{ji}^2
\]

whenever ||zB||^2<=R2. Every integer coefficient in this certified
box is enumerated: 348 combinations across the ten cases. Eight minima
use only the first coordinate. Actual source projections remain admitted;
the phase-four K8 prefix lies outside the outer floor box and is not
called floor-feasible. A separate full three-toll example has exactly
30 source classes out of 4096, checking the injectivity count.

The missing input is source-specific separation or a genuinely
word-dependent restriction on fresh directions. Small box volume, a short
dual vector and rank-one tolls supply none. These tests neither settle
arbitrary-length PC_h(b) nor refute an infinite fixed-source supplier.
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_renewal/evidence/_index|The evidence]] preserves their exact finite domains.
