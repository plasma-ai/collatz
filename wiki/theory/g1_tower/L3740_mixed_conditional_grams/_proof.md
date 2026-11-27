---
name: theory/g1_tower/L3740_mixed_conditional_grams/_proof
desc: Vector Jensen gives the residue floor, while the full mixed Gram escapes it with a finite rational polynomial; causal rows and exact incidence Grams delimit local payment.
tags: []
sources: []
created: 2026-10-28T05:41:08Z
updated: 2026-10-28T05:41:08Z
---

# theory/g1_tower/L3740_mixed_conditional_grams/_proof

Use normalized Haar measure and the invariant outer factor supplied by
L3739. Write E_N(h)=||h||_2^2+||hF_N||_2^2, always with the complete
product. The invariant reference is V_(N,q)=P_q W_N and its logarithmic
mean is L_(N,q). No product coefficient is discarded in an upper bound.


Let r_(N,q) be the number of residue classes modulo q visited among the
first N states. Then

    L_(N,q)=integral log(P_q W_N)>=log(1+r_(N,q)).           (P1)

This statement includes every residue fibre, not merely singleton fibres.
For a nonempty fibre j let t_j be its first time and k_j its first core
exponent. At fixed |v|=1, divide that fibre polynomial by s^t_j v^k_j.
The resulting time polynomial G_j has G_j(0,v)=1. Its boundary modulus
is unchanged. Subharmonicity of

    log(1+sum_j |G_j(s,v)|^2)

gives time-circle mean at least log(1+r_(N,q)), for each v.
For an elementary reduction, apply the unit linear functional aligned
with the vector (1,G_1(0,v),...) to that analytic vector; its modulus
is at most the vector norm, and scalar Jensen gives the same bound. Integrating
v proves (P1). Thus every q-invariant parameter-Hardy h with nonnegative
logarithmic time-zero normalization satisfies

    E_N(h)>=exp(L_(N,q))>=1+r_(N,q).                       (P2)

The first inequality also follows directly by applying time Jensen to
|h|^2 V_(N,q). No sign or multiplier a has been specialized here.

For a ternary odd run of depth D, the states from its first odd state
through its even exit have marks

    x_j+1=3^j 2^(D-j)m, 0<=j<=D, m odd.

Modulo 2^d, 1<=d<=D, the initial marks all vanish until the remaining
depth falls below d; the last d marks have distinct valuations d-1
through zero. Therefore the run visits exactly d+1 residue classes.
Any original prefix containing the run visits at least that many.
At q=2^D, (P2) is at least D+2. The same valuation argument uses
(a-2)x+c for other odd a and signs, with the zero-mark fixed case
separated. It is not a ternary-specific closing gain.

More generally, for one injective infinite integer orbit and any
cofinal N_i with q_i tending to infinity, r_(N_i,q_i) tends to infinity.
Indeed, take any fixed K distinct early states; all are present and have
distinct residues once N_i>=K and q_i exceeds their largest difference.
This is an obstruction to bounded normalized energy in the growing
invariant class. It is not a refutation of the H1 impossibility claim or
of a correction that mixes residues. The invariant outer reference
must be left behind, or its deficit must be paid, on deepening cuts.

The finite tests check depths 2,3,6,16 and all dyadic orders through
each depth. Those varying sources do not supply an infinite H1 source.

## The signed return and the local source charge

One plausible use of the fixed coordinate in the complete residue transfer would be
to charge each complete signed mass increment only a bounded number of
normalized rank-one source and terminal terms, of order C(n)/q. This
finite-cut claim is false even after retaining the joint coset product.
The failure can be certified without quadrature.

At source 3, normalize the first three graph coefficients 1,1,z by
unit-modulus changes, where z=u^(x_2-2x_1+x_0)=u. If a time-Hardy
multiplier has initial value alpha(u), its first three multiplier and
product rows, divided by |alpha|^2, have minimum

    min_(b1,b2) [2+|b1|^2+|b1+1|^2
                    +|b2|^2+|b2+b1+z|^2]
       =3-(2/5) Re z.                                    (P3)

The minimizing coefficients are b1=-(2+z)/5 and b2=(1-2z)/5.
These are a lower-bound calculation: all later rows are nonnegative
and are not deleted from any claimed upper bound. Applying (P3) to the
normalized time outer inverse at each u gives, for every N>=3,

    M_N>=log((15+sqrt(221))/10).

Meanwhile the exact two-row value is
M_2=log((3+sqrt(5))/2). In particular the complete source-3 return obeys

    mu_(2,5)>=log((15+sqrt(221))/(5(3+sqrt(5))))>0.         (P4)

The strict sign follows already from sqrt(221)>14 and sqrt(5)<14/5.
Every row through the complete even return is present at cut five.

For every dyadic q>=16, these five states are distinct modulo q. Thus
L_(2,q)=log 3, L_(5,q)=log 6, and the identity M_5-M_2=L_(5,q)-L_(2,q)-[D_(5,q)-D_(2,q)] becomes

    mu_(2,5)=log 2-[D_(5,q)-D_(2,q)].                     (P5)

Its positive remainder in (P4) does not shrink as q increases. No bound
mu_(2,5)<=C(3)/q with finite q-independent C(3) can hold. A fixed number
of source/terminal charges log 2/q also cannot pay it. This is the
metric version of the distinction between vector rank and multiplication rank: a sparse
source vector is not a low-rank multiplication operator.

This refutes the proposed local source-charge estimate, not an
amortized bound C(n) across infinitely many compatible returns. One
positive increment is entirely consistent with such a bound. It also
does not refute a comparison tied to additional all-level H1 input.

## The full mixed conditional Gram

The repair retains all off-diagonal coset correlations. At one complete
cut put V=P_q W_N, L=integral log V, and let B be its canonical time
outer factor, chosen invariant under the q roots. Define

    h_bar=exp(L/2)/B,     C=W_N/V.

Then integral log|h_bar(0,u)|=0, |h_bar|^2 W_N=exp(L) C,
and P_q C=1 exactly. For any finite set S of positive-time Laurent
monomials m_alpha=s^p u^d, define

    Gamma_(alpha,beta)=integral C m_beta conjugate(m_alpha),
    b_alpha=integral C conjugate(m_alpha),
    rho=b* Gamma^(-1) b,       Xi=1-rho.

The positive weight C makes both this Gram and the augmented Gram
including the constant monomial strictly positive: the distinct
monomials are linearly independent. Their Schur complement is therefore
positive. Completing the square gives the minimizing correction

    h=h_bar [1-sum_alpha (Gamma^(-1)b)_alpha m_alpha],
    E_N(h)=exp(L) Xi,   0<Xi<=1.                          (P6)

All new monomials have positive time degree, so the time-zero row of
h remains that of h_bar. Both norms and all product times are in Gamma.
There is no omitted boundary term. Since P_q C=1, two distinct trial
monomials whose spatial exponents are equal modulo q are orthogonal
in this Gram. Each diagonal entry is one. The useful entries are
precisely the correlations between different residues; replacing this
Gram by its diagonal would delete the tested mechanism.

For source 3, N=5 and q=4, h_bar=1/(1+gamma s u^(-4)). Put
gamma=3-2sqrt(2) and set

    c=1+(1/64)[
        s(2u^(-4)-8u^(-2)-9u^2-8u^3)
       +s^2(-8u^(-6)-8u^(-1)-6u^5)
       +s^3(-6u^(-3)-7u)-4s^4u^(-1)].

This is a rational rounding of the full ten-direction solve, using
every actual positive-time pair difference of the five-state graph.
It is not fitted to a selected odd subgraph. Exact Fourier integration
gives

    E_5(c/(1+gamma s u^(-4)))
       =10409/2048-(3535/4096)gamma
       <4.935<5.                                         (P7)

Here four residues are occupied, so (P2) is at least five for every
invariant correction. The strict crossing in (P7) confirms that the
full mixed repair escapes that declared-class obstruction.

There is also a finite rational polynomial certificate. Use

    h=c[1-(11/64)s u^(-4)+(121/4096)s^2 u^(-8)].

It has h(0,u)=1, time degree six, and exact complete energy

    E_5(h)=169546140211/34359738368<4.935<5.                (P8)

The exact convolution checks the entire product through time ten,
including its terminal row, and the separate multiplier norm. Spatial
negative powers remain: this is a time-Hardy Laurent polynomial with
the stated logarithmic normalization, not a bidisk-origin polynomial.
Time Jensen still gives the direct original-mass upper bound
M_5<=log E_5(h). No new consumer or spatial analyticity claim is needed.

For (P7), the evidence uses

    1/|1+gamma s u^(-4)|^2
       =(1/(1-gamma^2)) sum_(j in Z)(-gamma)^|j| s^j u^(-4j).

Multiplication by the finite full W_5 reduces every coefficient to a
finite exact expression in Q(gamma). Rational brackets for gamma are
verified by gamma^2-6gamma+1. For (P8), direct rational convolution is
independent of that infinite-series identity.

The growing construction takes sums of at most m of the same literal
pair differences. At this cut, exact rational trial energies at m=1,2,3
are respectively below 4.934, 4.737 and 4.672, with 10,50,145 tangent
directions. These are upper certificates, not a claim that floating
optimization found an exact minimum. The fixed, short certificate (P8)
is enough for the strict crossing. The improved finite value does not
pay the positive intrinsic return in (P4) and supplies no bound uniform
in future cuts.

## A complete deep return and the first-generation limit

The repaired construction was also tested at the specified
source 65535, cut 23: its sixteen odd transitions, all six following
even transitions, and the next odd state. All 23 states occupy distinct
residues modulo 65536, so V=24 and the invariant-class lower bound is
24. A rational trial in all 253 actual positive-time pair differences
has complete energy

    23796585862173137/1250000000000000 < 19.038.            (P9)

The evidence builds the polynomial and its whole product by convolution;
the output reaches time 44 and is fully included. This confirms a
non-invariant full-return improvement at a deep source. It does not
suggest bounded energy by itself.

There is an exact limitation on this first generation when the timed
graph vectors v_i=(i,x_i) have no nontrivial equality of three-term
multiset sums. Under that hypothesis all positive-time differences
v_i-v_j are distinct, and their complete Gram is

    G=(N-1)I+H*H,                                        (P10)

where the column (i,j), i>j, of H has a unit entry at head i and a unit
entry at tail j, in two separate sets of N rows. The forcing vector is
all ones. For distinct columns the only universal overlaps share a
head or share a tail; a further overlap would be a nontrivial timed
three-sum equality. The diagonal is N+1, including the multiplier.
Consequently

    min E_N(1+sum_(i>j)c_ij m_ij)
       >=N+1-[N(N-1)/2]/(N-1)=N/2+1.                    (P11)

The hypothesis and every entry of (P10) hold exactly at the 23-state
stress instance: all unordered triples were checked, and the actual
Gram has no mismatches with (P10). This explains why its first-generation
gain cannot by itself be the needed bounded-energy mechanism.
For the general integer-graph class, x_t=4^t gives arbitrarily long
three-sum-free examples, so (P11) rules out a uniform first-generation
upper bound on that class. This example is not a shortcut Collatz
orbit. No infinite actual H1 orbit satisfying the three-sum-free
hypothesis is asserted.

Higher sums of differences lie outside (P11). They were tested in
the preceding construction and give further complete savings. The conclusion is to
retain the higher coupled correlations, not to extrapolate (P11) into
a barrier for growing mixed support. Neither this finite source nor
the triple-sum condition is asserted for an infinite H1 orbit.

All these Gram formulas keep the multiplier a and signed toll through
the actual state list. They are valid for the signed and quinary maps
as well; their finite gain is not the missing ternary-specific estimate.
The earlier complete periodic controls remain admitted, including the
time-only restart 1-s^p. No invariance restriction is imposed on the
admissible class that would exclude those controls.
