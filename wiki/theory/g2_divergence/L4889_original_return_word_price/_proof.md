---
name: theory/g2_divergence/L4889_original_return_word_price/_proof
title: "Whole-prefix repetition and inverse-insertion prices"
desc: "Elementary original-source valuation proofs and their actual return-word applications."
tags: []
sources: []
created: 2026-10-28T08:38:29Z
updated: 2026-10-28T08:38:29Z
---

# Whole-prefix repetition and inverse-insertion prices

***

Use T(x)=x/2 for even x and (3x+1)/2 for odd x.
For the paired applications, X_t=T^(t+1)n, Y_t=T^t h,
h=(n-1)/2, a=s_n(t+1)-s_h(t), p=3^max(a,0), q=3^max(-a,0),
and c=q(X+1)-p(Y+1). The general fixed-word price below does not
require the paired application.

## Fixed-word price

Let h be one ordinary companion source. Suppose its prefix of length t
has affine data

    2^t Y_t = 3^s h+B.

Let a word w of length L and weight r>=1 have map

    F_w(y)=(3^r y+C)/2^L.

Set

    D=2^L-3^r,       rho=C/D,
    kappa=(B-2^t rho)/3^s,
    M=D(3^s h+B)-2^t C=D*3^s*(h+kappa).

D is nonzero and odd, and M is an integer. The number -kappa is
the pullback through the WHOLE original prefix of the word's local
fixed point rho. If w occurs R consecutive times starting at t, then

    D Y_(t+LR)-C = (3^r/2^L)^R (D Y_t-C),
    2^(t+LR) divides M.                                      (10)

Indeed the first identity is the affine fixed-point identity iterated
R times; multiply by 2^(t+LR), substitute the original prefix, and use
that 3^(rR) is odd. If M is nonzero, this gives

    t+LR <= v2(M)=v2(h+kappa) <= log2|M|.                    (11)

Here the middle equality uses that D*3^s is odd. The last bound is
on the integer M, not on a rational numerator with factors silently
discarded. If M=0, then Y_t=rho and F_w(Y_t)=Y_t; an actual occurrence
of the word makes h eventually periodic. Thus M cannot vanish for a
divergent H1 companion.

This is a fixed-original repetition price. It does not assert
that every new period must expose a new source bit. For the expanding
family in the linked research argument, the entire prefix gives

    kappa=1116403817/387420489,
    2^(27+3R) divides 387420489*n_R+1845387145.               (12)

The quantity on the right is positive and fixed when n_R is fixed, so

    27+3R <= v2(387420489*n_R+1845387145)
           <= log2(387420489*n_R+1845387145).

The evidence gives consecutive-copy bounds exactly 2,2,4,8,16,32,64.
The first source repeats after its last nonzero binary digit, which
does not contradict (12). For this word pattern the infinite formal
original is

    n_infinity=1-2*kappa=-1845387145/387420489 < 0.

In particular its indefinite extension cannot be an ordinary positive
source. Also n_R >= (2^(27+3R)-1845387145)/387420489, so the
arbitrary-R finite originals necessarily grow. This is a precise
source-dependent statement, not an ordinary-source occurrence theorem.

A finite set of pulled-back centers kappa, none equal to -h, gives a
finite upper bound on v2(h+kappa). Hence those same centers cannot
supply cofinal occurrences, even of a single copy at times t tending
to infinity. A finite list of LOCAL return words does not supply such
a finite set of original centers: B,s,t change with the prefix.

Standing: (10)-(12) and the finite-original-center consequence are
PROVED. A budget for changing original centers is OPEN.

## Inverse insertion

Next try an arithmetic operation instead of summing changing charges.
For an actual return of the same (a,c), the input and companion loop
words have the same length and weight. Their common affine slope
preserves the paired line. Keep the original prefixes and insert j
inverse copies of the loop. The candidate original companion and
original input are

    h_j=(2^L/3^r)^j*(h+kappa)-kappa,
    n_j=2h_j+1.                                             (14)

These formulas follow by pulling F_w^(-j)(Y_t) back through the
unchanged companion prefix. The paired line gives the corresponding
input formula. Odd-denominator rational inverses have the prescribed
parities, so the candidate pair follows the old prefixes and j inserted
loops into the original pair at time t. If it is a positive ordinary
pair, common future would preserve divergence and H2 of the input.
No preservation of those properties is claimed for a nonintegral pair.

For an expanding loop, 3^r>2^L and h+kappa>0 imply h_j<h. Thus
this can lower the rational original; its direction is not the
obstruction. The two n=17023 loops in the linked research argument are contracting, so their inverses
instead increase h and do not offer this descent.

There is a whole-prefix integrality obstruction when
v3(kappa)=-d<0. Since h is an ordinary integer,

    v3(h+kappa)=-d,
    v3((2^L/3^r)^j*(h+kappa))=-d-rj,
    v3(h_j)=-d-rj < 0,       j>=1.                          (15)

The last equality holds because the two summands in (14) have unequal
ternary valuations. Also v3(n_j)=v3(h_j)<0. Consequently no number
of these inverse-loop insertions is an ordinary-source operation.
Checking integrality only at the late endpoint would miss this
original-prefix price.

For the repaired expanding family, d=18 and r=2. Its first original
n=357917631 has the strictly smaller positive candidate

    n_1=1109316987144545327/3486784401,

whose denominator is 3^20. The checker verifies both rational paths
merge as asserted, for j=1 through 6. Equation (15), rather than the
finite sample, excludes every positive j for this family. The raw
n=5535 loop has d=17 and the same obstruction.

Standing: the rational joining operation and the conditional
all-j integrality obstruction are PROVED. This descent fails for
the tested expanding family. Loops with a different pulled-back
center, or operations changing the earlier prefix, are outside
(15); the actual ordinary supplier is still OPEN.

## Controls and verification

For 3x-1 the cycle 5,7,10 has word110, L=3,r=2,C=-5,
D=-1,rho=5. Its M=0, so the nonzero-price bound allows its
indefinite repetition. For 3x+1 that word instead has rho=-5.
Replacing 3 by 5 gives the analogous algebra and no convergence
conclusion. In the inverse-insertion obstruction, v3(2h_j+1)=v3(h_j)<0
as well, so the original input candidate is also nonintegral.

**Verification record.** This is an author proof, with no independent
review or external theorem premise. Exact arithmetic checks cover the
finite instances described in the evidence index. The source-dependent
changing-word supplier is not proved.

The [[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/variable_gap_original_preparations|preparation argument]] supplies the literal expanding family and the two changing-window controls.
