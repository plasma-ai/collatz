---
name: theory/g1_tower/L11804_complete_primitive_center_covers/_proof
desc: "Paid primitive-price bounds give complete finite center searches and exact two- and three-center minima."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# theory/g1_tower/L11804_complete_primitive_center_covers/_proof

***

The notation W_star and the global gcd are those of the
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/primitive_price|primitive-chain proof]].
The two-center parameterization consumes
[[theory/g1_tower/L3823_complete_rational_center_grid/_index|L3823's divisor grid and continuous alignment minimum]];
the price below retains additional full-content credit.

## Two centers

For B=1 let k=gcd(A_0,A_1) and Q be the primitive row residual. Then

    W_star=(M+1)H(q_0)H(q_1)out(Q)/out(k).            (T1)

This is the grid price W without this credit divided by out(k). It is not the content
of an arbitrary two-core linear combination; those are different gcds.
For instance the content-eleven renewal in L3828 does not by
itself mean that k=11 for its selected rational centers.

The complete L3823 divisor grid survives, with a changed price. Write

    r0=e f,  b0=d c0,  gcd(r0,b0)=1,
    q0=(e k-M d tau)/(d tau),
    q1=(c0 k-m f tau)/(f tau),
    gcd(k,f d tau)=gcd(tau,e c0)=1,
    alpha=e k/(d tau), R=b0/r0,
    Psi=(M+1)max(1,|alpha-M|)max(1,|R alpha-m|)/alpha.

The identity for the revised price is

    W_star=r0 smooth(k) tau Psi out(Q),
    smooth(k)=k/out(k),  Psi>=1.                     (T2)

The saturation exclusions still hold. If v2(r0)>=N then W_star>=2^N.
If v3(b0)>=S then

    Psi >= (M+1)R/(m+1),
    W_star >= (M+1)3^S/(m+1).                       (T3)

The first inequality follows from
max(1,|R alpha-m|)>=R alpha/(m+1). In the remaining interior, set
s=v2(r0)<N, z=v3(b0)<S, r=r0/2^s and b=b0/3^z. Then
Q=2^(N-s)b-3^(S-z)r is prime to six. If W_star<2^(N-1), (T2) implies
2r|Q|<2^(N-s), so b/r is a proper convergent of 3^(S-z)/2^(N-s).
The primitive point norm is at most 2^N 3^S. Thus the sharper two-center
consumer N<=log2 W_star+eps(N+aS)+c_2(eps) also holds.

For a complete finite search below T, require 2T<=2^N and
T(m+1)<=(M+1)3^S. Let Z=min_(alpha>0)Psi, attained at the four positive
breakpoints already used by L3823. Equation (T2) gives

    tau <= floor[T/(r0 |Q| Z)].

For fixed e,d,tau put

    k_cap=floor max(2M d tau/e, 2m f tau/c0,
                    4T/((M+1)e c0 |Q|)).             (T4)

Every admissible k with W_star<T is at most k_cap. Indeed, above both
alignment bounds, H(q0)>=e k/2 and H(q1)>=c0 k/2. Since out(k)<=k,
(T1) then gives W_star>=(M+1)e c0 k |Q|/4. The remaining divisor and
coprimality loops are finite and exhaustive. No center or k height cutoff
is imposed by hand.

The evidence utility content_price.py executes this cover. Exact global minima are:

| unchanged word | prefix | (M,m,N,S) | minimum W_star | centers (q0,qj) | k | Q |
|---|---:|---|---|---|---:|---:|
| 27 | 2 | (7,23,11,8) | 89208/1415 | (92/189,58/59) | 1415 | -1 |
| 27 | 3 | (7,13,15,10) | 4440/23 | (2/3,4/5) | 23 | -37 |
| 27 | 4 | (7,11,20,13) | 63774720/12287 | (1388/1557,1023/1024) | 12287 | 5 |
| 379 | 3 | (95,11,19,10) | 2557440/863 | (8/9,-17/80) | 863 | -37 |
| 4099 | 2 | (1025,103,16,8) | 75924/205 | (0,-1/2) | 205 | -37 |

The thresholds respectively were 145, 681, 11530, 7681, 1700, each above
its reported minimum and satisfying both guards. The candidate k counts
were 21124, 3016, 48576, 37312, 12360. An independent direct box of 6083
valid nonzero pairs checks (T1), the true primitive norm and all relevant
height inequalities. These are complete finite minima, not cofinal data.
At the N=15 prefix the price W without this credit has minimum 680.
The W_star minimum is 4440/23, attained at a direction with nonunit
residual -37. The complete cover is not restricted to raw-unit residuals.

**Exact remaining input, unknown:** the unchanged H1 word must force
cofinal divisor/convergent data with

    smooth(k) tau Psi <= 2^(-delta N) Lambda,
    Lambda=2^(N-s)/(r |Q|),                          (SUP-star)

or the fixed-B nondegenerate analogue of (P5). The finite cover proves
neither. A large convergent quotient without its alignment is insufficient.
Dirichlet-sized approximations only balance r|Q| at the 2^(N-s) scale;
a fractional saving still needs a word-dependent arithmetic effect.

## Any fixed number of centers

Fix any finite positive-bank chain with B links and an integer threshold T>1.
Write q_b=u_b/w_b in lowest terms, H_b=max(|u_b|,w_b), and
n_b=w_b*m_(p_b)+u_b>0. In this subsection n_b denotes the reduced shifted
numerator, not the cumulative clock. Let

    h=out(gcd(n_0,...,n_B)),
    h_tail=out(gcd(n_1,...,n_B)).

The identities proved above give the exact price formula

    W_star = [(M+1) prod_(b=0..B) H_b / h] prod_(Q_b != 0) [out(Q_b)/h]. (J1)

Every factor in brackets is a positive integer. This includes cases with
zero links by omitting those factors; no nondegeneracy is assumed in (J1).
Since h <= (M+1)H_0 and h <= h_tail, W_star<T implies

    prod_(b=1..B) H_b < T,
    (M+1)H_0 prod_(b=1..B)H_b < T h_tail.                  (J2)

Also h <= (m_j+1)H_B implies the uniform bound

    (M+1)H_0 < T(m_j+1).                                  (J3)

Thus enumerate all positive shifted tail centers with height product <T,
compute their h_tail, then enumerate exactly the source heights allowed by
(J2)--(J3). Compute the global L, each Q_b and the common h, and retain
exactly those satisfying (J1)<T. This is a finite exhaustive cover for any
fixed selected chain, including signed and zero residuals. It imposes no
independent height cutoff, no raw-unit restriction and no arbitrary cap on
the common divisor. Subsum checks subsequently identify admissible consumers.

Its completeness is a consequence of the paid price, not a numerical
observation. It does not bound the cost of enumeration uniformly in T or B.

### Complete three-center examples

The evidence utility joint_cover.py implements (J1)--(J3) for B=2 and
calls the direct relation checks in chain_checks.py on every retained
witness. Exact inputs come from the unchanged original-integer word fixture.
Disposable products are regenerated under evidence/output/. All fractions,
gcds, residuals and subsums are computed exactly.

| word and cuts | threshold | tail pairs | source trials | W_star minimum below threshold | centers of a minimizer |
|---|---:|---:|---:|---:|---|
| 27, (0,1,2) | 64 | 44414 | 18941 | 16 | (0,0,-1/2) |
| 27, (0,1,3) | 194 | 501020 | 296985 | 128 | (0,0,-3/16) |
| 27, (0,2,3) | 194 | 679893 | 1724485 | 144 | (-4/9,-2,-1) |
| regular ramp, (0,1,2) | 64 | 61025 | 0 | none | -- |
| shallow burst, (0,1,2) | 64 | 61025 | 0 | none | -- |

In the first three rows the found minimum is below the threshold, so it
is the GLOBAL minimum over all rational triples for those cuts, including
degenerate triples and zero links. Each reported minimizer has two nonzero
links and no proper zero subsum. At prefix 3 the two possible internal cuts
are both covered, so the minimum over all B=2 selected chains is 128.
In the last two rows the conclusion is only W_star>=64 for the specified
cuts. Their finite source integers are much larger than 64; this does not
refute any asymptotic assertion for one fixed source.

The exact minimizing primitive relations are respectively

    5103 + 81 - 64 - 5120 = 0,
    413343 + 6561 - 64 - 419840 = 0,
    129033 - 9 + 2048 - 131072 = 0.

Their common outside divisors h are all 1. Cleared residual pairs are
(2,-18), (16,-16), and (-27,27). The resulting margins N-log2 W_star
are 7, 8, and 15-log2(144). In particular the joint prices 16 and 128
beat the fully optimized two-center prices 89208/1415 and 4440/23 at the
same respective endpoints. This is a real finite benefit from retaining
one internal center, with its height paid, even without a large common
divisor. Thus adding such a center can improve the full primitive price.
It does not prove that an improving
choice can be repeated with bounded B on arbitrarily long prefixes.

The ramp and shallow-burst tests both reject every tail pair already at
(J2), before any source-center loop. All actual banks, including the large
original source, were retained; no smaller convenient realizer was substituted.

**Verification.** These are complete author proofs of finite coverage with
author-executed exact computations for the stated minima. The
[[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/word_returns/primitive_joint/center_chains/evidence/_index|evidence entry point]]
recomputes the covers and checks the individual minimizing directions.
No independent tier or infinite-history inference is asserted.
