---
name: theory/g1_tower/L10567_proportional_gap_odd_value_class/_proof
desc: An explicit nonempty parity class has an exact nonzero original-bank value on two cofinal order progressions.
tags: []
sources: []
created: '2026-10-29T00:00:00Z'
updated: '2026-10-29T00:00:00Z'
---

# theory/g1_tower/L10567_proportional_gap_odd_value_class/_proof

Let a be 3 or 5 and eta be +1 or -1. All valuations are dyadic;
v20 denotes twenty times the valuation normalized by v2(2)=1. Use F=Q(t), t^20=2,
O=Z[t], q=t^26/a, beta=a/2, z0=t^295/a^11, z1=t^275/a^10.
The projection is pi(c)=c_0+c_3+2(c_8+c_11+c_15+c_16).
Write Theta(z)=sum_(k>=0) q^(k(k-1)/2) z^k in the dyadic completion and
X=eta/a^10[Theta(z0)-beta^10 Theta(z1)+beta^10]. The dyadic theta combination is X, and rho=pi(X) is the same original
bank at every prefix, as in L3693. In this note R_delta=A_delta X-C_delta
for the SAFE integral field pair. This sign makes
Lambda(v)=c1 rho-c0=pi(sum v_delta R_delta) on the descent lattice.

Write m=floor(18h/5), D=floor(h/6), delta=-D,...,D+1,
k=m+h+1, and delta*=D+1. Define

    D_delta=52hm+26h^2+596h+20delta-26delta^2,
    e_delta=20ceil(D_delta/20)-D_delta,
    V_delta=26[binom(k,2)-2hk]+275(k-2h)-200
                +20ceil(D_delta/20).

Thus V_delta=20v2(R_delta), exactly. Let

    L_h={v in O^(2D+2): sum v_delta A_delta belongs to K5},

where K5={A in F: pi(t^e A)=pi(t^e)pi(A), e=3,8,11,15,16}. The coefficient of t^j in
the outer input v_delta* is denoted v_*,j.

## Statement

For either progression below, j is an arbitrary nonnegative integer:

| h | e_delta* | V_delta* mod 20 | w_h | ell_h(v), modulo 2 |
|---|---:|---:|---|---|
| 12+300j | 6 | 16 | 2563+108752j+1117610j^2 | v_*,0+v_*,1+v_*,4+v_*,7 |
| 18+300j | 0 | 15 | 5112+152380j+1117610j^2 | v_*,0+v_*,1+v_*,2+v_*,5+v_*,8 |

For every integral v in L_h,

    Lambda(v) = 2^w_h ell_h(v) (mod 2^(w_h+1)).           (P)

The set C_h={v in L_h: ell_h(v)=1} is nonempty. It is one coset of
the index-two sublattice L_h^0=ker(ell_h|L_h). Every member of C_h has
Lambda(v) nonzero and v2(Lambda(v))=w_h. In particular its scalar output
pair is nonzero. The complete source precision K_h is w_h-1 on these
progressions.

Neither nonempty coset nor exact value supplies a small member of it.

## Proof of the source expansions

L3693's constant term and safe normalizer give

    A_delta=a^E_delta t^e_delta U_delta,
    U_delta in 1+2 O_2,                                (A)

where O_2=Z_2[t]. Indeed, removing i roots in the expansion of H_delta(0)
and applying its quadratic coefficient twist increases twentyfold dyadic
valuation by at least

    i[26(m-|delta|+1)+275]-13i(i+1).

For 1<=i<=2h and m-|delta|>=2h this is greater than 20. Thus every
nonconstant contribution to A/H_delta(0) lies in 2O_2. This argument
needs no inference about ordinary size or specialized odd content.

In the first remainder term, the source with z1 is uniquely least.
Relative to its leading monomial, its root product is

    product_(l=1..h+delta)(1-beta q^l)
       product_(l=1..h-delta)(1-q^l).

The first factor beta q equals t^6 EXACTLY. Every other factor differs
from 1 by an element of t^26 O_2 or deeper: the next values are 26 and
32. The other theta source lies higher by
20(k-2h+10), and the next tail index lies higher by at least
26(k-2h)+275; both exceed 26 here. Consequently, for an odd rational
dyadic unit c_delta,

    R_delta=c_delta t^V_delta (1-t^6+O(t^26)).           (R)

The offset eta and all powers of the odd multiplier belong to c_delta;
they disappear in the parity calculation, not in the original reset.

The outer window has strictly least V_delta. The concave quadratic
D_delta has its minimum at an endpoint, and

    D_(-D)-D_(D+1)=12D+6>20

on both progressions. Hence every other ceil(D_delta/20) exceeds the
outer one by at least one. Each V_delta has the SAME residue modulo20.
Thus every other window contributes at least 2^(w_h+1) after projection.

On the two progressions, write V_delta*=20q0+r0 with r0=16 or15.
The O(t^26) error in (R), even after multiplication by an arbitrary
integral input, has field valuation at least 20q0+41. The elementary
projection bound is

    v2 pi(Y) >= ceil((v20(Y)-16)/20).

It sends that error to 2^(q0+2)Z_2. For the retained leading term, direct
multiplication in Z[t]/(t^20-2) gives

    pi(t^(16+j)(1-t^6))/2 mod2 = 1 precisely at j=0,1,4,7,
    pi(t^(15+j)(1-t^6))/2 mod2 = 1 precisely at j=0,1,2,5,8.

All these expressions are integral. Since c_delta* is odd, it has no
effect modulo2. Therefore w_h=q0+1, and (P) follows for all integer
inputs satisfying descent.

The floor phases are checked symbolically, not extrapolated. With
j indeterminate the outer denominator polynomials are respectively

    D_*=37554+1703920j+19123000j^2,
    D_*=78720+2459480j+19123000j^2,

and the remainder polynomials are

    V_*=51256+2175040j+22352200j^2,
    V_*=102235+3047600j+22352200j^2.

They give exactly the residues and w_h in the table. The computations
use m=43+1080j,D=2+50j or m=64+1080j,D=3+50j, so every floor is accounted
for throughout the progression.

## Nonempty integral coset

Both 1 and t^6 belong to K5. For t^6 this follows from
pi(t^6)=pi(t^9)=pi(t^14)=pi(t^17)=pi(t^21)=pi(t^22)=0.
Set e=e_delta* in {0,6}. By (A),

    u=t^e/A_delta* in F intersect O_2,
    u = 1 (mod 2O_2).

All power-basis coordinate denominators of u are odd. Choose a positive
odd integer d clearing them, put v_delta*=d u and set every other window
to zero. Then v is integral, its total A is d t^e in K5, and its outer
coordinate vector is congruent to 1 modulo2. In both rows of the table
this gives ell_h(v)=1. This proves nonemptiness. Dividing a common integer
coordinate gcd keeps the parity because that gcd is odd.

At h=12 this canonical inverse gives a vertical scalar output, because
pi(t^6)=0. Its primitive affine polynomial is the constant +1 or -1;
the raw precision is paid entirely by its content. At h=18 the inverse
has nonzero scalar A, but its ordinary height is enormous. Neither is a
useful output. They establish the exact coset to be represented cheaply.

## The conditional original-bank consumer

Let X_min and W be the original source bit heights and weights. Put

    c1=pi(sum v_delta A_delta), c0=pi(sum v_delta C_delta),
    H_raw=log2(|c1|+|c0|).

If, at unbounded h in either progression, v_h belongs to C_h and
w_h-H_raw tends to infinity, rho cannot be rational. Indeed, if rho=P/Q
in lowest terms, Q is odd. Then Q Lambda(v_h)=P c1-Q c0 is a NONZERO
integer of valuation w_h and ordinary size at most
max(|P|,|Q|)(|c1|+|c0|), a contradiction. A fixed positive integer M
realizing the tape would give P=M,Q=1. No changing finite realizers or
real evaluation is used.

A sufficient input bound is

    log2 ||v_h||_W <= K_h-X_min-epsilon h^2

for fixed epsilon>0. The O(log h) coefficient-multiplication factor is
then absorbed. If the output is divided by its full gcd g, the margin
does not decrease, apart from harmless bit rounding: the dyadic part
is subtracted from value and height, and the odd part only lowers
height. No cofinal estimate for g is used.

This construction permits one specified parity coset with a proved
nonzero value in place of two independent outputs. It does not prove
the required price. It still implies irrationality, a conclusion stronger
than the fixed-tape positive-integer exclusion, with no converse asserted.


## Verification and controls

This is an author-recorded uniform argument. The evidence checks the phase
polynomials symbolically, the source expansions at h=12,18 for a=3,5,
and explicit original-input and polynomial witnesses. The offset changes
the signs of C,rho,Lambda and preserves parity, valuation and full content.
The 3x-1 bounded-depth cycle is outside this increasing-depth schedule.
For a=5 the useful original-height allowance is negative, so the consumer
is not supplied. Its integer chart is 2^d M=eta modulo 3; the control
resets 8=9-1 and 32=25+7 are retained. No real theta value is identified
with the bank, and no changing finite realizer replaces one integer.
