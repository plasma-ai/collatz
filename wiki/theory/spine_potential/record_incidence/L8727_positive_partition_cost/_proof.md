---
name: theory/spine_potential/record_incidence/L8727_positive_partition_cost/_proof
title: "Proof of the positive-partition product bound"
desc: "A source-aware primitive normalization and a uniform obstruction over all positive partitions."
tags: []
sources: []
created: 2026-10-28T03:04:11Z
updated: 2026-10-28T03:04:11Z
---

# Proof of the positive-partition product bound

***

## Product condition and its scope

All paths below use the literal plus-map branches. The hypothetical source
is fixed; no existence of such an infinite path is asserted. The calculation
blocks a specified application of a theorem, not every arithmetic method.

At infinity and at three use all coordinate forms. At two use the
total-sum form and every coordinate except the distinguished source
coordinate. Their product over these three places is P. Absolute values
are normalized by |p|_p=p^(-1). These systems have both determinant
invariants one.
For primitive integer z and twisting supported at infinity, two and three,
with the sum of weights zero at each place, the geometric-mean inequality
gives H_Q(z)^d>=P(z). Evertse--Ferretti (2013), Theorem 2.1, (2.16) and
(2.18), requires H_Q(z)<=Q^(-delta) and Q>=d^(1/delta) in its large-Q
range. Hence a necessary condition for this specific application is

```text
P(z)<=d^(-d).                                      (S7)
```

The [[../library/evertse_ferretti_2013_quantitative_subspace/_index|published
Evertse--Ferretti statement]] supplies only the named numerical hypotheses;
its small-Q formulation is not used. The
[[research/models_computation/exact_invariants_and_burst_ranks/growing_burst_arithmetic/quantitative_scope|related
positive-burst calculation]] explains the same cost in a different system.
Here both determinant invariants are one because every nonzero full minor
formed from coordinate rows and the total-sum row is 1 or -1. At each place
the maximum twisted form is at least their geometric mean; the weights
sum to zero at that place. For primitive z every factor outside S is one.
Multiplying these inequalities proves the asserted H_Q(z)^d bound.

For a prefix with n letters and b B letters, let m_j count A letters
before its j-th B, put r=n+b and L=n+2b, and use the integer vector with coordinates

```text
X=3^r k_0,
U_j=2^(ell_j) 3^(r-R_j),
ell_j=m_j+3(j-1),  R_j=m_j+2j.
```

Their sum is 2^L k_n. The ungrouped product is exactly

```text
P=(k_0/3^v_3(k_0)) 2^(-L-v_2(k_n)).                (S8)
```

For a fixed original, v_2(k_n)<=log_2(k_0)+n log_2(3/2).
Thus when b grows linearly, the product's smallness is only exponential in n,
while (S7) costs d log d with d=b+1. One cannot insert b=b(n) into the fixed-count theorem L8725.
The following stronger calculation also tests grouping as a repair.

## Positive partitions on bounded A runs

Suppose, conditionally, that one fixed positive source has an infinite
A/B path whose A runs are bounded by M. Read prefixes immediately after
B letters; an eventual bound suffices after choosing a later fixed source.
Partition the b offset coordinates U_j into g nonempty groups, in any
fashion, and keep X as the distinguished source coordinate. Put d=g+1.

For a group G with least index u and greatest index v,

```text
sum_(j in G) U_j = 2^(ell_u) 3^(r-R_v) C_G,
C_G=sum_(j in G) 2^(ell_j-ell_u) 3^(R_v-R_j).
```

C_G is a positive integer coprime to six: its first term is the only odd
term, and its last term is the only term not divisible by three. Also
C_G>=3^(R_v-R_u).

Among the b-1 edges between successive B indices, at most g-1 are not
spanned by any group. To see this, the connected components of the union
of the group spans each contain a group, so there are at most g components.
Every unspanned edge has R_(j+1)-R_j<=M+2, and R_1<=M+2. Therefore

```text
sum_G (R_max(G)-R_min(G)) >= r-(M+2)g,
product_G C_G >= 3^(r-(M+2)g).                    (S9)
```

At the chosen endpoint v_2(k_n)<=M: the next A run has exactly
v_2(k_n) steps, and the infinite-path hypothesis makes those steps
available. The product for grouped coordinates is

```text
P_group=(k_0/3^v_3(k_0))
           product_G C_G / 2^(L+v_2(k_n)).
```

Any common divisor prime to six of these coordinates divides k_0. Removing
their common power-of-two/three part does not change the S-product; removing
the remaining common divisor q changes it by q^(-d), with q<=k_0. Thus the
primitive product obeys the uniform bound

```text
P_prim >= (9/8)^n /
          [2^M k_0 (k_0 3^(M+2))^g].             (S10)
```

Here 3^r/2^L>= (9/8)^n was used; no density enters.

Set B_0=k_0 3^(M+2), C_0=2^M k_0. If (S7) holds, then

```text
(g+1)^(g+1) <= C_0 B_0^g.
```

This bounds g, for example g<C_0 B_0. Uniformly over those bounded g,
(S10) tends to infinity with n, so (S7) eventually fails as well. Hence
eventually no positive partition at any dimension meets this particular
large-Q hypothesis on such a hypothetical fixed orbit.

This is a barrier to the specified application, not a refutation of the
hypothetical orbit, of the Subspace Theorem, of all signed forms, of all
grouping methods, or of positive A/B exclusion. The fixed k_0 in the primitive normalization
is essential; the argument is not uniform over newly chosen sources.

## The local signed-row repair

Let g_j=m_(j+1)-m_j. Adjacent offset coordinates satisfy exactly

```text
9*3^(g_j) U_(j+1) - 8*2^(g_j) U_j=0.              (S11)
```

Using these small signed differences to reduce the positive partition cost
produces zero forms. They already define subspaces containing the actual
vectors, so their zero product cannot supply exclusion. The fixed-source
integrality equation must still be used after that elimination. This is the
exact failure of this tested local signed repair, not a ban on a different
system of signed forms.

## Verification record

Author-recorded proof. Exact evidence checks all 930 positive set partitions
of 59 literal prefixes, including primitive normalization. The argument over
arbitrarily long hypothetical bounded-run paths is the span and dimension
calculation above, not an extrapolation of that finite test.
