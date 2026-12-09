---
name: theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_proof
desc: |
  Native odd-lattice strips pay clock changes; first-block congruence projection pays low Fourier conductors.
tags: []
sources: []
created: 2026-10-29T00:50:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/models_computation/moving_height_blocks/L9782_native_phase_reduction/_proof

***

The moving-height block B stops at the first accumulated valuation
strictly exceeding the source height, or at 1, with 1 absorbing. For h>=71
let E_2(h) and the core be as on the claim card. Throughout, every native
boundary is compared with the same original x. Put
rho=29/30, epsilon=2^-44, W_0=2^(h-1),
lambda=(1+sqrt(3))/(2sqrt(2)), and K_h=(49/18)W_0 rho^(2h).
The quantities with hats below are explicitly defined auxiliary inventories.

The input local carry bound and sharp clock formula are supplied by
[[theory/models_computation/moving_height_blocks/L9778_high_odd_count_tail/_proof|the explicit carry corollary]]
and
[[theory/models_computation/moving_height_blocks/L9733_source_carry_bounds/_index|the sharp source carry bound]].

## First-clock strips

Let h>=71. For an actual x in E_2(h), write

    y=B(x)=(3^t x+C)/2^A,  z=B(y),
    H=floor(log2 y),  H0=floor(log2(3^t x/2^A)).

Let D_h be the subset with H!=H0. Then the following is PROVED at
author scope:

    sum_(x in D_h) sqrt(z/x) < K_h/128.                  (clock-payment)

This is a native bound on one actual integer at a time. It does not
claim that D_h is empty.

The sharp first-block clock bound gives C/3^t<=gamma(h,t), where

    gamma(h,t) = [3^(t-1)+2^(h-t+2)(3^(t-1)-2^(t-1))]/3^t
               <= [1+2^(h-t+2)]/3 < 2^h,
    1<=t<=h+1.

If H!=H0, a dyadic threshold lies between the homogeneous and full
first endpoints. For some integer K, necessarily

    x in [2^K/3^t-gamma(h,t), 2^K/3^t).                 (strip)

For fixed t these centers double. Put L=2^h, which is even. For any
gamma<L, their strips contain at most gamma/2+1 odd integers of [L,2L).
Here is the endpoint argument, including a possible wrap across the
source height interval. Let a be the unique center in [L,2L). Only
the centers a and 2a can contribute. If only a contributes, one interval
of length at most gamma gives the stated count. If 2a also contributes,
write d=a-L; then 0<=d<gamma/2. The lower piece is [L,L+d) and the
upper piece is [2L-(gamma-2d),2L). Because L and 2L are even, their
odd counts are at most d/2+1/2 and (gamma-2d)/2+1/2 respectively.
Their sum is at most gamma/2+1. This use of the odd integer lattice
is why two independent interval-rounding errors are unnecessary.

Consequently, for each t, at most

    7/6 + (2/3)2^(h-t)

actual originals can belong to D_h. Dropping valuation and second
survival constraints only enlarges this count.

## Pay the full two-block weights

The retained local carry corollary gives delta_1,delta_2<epsilon on
the two actual surviving blocks. Let L3=log2(3). Then

    y<(1+epsilon)3^t,
    z<(3/2)(1+epsilon)y^L3.

The latter follows from the second clock: u<=H+1 and D>=H+1 give
z<(1+epsilon)(3/2)^(H+1)y <= (3/2)(1+epsilon)y^L3.
Use 3^200<2^317 and (317/200)^2/2<201/160 to obtain

    sqrt(z/x) < (4/3) 2^((201/160)t-h/2).                (strip-weight)

For the constant, sqrt(3/2)<5/4, (1+L3)/2<2, and
15(1+epsilon)^2<16 imply
sqrt(3/2)(1+epsilon)^((1+L3)/2)<4/3.

Multiplying the odd-lattice count by (strip-weight) and summing
t=1,...,h+1 bounds the weight by

    (14/9)2^(-h/2) sum_t 2^(201t/160)
      +(8/9)2^(h/2) sum_t 2^(41t/160)
    < (40/3)2^(121h/160).                              (strip-sum)

For explicit constants, q=2^(41/160) satisfies 19/16<q<6/5:
19^160<2^681 and 2^41*5^160<6^160. Summing the two geometric
series, with ratios 2q and q, bounds their coefficients by
1064/165 and 304/45; their sum is less than 40/3.
For each ratio r>1 write r^2/(r-1)=r*(r/(r-1)); use its upper
bound for the first factor and its lower bound for the decreasing
second factor. This gives exactly the two displayed rational constants.

Finally (strip-sum)<K_h/128 for every h>=71. At h=71 this is the
exact integer inequality

    61440^160 * 30^(320*71)
      < 49^160 * 2^(39*71) * 29^(320*71).

The right-to-left ratio grows with h because
2^39*29^320>30^320. Both integer checks pass. This completes the
unbounded proof; the finite computation is not its height induction.

## Common original intervals

Remove D_h temporarily. Every remaining actual E_2 source has H=H0>=h.
Its two multipliers necessarily obey the relaxed power guards

    (2^44+1)3^t >= 2^44*2^A,
    (2^44+1)^2 3^(t+u) >= 2^88*2^(A+D).                (relaxed)

No exact replacement of survival by homogeneous expansion is asserted.
These are necessary upper-cover conditions, using both local carry
bounds. Extra accepted words are harmless for the upper bound.

Fix h,t,A,H,u,D, with A>h, D>H and H>=h. Every word pair in this
count group now has the SAME original interval

    I=[2^h,2^(h+1)) intersect
      [2^(A+H)/3^t, 2^(A+H+1)/3^t).                    (common-I)

Its first proper odd positions choose t-1 members of {1,...,h}; the
second choose u-1 members of {1,...,H}. Their multiplicity is
binom(h,t-1)binom(H,u-1). With K=t+u, E=A+D, M=2^(E+1), full
composite C, and a=sqrt(3^K/2^E), each pair contributes

    a N,  N=#(I intersect (r+M Z)),
    r=(2^E-C)3^(-K) mod M.

Let Qhat be the sum of these native residue inventories over (relaxed),
and Vhat the sum of a*length(I)/M over the same words. Define the core
restriction from the ORIGINAL first h parity bits, exactly as before.
If the last proper first odd position is h, their count is k=t-1;
otherwise k=t. The respective word multiplicities are
binom(h-1,t-2) and binom(h-1,t-1). They can be kept separately.

For every good actual core source, its actual two words occur here with
their original source, carry, and native residue. Thus

    W_core <= W_(core intersect D_h) + (1+epsilon)Qhat_core. (cover)

The auxiliary inventory is NOT B^2 on all of its admitted originals:
on an extra source its second clock can be H0 rather than its actual
first endpoint height. The payment and the exact injection of the good
sources justify its use as an upper cover. They do not identify those
extra paths with actual moving-height blocks.

## Exact first-block projection

For each fixed count group let P(ell)=sum_words exp(2*pi*i*ell*r/M).
The group weight a is constant, and I is its common half-open original
interval. Here and in Fourier formulas i denotes sqrt(-1).

Put M1=2^(A+1). Modulo M1, every pair
residue reduces to its first-word native residue r1. The second word
does not change it. Let

    F_I(ell)=sum_(n in I intersect Z) exp(-2*pi*i*ell*n/M).

The native group count is M^-1 sum_ell F_I(ell)P(ell). Its part over
ell=j*M/M1, 0<=j<M1, is exactly

    2^-D binom(H,u-1) sum_first # (I intersect (r1+M1 Z)). (projection)

This follows from finite Fourier orthogonality. It includes the principal
character and every character of conductor at most M1, in particular
the parity and quarter-modulus characters. It is nonnegative.

Let Lhat_core be the weighted sum of (projection), and define Rhat_core
as the remaining signed high-conductor sum. This gives the exact identity

    Qhat_core=Lhat_core+Rhat_core.                     (low-high)

There is no triangle inequality in this identity. Source intervals and
first native residues remain in both terms.

The following unbounded bound is PROVED at author scope:

    0<=Lhat_core<=Lhat_all < (3/2)W_0 lambda^(2h), h>=1. (low-payment)

Each original has one raw first block word and one homogeneous
endpoint height H0, so it contributes at most once to the first-word
inventory. To prove the bound, fix such a first-word original in (common-I). The
second-word part of (projection), summed over u,D, is a deliberately
defined geometric reference of moment a0 lambda^H, with H>=h.
Here a0=sqrt(3)/(2sqrt(2)-1): its word probabilities are 2^-D,
its odd count is 1+Bin(H,1/2), and its total valuation is H+1+R,
where Pr(R=r)=2^(-r-1) independently. Summing the two elementary
moments gives the displayed value.
Removing its relaxed guards only increases it. The first word is still
native. If k is the number of ones in its first h shortcut bits, then
t<=k+1 and A>=h+1 give

    sqrt(3^t/2^A) <= sqrt(3/2) sqrt(3^k/2^h).

The initial native parity bijection gives exactly binom(h-1,k-1)
originals of each k. (This is the classical parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.) Summing over all first originals, including any
extra ones admitted by dropping the guards, proves

    sum_first sqrt(3^t/2^A)
      <= b1 W_0 lambda^h,  b1=3sqrt(2)/(1+sqrt(3)).

Here the harmless raw first clock can be continued through 1 for extra
sources; actual E_2 sources never absorb. Since
a0*b1=3sqrt(6)/[(2sqrt(2)-1)(1+sqrt(3))]<3/2, the result follows.
The last inequality is equivalent to 1+sqrt(3)<2sqrt(2).
Thus the observed dyadic resonances are paid without assuming their
cancellation or converting the native second word into a random one.

## The sufficient residual bound

It remains an open problem to prove

    Rhat_core(h) <= (6/5)W_0 rho^(2h), h>=71.             (HIGH)

Under this hypothesis, the cover and low-conductor bounds give

    W_core < [(27/10)(1+epsilon)+49/2304]W_0 rho^(2h)
           < (49/18)W_0 rho^(2h)=K_h.

The strict last comparison is the rational inequality
(27/10)(1+2^-44)+49/2304<49/18. This proves the implication only.
The constants lambda<29/30 and a0^2<9/10 follow from
sqrt(3)<782/450 and sqrt(2)<17/12 respectively, where
a0=sqrt(3)/(2sqrt(2)-1).

## Scope and verification

The first-clock strip proof uses odd integer originals in [2^h,2^(h+1)).
The projection retains the native first-word residue. Only its deliberately
defined second-word reference has a geometric law. Extra paths in Qhat
need not follow the actual second block clock; the paid-exception injection
justifies the upper cover and does not identify those extra paths as B^2.

The multiplier 5 has half-moment factor (1+sqrt(5))/(2sqrt(2))>1, so
this decay argument does not carry over to 5x+1. The projection identity
itself is not sign-sensitive. The 3x-1 small cycles invalidate the ordinary
finite convergence base used by the separate whole-target sketch. No
native control is claimed to converge by this reduction.

The [checker](evidence/_index.md) replays the exact constants, finite strip
geometry, complete small common-interval trees, independent core originals,
and first-modulus residue projection. These checks support the stated
constructions; they do not prove HIGH. The proof is author-recorded,
without independent or formal verification.
