---
name: research/models_computation/source_arithmetic_tools/mahler/ternary_container
title: "Ternary escape at the complete original source"
desc: "An exact integer-zero container has finite separation certificates; uniform useful selection still needs the actual numerator arithmetic."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-12-09T06:46:49Z
---

# Ternary escape at the complete original source

***

The [[theory/models_computation/L11192_ternary_integer_zero_container/_index|ternary container theorem]]
puts every integer-source zero form into one source-independent sublattice.
The [[theory/models_computation/L11193_finite_ternary_separation/_index|finite separation theorem]]
certifies escape in sixteen actual-source instances and proves its failure
in four fixed-positive-integer controls. Uniform escape remains open.

Use the complete source and notation of
[[theory/models_computation/L11178_quadratic_source_odd_conductor/_index|L11178]].
Put y=35U+cV, Z_M=27UM+y and
Gamma3={lambda in Gamma:v3(y)>=3}. Its index is 3^(D3+3).
A vector outside Gamma3 gives a primitive full pair with
v3(a)>v3(b)=0, hence nonzero value at every ordinary integer.
At d=ceil(5n/3), J=floor(12n/5), the sufficient minimum comparison is

```text
S3: lambda_1(W Gamma3)>lambda_1(W Gamma).
```

Together with the
[[theory/models_computation/L11179_rectangular_weighted_height/_index|ordinary first-minimum bound]],
S3 supplies a useful vector at the full affordable height. Under the
one-original hypothesis xi=M, the complete conductor and full clearing
then give the contradiction in the
[[research/models_computation/source_arithmetic_tools/mahler/construction|end-to-end construction]].
S3 implies the corresponding quadratic-family exclusion theorem; its
relation to the general target is not established as strictly weaker.
It is not an independently confirmed keystone. A useful vector can lie inside
Gamma3, so S3 does not replace every slab, odd-coset or rank-two supplier.

## Exact finite certificates and controls

The finite proof retains an ambient vector and a complete container
basis, checks the latter's index against a reconstructed saturated
kernel, and compares an exact Gram lower bound with the ambient
vector's true weighted norm. It never infers shortest-vector status
from a lattice reduction output. The cases cover Thue n=6,8,10,12
and six specified prefixes at each of n=14,16. Each permits arbitrary
continuation of its retained prefix, but other prefixes remain uncovered.
The Thue complete exclusion margins K-H are
165,300,492,736,1021,1340, respectively.

For the profile, PF, large-twist and least-twist sources at n=12,
M=1895 is the same fixed original in every head. An exact zero-ball
bound proves that every shortest vector has value zero there. The
large apparent conductor-minus-height difference of a zero pair
cannot be spent. These controls preserve the relevant local profile;
the useful estimate must exploit unshared actual-source arithmetic.
The [[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|retained inputs and direct checker]]
contain all coefficients, denominators, content and control definitions.

## What the failed repairs actually require

**Top elimination.** Eliminating the last n columns at three gives a
single cyclic character on the free coordinates. Its full unit residues
include every pivot correction. Local valuations of those residues do
not bound the ordinary magnitude of their centered sum. The actual
source and least-twist control have the same valuation pattern while
the latter has cheap zero forms. No source-specific estimate on the
coupled residue sum is proved. A repair must use the actual units and
weighted coordinate sizes together.

**Backward rows.** Membership in Gamma3 does not imply the exact
backward cancellations R_(-s)=sum_j W_j lambda_j f_(J+j-s)=0.
For the retained short n=12 true container vector, R_(-1),...,R_(-4)
are nonzero with ternary valuations -3508,-3508,-3222,-2954. These
are reconstructed directly from the complete retained basis.

There is a valid transport identity. For u in Gamma(n+s,d,J-s),
J>=s, set raw lambda_j=q^(sj)u_j. Then
W_J lambda=W_(J-s)u, and old row t is new row t+s. The difference
between the two full V coordinates is the sum of the first s cancelled
new rows, with factors q^binom(J-s+t,2); thus both original
coefficients agree. Clearing all raw denominators by D and dividing
the full coordinate gcd g multiplies both weighted norm and source
pair by D/g. This factor may be less than one and must be retained.
The identity does not place the transported vector inside Gamma3.
A uniform relaxed-congruence repair must control the coupled carries
and this complete integral price.

**Duality.** The correct integral character is
Phi=2^D2*3^D3*y and the modulus is N=3^(D3+3). For L=W Gamma,

```text
(W Gamma3)*=L*+Z*(f_Phi/N).
```

Omitting the dyadic clearing is false already on Gamma=Z with
y(x)=x/(2*3^D). The actual container is 3^(D+3)Z, but the
uncorrected proposed dual has an extra denominator two.
Nor does one generator's distance determine a minimum bound:
unit multiplication modulo N leaves the container unchanged while
moving that distance. On Z^2, for odd N, the character
((N-1)/2,0) has centered generator distance near one half but
container NZ times Z with unchanged first minimum.

A sufficient repair is a complete independent dual frame. If r
independent covectors of the container dual have Euclidean norm at
most Y, every nonzero primal vector has a nonzero integral pairing
with one of them. Hence its infinity norm is at least
1/(sqrt(d+1)Y). A frame with Y<1/(sqrt(d+1)X), for a known
ambient vector of norm X, proves S3. Its uniform construction from
the actual numerator is open. This is a restated missing estimate,
not a shorter proof already in hand.

**Cramer nonvanishing and price.** For any n+1 distinct columns,
form the primitive cofactor vector lambda of the first n rows.
Strict reversing valuation assignments make every needed minor
nonzero. In the complete tail expansion

```text
Lambda=sum_(t>=n) q^binom(J+t,2) A_t lambda,
```

the term t=n is uniquely least in binary valuation. Moving the
last determinant row from n to t>n changes its reversing product by
10(t-n)j_min+38(t-n)+E_(J+t+j_min)-E_(J+n+j_min), in addition
to the increasing tail prefactor. Primitive cofactor normalization
subtracts the minimum cofactor valuation. Thus

```text
v2(Lambda)=10binom(J+n,2)
 +v2(det(rows 0,...,n; chosen columns))
 -min_j v2(the n-minor omitting column j).
```

This proves nonvanishing. It does not prove a universal cubic lower
bound on primitive height. Such a price theorem would also have to
control full cofactor content and exceptional column shapes.
The finite unfavorable shapes do not establish that theorem.

## Next useful comparison

The actual numerator
N_k=(7*2^(5k+28)-51*3^(3k+15))/5 satisfies
N_(k+2)=59N_(k+1)-864N_k. Partial separate-component rows retain
this arithmetic without exhausting the rectangular width. The
[[research/models_computation/source_arithmetic_tools/mahler/quadratic_lifts|partial-image comparison]]
at (n,d,J)=(12,20,28) gives two independent, affordable full source
pairs after one or two additional component rows. The fixed-1895
control pays negative margins in the same comparison. These are
useful finite witnesses, not a bound for the full weighted quotient.

The next missing input is a uniform useful-image or ternary-escape
bound for the actual recurrence with its original weights. A smaller
kernel, a rank count or an additional contact digit alone does not
provide it. Full Thue branching and nonlinear specialization remain
alternative routes, with the entire parameter and primitive-content
prices retained.

## Native scope

The short applicability pass has the following conclusions. Row names
refer to the [[research/models_computation/source_arithmetic_tools/mahler/applications|seven priced application interfaces]].

| Interface | Action and remaining input |
| --- | --- |
| GE_bin source-paid RC | Acts on the quadratic grammar; arbitrary native representation, original root and RC/source-credit transfer are absent. |
| Three-ratio nonresonance | The primitive ternary guard applies to a complete integer chart; no uniformly affordable native row is constructed. |
| Mixed phase | No action on the full Haar graph or cumulative signed energy without a priced scalar representation. |
| Complete Thue reset | Acts on complete cancellation, conductor and finite escape; uniform height, arbitrary H1 and the full reset endpoint remain open. |
| Fixed-u0 stabilization | Needs an actual-source identification and weighted image estimate that are not supplied. |
| Native re-entry | Does not supply post-departure continuation or original-paid merger credit. |
| Common-endpoint tail | Does not supply a deep population or capped eighth-moment estimate. |

The exact signed cycles through 5 and 17 and quinary cycles through
13 and 17 have periodic clocks and do not satisfy the growing quadratic
clock hypothesis. Signed M5 originals also lack the positive-original
real guard. Within the quadratic grammar, the fixed-integer controls
satisfy local arithmetic while failing affordable escape. No excluded
native class is inferred from the finite supplier certificates.
