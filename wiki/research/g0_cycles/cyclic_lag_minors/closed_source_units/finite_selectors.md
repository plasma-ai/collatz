---
name: research/g0_cycles/cyclic_lag_minors/closed_source_units/finite_selectors
desc: "Strict finite unit certificates and a targeted 306-state counterexample to the bounded selector, including tested pivot and polynomial-unit repairs."
tags: []
sources: []
created: 2026-10-28T00:58:36Z
updated: 2026-10-28T00:58:36Z
---

# research/g0_cycles/cyclic_lag_minors/closed_source_units/finite_selectors

***

**Verification record.** This is a complete author-recorded argument,
tier 0, with finite author checks. No independent review, formal proof,
novelty claim or proof of L526 is asserted. The
[[research/g0_cycles/cyclic_lag_minors/closed_source_units/evidence/_index|portable exact evidence]]
reconstructs its stated controls. The general deductions use the written
proof; numerical experiments are not a universal premise.

Write mu*x_i+c=2^{e_i}x_{i+1} for one closed odd cycle,
with positive exponents, K phases, A=sum e_i, B_0=0 and
B_{t+1}=B_t+e_t. Extend x periodically and B by B_{t+K}=B_t+A.
Put D=2^A-mu^K and S_t=sum_{0<=u<t}mu^{t-1-u}2^{B_u}; S=S_K.
Then D*x_0=cS. For positive forcing and positive labels, D>0;
rotate to the minimum m=x_0. The target uses mu=3,c=1.
All signed and multiplier-five controls keep their native mu and c.
N_{2,3}(z)=|z|_infinity |z|_2 |z|_3 for nonzero rational z;
core_6(n) removes all factors two and three from |n|.

The [[theory/g0_cycles/L2968_full_phase_algebra_cofactors/_index|full phase algebra and affine cofactor identity]]
and [[theory/g0_cycles/L2969_unit_basis_closed_source_height/_index|unit height and paid valuation bounds]]
define the matrices used here. For coprime A,K, theta^K=2,
a_((-At) mod K)=2^(B_t-ceil(At/K))*x_t and
M_(r,s)=2^[r<s]a_((r-s) mod K). The exact functions and masks,
including every zero and determinant clearing, are in the shared evidence.
All decimal values below are displays of exact rational comparisons.

The small first test of the stronger proposed selector inspected every
minor for primitive necklaces of length 2 through 7, at the two smallest
total exponents with positive closure, and with minimum greater than one.
All 141 eligible minimum-rooted words had a strict minor. This supplies
no all-word implication; it did not justify expanding the census.
## Unit selectors and targeted repairs

The declared unit family is T_1^j for j=1,...,6 and T_s^j
for s=2,3,6 and j=1,2. Every operator uses determinant-one matrices.
For each, degree one tests all coefficients; degree two and three use
the regular actual-phase row/column lags 1,2,3 and all K bases.

| source | strict masks | best norm | operator / degree |
| --- | ---: | ---: | --- |
| first 306 | 2 | 0.6103675648 | T_1^2 / 2 |
| modified 306 | 2 | 0.6315862533 | T_1^2 / 2 |
| third 306 | 606 | 0.0001384675 | T_6^2 / 3 |
| 929-cancelling 306 | 2 | 0.6109237047 | T_1^2 / 2 |

The first, modified and prime-cancelling quadratic uses basis rows
(0,127), columns (159,234), and H=32, so its determinant clearing is
2^64. The two/three valuations of the first two values are (-27,1).
The first quadratic's three contributing actual-phase arrays are

    ((165,162),(166,163)),
    ((218,215),(219,216)),
    ((271,268),(272,269)).

The unit matrix specifies their binomial weights and cyclic wrap
factors exactly. These are interleaved actual contexts separated by
53 phases, not a claim that a basis shift of one is one orbit step.
The best third-control cubic has rows (0,127,254), columns
(139,214,289), H=15 and determinant clearing 2^45.

**False bounded selector.** The first source has B_165=244 and
(e_164,e_165)=(1,5), with zero-based exponent indices. Raise B_165
by two, replacing that adjacent pair by (3,3), and leave every other
prefix height unchanged. All exponents remain positive, A and K are
unchanged, and the source remains primitive and ballot, with minimum
about 1438.611961. The exact change is

    Delta S=3^(K-1-165)2^244(2^2-1).

For this source the entire declared unit family has no strict minor;
its least nonzero norm is one. The intermediate height increase by
one still has two strict masks, best norm about 0.8360333. Thus the
failure is a targeted adjacent-exponent transfer, not an enlarged
random word search. Its W changes only from about 1.47135203 to
1.47135735. Real smallness of the bridge alone cannot preserve
the paid local certificate.

The exact height-polynomial change is

    Delta G=3 theta^(K B_165-A*165)/(theta^A-3).

Its full norm has two/three norm 1/D. This is not a source certificate:
it subtracts labels of two different cycles. An ordinary source is
not authorized to inherit the other source's ordinary integrality.

**Forcing-pivot repair, first test false.** On the edited source,
T_6^2 has the quadratic pivot at rows (0,127), columns (195,16),
whose free-root identity is exactly

    pivot = c^2/2^39.

For c=1 this is a dyadic unit, so taking its Schur complement is a
legitimate source-conditioned operation. The complete first border
test uses every remaining row and column: all 92416 cubics are
nonzero, none is strict, and the best norm is about 1.79294344.

The next degree repair uses fraction-free condensation. If P_(u,v)
is a cubic bordering the fixed quadratic pivot p, and (u0,v0) is
the least-norm cubic, then

    p Q_(u,v)=P_(u0,v0)P_(u,v)-P_(u0,v)P_(u,v0).

The evidence checks exact division and independently compares direct
quartic determinants. All 91809 permitted quartics are nonzero,
none is strict, and the best norm is about 2.39751334. Degrees three
and four retain clearings 2^96 and 2^128, respectively.

For an offset clearing c=q the pivot scales by q^2, its cubic border
by q^3, and its Schur quotient by q. The quotient need not be
S-integral merely because the offset labels are integers. The raw
cubic/quartic certificates are therefore the retained controls, and
their q^3/q^4 norm identities and ordinary floors are checked.

**Mixed, signed and inverse-unit repairs, first tests false on the
edited source.** The six products T_s T_t, s<t in {1,2,3,6}, were
tested in the same regular families. None is strict there, although
the third original control has 367 strict masks under these products.
The edited source was also tested with theta^s+1 and its square for
s=1,3,9,17, and with U_3^(-1),U_6^(-1),U_1^2/U_3,U_1^2/U_6.
All are explicitly represented integral units of norm one. None
gives a strict mask in that declared family. Their full polynomial
coefficients and row absolute-sum costs are retained. In particular,
the inverse operators are not being treated as coefficient-free.

Every native control preserves its multiplier and sign. The original
unit tests include positive 3x-1, negative 3x+1, both native 5x+1
cycles, and all specified ordinary offset clearings. Every nonzero
ordinary raw minor meets its norm floor. Positive-forcing real-height
claims are not applied to the signed controls. Native-five affine
normalizations keep their five-powers; the literal two/three floor is
also checked where those raw matrices are used.
