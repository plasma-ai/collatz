---
name: research/g0_cycles/shared_integer_values/coupled_pencils/adjacent_firing
desc: >-
  One actual firing and two consecutive anchor degrees recover exactly
  the true divisor; the remaining strictness is literal-unit arithmetic.
tags: []
sources: []
created: 2026-10-27T23:05:00Z
updated: 2026-10-27T23:05:00Z
---

# research/g0_cycles/shared_integer_values/coupled_pencils/adjacent_firing

This proves
[[theory/g0_cycles/L2529_adjacent_firing_exact_content/_index|L2529]].
The observation is a single legal firing of the same closed matching.
It removes the false-root problem without requiring a complete carry
map or a stopping bound for repeated stabilized doublings.

## Exact coefficient identity

Let K>=2, E>=1, Q=2^E, D=Q-3^K nonzero, and c=2^t for an integer t>=0.
For H in Z[X] of degree less than K, put

```text
g=gcd(abs(D),H(3)), W=c(X-3),
F_n=X^n-3^(n-K)Q, R_n(Z)=Res_X(F_n,H+ZW), n=K,K+1,
c_n=core_(2,3)(content_Z R_n).
```

Here content is the gcd of all coefficients; core removes only factors
two and three. Then each c_n is a positive divisor of abs(D), and

```text
gcd(c_K,c_(K+1))=g.                                      (1)
```

For the lower bound, reduce modulo g. Each F_n has the factor X-3,
and H+ZW vanishes at three. Multiplicativity of the resultant over
the coefficient ring proves that every coefficient of R_n is divisible
by g. Because D is coprime to six, stripping two and three preserves g.

The coefficient of Z^n is

```text
L_n=(-1)^(n+1)c^n 3^(n-K)D.
```

In particular c_n divides abs(D). Put Delta=QH(3)-DH(0). This is divisible
by three. If alpha ranges over the complex roots of F_n, then

```text
sum_alpha H(alpha)/(alpha-3)=n*Delta/(3D).
```

To check this, divide H(X)-H(3) by X-3. The quotient has constant
coefficient (H(3)-H(0))/3 and degree at most K-2. Sums of alpha^j vanish
for 1<=j<n, while

```text
sum_alpha 1/(alpha-3)=-F_n'(3)/F_n(3)=n*3^(K-1)/D.
```

The subleading coefficient of R_n is therefore

```text
C_n=(-1)^(n+1)c^(n-1)3^(n-K)n*Delta/3.
```

At every prime dividing D, the factors c and three are units. The common
content thus divides

```text
gcd(D,K*Delta,(K+1)*Delta)
 =gcd(D,Delta)=gcd(D,H(3))=g.
```

This and the lower bound prove (1), including all valuations. No
separability hypothesis modulo a prime is needed.

## Actual legal observations

Use the balanced matrix and prefix sums from the
[[research/g0_cycles/shared_integer_values/coupled_pencils/_index|source definition]].
For the last column of M,

```text
P_(M e_(K-1))=2^T_(K-1)(X-3).
```

A normalized literal forcing has f_i>=1. With every balanced label one
or two, h=4f admits a legal firing at column K-1: its predecessor entry
is at least four, and the threshold is at most four. The resulting
h'=h-M e_(K-1) is nonnegative and has quotient 4x-e_(K-1).
The original ordinary shared values and the integer firing are retained;
no separately integral matching is inserted.

Take H=P_h and W=P_h-P_h'. The homogeneous pencils UH+VH' and UH+VW
are related by an integral unimodular substitution in U,V. Their
homogeneous resultant coefficient contents agree. Dehomogenizing gives
the same contents as the two observed states. Since H(3)=4N_0, (1)
recovers exactly gcd(D,N_0), the original full true divisor.

Legality makes these observations available within the source
construction. It is not needed for the algebraic identity. The observed
forcings need not themselves be literal power-of-two sources.

## Why both anchors matter

For K=5,E=15,H=5,c=2^12, the two content cores are (25,5), whereas
D=32525 and g=5. For K=4,E=8,H=5,c=2^6 they are (5,25), whereas
D=175 and g=5. These algebraic examples show both directions of partial
ramification; their selected firings are not claimed legal. Either
single-anchor exact-content statement is false.

The
[[research/g0_cycles/shared_integer_values/coupled_pencils/evidence/_index|evidence]]
reconstructs complete coefficient polynomials, checks the displayed
leading coefficients, and checks both contents on 215 actual small
literal sources. It also checks the legal pair on the
[[research/g0_cycles/shared_integer_values/coupled_pencils/critical_cells|47468-state critical source]].
The nine physical controls retain their own multiplier and forcing.
Their paired content equals abs(D), so none is excluded. Signed cases
use the algebra without a positive-dissipation stabilization claim.

## The strictness gap

Equation (1) proves the full-size upper bound g<=D for positive D.
Strictness is exactly D not dividing H(3). The subleading coefficients
recover Delta, whose residue modulo D is QH(3); the legal firing has
not supplied an additional literal-unit condition on this residue.

Strictness for arbitrary positive integral forcing is false: the
offset-five cycle through 23 gives a legal pair with D=5 and both
contents five. That is not a counterexample to the literal-unit
supplier. Dividing its forcing by five also divides its actual values.
The primitive literal-unit minimum-three case remains open.

This does not prove that another unit-specific estimate is impossible.
It identifies the exact input still missing after complete alias removal.
The original stable-state supplier
[[theory/g0_cycles/L2526_strict_coupled_pencil_supplier/_index|L2526]]
uses different observations and remains open. The actual smaller literal
return supplier is also untouched.

## A failed carry compression

The closed carry map is a composition of
`t -> floor((3t+b_i)/2^epsilon_i)`. It cannot generally be replaced by
one affine floor, even in a positive mechanical cell. With eps=(2,2,1)
and b=(2,2,2), its return F has F(2)=4 and F(31)=26. An identity
F(t)=floor((27t+B)/32) would require both 74<=B<=105 and -5<=B<=26.
The entry f=(1,1,1) is the actual rational unit source
(37/5,29/5,23/5), whose minimum exceeds three.

A residue table also has a precise limitation. Successive integer
translations through the floors give F(t+Q)=F(t)+3^K, Q=2^E.
Thus R(t)=QF(t)-3^K t is Q-periodic. Any positive integral period d
would give Q(F(t+d)-F(t))=3^K d, forcing Q to divide d. The least
period is exactly Q. This rules out shortening that table's period,
not circuit representations, special-family formulas, or bounds on
the actual least fixed carry. The adjacent-firing construction avoids
needing this compression for alias removal; it leaves the strictness
gap just stated.
