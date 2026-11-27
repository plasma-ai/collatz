---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/paid_repairs
desc: "Forty original-source auxiliary polynomials and thirty-two complete-head pencils with full primitive prices."
tags: []
sources: []
created: 2026-10-28T19:06:50Z
updated: 2026-10-28T19:06:50Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/paid_repairs

***

For a binary sequence epsilon_i, put

    r=2/3, q=2^10/3^8, z0=2^38/3^27, z1=(32/27)z0,
    c0=-51/5, c1=(56/5)(32/27)^5,
    E_n=sum_(0<=i<=n) epsilon_i,
    f_n=r^E_n q^binom(n,2)(c0 z0^n+c1 z1^n),
    C=16r^7, h_k=sum_(j<k)f_j,
    Phi(Z)=sum_(n>=0) f_n Z^n, T(Z)=Phi(Z)-f_0.

[[theory/g1_tower/L3969_bounded_defect_coefficient_lift/_index|L3969 identifies these exact coefficients and their valuations]]
with the complete blocks `1^(7+5i+epsilon_i)0(11010)^(5+i)`.
After the complete prefix `1110`, the original two-adic source is
`xi=-(35+C Phi(1))/27`; the prefix coordinate is `(27xi+19)/16`.
The value `Phi(1)` in this source identity is a two-adic sum. Its real sum
must not be substituted for it.

## One-source nonlinear construction

[[theory/g1_tower/L3970_complete_source_function_zero/_index|L3970 proves the ungrouped formal-function bound used here]].
Its finite specialization must still be checked as a separate polynomial.

Choose a finite set of monomials Z^j T^i. For each column compute the exact
series coefficients of that monomial. With K columns, cancel coefficients
0,...,K-2 by rational row reduction. This gives an exact polynomial
P(Z,T); L3970 prevents it from being the zero formal function. In all the
retained cases the row rank is K-1 and the first nonzero formal coefficient
is at K-1. Specialization at Z=1 is separately checked to give a nonzero
polynomial of the intended degree.

With C=16r^7, the complete original polynomial is

    Q(X)=P(1,-(27X+35)/C-f_0).                            (13)

Its least rational denominator is cleared and the gcd of *all*
coefficients is removed. The resulting primitive polynomial is evaluated
at xi reconstructed independently from prefix 1110 and the full ordinary
blocks. Its exact valuation is checked at two precisions. Nothing is
evaluated at independently selected finite realizers.

For a complete cut k and block length b, let

    mu_j=sum_(h<b) f_(k+b j+h), H_k=sum_(i<k) f_i,
    T_(k,b)(Z)=sum_(j>=1) mu_j Z^j.

The same construction replaces f_0 in (13) by H_k+mu_0. Consequently
T_(k,b)(1)=Phi(1)-H_k-mu_0; the grouping drops no source term. This is the
tested repair to the separate branch-value problem. No branch value is
assumed integral. The general bound L3970 is stated for the ungrouped T;
the grouped finite tests verify their ranks and first residual directly.

Four designs were tested, preserving every primitive coefficient:

* Rectangles 0<=i<=d, 0<=j<=m, d=1,...,4 and m=1,2,3: 12 cases.
* The nonlinear rectangles d=2,3, m=1,2 after cuts k=4,8: 8 cases.
* The same nonlinear rectangles with complete block lengths b=4,8: 8 cases.
* Staircases 0<=j<=m+s(d-i), d=2,3,4, m=1,2, s=1,2: 12 cases.
  These allocate more coefficient slots to the lower source powers,
  responding to the 1/e contraction in (11), rather than repeating a
  rectangular coefficient allocation.

Every one of these 40 finite primitive polynomials has **no root modulo
3**, hence no integer root at all. This is checked on every residue class
using its retained complete coefficients. It is a stronger finite integer
guard than positive coefficients. A positive real root in some of the
examples therefore does *not* mean an admissible positive-integer zero.
The mod-3 guard is not claimed here for every order.

Representative exact precisions and diagnostic paid gains are:

| Design | Degree | H | log2 coefficient 1-norm | (H-log2 norm)/degree |
| --- | ---: | ---: | ---: | ---: |
| rectangle m=1 | 1 | 148 | 135.8616 | 12.1384 |
| rectangle m=1 | 2 | 246 | 325.5013 | -39.7506 |
| rectangle m=2 | 2 | 447 | 731.1636 | -142.0818 |
| rectangle m=2 | 3 | 621 | 1669.4895 | -349.4965 |
| cut 4, rectangle m=1 | 2 | 871 | 1004.2837 | -66.6419 |
| cut 8, rectangle m=1 | 2 | 1819 | 2078.5263 | -129.7632 |
| block 4, rectangle m=1 | 2 | 1722 | 3918.5957 | -1098.2978 |
| block 8, rectangle m=1 | 2 | 5512 | 14556.3920 | -4522.1960 |
| block 8, rectangle m=2 | 3 | 18631 | 100895.3448 | -27421.4483 |
| staircase degrees [3,2,1] | 2 | 502 | 674.9152 | -86.4576 |
| staircase degrees [5,3,1] | 2 | 812 | 1153.7292 | -170.8646 |

The only positive paid gain among all 40 is the first affine example.
All 37 nonlinear examples have strictly negative gain, certified by the
integer comparison norm>2^H. All have the finite integer-root guard.
Thus root admissibility is *not* the failure of these particular tests;
the original coefficient price is. The staircase [3,2,1] improves the
same-column rectangle [2,2,2] but still has negative paid gain. No fitted
asymptotic, universal price ceiling, or failure of every auxiliary is
inferred from this table.

A short secondary check tested the untested even-index version of the
stride-two pencil: indices 2+2i+2j, normalization r^(-k/2). Every head is
still complete. Its real guard follows from the unweighted sampled-pencil
guard and row/column geometric rescaling. At N=2,4,6,8,10 the paid gains
per degree are 10.1983,-20.9038,-100.4840,-235.0589,-426.2319.
Every coefficient gcd after least clearing is one. Sampling the
defect-free last forcing layer therefore does not repair these finite
prices. It is not a theorem about every phase choice.
## Complete-head pencil prices

[[theory/g1_tower/L3974_complete_source_positive_pencils/_index|L3974 proves the specified all-order root guards]].
The following exact finite comparisons concern primitive prices.

Every polynomial is interpolated exactly and checked at another argument.
Its least common denominator and full coefficient gcd are removed. The
resulting primitive polynomial is evaluated at the original source rebuilt
directly from all ordinary blocks following 1110, at two different precisions.
The same exact finite valuation is required at both precisions. The actual
integer comparison of `||P||_1` with `2^H` decides each gain sign; floating
logarithms only display the value per degree.

| Family | N=2 | N=4 | N=6 | N=8 | N=10 |
| --- | ---: | ---: | ---: | ---: | ---: |
| Full E, odd stride 2 | 16.054 | -6.267 | -83.420 | -216.781 | not run |
| Full E, stride 4 | -31.118 | -256.153 | -699.188 | not run | not run |
| Full E, row stride 2 / column stride 1 | 20.658 | 20.590 | -8.428 | -59.378 | -150.807 |
| Consecutive, no E normalization | 19.689 | -7.036 | -34.632 | -72.717 | -132.231 |
| Consecutive, ceiling parity normalization | 6.174 | 1.853 | -34.223 | -71.755 | -131.532 |
| Consecutive, floor parity normalization; finite guard only | 23.580 | 1.116 | -34.940 | -76.372 | -132.506 |

For example odd stride two, N=4 has exact H=2574 and coefficient norm
logarithm about 2599.068; N=8 has H=17513 and norm logarithm 19247.252.
There is no omitted full gcd in these cases: it is one after least clearing.
The asymmetric N=8 and N=10 cases have additional gcds 49 and 7 respectively;
these are divided before displaying the losses. Every listed finite
polynomial has positive coefficients.


## Failure and repair scope

The odd and asymmetric samples, removal of cumulative defect scaling,
ceiling/floor parity scalings, complete tail cuts, complete block grouping
and staircase source-degree allocations all retain the original source.
None supplies the missing cofinal paid estimate. The forty nonlinear/affine
auxiliaries have finite modulo-three guards, so a positive real root in an
example is not an admissible integer zero. Their exact norm comparisons,
not a failure of that guard, give the stated nonlinear losses.

The two assets [original polynomials](evidence/assets/original_polynomials.json)
and [pencil polynomials](evidence/assets/pencil_polynomials.json) contain
all 72 complete primitive coefficient vectors, exact inputs, denominators,
gcds and source valuations. The [driver](evidence/main.py) reconstructs
them rather than accepting stored success fields. It also retains the
odd content 49 and 7 in the asymmetric order-eight and order-ten cases.
These finite results do not bound every kernel direction, order, phase
choice or source polynomial.
