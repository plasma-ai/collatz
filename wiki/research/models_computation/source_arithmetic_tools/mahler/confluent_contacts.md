---
name: research/models_computation/source_arithmetic_tools/mahler/confluent_contacts
title: "Confluent source contacts and their complete price"
desc: "Euler derivatives give a second source image and extra binary precision, but exact small-order cofactor kernels retain an unpaid degree and coefficient cost."
tags: []
sources: []
created: 2026-10-30T00:00:00Z
updated: 2026-10-30T00:00:00Z
---

# Confluent source contacts and their complete price

[[research/models_computation/source_arithmetic_tools/mahler/_index|Quadratic source arithmetic]].

These are author-derived arguments and exact finite tests, without
independent verification. They use the complete two-component source
r=2/3, rho=32/27, q=1024/6561, z=2^38/3^27,
w_l=r^E_l(-51/5+(56/5)rho^(l+5)), h_l=z^l w_l,
S=sum_l q^binom(l,2)h_l and xi=-(35+cS)/27, c=2^11/3^7.
Here E_l is the cumulative binary Thue count through l. For polynomial
coordinates P_j, put lambda_j=z^(-j)P_j(q),
mu_j=q^(-binom(j,2)-Jj)lambda_j, U=sum_j mu_j,
V=sum_j mu_j H_(J+j), with H_k=sum_(l<k)q^binom(l,2)h_l.
The raw original pair is (27U,35U+cV), normalized by its entire least
common denominator and common integer content. The
[[theory/models_computation/L13106_even_block_polynomial_lifting/_proof|even-block proof]]
and [[research/models_computation/source_arithmetic_tools/mahler/even_blocks|useful-tail sketch]]
retain the exact source and all open transfers.

## The Euler-derivative repair, including its extra precision

Write E=Q d/dQ and K_tj=w_(J+t+j)Q^(tj). Impose both polynomial
equations

    sum_j K_tj P_j=0,  sum_j j K_tj P_j=0,  0<=t<n.

Differentiating the first gives K_t(EP)=-t K_t(jP)=0. Thus P and EP
both cancel all original n rows, and their pair images can be independent.
This is a genuine way to change a source image; scalar Q multiplication
only scales it. Nonzero-image independence is a separate condition.

### An unconditional degree cost

Let e_j=deg P_j for nonzero P_j. At every t in0,...,n-1 the largest
exponent among e_j+t j must occur at at least three distinct j. Otherwise
the two leading-coefficient equations, with rows1 and j and nonzero w,
form an invertible one- or two-column Vandermonde system. In the upper
envelope of the lines e_j+t j, the face at each of these n parameters
therefore has horizontal width at least2. The faces occur in increasing
column order and have disjoint interiors. Summing their widths gives
d>=2n. Summing their vertical drops gives

    D>=2 sum_(t=0..n-1)t=n(n-1).

For h moments j^s,0<=s<h, the same Vandermonde proof gives d>=hn and
D>=h*n(n-1)/2. These statements use characteristic zero and nonzero
weights; they do not rely on the source being an integer.

Using only the old ordinary-row conductor, this cost would exhaust the
quadratic price allowance. That alone is not a correct rejection of the
repair: the extra cancellations also buy extra native tail valuation.
The next calculation retains that gain.

### Paired-row determinant valuation

For the actual source v2(w_l)=E_l, and E_l is nondecreasing with increments
zero or one. Take the2n pivot columns0,...,2n-1 of the two-moment matrix.
Group its determinant expansion by unordered pairs assigned to the n
row indices t. Each term is a signed product

    product_t (j_t^+-j_t^-) w_(J+t+j_t^-) w_(J+t+j_t^+)
              Q^[t(j_t^-+j_t^+)].

The reverse assignment puts the adjacent pair
{2n-2t-2,2n-2t-1} in row t. Its exponent and binary weight are

    A=n(n-1)(4n-5)/6,
    b0=sum_t [E_(J+2n-t-2)+E_(J+2n-t-1)].

It is the unique assignment of least exponent, and its pair differences
are all one. Sorting any other assignment toward it by inverted exchanges
decreases the exponent by at least the exchanged column distance. The
corresponding E-sum changes by at most twice that distance. Thus a term
whose exponent is A+k has E-sum at least b0-2k; its difference factors
have nonnegative binary valuations. At v2(q)=10 it has valuation at
least10A+b0+8k. Hence the pivot determinant has exact valuation10A+b0.

Append a new value row at u>=n and the column2n. The reverse assignment
puts column0 in this row and shifts each old pair up by one. Its exponent
is A+2*C(n), all pair differences are again one, and the same exchange
argument proves a unique least binary valuation. Put

    bshift=sum_t [E_(J+2n-t-1)+E_(J+2n-t)].

For the cofactor polynomial tuple P on columns0,...,2n, with all its
common polynomial factors removed, and R_u=sum_j q^(uj)w_(J+u+j)P_j(q),
the exact quotient identity gives

    v2(R_u)-v2(P_(2n)(q))
       =20*C(n)+E_(J+u)+bshift-b0.

The complete tail term also includes q^C(J+u) z^(J+u). Its valuation
strictly increases with u, so its first term proves exact nonvanishing
of the infinite source value. This applies at every n and J; all
coefficients and common polynomial divisions are retained. It does not
bound the coefficient norm or the final primitive pair height.

For a wider confluent kernel, append any free column m>=2n instead.
The least exponent is unchanged, the row0 pair difference is now
m-2n+1, and its valuation is nonnegative. The same exchange estimate
gives a lower valuation bound, with the E-sum increased by
E_(J+m)-E_(J+2n)>=0. Summing over free coordinates preserves this
bound. After the usual integer lambda clearing it improves the
ordinary-row conductor by5n^2+O(n), without asserting nonvanishing.

### The repaired allowance and its exact new failure point

Put h=8log2(3), g=h-10, alpha=d/n, gamma=J/n, delta=D/n^2.
Before coefficient height, the improved leading paid allowance is

    F2=5(gamma+1)^2+10
       -g(alpha^2/2+gamma*alpha)-h(delta+gamma^2/2).

It uses the same complete source-pair denominator and primitive-content
calculation as the original consumer. At alpha=2, gamma=7/4, delta=1,

    F2=1645/16-(257/4)log2(3)>625/656,

by3^41<2^65. Thus an integral confluent relation with d=2n+O(1),
J=7n/4+O(1), D=n^2+O(n), coefficient exponent below625/656 and a
valid nonvanishing certificate would actually pay. The extra gain must
not be dropped when assessing this repair.

The narrow cofactor line has exact first tests at (n,J)=(2,3),(3,5),
(4,7),(5,9),(6,11). Its complete polynomial gcd is only Q^A in all
five cases, and its exact minimal nonzero degree is respectively
6,22,52,100,170. These are minimum degrees of the entire rational
polynomial kernel, not selected-vector degrees: the matrix has full
row rank and its gcd-one cofactor tuple generates its rank-one kernel.
The degrees equal n(n-1)(2n+5)/3 in these tests. All P and EP images
are independent, but their complete primitive margins are respectively

    (-206,-203), (-523,-526), (-1078,-1084),
    (-1904,-1902), (-3050,-3052).

The exact repaired conductor formula is checked on four successive
tail rows per case and on each entire primitive pair. Eight constant-weight
examples with w_l=1 attain D=n(n-1), showing that the general degree floor
is sharp but does not provide that degree at the actual source.

[GAP P3] The actual-source cofactor line would need a nonmonomial common
factor removing cubic degree to reach the repaired quadratic allowance.
None occurs in these five complete tests. A wider kernel would need a
comparably strong low-degree construction plus its coefficient price and
nonvanishing; a dimension upper bound or average degree is not such a
construction. No uniform impossibility is inferred, but no credible cheap
confluent construction is presently supplied. The direct even-block tail
route remains the preferred live continuation.

## Evidence and controls

Run the `even_confluent` part of
[[research/models_computation/source_arithmetic_tools/mahler/evidence/_index|the retained exact evidence]].
It rebuilds every cofactor, complete polynomial gcd and primitive source
pair in the eight specified actual-source cases, including the five
minimal-degree tests above. It checks the exact extra conductor on four
successive tail rows and eight constant-weight controls. The determinant
exchange proof supplies the universal conductor assertion; the finite
gcd tests do not prove a universal cubic minimum degree.

The extra precision uses v2(q)=10 and the unit-increment source counts.
The positive and negative native cycle controls are not represented by
this quadratic source. All their original prices remain in the
[[research/models_computation/source_arithmetic_tools/mahler/applications|separate native consumers]].
A source-specific low-degree construction would repair the tested
cofactor failure; generic polynomial rank alone does not supply it.
