---
name: theory/g1_tower/L3714_positive_real_graph_corrections/_proof
desc: Positive-real denominators, complete weighted energy identities, zero-free finite corrections and their exact source-dependent gap.
tags: []
sources: []
created: 2026-10-27T11:03:35Z
updated: 2026-10-27T11:03:35Z
---

# theory/g1_tower/L3714_positive_real_graph_corrections/_proof

All norms and integrals use normalized Haar measure. Time is s and the
spatial parameter is u. Laurent spatial coefficients are allowed throughout.
The argument is author-derived.

## The complete pair

Let F=sum_(t<N)s^t u^z_t, q_0=1 and g=qF. Decompose its full
boundary weight by time frequency:

    w=|q|^2+|g|^2=lambda(u)+P(s,u)+conjugate(P(s,u)),
    P=sum_(p>=1)s^p P_p(u),       e=integral_u lambda.

The decomposition includes every coefficient of g. The zero time row obeys
lambda>=2, from q_0=1 and g_0=u^z_0. Choose a constant Lambda>=sup lambda
and set

    R=Lambda+P,       H=Lambda/R,       Phi=P/R=1-H,
    W=2Lambda-lambda >= Lambda.                           (1)

For integer Laurent input coefficients a sufficient integral choice is
Lambda=sum_d |[u^d]lambda|. On the time circle,

    Re R=Lambda-lambda/2+w/2 >= Lambda/2.

Harmonic extension gives the same lower bound inside the time disk. Thus
R is zero-free, H_0=1, Re H>0, and |H|<=2. Also
|R|^2-|P|^2=Lambda(Lambda-lambda+w)>=0, so |Phi|<=1.

Direct algebra gives

    w|H|^2=2Lambda Re H+(lambda-2Lambda)|H|^2.

The time means of Re H and |H|^2 are respectively 1 and
1+sum_(j>=1)|H_j(u)|^2. Therefore

    E(qH)=||qH||^2+||gH||^2
         =e-sum_(j>=1)integral_u W(u)|H_j(u)|^2,
    ||qH||^2 <= 4||q||^2.                                (2)

Every summand in (2) is nonnegative. Consequently any finite partial sum
at least e-C certifies complete energy at most C. This is a sufficient
coefficient certificate, not a bound on its size for an infinite source.
If P is nonzero, (2) strictly improves the seed energy e.

## Finite, normalized and zero-free corrections

Define

    K_m=sum_(j=0)^m (1-j/(m+1))H_j(u)s^j,    h_m=qK_m.    (3)

For each fixed u, K_m is the Fejer average of H on the time circle.
Positive averaging preserves both |K_m|<=2 and Re K_m>0. Thus K_m has
no zero in the closed time disk, h_(m,0)=1, and

    ||h_m||^2 <= 4||q||^2.                               (4)

These statements hold at every finite m. A zero-free seed q with only
boundary zeros, such as (1-s)(1-s/u) or 1-s^p, additionally gives exact
zero time logarithmic mean for h_m. For a general seed, time Jensen still
gives a nonnegative logarithmic mean, since its time-zero coefficient is one.

When Lambda is integral and P has integer Laurent coefficients, the
coefficients are explicitly H_j=A_j/Lambda^j, where

    A_0=1,
    A_j=-sum_(p=1)^j Lambda^(p-1) P_p A_(j-p).            (5)

Missing P_p are zero. Hence every h_m is a finite Laurent-parameter
polynomial with rational coefficients. No residue or carry is identified
with another frequency in this recursion.

For a quantitative schedule write L_q for the sum of the absolute
coefficients of q, and C_P=sum_(p,d) p |[u^d]P_p|. Differentiating H gives

    ||dH/dtheta||_infinity <= 4C_P/Lambda.

Parseval and the Fejer weights imply

    ||K_m-H||_2 <= 4C_P/[Lambda(m+1)].                    (6)

Indeed each coefficient error is at most j/(m+1) times |H_j|,
including j>m. The full pair norm of multiplication by (q,g) is at
most L_q sqrt(1+N^2)<=L_q(N+1). Taking

    m=ceil(4 L_q(N+1) C_P/Lambda)

therefore makes the pair error less than one, unless P=0, in which case
m=0 is exact. In particular

    E(h_m) <= (sqrt(E(qH))+1)^2 <= 2E(qH)+2.              (7)

This gives a finite schedule, not merely fixed-prefix convergence.

## Original monomial graphs

For q=1 define

    C_p(u)=sum_(t<N-p)u^(z_(t+p)-z_t),
    P=sum_(p=1)^(N-1)s^p C_p(u),       Lambda=lambda=N+1.

Then (2) becomes

    E(H)=(N+1)(1-||Phi||^2),
    ||H||^2=1+||Phi||^2<2.                              (8)

The strict inequality follows also from w>=1. Fejer contraction gives
||K_m||^2<=||H||^2<2. In this special case
Re R>=(N+2)/2 and sum_p p(N-p)=N(N^2-1)/6, so
||dH/dtheta||_infinity<=(2/3)N^2. Taking m=N^3 already gives
the pair error less than one and (7).

For N=2, with delta=z_1-z_0,

    H=1/(1+s u^delta/3),
    ||H||^2=9/8,       ||HF||^2=3/2,       E(H)=21/8.

This includes descending exponents. For example source 4 gives delta=-2;
the valid parameter trial is not a bidisk polynomial.

For an actual original source n, deleting its first state gives

    R_N-R_(N-1)^tail=u^(-n)F_N,
    H_N F_N=(N+1)u^n(1-R_(N-1)^tail/R_N).                (9)

The two R's have constants N+1 and N. To prove (9), regard R_N as one
plus the sum over all pairs 0<=i<=j<N of s^(j-i)u^(x_j-x_i).
The removed i=0 row is exactly u^(-n)F_N. Thus a cofinal bound of the
squared quotient difference by C(n)/(N+1)^2 would pay the product norm.
No such estimate is proved.

## Full depth boundaries and controls

For positive T_(a,c) orbits, a>=3 odd and c in {-1,1}, put
d_t=v2((a-2)x_t+c), assuming the argument is positive. The signed fixed
state x=1 for a=3,c=-1 is separated. At an odd step

    (a-2)T(x)+c = a((a-2)x+c)/2.

Positive depths therefore decrement by one until an even state, whose
depth is zero. For Psi=sum_(t<N)s^t u^d_t take q=(1-s)(1-s/u).
Then ||q||^2=4, L_q=4, and (4) gives ||h_m||^2<=16. The exact
boundary decomposition supplied by
[[theory/g1_tower/L3711_mixed_interface_corrections/_index|L3711]]
is an alternative way to compute qPsi; the theorem here simply multiplies
the full polynomials. Both approaches retain the last two product rows.

The signed cycle from 5 has period 3 and the quinary cycle from 13 period
7. Seeds 1-s^3 and 1-s^7 have full energies 8 and 16 on their tested
cuts; (2) retains their boundedness. The argument contains no ternary-specific
upper gain and does not exclude these positive cycles.

## Application and limitation

For h_0(u)=1, time Jensen and ordinary Jensen give

    integral log(1+|F|^2) <= log(||h||^2+||hF||^2).        (10)

Applied to (2), a cofinal bound for

    e_N-sum_(j>=1)integral W_N |H_(N,j)|^2               (11)

would provide the needed logarithmic-mass bound, and (7) would provide
finite polynomials too. For original graphs this is the unweighted deficit
in (8); for depth boundaries it is the weighted deficit (11). The estimate
from one ordinary integer H1 source remains open in both cases.

These parameter constructions do not supply a bidisk multiplier. They also
do not convert fixed-prefix convergence, an increasing sequence of sources,
or a parity-word bound into a cofinal estimate for one source. The
[[research/spine_potential/g1_tower_kill_l527/mixed_block_multipliers/_index|research argument]]
keeps this missing implication explicit.
