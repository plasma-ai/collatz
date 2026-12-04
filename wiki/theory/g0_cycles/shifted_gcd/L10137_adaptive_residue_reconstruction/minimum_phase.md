---
name: theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/minimum_phase
desc: "A high primitive closed cycle passes every smooth-modulus floor between three and nine times its unique minimum."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T22:41:39Z
---

# theory/g0_cycles/shifted_gcd/L10137_adaptive_residue_reconstruction/minimum_phase

Work in the exact H=2,d=1 trial recurrence

    2^e V_next=3V+(2^(e-1)-1)/3, x=6V-1.

Put v0=7*2^23=58720256. The ordinary future and past words

    F=(1^23,3,3),
    P=(7,5,7,3,3,3,3,7,7,3,3,7,5,5,7,5,7,3)

carry v0 to 92672191658 and 187631160071947648994345337 to v0,
respectively. Every row is ordinary. All noninitial F phases exceed
v0, while P decreases strictly. The past can be recovered backwards:
choose k in {1,2,3} with k=2u modulo three and set

    u_previous=(2^(1+2k)*u-(4^k-1)/3)/3.

Eighteen iterations give P. This is an ordinary finite segment, not
an assertion of ordinary periodicity.

## The complete word

Join these contexts by the literal word

    F (1,1,1,3)^r (1,1,3)^s P,
    r=126508723777137713246, s=175405132419088912001.

The full counts are

    K=1032250292365817589030,
    E=1636078004758270839600.

Its single run of 23 one-letters makes it primitive. All exponents
are odd and a three occurs, so H=2 exactly. Write F(v)=f*v+h_F
and P(v)=p*v+h_P, and put

    alpha=27/32, beta=81/64, c3=4/5, c4=8/17,
    lambda=p*f*alpha^s*beta^r=3^K/2^E,
    h=(h_F+c4)/f, j=p*c3+h_P.

The bridge map is

    v -> alpha^s*beta^r*(v+c4)-alpha^s*(c4+c3)+c3.

Therefore the complete cyclic fixed point at the beginning of F is

    V=(lambda*h+j-p*alpha^s*(c4+c3))/(1-lambda).

## Exact enclosure and global minimum

Here (E,K)=2394090*(683381996816440,431166034846567).
To enclose delta=E*ln2-K*ln3 use 160 terms of

    ln((1+z)/(1-z))=2*sum_(j>=0) z^(2j+1)/(2j+1)

at z=1/3 and z=1/2. The omitted tail lies between zero and
2*z^321/(321*(1-z*z)). Rational arithmetic gives 0<delta<10^-6.
The alternating cubic lower and quadratic upper bounds for exp(-delta)
enclose lambda. Also alpha^s<2^-1000, because alpha^5<1/2 and s>5000.
Substitution into the exact fixed-point formula gives

    59013870.78 < V < 59013870.79,
    v0 < V < (101/100)*v0.

The certificate checks these comparisons as fractions; the printed
decimals are not inputs to the proof. In particular V is nonordinary.

Every other phase exceeds V. The F phases do, by direct propagation
of its rational interval. Coasts of length four expand. Coasts of
length three contract above their fixed point 4/5 to
X=(V-h_P)/p>V. Within a coast the one-letters increase the value,
so its minimum occurs at a boundary. Each P row contracts above its
fixed point, at most 1/5. Hence V is the unique global minimum.

The word is high at every phase. On the long initial coast the
phase cofactor is V/2^23>7. Bridge coast cofactors are at least
V/8>7; all other coast-start cofactors exceed V>7. These cofactors
are constant along their one-letter runs. Thus every Y_i=3*w_i>21,
above the H=2 failure threshold three. Also every literal value x=6V_i-1
is positive and greater than one.

## Every selected minimum floor passes

The retained ordinary F and P contexts imply congruences of the full
closed rational value, whose denominator is prime to six:

    V=v0 modulo 2^29, V=v0 modulo 3^18.

For a smooth modulus Q=2^a*3^b with 3V<Q<=9V, the certified upper
bound gives a<=28 and b<=18. Therefore Q divides 2^29*3^18,
and v0<Q. Its least representative is

    [V]_Q=v0<V.

Every one of the 29 possible exponent pairs passes. This disproves
minimum-only rejection even with free choice of any such modulus
on a primitive high literal-unit cycle with minimum greater than one.

It does not disprove all-phase reconstruction. At physical phase two,

    132781209 < V_2 < 132781210,
    2^29>3V_2, [V_2] modulo 2^29=400556032>V_2.

Nor does it disprove L2730: nonintegrality of V means d0>1, and
d0 is odd and prime to three, hence d0>=5 and G/(2q)<=3/5.
Other phase selection rules and larger moduli are outside the
counterexample's scope.
