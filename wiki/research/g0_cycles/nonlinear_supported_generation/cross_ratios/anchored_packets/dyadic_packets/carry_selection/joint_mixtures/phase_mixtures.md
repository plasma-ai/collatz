---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/phase_mixtures
desc: "Automatic integer descent from positive phase moments, its binary obstruction and guarded coarse repairs."
tags: []
sources: []
created: 2026-10-28T21:00:00Z
updated: 2026-10-28T21:00:00Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/carry_selection/joint_mixtures/phase_mixtures

***

For a positive-letter word w=(a_1,...,a_l), write A=sum a_i,
s_i=a_1+...+a_i, X_w=2^A, Y_w=3^l,
C_w=sum_(i=0)^(l-1) 3^(l-1-i)*2^s_i, and D_w=X_w-Y_w.
Then T_w(x)=(Y_w*x+C_w)/X_w and
C_(uv)=Y_v*C_u+X_u*C_v. An ordinary positive cyclic source has
D_w>0 and D_w|C_w. Native offset k means the map (3x+k)/2^a;
its fixed point is k*C_w/D_w. A rational fixed word or an ordinary
open window does not supply an ordinary cyclic source.

Fix an actual primitive ordinary cycle x_j, j modulo l, with exponent word
w=(a_j), total A, conductor D=2^A-3^l, and maximum M. Choose weights
alpha_j>=0, sum alpha_j=1, in Z[1/6], with at least two positive weights.
Let

    S_i(j)=a_j+...+a_(j+i-1).

Suppose there are integers B_0=0,B_l=A, with B_(i+1)>B_i, satisfying

    sum_j alpha_j*2^S_i(j)=2^B_i       (0<=i<=l).

Define

    alpha_(i,j)=alpha_j*2^(S_i(j)-B_i),
    z_i=sum_j alpha_(i,j)*x_(i+j),
    b_i=B_(i+1)-B_i.

Every row of alpha_(i,j) sums to 1. The actual source rows give

    3*z_i+1 = sum_j alpha_(i,j)*2^a_(i+j)*x_(i+j+1)
              =2^b_i*z_(i+1).

The weights and source phases return after l steps, so z_l=z_0. Also
z_i belongs to Z[1/6]. Its literal rational target word has the same total
clock (l,A), hence its reduced denominator divides D. Since gcd(D,6)=1,
z_i is an integer. The odd carry of each rotated target word and odd D give
oddness, so every displayed exponent is exact. Every z_i is a strict convex
combination of at least two distinct source states; consequently

    min(X)<z_i<M.

For a nontrivial source this target is nontrivial and has smaller maximum.
This proves a conditional supplier, with automatic ordinary integrality and
strict maximum comparison. It does not prove the moment equations have a
nontrivial solution on an arbitrary source and does not pay frozen support.
The use of one ordinary cyclic source is exactly the Z[1/6] integrality step.
A rational source instead leaves its odd denominator in place.

For a multiplier q, the analogous automatic payment requires denominators
supported on 2 and q. This distinction matters to the controls: native
5x+1 F13 maps to F17 with initial weights (4/5,1/5,0), while the triadic
smoothing of F17 does not give an integer target for multiplier five.

## Valuations one and three

If every source exponent is 1 or 3, set

    z_i=(2*x_i+x_(i+1))/3  when a_i=1,
    z_i=(x_i+2*x_(i+1))/3  when a_i=3,
    b_i=(a_i+a_(i+1))/2.

Checking the four adjacent exponent pairs proves
3*z_i+1=2^b_i*z_(i+1). The sums of the b_i and a_i agree. Each z_i lies
in Z[1/3], and periodicity puts its denominator in D, which is coprime to 3;
therefore all target states are odd integers. The convex formulas put every
target state strictly inside the source extrema. Thus a least-maximum
nontrivial ordinary cycle cannot have all valuations in {1,3}.

This is a genuine conditional source construction at arbitrary period, not a
finite word census. It is NOT a proof that no {1,3} cycle exists without the
least-maximum hypothesis: the smaller target may have valuations in {1,2,3},
and the main problem's remaining class is still hard. No support supplier is
claimed. For instance the native offset-5 cycle (19,31,49), word 113, maps to
(23,37,29), word 122, adding primes 23,29,37. Two longer native tests are reconstructed by the evidence, including an all-{1,3} word with normalized minimum above 5.
All native 3x-1 controls remain compatible, since their nontrivial words have
an exponent 2. Positive ordinary 1 has exponent 2 as well.

## Binary obstruction and exact moment tests

For a primitive word with every exponent in {1,2}, the moment construction
above admits no nontrivial nonnegative mixture, over any coefficient field.
Indeed, at each step the target power 2^b_i is a convex average of 2 and 4.
It must be an endpoint. Therefore every positively weighted source phase has
the same exponent at that step. The same is true at every step, making all
supported phase words identical; primitivity leaves only one phase.

This refutes universality on primitive binary words as a combinatorial
statement; it is not an ordinary positive-cycle counterexample. The existence
of an ordinary nontrivial binary cycle remains unresolved here. The obstruction
applies to synchronous phase mixing, not to coarser literal packet matching.

Exact full-clock tests also found no nonrotation nonnegative mixture for
w=1111312123 (4995 nonrotation target words) or w=11111152 (784 targets).
For w=(1,1,1,1,3,1,2,1,2,3) and v=(1,1,3,1,1,1,3,2,1,2),
the unique synchronous weights are

    (464,-228,173,-45,109/2,-210,107,-48,131/2,-112)/221,

so it fails both positivity and the allowed denominator condition. It cannot
be justified by calling its full synchronous representation a convex mixture.
The binary word 12122 has no nonrotation mixture among its 30 target words,
as the general binary proof predicts. These are complete moment-matrix tests on the stated words only.

## Coarse matching and peak guards

At the common block clock (3,5), words 212 and 221 have carries 29 and 37.
Their mixture with weights 3/4,1/4 has carry 31, exactly the word 131:

    (3*C_212+C_221)/4=C_131.

If source phases supply those two blocks, this is a literal packet between
the corresponding quarter-weighted endpoints. It escapes the synchronous
restriction. Endpoint matching does not bound its interior maximum.

The ordinary source window

    1915,2873,2155,3233,2425,1819,2729  (word 121221)

gives the two donor blocks starting at phases 1 and 3. The target is

    2963,4445,1667,2501  (word 131).

Every exponent and both weighted endpoints are exact, but the target maximum
4445 exceeds the source maximum 3233. This is an actual ordinary failure of
using only the coarser boundary averages as a peak certificate.

A tested repair charges the peak to two earlier source contractions. Suppose
each donor input x,y is preceded by two source exponents 2. Those earlier
states are (16*x-7)/9 and (16*y-7)/9. With z=(3*x+y)/4, their weighted
average is (16*z-7)/9. The largest state of target block 131 is
(3*z+1)/2 for z>=5, and

    (16*z-7)/9 - (3*z+1)/2 = (5*z-23)/18 > 0.

Thus those preceding states pay a strict peak bound. This holds for all
eligible ordinary source values, rather than only at a sampled input.
An actual source window realizing both guards is

    1550209,1162657,871993,653995,980993,735745,
    551809,413857,310393,232795,349193,

with word 2221222221 and donors at indices 2 and 7. Its target is
(757459,1136189,426071,639107), word 131. The source and target maxima
are 1550209 and 1136189. Both endpoint matching and all valuations are exact.
This repairs the local peak failure; it does not yet close a target.

Fixed quarter-weight paired-phase assembly was tested on four cyclic rational
source words. Every source rotation, partner shift and packet length at most
one source period was considered. Clock equality, actual carry decoding,
positive target intermediates and strict complete peak were all required.
The resulting finite packet graphs were checked for directed cycles, allowing
arbitrary winding within this packet set. No closed selection was found:

| Source word | Clock-return candidates | Literal packets | Strict-peak packets |
|---|---:|---:|---:|
| 12122 | 60 | 21 | 14 |
| 2221222221111 | 676 | 164 | 160 |
| 1212121221222 | 1052 | 274 | 186 |
| 1111312123 | 306 | 46 | 46 |

All four rational sources have minimum above 5. The second word contains the
guarded local patterns; nevertheless its accepted packets do not close.
This is an exact failure for these specified packet dictionaries, not a
refutation at unbounded packet length or of ordinary-source forcing.
