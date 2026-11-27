---
name: theory/g0_cycles/L2942_distributed_ordinary_edit_rigidity/_proof
desc: "A minimum-based shared-arc recurrence and exact uniform binary six-edit exclusion."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2942_distributed_ordinary_edit_rigidity/_proof

***

Let x_i,y_i denote the two aligned positive odd integer cycles. Their
words are different. Equality at any aligned phase would force equality
of every subsequent state and exponent by the deterministic accelerated
map, so all aligned state differences are nonzero.

## The shared-arc recurrence

Set H_0=0 and H_(i+1)-H_i=f_i-e_i. Equal totals give H_K=0.
Its oscillation is at most D, the total downward exponent change.
At any cut the positive cyclic numerator of f is a weighted sum of
the source summands multiplied by 2^(H_j-H_cut). Consequently

    y_i <= 2^D x_i

at every phase. This comparison holds at rational scope as well;
the next step uses ordinary integrality.

On a common arc of L rows and total exponent E, subtraction gives

    2^E(y_end-x_end)=3^L(y_start-x_start).

The nonzero integer endpoint difference is therefore a multiple of 3^L.
Each ordinary step satisfies x_next+1<=(3/2)(x+1). Hence

    3^L <= abs(y_end-x_end) < 2^D x_end
        < 2^D (3/2)^L(x_start+1),
    L < D+log_2(x_start+1).                         (1)

Cut at x_0=m and divide the K rows into shared arcs separated by the
r changed rows. There are at most r+1 shared arcs. If
h=log_2(x+1) at an arc's start, then after that arc and its following
edited row, (1) gives

    h_next < alpha*h+(alpha-1)(D+1).

Thus Z=h+D+1 increases by a factor less than alpha at each such stage,
and that stage has L+1<Z rows. The final shared arc also has fewer
than its current Z rows. Adding the geometric bounds proves

    K < (log_2(m+1)+D+1)*(alpha^(r+1)-1)/(alpha-1).   (2)

For a binary source every loss is a change from two to one. There must
be a gain position because totals agree and the words differ. Therefore
D<=r-1, even if source-one positions also change. Substitution in (2)
gives the claimed binary bound. The all-height polynomial minimum bound
of L2921 makes its right side O(log K) for any fixed r; hence required
support grows without bound with K.

For K=2^t<2^65536 the finite minimum bound gives
log_2(m+1)<35+2t. Replacing alpha by the strict upper bound 8/5
and computing rational geometric sums gives these necessary supports:

| t | 12 | 20 | 40 | 80 | 160 |
| --- | ---: | ---: | ---: | ---: | ---: |
| r at least | 7 | 18 | 47 | 104 | 221 |

The first entry also uses the uniform seven-row conclusion below.

## Six changed rows cannot suffice for a nontrivial binary source

The elementary fixed-point equation excludes K=1. The general finite
remainder in the proof of L2912 excludes every nontrivial ordinary
presentation with 2<=K<2900. Thus it is enough to consider K>=2900.
Write n=2K-A for the number of source ones and X for its maximum.
A source-two step does not increase x+1, so

    X+1 <= (3/2)^n(m+1).

The cycle product gives A/K>log_2(3). Since 3^53>2^84,

    n < 22K/53.

If r<=6, then D<=5 and one circular shared arc has at least
L=floor((K-1)/6) rows. Both endpoint states lie below 32X, and the
shared-arc difference is a nonzero multiple of 3^L. It suffices to prove

    32*(3/2)^n*(m+1) < 3^L.                        (3)

For K<2^65536, the finite portion of L2921 gives
m<2^35*n*K/3. Put N=floor(22K/53). The following stronger exact
comparison implies (3):

    2^N > 32*(2^35*N*K+3)*3^(N-L-1).              (4)

The evidence verifies (4) at every integer 2900<=K<=3217.
Increasing K by 318 raises N by 132 and L by 53. The exponential
ratio improves by 2^132/3^79>64, whereas the polynomial factor grows
by less than two. Indeed (N+132)(K+318)<2NK at each base, and
the factors (1+132/N)(1+318/K) decrease thereafter. The added
constant 3 does not increase this ratio. These 318 bases and induction
prove (4) for the complete finite range.

For K>=2^65536, L2921 gives m+1<2^18433 K^6. Put
q=floor(K/318). Then L>=53q-1 and N<=132q+131, so

    3^L/(3/2)^N
      >= (2^132/3^79)^q * 2^131/3^132
      > 2^(6q-133).                               (5)

At q=3297, K<318(q+1)<2^21 and
6q-133>18438+126. Therefore the last quantity exceeds
32*2^18433*K^6 throughout that block. In every subsequent block,
the exponential lower bound grows by 64; the sixth-power upper bound
grows by ((q+2)/(q+1))^6<64. This proves (3) for every
K>=318*3297, in particular throughout the required infinite range.

In both ranges the shared-arc endpoint difference is strictly less
than 3^L, a contradiction. Thus r>=7. In the binary donor subfamily
whose gains and losses are all one, r=2ell, so ell>=4 and r>=8.
For general positive target compositions gains can concentrate, and
seven is the conclusion retained.

## Integrality and standing

The proof compares one pair of actual positive integer cycles.
Rational differences have no nonzero spacing of 3^L, so the finite
changed-forcing witnesses are not counterexamples. The 3x-1 cycle
product has negative logarithmic correction and does not meet the
positive L2921 hypotheses. Multiplier five changes both growth and
spacing. Negative 3x+1 cycles are outside the positivity assumption.

**Verification record.** Author proof using the exact scopes of L2921
and the general finite remainder in L2912. The unrestricted inequality
uses neither analytic input. The binary uniform corollary inherits
their author standing; no review or Lean warrant is asserted.
