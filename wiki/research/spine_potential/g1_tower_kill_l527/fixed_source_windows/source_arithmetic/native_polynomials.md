---
name: research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/native_polynomials
desc: |
  Literal coefficient cancellation, whole integer saturation and paid source images give finite useful forms.
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/native_polynomials

***

This is a construction in the specific nonlinear carry-one grammar. It
uses actual coefficients beyond their valuation profiles. The finite result
and its general precision implication are recorded in
[[theory/g1_tower/L11708_literal_polynomial_source_forms/_index|L11708]]. Neither a cofinal price nor arbitrary-H1 acquisition is proved.

## Formal coefficient system

Let d_i=16+i+floor(sqrt i), with unit gaps and carry one. Set

    c_i=i(i-1)/2+sum_(j=0)^i floor(sqrt j),
    q=2/3, z=2^18/3^17, F_Y(X)=sum_i Y^c_i X^i,
    m=3r, n=2r, L=m+n+1,
    E=m(m+1)/2+mn+18L.

For a nonnegative integer tau define

    nu_j=j(c_(m+1)-c_m),
    mu_j=sum_(i=1)^j(c_(m+n+2-2i)-c_(m+n+1-2i)),
    Q_j(Y)=sum_(e=nu_j)^(mu_j+tau) b_(j,e)Y^e,
    Q(Y,X)=sum_(j=0)^n Q_j(Y)X^j.                  (1)

Empty exponent intervals contribute no variable. The bounds nu_j, mu_j
are motivated by the orders at zero and degrees at infinity of normalized
rational exact-Padé coefficients. Strict convexity of c makes the extremal
minor matchings unique: the minimum changes j occurrences of c_m to
c_(m+1); reverse maximum matching gives the increments in mu_j. A rational
function may have nu_j>mu_j, recording a denominator. For the affine
profile c_i=i(i-1)/2 the bounds are mj and j(m+n-j).

Impose the finite integer system

    sum_(j,e: e+c_(k-j)=s) b_(j,e)=0
        for m<k<L and each s<E-18k.                (2)

The matrix entries are zero or one. This uses the literal coefficient of
Y^c_i; a carry-weighted profile would change the entries and is not covered.
For each k in (2), the polynomial [X^k]QF_Y has no term below Y^(E-18k).
Substitution Y=2/3 therefore supplies the binary congruence of order
E-18k. For k>=L all terms satisfy it automatically, because nu_j>=mj
and c_i>=i(i-1)/2 give

    nu_j+c_(L-j)+18L>=mn+m(m+1)/2+18L=E.

The left side increases as L is replaced by k. Put
P=[Q(q,X)F_q(X)]_(degree<=m). For a complete prefix of N>=L rows,

    F_N(z)=sum_(i<N)q^c_i z^i=3^16 C_N/3^P_N,
    3^P_N u_0+C_N=2^K_N u_N.                      (3)

For clarity, P_N in (3) is the total odd exponent and P(X) is the
polynomial numerator. One checks K_i=c_i+18i and
P_(i+1)-16=c_i+17i, proving the series identity. The complete endpoint
also has binary order at least E: K_N>=K_L>=E and Q(q,z) has no negative
binary valuations. Truncating F at N loses only terms of order at least E.

Clear the full power-of-three denominator of
(3^16 Q(q,z),P(z)) to (Araw,Braw). If this pair is nonzero, divide by its
whole gcd g. Then

    A=Araw/g, B=Braw/g, e=E-v2(g),
    endpoint=A 2^K_N u_N/3^P_N,
    residual=A C_N/3^P_N-B,
    A u_0+B=endpoint-residual.                    (4)

Both residuals have binary order at least e. The construction alone does
not ensure a nonzero evaluated pair, an integer nonroot, or useful height.
All three are checked for the retained finite witnesses.

## Failed support and the paid repairs

The tau=0 prescription has no nonzero vector already at r=1:
c_2=3,c_3=6,c_4=11,c_5=17, and

    Q_0=b_0, Q_1=b_5 Y^5+b_6 Y^6, Q_2=0.

The k=4 equations give b_0+b_5=0 and b_6=0; k=5 separates b_5 and b_0,
forcing both to zero. This refutes this support prescription, not all
polynomial filters. At tau=1,

    Q_0=-(1+Y), Q_1=Y^5+Y^6+Y^7, Q_2=-Y^10

satisfies (2), but its full paid price is negative.

The following are exact finite minima for this prescribed support:

| r | 1 | 2 | 3 | 4 | 6 | 8 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Minimum tau | 1 | 3 | 11 | 14 | 32 | 60 |
| Rational kernel rank | 1 | 1 | 2 | 1 | 2 | 5 |

Full column rank modulo the prime 1000000007 rules out the last smaller
tau, and nesting rules out all smaller supports. Exact integer nullspaces
supply the displayed ranks. The affine tau=0 control has a Gaussian kernel
at all six orders. No asymptotic overhead bound follows from this table.

A fraction-free rational nullspace basis need not span the whole integer
kernel. At r=8 the first normalized rows have index greater than 2^4748.
Treating their coefficient sizes as an unavoidable outside cost would
therefore be false. The following exact saturation repairs this defect.

## Whole coefficient saturation

Let B be a k-row rational-kernel basis with integer entries. Choose pivot
columns J and set C=B_J, D=C^(-1)B, so D_J is the identity. Every integer
point of the rational row span is exactly

    zD, where z in Z^k and every coordinate of zD is integral. (5)

Each column of D gives an integer congruence on z. On a current integer
basis, let h be its image modulo M. A unimodular HNF transformation of
the column (h_1,...,h_k,M) gives k zero rows. Their projections to the
first k coordinates generate the **whole** congruence kernel: any integer
solution lifts uniquely with last coordinate -(z.h)/M, and the zero rows
span all such lifts. Its index is M/gcd(M,h_1,...,h_k).

Iterate over all columns, then apply only unimodular size reduction.
This proves saturation, not just containment in a finite-index subgroup.
The checker verifies the full transformation, index, integrality and all
original equations again. No factorization of the denominators is needed.

Each resulting source form is separately cleared and primitively divided.
Align their precision orders by powers of two, then take the whole HNF
of these paid source pairs. A unimodular two-dimensional reduction keeps
explicit multipliers back to all input pairs. Divide each final pair by
its whole gcd and check (4) again. This image module depends on the chosen
saturated basis and its individual primitive divisions; it is not claimed
to be a basis-independent image of the unnormalized coefficient kernel.

## Finite useful price and its limit

All tests fix the same positive 5260-bit source before changing r, tau,
saturation or source-image reduction. It realizes all 82 literal nonlinear
rows, whose unchanged endpoint is used in every residual check. Selected
primitive pairs have 3|A and 3 not dividing B, so their value is nonzero at
every ordinary integer source. Let gain=e-log2 max(|A|,|B|).

| r | tau used | Whole coefficient rank | Gain, approximately | Certified integer lower bound |
| --- | ---: | ---: | ---: | ---: |
| 1 | 1 | 1 | -4.364 | — |
| 2 | 3 | 1 | -1.821 | — |
| 3 | 11 | 2 | 98.236 | 98 |
| 4 | 15 | 4 | 174.560 | 174 |
| 6 | 33 | 7 | 355.531 | 355 |
| 8 | 60 | 5 | 543.193 | 543 |

The integer certificates use e-bit_length(height), not rounded logarithms.
At the minimum tau=14, r=4 has one source direction of gain approximately
-47.309. At r=6,tau=32 the two paid source directions have gains
approximately -3.83 and -3.98. One extra degree gives useful two-dimensional
images; at r=6 it removes all outside primes from their index. At r=8,
whole-kernel saturation is the repair that makes the price useful.
The overhead minima concern existence of coefficient solutions only.
The failed prices name the displayed directions and reduction procedure;
no optimality over all primitive source-image combinations is asserted.

This establishes actual finite constructions, not a growing-order
estimate. The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/coefficient_phase|exact clean-index countermodel]] shows why proving only the
support overhead, kernel saturation or outside-index bound would still
leave an unpaid native binary phase. A cofinal bound for a guarded
representative of height at most 2^(e-omega(r)), omega(r) tending to
infinity, is unknown.

## Native scope and controls

The complete seed21819 rows (2,1,3),(2,63,11), with banks5455,6137,27,
give 3^4*5455+513=2^14*27. At z=2/3 the next coefficient is f_1=84,
not 63(2/3)^2=28: 1+84(2/3)=9*513/3^4. The literal coefficient system
(2) consequently has no justified transfer to this native carry fixture.
Separate binary and ternary profiles, all carries and the actual H1
supplier remain necessary.

The negative-toll cycle at 17 and multiplier-five chart 2^d u=1 modulo3
are replayed; neither supplies (2). Both complete residuals and the whole
gcd remain in every source form. Delta(u)=9(u-7)/4096 shows why formal
rank cannot replace source nonvanishing. Ordinary positivity enters the
final integer price consumer. No statement about a rational or 2-adic
source is substituted for that consumer. The [[research/spine_potential/g1_tower_kill_l527/fixed_source_windows/source_arithmetic/evidence/_index|evidence]] reconstructs all
systems and retained vectors without relying on cached success output.
