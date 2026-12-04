---
name: theory/models_computation/source_elimination/L10022_joint_formal_nonabsorption/_proof
desc: "A real critical test separates source and donor signs; a cylinder measure preserves irrational rational-separation bounds."
tags: []
sources: []
created: "2026-10-29T03:00:00Z"
updated: "2026-10-29T03:00:00Z"
---

# theory/models_computation/source_elimination/L10022_joint_formal_nonabsorption/_proof

***

Use a formal variable Y and source x_0=Y-10. Its finite native
parity word defines an affine function of Y at every clock. For every donor,
its word is determined by the source word and the normalized relative relation

    u*(z+1)=v*(x+1)+g,
    u=3^max(-e,0), v=3^max(e,0).

The donor bit is the source bit XOR the parity of g. With integer source
letter b, the exact updates are:

    g even, b=1: (e,3g/2);
    g even, b=0: (e,(g+u-v)/2);
    g odd, b=1, e>=1: (e-1,(g+u)/2);
    g odd, b=1, e<=0: (e-1,3(g+u)/2);
    g odd, b=0, e<=-1: (e+1,(g-v)/2);
    g odd, b=0, e>=0: (e+1,3(g-v)/2).

A formal merger is the state(0,0), that is equality of affine functions,
not merely a coincident value at a chosen rational Y. The two extra initial
states are(-2,-27) for Y/9-5 and(-1,-18) for Y/3-10.


Consider the infinite word class

    w (OOE | OOOE) (OOE | OOOE) ...,
    w=OOOO OOE OOOE OOOE=111111011101110.

For the two block maps

    F_2(x)=(9x+5)/8,       F_3(x)=(27x+19)/16,

their inverse contractions preserve I=[-5,-19/11]. Every infinite block
word therefore has a real critical source whose values at block
boundaries stay in I. Pulling back w gives a real test Y_* with
source x_0=Y_*-10. At clock four the critical value is still in I, so

    665/81 <= Y_* <= 7891/891 < 9.

The source W=x+1 is strictly negative at all intermediate times as well:
O multiplies W by3/2, and each E ends at another boundary in I. This
real test is not identified with the 2-adic source or with3^A.

For the formal donors Y/9-5 and Y/3-10, exact relative transport
along w gives respectively

    (e,g)=(-6,796),        (e,g)=(-5,67)

at clock15. Neither relative state is(0,0) at any earlier clock.
At clock15, W_x lies in[-4,-8/11], hence both donor W values are
positive; the latter is at least63/243=7/27. Every subsequent affine
donor O or E preserves positivity. A formal merger would be an identity
of affine functions of Y, and evaluation at Y_* would equate opposite
signs. Thus neither donor can formally merge on any of these words.

Every power donor3^dY-1 also has positive W at Y_* initially and forever,
so the same argument excludes every integer d. The word class avoids
the whole power bank and these two additional donor formulas. No such
claim is made for all other negative-cycle donors or all affordable heads.

The [[theory/models_computation/source_elimination/L10007_rational_separation_blockers/_index|cylinder-measure rational-exclusion argument of L10007]] survives this
fixed15-letter prefix. Give the two blocks probabilities2^(-3s) and
2^(-4s), with2^(-3s)+2^(-4s)=1. A cylinder specifying m letters has
mass at most2^(-s(m-18)). Exclude the ball around each reduced rational
rho of odd denominator and height H at depth floor(8 log2 H)+35.
There are at most4H+1 such reduced rationals of exact height H. Thus the
removed mass is at most

    2^(-16s) * sum_(H>=1) (4H+1)*H^(-8s)
      <= 2^(-16s)*5*(1+1/(8s-2)) < 11/12.

For the strict inequality use s>719/2500, 2^23>24^5 and
5*(1+625/188)<22, as in the re-derived argument of L10007.
A positive-mass remainder has dimension at least s and
satisfies

    v2(Y-rho) <= 8 log2 H(rho)+34

for every such rational rho. This selected remainder is irrational.
Thus logarithmic separation and the relative transition rules alone do
not force formal absorption, even for these two donor formulas whose
entrances are affordable on the positive family. A positive-payment
argument still has to use that actual family. No positive integer
counterexample is constructed.


## Interpretation

The two affine formulas have positive, originally affordable entrances on
the prescribed integer family by
[[theory/models_computation/source_elimination/L10021_discounted_native_entrances/_index|L10021]].
That is contextual information, not a positivity premise for this construction.
Here the source belongs to a space of formal words and its selected irrational
2-adic realizations. The real Y_* is solely a test for affine identities;
it is never substituted for an actual positive original.

The result therefore obstructs formal absorption from the transition rules
and the stated rational-separation inequalities alone. It does not refute
payment for any positive original, or absorption by other affordable donor
formulas. No controls are claimed to satisfy the 3x+1 entrance identities.
