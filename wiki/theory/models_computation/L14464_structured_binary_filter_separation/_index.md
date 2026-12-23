---
name: theory/models_computation/L14464_structured_binary_filter_separation
desc: |
  Fourfold separation holds for sparse minimum binary
  recurrences, for filters with only Pisot factors near
  243/128 and for several proportions of cyclotomic factors.
  Repeated factors are allowed. The general problem stays open.
tags: []
sources: []
id: L14464
statement: |
  For a nonzero binary word of length B let F=sum f_i X^i
  in Z[X] be primitive with f_h>0 and of least degree h>=1
  among nonzero rational recurrences sum_i f_i b_(j+i)=0
  for 0<=j<B-h. Suppose B>=4h and put lambda=243/128.
  Then lambda^(B-h)|F(lambda)|>sum_i |f_i| in each case below.
  (a) F has at most three terms. Also for each fixed
  0<epsilon<1 and all sufficiently large h it suffices that
  F have at most (1-epsilon) log_9 h terms.
  (b) Every irreducible factor over Q meeting the closed
  disk of radius 10^(-7) about lambda is up to scaling
  the minimal polynomial of a Pisot number.
  (c) F=CQ in Z[X], C a product of X and cyclotomic
  factors with repetitions allowed. Write d=deg Q. It
  suffices that B>=ch and d<=ah for one of (c,a)=(4,0.32),
  (7,0.775),(7.5,0.845),(8,0.912). For C(1) nonzero
  (4,0.4) also suffices. [map: finite binary words]
status: proved
tier: 0
depends_on:
  - L14463
created: 2026-12-23T04:49:37Z
updated: 2026-12-23T04:56:43Z
---

# theory/models_computation/L14464_structured_binary_filter_separation

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14464_structured_binary_filter_separation/_proof|_proof]]: Small support bounds coefficients by binary minors.
A finite Schur calculation excludes a Pisot root in the
critical disk. Cyclotomic factors put a lower bound on the
coefficient norm of a possible failure.

[[theory/models_computation/L14464_structured_binary_filter_separation/evidence/_index|evidence/]]: Enumerate integer Taylor coefficients through index
nineteen by outward interval bounds. Check the small
cyclotomic values and determinant constants.

***

**A failure of fourfold separation needs a root near
$243/128$ that is not a Pisot number. Sparse support and a
large cyclotomic part give separate ways to force separation.**

## Statement

For a nonzero binary word of length $B$ take a nonzero
rational forward recurrence of minimum degree $h\ge1$.
Write it as a primitive integer polynomial $F=\sum f_iX^i$
with $f_h>0$, so $\sum_i f_i b_{j+i}=0$ for $0\le j<B-h$.
Let $\lambda=243/128$, $B\ge4h$. Each of the following
conditions suffices for
$$
 \lambda^{B-h}|F(\lambda)|>\sum_i|f_i|.
$$

**(a) Sparse support.** At most three coefficients are
nonzero. For any fixed $0<\epsilon<1$ and all sufficiently
large $h$, at most $(1-\epsilon)\log_9 h$ nonzero
coefficients also suffice.

**(b) Pisot factors.** Each irreducible rational factor
having a root in $|z-\lambda|\le10^{-7}$ is proportional
to the minimal polynomial of a Pisot number. This is a
real algebraic integer above one whose other conjugates
all lie in the open unit disk.

**(c) Cyclotomic factors.** Write $F=CQ$ over the integers,
where $C$ is a product of factors $X$ and cyclotomic
polynomials with arbitrary multiplicities. It suffices to
have $B\ge ch$ and $\deg Q\le ah$ in any row of the table.

| $c$ | $a$ | Additional condition |
| --- | --- | --- |
| $4$ | $0.32$ | None |
| $4$ | $0.4$ | $C(1)\ne0$ |
| $7$ | $0.775$ | None |
| $7.5$ | $0.845$ | None |
| $8$ | $0.912$ | None |

## What it says

A determinant on the support bounds all coefficients even
when the exponents are very far apart. The disk test allows
arbitrary irreducible factors away from a single short
range. The last criterion allows a residual polynomial
of positive relative degree with no restriction on its
roots beyond what the recurrence implies.

## What it does not give

No argument forces one of these cases for all binary words.
The general [[theory/models_computation/L10900_fourfold_binary_filter_separation/_index|fourfold problem]]
and the problem of producing a low degree recurrence on a
given integer trajectory remain open.

## What was on file and what is new

[[theory/spine_potential/L10496_ge_fixed_norm_separation/_index|L10496]]
treats a fixed coefficient norm below $371$. Here the norm
can grow with the support. The
[[research/models_computation/source_sensitive_nonvanishing/selection_limits|unit disk argument]]
covers products with every root in that disk.
[[theory/models_computation/L10898_uniform_cyclotomic_filter_price/_index|L10898]]
bounds products of distinct cyclotomic factors and powers
of $X$. The table allows repeated factors and a residual
polynomial. The Pisot exclusion uses a finite test inside
the proposed disk.

**The search behind "new".** On 2026-12-23 a search of
the claim ledger, research paths, pending submissions and
library titles covered L10900, Pisot, trinomials, binary
filters, fixed norm separation and cyclotomic filters.
This is a corpus comparison. No literature search was made.

## Standing

Proved at tier 0. Working notes proposed the three families
and a Schur test for a wider interval. A separate reader
reported checks of the interval calculation and cyclotomic
bounds in those notes. The model and independence are
unconfirmed. The card author derived the support bound,
the narrower exclusion and the table by short minors,
and wrote and ran the finite checks. No independent
verification of this version is claimed.

**Dependency roles.** The tier 0
[[theory/models_computation/L14463_binary_filter_separation_by_minors/_index|L14463]]
gives nonvanishing and the small degree ranges. Its proof
gives the independent columns, root localization and the
upper and lower bounds for short determinants.

## How to verify

Read the [proof](_proof.md) with the
[finite checks](evidence/_index.md). In particular, check
that an undecided boundary case remains in the tree and
that the determinant estimates use the same number of
columns on both sides.

## Roadmap

The open case includes filters with a large noncyclotomic
part and a non-Pisot root very near the evaluation point.
