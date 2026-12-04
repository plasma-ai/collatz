---
name: theory/models_computation/L12828_full_pinned_comparison_catalogue/_proof
desc: "The full pinned comparison catalogue uses comparison-length mismatch depths and preserves literal prices under source prefixes."
tags: []
sources: []
created: 2026-10-29T17:59:06Z
updated: 2026-10-29T17:59:06Z
---

# theory/models_computation/L12828_full_pinned_comparison_catalogue/_proof

***

Fix the complete original denominator D=2^A-3^K>0 and the odd
rotation numerator rho. For a binary word u of length n and weight k>=1,
let D_u=2^n-3^k, r_u=sum_j 3^(k-1-j)2^t_j and
N=D_u*rho-D*r_u. The first and last pins imply n>=2 and 1<=k<n.

For N nonzero, put c=v2(N). The exact inverse construction of
[[theory/models_computation/L12538_periodic_comparison_inverse_transfer/_index|L12538]]
identifies c as the first mismatch of the source and periodic comparison
parity streams. For c<n, compute a=D_u*rho*2^(-c) modulo D in [0,D).
If a=0, there is no nonzero odd integer q in (-D,D) in that residue
class. Otherwise the unique such q is a when a is odd and a-D when a is
even. A strict hit must therefore have

    r_u=(D_u*rho-2^c*q)/D.

Conversely, if this constant decodes to a word of the stated length and
weight with the desired pins and D_u>0, its N is exactly 2^c*q, so the
valuation is c and its residual q/D is nonzero and strict. The exact
decoder gives both directions; mere range or congruence membership does not.

For c>=n, the parity streams agree for their first n positions. Hence
u must be the actual length-n source prefix. Test that single word directly,
including its exact N, valuation, pins and conductor sign. This also retains
prefixes whose reduced seed fails an imposed comparison restriction. These
two cases exhaust the full catalogue. Summing n weights and n depths for
n<=L gives O(L^3) candidates plus one prefix per n. This count is not a
bit-complexity or literal-price bound.

For an efficient exact scan retain
B=D*l_c+2^c*a_c with B=D_u*rho and 0<=a_c<D. At c=0 use divmod(B,D).
If a_c is even, the next pair is (l_c,a_c/2). If a_c is odd, it is
(l_c-2^c,(a_c+D)/2). Substitution proves the invariant at c+1. The
candidate constant is l_c in the odd case and l_c+2^c in the even case.
A zero residue remains zero at every depth.

For literal compilation, follow actual source rows to
2^E*x_t=3^h*x_s+S with E>=c. For R=(a*x_s+b)/2^c choose centered
u congruent to a*(3^h)^(-1) modulo 2^c, and put
v=(a-u*3^h)/2^c and C=(b-u*S)/2^c. L12538 proves these are integers
and R=u*2^(E-c)*x_t+v*x_s+C*U. The mass is at most
|u|*2^(E-c)+|v|+Ucost*|C|, support at most four and height at most
mass. The complement U-R costs at most Ucost more, has even coefficient
sum and image in (0,2).

At the actual minimum m>1, 3m+1=2^e*y with y>=m implies e=1,
and 2^f*m=3z+1 with z>=m implies f>=2. Thus its binary period W
starts 11 and ends 0. Exact closure, equivalently the prefix identity of
[[theory/models_computation/L12540_periodic_comparison_fibres/_index|L12540]], gives

    N_(W^j*u)=2^(jA)*N_u.

For one prefix this follows from r_(Wu)=3^k*r_W+2^A*r_u and
r_W=rho; induction gives all j. Valuation rises by jA, so R is
unchanged. A seed ending 0 acquires the strong initial pin for j>=1.
Since (2^A/3^K)>1, the ratio
(2^A/3^K)^j*(2^n/3^k) eventually exceeds one, giving positive
comparison conductor. The original literal vector already represents
that same R at the same complete source. Reusing it keeps mass, height
and support exactly unchanged; this is a pointwise statement, not an
identity of affine functions off the source.

On an ordinary source N/D is integral. When nonzero, its normalization
is an odd integer and cannot be strict. Neither the catalogue nor the
prefix operation supplies the missing ordinary-source seed.
