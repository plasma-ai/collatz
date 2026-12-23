---
name: theory/models_computation/L14463_binary_filter_separation_by_minors
desc: |
  At 243/128 the fourfold binary separation bound holds
  through recurrence degree 46. Length at least 8.592
  times the degree suffices in every degree. The general
  fourfold question stays open.
tags: []
sources: []
id: L14463
statement: |
  Let b be a nonzero binary word of length B. Let F in Z[X]
  be a primitive polynomial of least degree h among nonzero
  rational forward recurrences, with f_h>0 and
  sum_(i=0)^h f_i b_(j+i)=0 for 0<=j<B-h. Suppose h>=1
  and B>=4h. Then F(243/128) is nonzero. If h<=60 then
  f_h=1 and |f_0|<=1. With lambda=243/128,
  lambda^(B-h)|F(lambda)|>sum_i |f_i| whenever
  B>=1074h/125 or B>=ch and h<=H for one of the pairs
  (c,H)=(4,46),(5,180),(6,667),(7,2423),(15/2,4607),
  (8,8755),(17/2,16631). [map: finite binary words]
status: proved
tier: 0
depends_on:
  - L10895
created: 2026-12-23T04:45:39Z
updated: 2026-12-23T06:31:56Z
---

# theory/models_computation/L14463_binary_filter_separation_by_minors

[[theory/models_computation/_index|..]]

[[theory/models_computation/L14463_binary_filter_separation_by_minors/_proof|_proof]]: A large root maps each binary column to a geometric progression.
Replacing one column bounds every early minor. In high degrees,
division by monic polynomials gives a conflicting volume bound.

[[theory/models_computation/L14463_binary_filter_separation_by_minors/evidence/_index|evidence/]]: Integer comparisons check the root bounds, the two
endpoints for each determinant estimate and the constants
for all large degrees.

***

**For a minimum binary recurrence of degree $h$, separation
at $243/128$ holds at length $4h$ through degree $46$ and
at length $\lceil8.592h\rceil$ in all degrees.**

## Statement

Let $b_0,\ldots,b_{B-1}$ be a nonzero word over $\{0,1\}$.
Take a nonzero rational polynomial of minimum degree $h$
satisfying
$$
 \sum_{i=0}^h f_i b_{j+i}=0\qquad(0\le j<B-h).
$$
Normalize it to $F=\sum f_iX^i$ with coprime integer
coefficients and $f_h>0$. Assume $h\ge1$, $B\ge4h$ and
put $\lambda=243/128$. Then $F(\lambda)\ne0$. In degrees
through $60$ we have $f_h=1$ and $|f_0|\le1$.

For $B\ge1074h/125$ we have
$$
 \lambda^{B-h}|F(\lambda)|>\|F\|_1=\sum_i |f_i|.
$$
This also holds for $B\ge ch$ through the indicated degree.

| $c$ | $4$ | $5$ | $6$ | $7$ | $15/2$ | $8$ | $17/2$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Largest degree covered | $46$ | $180$ | $667$ | $2423$ | $4607$ | $8755$ | $16631$ |

## What it says

A failure would produce a large root. Its powers on the
first few binary columns are very small relative to the
last power. Cramer's rule then limits every determinant
formed from early columns. At large degrees the evaluation
bound forces a large coefficient norm, which gives an
incompatible lower bound for the sum of squared minors.

## What it does not give

The unrestricted fourfold question
[[theory/models_computation/L10900_fourfold_binary_filter_separation/_index|L10900]]
remains open. Separation supplies no upper bound on the
minimum recurrence degree along an integer trajectory.

## What was on file and what is new

The [[research/models_computation/source_sensitive_nonvanishing/selection_limits|selection analysis]]
gives the unit disk case and exhaustive tests through
degree seven. Its small evaluation examples also follow from
[[theory/spine_potential/L10495_ge_unit_evaluation_cost/_index|L10495]].
The polynomials in L10495 have coefficient norm at most
$121h+136$. For sufficiently large $h$ this is below
$2^h(3h+1)^{1/4}$, the bound from L10895 at $B=4h$.
The proof here uses the full binary column constraint.
[[theory/models_computation/L10899_quadratic_binary_recurrence_rigidity/_index|L10899]]
gives eventual periodicity under a quadratic length hypothesis.
The linear squarefree criterion of
[[theory/models_computation/L10897_linear_squarefree_rigidity/_index|L10897]]
is refuted. This result obtains the displayed finite and
linear ranges without a classification of factors.

**The search behind "new".** On 2026-12-23 a search of
the claim ledger, standing table, research paths and pending
submissions covered binary recurrence height, filter
separation, $243/128$, the slope gap and L10900. The
comparison is internal. No literature search was made.

## Standing

Proved at tier 0. Working notes on binary filter separation
proposed the ranges through degree $45$ and at slope $43/5$.
A separate reader of those notes checked the row bounds and
finite tests. The reader's model and independence are
unconfirmed. The card author derived the stronger ranges by
column replacement and reciprocal power series and wrote
and ran the endpoint checks. The reading of the notes does
not verify these arguments.

**Dependency roles.** The tier 0
[[theory/models_computation/L10895_finite_binary_recurrence_height/_index|L10895]]
bounds Mahler measure and the coefficient norm. Its proof
supplies the complementary minor argument for each initial
matrix of columns.

## How to verify

In the [proof](_proof.md), check the column indices in (2),
the use of integrality at $K=0$ and the direction of the
division estimate in (5). The [exact tests](evidence/_index.md)
check the endpoints and numerical inequalities.

## Roadmap

The remaining task is to control evaluation below the
all-degree slope when the short determinant bounds overlap.
