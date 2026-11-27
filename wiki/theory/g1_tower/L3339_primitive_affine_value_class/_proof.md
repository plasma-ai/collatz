---
name: theory/g1_tower/L3339_primitive_affine_value_class/_proof
desc: |
  The dyadic localization permits odd lifting; the affine slice is a congruence lattice whose nonzero value classes detect irrationality.
tags: []
sources: []
created: 2026-10-26T13:45:00Z
updated: 2026-10-26T13:45:00Z
---

# theory/g1_tower/L3339_primitive_affine_value_class/_proof

***

The coefficient norm is the sum of absolute values. Write v2(0)=+infinity
only in divisibility conditions; every stated exact valuation is finite.

### Odd saturation preserves the complete primitive certificate

By [[theory/g1_tower/L3337_unweighted_term_jet_index/_index|the dyadic jet theorem]],
U_n has full rank and its localization at 2 is the stated diagonal
Taylor module. Choose an integer row basis H for U_n. For an integer
coefficient vector Q in J_n the rational row Q H^(-1) is 2-integral.
Its finitely many denominators are odd. Their least common multiple t
is odd and positive, and tQ belongs to U_n. The converse follows by
dividing by the dyadic unit t. Hence

    J_n={Q in Z[X]: tQ in U_n for some positive odd t}.       (1)

If C is the full coefficient gcd of nonzero Q, then the full coefficient
gcd of tQ is tC. Thus both its primitive polynomial Q/C and v2(C)
are unchanged. This uses the complete gcd, not selected prime factors.
It imposes no bound on t, and none is needed for this primitive equality.

The character

    chi_n(Q)=Q(rho)/2^w_0 modulo 2,       Q in J_n,

is defined by the value divisibility. It is onto, since the constant
polynomial 2^w_0 belongs to J_n. The class chi_n=1 consists exactly
of the polynomials of value valuation w_0. Odd lifts preserve this class.
For a polynomial in it, complete primitivization gives exact value
valuation w_0-v2(C); nonvanishing is proved, not inferred from its degree.

### The affine slice

Let Q=AX+B belong to J_n. Its first derivative says 2^w_1 divides A.
The value condition and rho in Z_2 then imply that 2^w_1 divides B.
Conversely these two coefficient divisibilities and the value condition
are sufficient, since all higher jets vanish. Therefore, with h_n=w_0-w_1,

    J_n intersect Z[X]_(degree<=1)
      =2^w_1 {AX+B: v2(A rho+B)>=h_n}.                      (2)

The first value class in (2) corresponds to valuation exactly h_n in
the braces. The displayed factor 2^w_1 multiplies value and coefficient
norm equally. Further powers of 2 in the coefficient gcd do the same.
An odd gcd can be divided without changing the value class; hence
least-norm representatives of this class have no odd content.

### Rational banks bound every primitive gain

Suppose rho=a/b in lowest terms, with b positive and odd, and put
B_0=max(|a|,b). For a nonzero-value affine integer polynomial P=A X+B,

    2^v2(P(rho)) <= |Aa+Bb| <= B_0 ||P||_1.                 (3)

Consequently every such gain is at most log2 B_0. In particular psi(h)
is bounded, and no cofinal sequence in the statement is possible.
Polynomials vanishing exactly at rho do not belong to a nonzero value
class and cannot evade (3).

### Irrational banks give arbitrarily good finite-valued approximants

Suppose rho is irrational. For an integer r>=1 consider the
(2^r+1)^2 pairs (A,B) with 0<=A,B<=2^r. Their residues A rho+B
modulo 2^(2r) occupy only 2^(2r) classes. The difference of two
colliding pairs gives a nonzero integer polynomial Q of degree one,
coefficient norm at most 2^(r+1), and value valuation at least 2r.
It is degree one because a nonzero constant of absolute value at most
2^r cannot be divisible by 2^(2r). Irrationality makes its valuation finite.

Divide Q by its complete content C=2^c C_odd, and call the resulting
primitive polynomial P. Write v=v2(P(rho)), H=log2||P||_1. Then

    v>=2r-c,       H<=r+1-c-log2 C_odd,
    v-H>=r-1,      v>=2H-2.                                (4)

The finite v are unbounded, and each approximant has gain at least
v/2-1. If h>=v, the polynomial 2^(h-v)P has valuation exactly h
and norm 2^(h-v)||P||_1. Therefore

    psi(h)>=v-H for every h>=v.                             (5)

Equations (4)-(5) prove psi(h) tends to infinity. Together with (3),
this proves the claimed equivalence for every dyadic bank. No rate
depending only on h is obtained from (5).

### Cofinal ambient orders do not weaken the irrationality assertion

Strict increase and strict discrete convexity of the integer clock imply
T_(j+1)-T_j>=j+1. Direct subtraction gives

    h_n=T_(n-2)+n(T_(n-1)-T_(n-2)) >= n(n-1).              (6)

These h_n strictly increase. For one of the approximants from (4), with
v sufficiently large, choose the least n>=3 with h_n>=v. Then
h_(n-1)<v, so (6) gives n<=2+sqrt(v). These least orders are unbounded
as v tends to infinity; pass to a subsequence on which they increase.

Set Q_n=2^(w_0-v)P. It is integral, its value has exact valuation w_0,
and its slope is divisible by 2^w_1 because v<=h_n. Thus (2) puts
it in J_n. By (1), an odd multiple belongs to U_n. Complete
primitivization of either version is the original P. Finally,

    (v2(P(rho))-log2||P||_1)/n
        >=(v/2-1)/(2+sqrt(v)) -> infinity.                  (7)

This proves the cofinal implication without presuming that a returned
lattice basis consists of shortest vectors. The converse is already (3).

### The missing arithmetic input

The proof applies to every center rho satisfying the hypotheses,
including rational centers with exactly the same clocks and local
indices. In particular rho=1, L_j=X-1+2^T_j is an explicit integer
control. All positive-gain polynomials in this control vanish at one;
no such polynomial can lie in the required nonzero value class.

For a reset tape the unresolved assertion is about its specific dyadic
bank, which contains the multiplier and carry data. The generic lattice
equivalence does not show that this bank is irrational, and a formal
compatible residue is not an infinite positive integer orbit.

An inadmissible exact root is a separate possibility. For example the
3x+1 reset tape d_j=2,g_j=1 has compatible bank rho=-1, since its
defining geometric sum is -1/(9-8). The exact linear relation X+1
excludes a positive integer bank even though its nonzero value-class
gain is bounded. Sampling at j^2 gives strictly convex clocks if the
present hypotheses are desired, without changing the bank. Thus the
finite nonzero-value criterion here is not necessary for the broader
pair-or-admissible-root route.
