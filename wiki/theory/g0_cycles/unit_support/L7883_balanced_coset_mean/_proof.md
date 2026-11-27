---
name: theory/g0_cycles/unit_support/L7883_balanced_coset_mean/_proof
desc: |
  Exact argument, literal controls and limits of the conclusion.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/unit_support/L7883_balanced_coset_mean/_proof

***

## Aggregate coefficients

Set $\rho_i=2^{a_i}n_{i+1}/(mn_i)$. An accepted source product has
an integer coefficient vector $h^{(j)}$ such that

\[
 \sum_i h_i^{(j)}=1,\quad E_j=\sum_i a_i h_i^{(j)}>0,
 \quad \prod_i\rho_i^{h_i^{(j)}}=
 \frac{2^{E_j}v_j}{m u_j}.
\]

These literal equalities are hypotheses; no unit-gap acceptance theorem
is assumed in their proof below. The accepted-row operation in
[[theory/g0_cycles/unit_support/L7857_signed_ratio_completion/_index|L7857]]
is one way to establish them.

If the $l$ output rows have equal endpoint products, their valuations
away from $2,m$ sum to zero. For
$H=\sum_{j=1}^l h^{(j)}$ this says $BH=0$. The cyclic source satisfies
$B\mathbf1=0$. Its assumed rank therefore gives
$\ker_{\mathbb Q} B=\mathbb Q\mathbf1$, hence $H=t\mathbf1$.
Since $H$ is integral, $t$ is an integer. Summing coordinates and taking
the exponent functional gives

\[
 l=kt,\qquad \sum_j E_j=At.
\]

The multiset is nonempty, so $t\ge1$. This proof allows mixed output
signs but does not identify a mixed-sign loop as an orbit of one fixed map.

## Pairwise-coprime source states

Suppose the distinct source states are pairwise coprime. For every
$n_i>1$, a prime dividing it appears in no other state. The corresponding
equation $BH=0$ is a nonzero multiple of $H_{i-1}-H_i=0$.
There is at most one state equal to 1. Deleting at most one edge from
the cyclic chain of these equalities still connects every coordinate.
Thus the kernel consists exactly of constant vectors and the rank is
$k-1$, including the one-state case.

This is a rank condition on prime incidence. Full scalar ratio rank
does not by itself imply it, and no such substitution is used.

## Sign and scope

For a negative-unit source, multiplying the original equations gives
$2^A=\prod_i(m-1/n_i)<m^k$, so $A/k<\log_2 m$. An all-positive
balanced family would instead have
$2^{\sum E_j}=\prod_j(m+1/u_j)>m^l$, contrary to the proved equality
of means. The reverse argument applies to an all-negative balanced family
from a positive-unit source.

Same-sign families can still have different exponent orders or normalize
to different cycles with the same mean. No assertion of uniqueness,
integral normalization or strict descent follows from this proposition.
If the incidence kernel is larger, its hypotheses do not apply.

## Literal controls and escape from the source group

The exact incidence ranks for the trivial unit-3 source, negative cycles
through 5 and 17, positive multiplier-five cycles through 13 and 17,
and the offset-47 clearing are respectively $0,1,6,2,2,3$, each $k-1$.
The last source checks the algebra, not unit acceptance.

For an accepted vector $h$, let $M=\max h_i\ge1$. Taking $M-h_i$
copies of original source row $i$ and one copy of the accepted row
produces a balanced multiset with aggregate coefficients $M\mathbf1$.
Its length is $Mk$ and exponent sum $MA$. This construction itself
needs no incidence-rank hypothesis. The evidence checks the six generated
M17 inputs $125,407,1517,3355,121,4961$: five give length seven and
total eleven, and the last gives length fourteen and total twenty-two.
The first four use only negative rows; the last two are mixed-sign.

On the same full support, the negative cycle $5\to7\to5$ has mean
$3/2$ rather than $11/7$. It lies outside the source ratio group:
every M17 generator has equal 7- and 13-valuations, whereas the two
ratios $14/15,20/21$ have valuation differences $1,-1$.
Thus full-support selection can escape the coset restriction. This
control supplies no corresponding new-row theorem for an unknown
positive unit-3 cycle.
