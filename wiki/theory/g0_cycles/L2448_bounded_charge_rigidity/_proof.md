---
name: theory/g0_cycles/L2448_bounded_charge_rigidity/_proof
desc: "Conductor divisibility and reduction modulo the dyadic block scale force constant bounded digits."
tags: []
sources: []
created: 2026-10-27T17:02:28Z
updated: 2026-10-27T17:02:28Z
---

# theory/g0_cycles/L2448_bounded_charge_rigidity/_proof

***

For w=(a_0,...,a_(K-1)), use

    N(w)=sum_i 3^(K-1-i)2^(sum_(j<i)a_j),
    D(w)=2^(sum_i a_i)-3^K.

An ordinary integer fixed point of its affine word map requires
D(w) to divide N(w). If source block i has charge d_i among the
q_j, complete composition gives

    N(source)=n S_t+e W,
    W=sum_(i=0)^(t-1)d_i b^i c^(t-1-i),
    D(source)=(b-c)S_t.

Hence S_t divides eW and, by coprimality, W=j S_t for an integer
j. The ratio W/S_t is a positive weighted average of the d_i,
so j lies between their minimum and maximum. Thus

    sum_(i=0)^(t-1)(d_i-j)b^i c^(t-1-i)=0.                 (1)

Reduction modulo b, using gcd(b,c)=1, gives b dividing d_0-j.
But |d_0-j|<b, so d_0=j. Remove that term and divide (1) by b;
the same argument gives d_1=j. Induction forces every d_i=j.
This is an exact digit argument, not a statistical assertion.

The chosen block numerators are therefore identical. For fixed k,a,
a positive exponent word is determined by its numerator: when k>1,
subtract 3^(k-1) from N and take the two-adic valuation to recover
the first exponent, divide by that power of two, and repeat. The
last exponent follows from a. For k=1 it is a itself. Thus all
chosen blocks are identical, as claimed. In particular, a primitive
cycle cannot have such a presentation with t>=2.

The only ordinary-source input is D(source)|N(source) for that
one closed integer orbit. Rational fixed points, separate local
congruences and arbitrarily long positive open paths do not supply it.

## Nonconstant run patterns

Let the alphabet contain every ordering of r P-blocks and s Q-blocks,
and every word obtained from one of those by replacing one P by J.
Every block word has k=2r+3s and a=3r+5s. Every numerator is odd,
so use e=2 and n equal to the least numerator. The factor S_t is
odd, giving the required coprimality at every t.

The least numerator occurs at P^r Q^s with no replacement. For
the greatest, put all Q first, then J, then the remaining P:

    U_min=P^r Q^s,       U_max=Q^s J P^(r-1).

To check these extrema, swapping PQ to QP increases the two-block
numerator by 48; swapping JQ to QJ increases it by 58; swapping
PJ to JP increases it by 2. Embedding any such swap multiplies
its difference by positive prefix and suffix weights. Replacing
P by J also increases the numerator. These exchanges sort each
word in the asserted direction.

One has N(P^r)=5(9^r-8^r) and
N(Q^s)=(23/5)(32^s-27^s). Composition and the first P replacement
in Q^s P^r therefore give the exact charge width

    (N(U_max)-N(U_min))/2
      =(24/5)(9^r-8^r)(32^s-27^s)+32^s9^(r-1).            (2)

If (2) is less than b, the digit theorem applies. With
alpha=(9/8)^r and beta=(27/32)^s, the ratio of (2) to b is

    (24/5)(alpha-1)(1-beta)+alpha/9.                       (3)

For r=1 this is 3(1-beta)/5+1/8<29/40<1, and the conductor
is positive for every s>=1 because (9/8)(27/32)=243/256<1.
For r=2 positivity begins at s=2; (3) increases with s, and its
exact value at s=6 is 65667497352/68719476736<1.
For r=s=3, the width is 16283544<16777216=b and the conductor
is positive. This proves the named unbounded and finite parameter
ranges without extrapolating a census.

For example r=s=2 gives eighteen complete blocks. Their least and
greatest numerators are 148813 and 215389, so the width is
33288<65536. They include PPQQ, PQPQ and JPQQ. Any mixture of
these, or of the full eighteen-block alphabet, is excluded at every
block count. Individual P and Q runs can vary; the condition is
on complete equal-total blocks, not on equal individual runs.

## Scope, failed extension and controls

The width cannot be dropped from the digit argument. For two formal
charges (0,b+c), one has S_2=b+c and W=b(b+c), so S_2 divides
W although the digits differ. This is a counterexample to the
arithmetic inference without its width premise, not an ordinary
3x+1 countercycle or a pair of asserted exponent-word numerators.

Arbitrary unequal-total blocks need not have the factor S_t at all.
Regrouping into equal-total blocks helps only when the actual source
admits that partition and the resulting charge width and coprimality
are proved. Neither condition is imposed on an unhandled source.

The arithmetic proof is sign-blind. Replacing +1 by -1 negates
the numerators and reverses the charge interval, preserving its width.
For an odd multiplier m, use c=m^k and require gcd(e,S_t)=1
for that c. The positive 3x-1 cycles through five and seventeen
and 5x+1 cycles through thirteen and seventeen remain literal in
the evidence. The P/J/Q application uses multiplier three in
its numerator extrema. It supplies no whole-target sign separation.
