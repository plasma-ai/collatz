---
name: theory/g0_cycles/nonlinear_supported_generation/L9104_row_product_cycle_isolation/_proof
desc: "The exponent-one argument for product isolation and the factored binary synchronization identity."
tags: []
sources: []
created: 2026-10-28T11:51:57Z
updated: 2026-10-28T11:51:57Z
---

# theory/g0_cycles/nonlinear_supported_generation/L9104_row_product_cycle_isolation/_proof

***

## Literal row products

For odd positive n,m at ordinary multiplier 3 and offset 1,

    B(n,m)=3nm+n+m,
    3B+1=(3n+1)(3m+1),
    T(B)=T(n)T(m),   a(B)=a(n)+a(m).

B is positive and odd, and the successor is supported on the two source
successors. The input B need not be supported on their frozen prime set.
That is a separate acceptance check.

For a general odd multiplier q and offset d with gcd(q,d)=1, an r-fold
product of source tops has the required residue d modulo q precisely when
d^(r-1)=1 modulo q. Thus native 3x-1 permits only odd arities. This
congruence is not support or endpoint matching.

## Isolation of the product monoid

Every nontrivial positive ordinary 3x+1 cycle has an exponent-one row.
Otherwise all exponents would be at least 2, and every state n>1 would
strictly decrease, since (3n+1)/4<n. Such a cycle cannot contain 1.

Suppose all tops of another cycle are products of source tops with
nonnegative integer multiplicities. Every generator is even. At an
exponent-one target row, its product contains exactly one source generator
with multiplicity one. Its input is a source input; the cycles therefore
coincide. If the target is the fixed cycle 1 and the source is nontrivial,
its top 4 cannot be such a product: all source tops are at least 10.
If the source is 1, its monoid consists of powers of 4 and supplies no
exponent-one row. These cases prove the ordinary assertion, including
the trivial source and target.

For native 3x-1, (3n-1)/4<n for every positive n, so every positive cycle
has an exponent-one row. The same even-generator argument identifies it
with a source row. This proves the native assertion. No analogous
exponent-one necessity is asserted for multiplier 5.

For any offset, the weaker minimum argument is also useful: a nonempty
product of source tops has successor a product of source successor
states. If all source states are at least m>1, that successor is at
least m, and equality entails a single source state equal to m.

## Naturally synchronized binary quotients

Let P(n)=qn+d and

    Q(n,m;k)=(P(n)P(m)/P(k)-d)/q.

A top quotient is a literal row only when it is an even integer and its
decoded input is positive odd; input support remains a separate check.
The natural shifted monomial template would use input nm/k so that its
successor can be the corresponding product of shifted source states.
Direct expansion gives

    (qnm+dk)(qk+d)-k(qn+d)(qm+d)=qd(n-k)(m-k).

Since q,d,k and P(k) are nonzero, Q=nm/k holds exactly when n=k or m=k.
Both are cancellations giving an old row. The identity does not classify
higher arities, arbitrary source-dependent index choices, or the
quotient-plus-endpoint recipes retained by the row-operation sketch.

For accepted binary quotients the ratio correction is explicit:

    rho_d(qQ)=rho_d(qn)rho_d(qm)/rho_d(qk) * nm/(kQ),
    rho_d(qn)=(qn+d)/(qn).

Removing that correction would falsely identify formal ratio multiplication
with literal generation.

**Verification.** The proofs above are author-recorded. Exact identity
checks and native controls are retained with the row-operation evidence.
