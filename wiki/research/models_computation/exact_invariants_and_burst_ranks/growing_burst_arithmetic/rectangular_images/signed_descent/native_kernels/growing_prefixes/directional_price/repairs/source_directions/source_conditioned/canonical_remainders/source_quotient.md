---
name: research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/source_quotient
desc: "Complete nonlinear contact ideal, complementary conductor saturation and the canonical useful normal form."
tags: []
sources: []
created: 2026-10-29T04:30:24Z
updated: 2026-10-29T04:30:24Z
---

# research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/rectangular_images/signed_descent/native_kernels/growing_prefixes/directional_price/repairs/source_directions/source_conditioned/canonical_remainders/source_quotient

These are author-recorded arguments with exact finite evidence. The core statements are filed as L11597, L11598 and L11599. No cofinal price bound is asserted.

## 4. Two-scale auxiliaries: collapse of independence, not all nonlinear work

For any fixed prefix of length k of the same original,

    q^k y_k=p^k y0+B_k.

The auxiliary point lies on the known rational line
q^k V-p^k U-B_k=0. If Phi(U,V) has degrees a,b in U,V, restriction to
that line has degree at most a+b, and q^(k b) clears its coefficients.
The restriction map on the (a+1)(b+1)-dimensional rectangle has rank a+b+1
and kernel dimension a b. High-order vanishing bought inside that kernel
is simply vanishing on the entire line. An index argument cannot count it
as independent approximation to two unrelated points. Powers of the line
equation give exact examples at every order. More scales or different
groupings of the same actual source still have one rational parameter.

This verifies the failure of the proposed independent two-scale Roth/Dyson
step. It does NOT prove that every multivariate construction is strictly
worse after height optimization, nor that every nonlinear restriction is
literally an L11595 linear Padé pair. Those stronger assertions exceed
the restriction calculation. A nonlinear zero estimate with all coefficient
prices remains possible in principle and was tested through the following
complete finite ideal, rather than discarded by terminology.

### The complete nonlinear source-zero ideal

Retain the endpoint bank

    p y0+c E_M(beta)=p beta^M y_M.

Put u0=-p y0/c and

    H_M(X)=E_M(X)-(p y_M/c)X^M,
    F_M(X)=X^M(pX-q).

In Q[X,U] the simultaneous ideal of formal contact through M and vanishing
at the actual rational point is exactly

    I_M = (U-H_M(X), F_M(X)).                        (NI)

More explicitly its defining conditions are Phi(X,E_M)=0 mod X^M and
Phi(beta,u0)=0. To prove (NI), divide by U-H_M and then by F_M. The unique
remainder R(X), deg R<=M, has the same contact through M and the same point
value. If both vanish, R is divisible by X^M and vanishes at beta!=0, so
R=0. The displayed generators satisfy both conditions. This also proves
that an arbitrary full-contact auxiliary has remainder k X^M, with

    k beta^M=Phi(beta,u0).

The quotient has Q-dimension M+1, and its full-contact value subspace is
one-dimensional. The entire endpoint y_M is in H_M. For example U-E_M
reduces to -(p y_M/c)X^M. It is not legitimate to assign the remainder a
height independent of that endpoint or of all denominator clearing.

The 18 exact nonlinear tests use actual binary prefixes at all three ratios,
including cubic U dependence. They verify contact, point value, quotient
degree and the endpoint coefficient. The new formula is a complete finite
algebraic reduction, not a primitive height theorem.

A transverse derivative can leave the point ideal but loses formal contact:
partial_U(U-H_M)=1. The tangent derivative partial_X+E_M' partial_U instead
gives (p y_M/c) M X^(M-1), retaining the endpoint price. Thus neither
automatic nonvanishing nor a dimension count pays the missing direction.
The earlier higher-contact point-ideal obstruction in binary_pade remains
applicable; it is not superseded by this finite ideal description.

## 5. Strong repair: positive inverse, then complementary saturation

The proposed repair uses the ordinary source in the inverse itself. Let

    F(X)=p y0+c E_M(X),       f0=p y0+c e0=q y1.

Its real value is positive. Indeed for y0>1, the full bounded-digit series
has no zero in |X|<=beta, since |c E(X)|<=p< p y0. This real root-free
fact does not provide an integer inverse with cheap coefficients.

Form R=f0/F mod X^M, with R(0)=1, and let D clear ALL coefficients of R.
Then A=D R is integer and A F=D f0 mod X^M. The associated pair is

    P=(D f0-p y0 A)/c.

Clear its remaining coefficient denominator if necessary, then divide the
whole pair content. This gives a genuinely useful pair of degree at most
M-1. Its value and bill are computed on the original y0, not on a free y1.

For e1=1, f0 has v2(f0)=log2 q and f1=c is odd. The coefficient of X^n
in f0/F has numerator (-c)^n modulo primes dividing f0 but not c, over
f0^n. In particular v2(D)=(M-1)log2 q. The inverse's constant D f0
already pays q^M. All tests keep the extra odd primes as well. Primitive
reduction does not give a missing power of q for free.

The strongest attempted repair was to use BOTH complementary inverses.
For the same original, define the formal series

    F0=p y0+c E,
    F1=-p(y0+1)+c/(1-X)-c E.

Their constant terms are q y1 and -q(y1+1), so their outside prime factors
are coprime. For i=0,1 form R_i=f_i0/F_i mod X^M, let D_i be its least
coefficient denominator and A_i=D_i R_i. Set T_i=D_i f_i0. Then

    gcd(|T0|,|T1|)=q^M.                              (CG)

Here is the source-aware proof, including the q powers. For each prime ell
of q, if the first nonzero digit after position 0 of that inverse's digit
stream is at h<M, the actual h-1 zero transitions give
v_ell(f_i0)=h v_ell(q). In the inverse, the coefficient at kh has unique
lowest-valuation term (-c/f_i0)^k; other terms have fewer factors. Hence

    v_ell(D_i)=h floor((M-1)/h) v_ell(q),
    v_ell(T_i)=h ceil(M/h) v_ell(q) >= M v_ell(q).

If no such digit occurs, its constant term already has valuation at least
M v_ell(q) and R_i=1. One of the two complemented streams has digit 1 at
position 1, so one T_i has EXACT valuation M v_ell(q). Each D_i has prime
support contained in f_i0, and gcd(f_00,f_10)=q. This proves (CG), also
for M=1 directly. The valuations come from the actual unchanged-source
prefix; they are not independent local choices.

Choose integers u,v with uT0+vT1=G=q^M. The integer polynomial

    Phi(X,U)=(1-X)[u A0(p y0+cU)
                  +v A1(-p(y0+1)-cU)-G]+v c A1

has Phi(X,E)=0 mod X^M and exact nonzero point value

    Phi(beta,u0)=-c q^M/p.

Thus this is explicit direction-specific removal of every outside prime
from the CONSTANTS, followed by escape from the actual source-zero ideal.
It is not blocked at the first extra-prime objection. The resulting
polynomial coefficients, their full content, and their archimedean size
remain to be paid. If its primitive content is g, the degree-d scalar value
is -p^(d-1)c^2 q^M/g. Its full coefficient bill was evaluated exactly.

The actual first tests give these approximate log2(bill/conductor) values;
the evidence assets retain the exact rationals and all coefficients:

| Ratio, original y0, precision M | Single inverse | Paired primitive inverse |
| --- | ---: | ---: |
| 9/8, 620739783231, 20 | 847.131028 | 1171.910710 |
| 243/128, 576192874394101860464770573132416, 17 | 1992.599077 | 2343.025385 |
| 2187/2048, 119966277989322435756793488346492392797988173864094266294271, 19 | 3802.235692 | 4236.415333 |
| fixed ceiling 3/2, y0=2, 20 | 62.348683 | 62.836534 |

All three native cases retain their physical parity words, original affine
banks and cosets. The 3/2 case is a prefix of a genuine infinite ordinary
control, not a variable source. Exact nonvanishing and complete saturation
have been achieved at this finite scope; useful price has not.

## 6. Best degree repair: every input gives the canonical direction

Apply L11595's complete module reduction to the linear-in-U polynomial
above, viewed as a pair A=-coefficient_U(Phi), P=constant_U(Phi). This
preserves the full source value and precision M. Clear the least denominator
of BOTH reduced polynomials and divide their full integer coefficient gcd.
The exact retained tests are:

| Ratio, precision M | Pivot degrees | Primitive degree | log2(bill/q^M) |
| --- | --- | ---: | ---: |
| 9/8, 20 | 11,10 | 10 | 21.796944 |
| 243/128, 17 | 9,9 | 8 | 64.264207 |
| 2187/2048, 19 | 10,10 | 9 | 103.330809 |
| fixed 3/2 source 2, 20 | 11,10 | 10 | 1.874549 |

This substantially repairs the preliminary degree and coefficient growth.
It still supplies no strict conductor saving.

There is a stronger exact simplification. Fix M, the source, E_M and a
fixed polynomial module normal form NF. Let

    R_M=NF(0,X^M).

Since G_y(0,X^M)=c beta^M !=0, R_M is nonzero. For ANY pair V=(A,P)
with A E_M-P=0 mod X^M,

    NF(V) = [G_y(V)/(c beta^M)] R_M.                 (CD)

Indeed subtract the displayed multiple of (0,X^M) from V. Its contact and
source value are zero, so it belongs to the complete source-zero module.
Normal-form reduction is Q-linear and annihilates that module. Distinct
leading positions make the normal monomial complement direct, which proves
uniqueness. This proves (CD) and the tests verify it coefficient by coefficient.
After clearing denominators and primitive reduction, every nonzero output is
the SAME pair up to sign. The paired inverse, another Bezout input, or a
differential input with the SAME precision cannot change that final direction.
Differential constructions at a different precision remain distinct.

This corrects an overly optimistic repair strategy: complicated escape is
unnecessary for this full-precision normal form. One can construct it directly
from the monomial. It also identifies the true price: a short lift in the
source-value coset, not acquisition of a formal nonzero input. Other normal
forms, other representatives of the coset and different precisions can have
different costs; (CD) is not a theorem that every useful row has the same
cost, nor a minimum certificate.

### Native tests of the direct construction

Use the native forced recurrence with (p,q,c)=(m,2,c), digits
 e_j=epsilon_j m^(j-S_j), and Y_j=m^(j-S_j)n_j. With
M=N+floor(3N/4)+1, construct R_M directly, clear every coefficient denominator
and content, and embed its A polynomial in the original N-window. The full
bank is replayed and Gamma is checked separately from the source value.

| Original, N | Primitive degree | log2 native homogeneous price |
| --- | ---: | ---: |
| 27, 24 | 21 | 14.006155 |
| 837799, 80 | 70 | 33.270009 |
| 2^20-1, 24 | 21 | 40.090875 |
| L5198 primitive short chain r=2, N=72 | 63 | 102.321635 |
| L5198 primitive short chain r=4, N=72 | 63 | 119.512221 |
| L5198 primitive short chain r=8, N=72 | 63 | 127.014823 |

These rows have nonzero Gamma and valid full original banks. For comparison,
the full-window exact optima at original 27,N24 and 837799,N80 have logs
10.028161 and 20.724821. These rows do not improve or replace those optima.
The original-27 prefix through 43 steps has minimum 27 and is noncontracting.
The 837799 prefix through 141 steps has minimum 638255; it is an actual
prefix, not an additional noncontracting example.
The short-chain constructor retains its entire 86-step prefix, companion,
ternary guard and grouping gcd. The r=4 case uses the required extra lift 1;
the others use lift 0. These are finite changing-source tests, not a bound
on one source at unbounded horizons. The Mersenne case retains its long
first burst rather than restarting after it.

The four actual cycle controls have pivot pairs (3,41), (11,33), (5,39),
(7,37). Their direct useful source remainders have degrees 40,32,38,36,
all exceeding N=24. They therefore cannot be embedded in the tested native
kernel. It would be false to infer a universally short source direction
from the pivot-sum identity M+1. These tests use multipliers/carries
(3,-1) at 5 and17 and (5,+1) at1 and13.

**Exact remaining failure:** no bound controls the primitive R_M height on
cofinal binary prefixes, and no theorem gives its degree and nonzero Gamma
on the general native rank-two scales. Even when degree and Gamma pass,
the measured native price is large. The desired quantitative assertion is
unknown; the fixed-normal-form identity (CD) is proved. A new choice of
input followed by the same NF is not a fresh height strategy.
