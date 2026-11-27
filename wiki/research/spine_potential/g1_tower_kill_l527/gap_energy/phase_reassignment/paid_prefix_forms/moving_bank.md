---
name: research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/moving_bank
desc: Cheap-price finiteness remains open after exact clock telescoping and complete carry recognition.
tags: []
sources: []
created: 2026-10-28T02:10:00Z
updated: 2026-10-28T02:10:00Z
---

# research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/moving_bank

All logarithms are base two. Put alpha=log2(3), delta=1-3alpha/5.
An admissible free edge from a positive odd integer u is

    C=(-3^D u) mod 2^k, v=(3^D u+C)/2^k,

with k,D>=1, 0<C<2^k and v odd. For a=delta-c define

    lambda=k-log2 C, w=lambda-a k-epsilon*alpha D,
    V(u)=sup of sums of w over finite chains with k>=k_*.

The empty chain is allowed. All chains start at the same u. Concatenation
gives V(u)>=w+V(v) in the extended nonnegative reals, for any choice of
price. This does not prove finiteness or an adequate price.

## The required range and exact phase budget

For actual consecutive late pd anchors, complete carries give
k_i=G_i+d_(i+1), D_i=d_i+o_i, 0<A_i<3^o_i 2^(G_i-o_i) and
3d_(i+1)>2G_i. The
[[theory/g1_tower/L3865_pd_chain_clock_budget/_index|local margin and exact
phase telescope]] prove lambda_i>delta k_i and

    sum D_i=sum k_i+d_0-d_n-E, E=sum(G_i-o_i)>=0.

Thus one H1 tail has divergent priced partial sums whenever

    0<c<delta, 0<epsilon<c/alpha.                              (C)

The sufficient statement CF_good is the existence of c,epsilon,k_* in
this range such that V(u)<infinity for every positive odd integer u.
It implies L527, but remains open. It is a stronger free-chain hypothesis;
no claim of strict weakening is made. Finiteness restricted exactly to
hypothetical H1 paths is target-equivalent by contradiction and vacuity.

The loose assertion with merely positive c,epsilon is insufficient. Set
a=1/25, c=delta-1/25, epsilon=1, k_*=11. Every free edge satisfies

    w-(log2 u-log2 v)=-ak+log2(1/C+1/(3^D u))
                    <=-ak+log2(4/3)<=0,

because 2^11 3^25>4^25. Consequently 0<=V(u)<=log2 u. These parameters
are outside (C); using the forcing theorem with different parameters is
invalid.

For at most n edges, the complete positive staircase has height at most
2^K 3^P(u+n), where K=sum k and P=sum D. The fixed-dimensional input
consumed by [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452's
fixed-term inequality]] gives, at its inherited standing,

    sum lambda_i<=log2 u+eta[K+alpha P+log2(u+n)]+c(n,eta).

For eta<=min(a,epsilon), subtracting the price yields finiteness at each
fixed n. The constant remains uncontrolled as n grows. No new external
premise or uniformity in dimension is asserted.

## Exact failures of simple bounds

The correction log2(1+C/(3^D u)) need not be at most one. The free edge
u=v=1,D=1,k=10,C=1021 has correction log2(1024/3)>8. A globally valid
replacement retains the whole toll:

    w=log2 u-log2 v+(1-epsilon)alpha D-ak+h,
    h=log2(1/C+1/(3^D u))<=log2(4/3).                         (D)

Restricted to D<=theta k, if b=a-(1-epsilon)alpha theta>0 and
k_*>=log2(4/3)/b, this proves V_restricted(u)<=log2 u. It supplies no
unrestricted cheap-price theorem. Non-growing bank values alone are also
insufficient: u=v=1,k=149,D=94,C=2^149-3^94 has positive reward at
a=1/25,epsilon=1/1000, certified by 2^(960k)>C^1000 3^D. Repetition
gives V(1)=infinity for every k_*<=149 at those parameters. This does not
refute the existential cutoff in CF_good. A boundary-loop scan through
k=5000 has no larger positive example in its declared maximal-D domain.

No potential f(u)=b log2 u+constant works in (C). Exact unit edges with
D=1 and arbitrarily large k force b>=1-a. At fixed k, an arithmetic
progression of D with odd quotients forces b<=epsilon. These conflict in
(C). This is a restriction on that size-only family, not every arithmetic
potential. A positive transfer operator with edge weights 2^(s w), 0<s<1,
and a summable power measure u^(-t) also fails: for fixed k,u=1 and
D tending to infinity, its column contribution grows proportionally to
v^t 3^(-s epsilon D), unbounded when t>s epsilon. Summability needs t>1,
whereas s epsilon<1. An exceptional arithmetic measure is not excluded.

The exact boundary/interior split is

    3^D u<2^k iff v=1;
    v>=3 implies 3^D u>2^(k+1).

The middle interval would yield the forbidden even quotient two.
The test k>bit_length(3^D u) misses the equality case, including useful
near-boundary edges. Interior high-luck free cycles exist too:
u=v=3,k=65,D=41,C=3(2^65-3^41) is positive-reward at the same price.
It is not a divergent orbit. The deep fixture has 19 growing interior
rows, so a local ban on growing interior edges is false.

For rational or two-adic banks, the constant unit shape k>=3,D=1 has
fixed bank 1/(2^k-3) and a divergent positive priced sum in the cheap
range. It is not an integer. Clearing its fixed odd denominator changes
the repeated toll price and is not free.

## Unit congruences and the actual word

For k>=3, the order of three modulo 2^k is 2^(k-2), from
v2(3^(2^r)-1)=r+2 for r>=1. Hence a phase window shorter than that
order contains at most one D with 3^D u=-1 mod 2^k. This uniqueness
requires a phase window; a search with no D or k bound is not finite.

The exact census covers every odd 0<u<2^24, k_*<=k<=40 for
k_*=24,...,40, 1<=D<=24000 and 3^D<=2^(1000k), with C=1.
Inverse residues cover all possible first banks. Subsequent banks have
no size cutoff, and each trajectory is followed to its first missing
edge. The phase window is shorter than 2^22. A separate direct scan
agrees on u<256,D<64,8<=k<=14.

| Minimum clock | Initial edges | Longest path in the declared box |
| --- | ---: | ---: |
| 24 | 15775 | 2 |
| 25 | 8209 | 2 |
| 26 | 4241 | 1 |
| 30 | 306 | 1 |
| 35 | 16 | 1 |
| 37--39 | 1 each | 1 |
| 40 | 0 | 0 |

One longest path starts at 14804535 and uses (k,D)=(29,78),(24,2611).
It is not a two-row actual unit chain. Indeed, a complete actual stretch
with C=1 must have G=1: its last even letter contributes 2^(G-1).
Then o=0,D=d,d'=k-1. Successive actual unit rows therefore require
D_(i+1)=k_i-1, which the displayed free path violates. The deep fixture
obeys this coupling throughout. No unrestricted phase cutoff follows.

## Consistent depths and complete carry recognition

A free edge has no depth until one is assigned. A necessary numerical
envelope for actual pd stretches is

    G=k-d'>=1, o=D-d, 0<=o<=G-1, C>=2^(G-1),
    5d'>2k, 5d'<=5d+2k.                                      (E)

For an incoming integer depth interval [l,h], its exact propagated
interval for this declared envelope is

    lower=max(1,k-bit_length(C),floor(2k/5)+1),
    upper=min(k-1,min(h,D)+min(floor(2k/5),k-D-1)),

provided min(h,D)>=l and lower<=upper. This does not certify an actual
toll word. Whole free chains can pass (E) while failing the carry grammar.

The evidence retains depth-envelope beams from u=1 with
D<=2k_*, k_*<=k<=k_*+64, width 40 and at most 30 levels. For
k_*=40,160,320, their retained lengths are 30,30,29 and clocks
1736,5609,9814. Every retained score is positive by the exact comparison
2^(960 sum k)>(product C)^1000 3^(sum D). Local luck C^5<3^(3k)
also holds on the retained k_*=160 strong-envelope witness. These are
finite source-specific constructions, not an asymptotic refutation.

To recognize the actual word, start its exit chart at y=3^d u. At
position t, an odd letter sends y to 3y/2 and A to 3A; an even letter
sends y to (y+1)/2 and A to A+2^t. After G letters require the exact
endpoint y=2^d'v, phase D=d+o, clock k=G+d', and carry A=C. The
consecutive-pd requirements through this endpoint are

    3v2(y_t)-2t < 3d'-2G for each intermediate t,
    3d'<=5d+2G.

This is a finite-prefix recognizer, not a certificate about unexamined
future times. It accepts all 19 deep rows and both CRT rows with one
consistent initial depth. Every retained positive clock-price beam,
including the envelope witnesses, has no matching first actual row even
after all d<=D are considered. The two positive logarithmic-price
samples match one row and fail the next. The evidence checks these
specific witnesses; it does not claim to optimize over every beam.

## Complete consumers, source support and remaining input

The arithmetic consumer with full norm Phi, sum of selected heights S,
defect D and ell comparisons must obey

    cN<=ell*C_3(epsilon)+m log2 9+rho(N)+K_0.

This is a necessary compatibility condition at the inherited premise for
three-coordinate comparisons. A lower bound on C_3 cannot imply a lower comparison
count by dividing by that lower bound; the finite error terms cannot be
dropped. The condition does not prohibit informative finite cofactor tests
or prove the fixed triangle optimal in richer domains.

Likewise, positivity gives a lower bound on an intermediate original carry
T_j/2^K_j in terms of u_j. Its height above the prefix cut does not imply
erasure of a whole new interval: both moving interval endpoints matter.
L3613 blocks its literal-phase resource at its own stated scope, not every
changed-phase signed construction.

The live input is a finite cheap-price arithmetic super-solution on recognized
states (u,d), or the fully paid nonzero prefix forms in
[[research/spine_potential/g1_tower_kill_l527/gap_energy/phase_reassignment/paid_prefix_forms/general_forms|the alternate comparator]]. Each must
keep one original integer throughout. The exact complete word is meaningful
additional structure, but recognizing it alone does not prove the needed
bound. Source ranks, disjoint support and a favorable accumulated reset
remainder remain open in the capacity formulation.

The controls retain y=x-1 for negative toll and y=3x+1 for multiplier five,
with the latter's 2^d u=1 mod 3 condition. The exact phase telescope holds
on 72 seed-27 positive rows, 20 seed-5 negative-cycle rows, and 34/12
multiplier-five seed-7/seed-1 rows. The positive multiplier-three luck
coefficient is not imported into the other charts. Delta(7)=0 is preserved.
