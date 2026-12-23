---
name: theory/g0_cycles/L14490_minimum_disagreement_exceptions
desc: |
  Exactly six cyclic exponent words with minimum disagreement at
  most three fail the pair test at that minimum. Four have minimum
  three. Twelve disagreements always suffice and can be necessary.
tags: []
sources: []
id: L14490
statement: |
  For a primitive cyclic word e of K>=2 positive integers let E=sum e_i,
  D=2^E-3^K, P_i(s)=sum_(0<=r<s) e_(i+r),
  N_i=sum_(0<=s<K) 2^P_i(s) 3^(K-1-s). Assume D>0 and all N_i>D.
  For i<j let m(i,j) count unequal P_i(s),P_j(s) for 1<=s<K.
  Let mu=min m(i,j)<=3 and r be the least m(i,j) with
  core_6(N_i-N_j)<D, or infinity if absent. The core removes
  all factors two and three from the absolute value. Under the
  effective measure of L328, r=mu except for these words up to
  rotation, listed as digit strings with (mu,r) in order.
  11132 (2,4), 11312 (2,3), 1112111512 (3,4), 1113114112 (3,7),
  1113121114 (3,4), 11111151111611112 (3,12).
  [map: odd returns with 2^e_i x_(i+1)=3x_i+1]
status: proved
tier: 0
depends_on: [L328]
created: 2026-12-23T04:41:00Z
updated: 2026-12-23T04:56:43Z
---

# theory/g0_cycles/L14490_minimum_disagreement_exceptions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L14490_minimum_disagreement_exceptions/_proof|_proof]]: Moving the start to another agreement preserves the number
of disagreements. Apply the gap bound to these pairs alone,
then test all pairs of each surviving word.

[[theory/g0_cycles/L14490_minimum_disagreement_exceptions/evidence/_index|evidence/]]: Enumerate marked cuts through three disagreements and test
all rotation pairs for each surviving exponent word.

***

**Among words with minimum prefix disagreement at most three,
exactly six rotation classes need a pair with more disagreements
to give a core below the denominator.**

## Statement

Let $e$ be a primitive cyclic word of $K\ge2$ positive integers.
Write $E=\sum_i e_i$, $D=2^E-3^K$ and
$$
 P_i(s)=\sum_{0\le l<s}e_{i+l},\qquad
 N_i=\sum_{0\le s<K}2^{P_i(s)}3^{K-1-s}.
$$
Require $D>0$ and $N_i>D$ at every site. For $0\le i<j<K$ let
$m(i,j)$ count the $1\le s<K$ with $P_i(s)\ne P_j(s)$.
Let $c_6(z)$ remove all factors of two and three from $|z|$
for $z\ne0$. Put
$$
 \mu=\min_{i<j}m(i,j),\qquad
 r=\min\{m(i,j):i<j,\ c_6(N_i-N_j)<D\},
$$
with empty minimum infinite. Suppose $\mu\le3$.
Under the effective measure of L328 we have $r=\mu$ except
for the following list up to rotation. Each digit is one exponent.

| Word | $\mu$ | $r$ |
| --- | ---: | ---: |
| 11132 | 2 | 4 |
| 11312 | 2 | 3 |
| 1112111512 | 3 | 4 |
| 1113114112 | 3 | 7 |
| 1113121114 | 3 | 4 |
| 11111151111611112 | 3 | 12 |

## What it says

A search through twelve disagreements suffices, and eleven can
fail. At lengths $K\ge18$ a search restricted to pairs attaining
the minimum suffices. The last four rows classify the failures of
[[theory/g0_cycles/L10344_minimum_support_pair_selector/_index|L10344]],
whose domain requires exactly three disagreements at the minimum.

## What it does not give

The pair with the fewest disagreements among successful pairs need
not minimize the core. The classification stops at $\mu=3$.
It adds no exclusion of integer cycles beyond the unrestricted test.

## What was on file and what is new

The [[theory/g0_cycles/L10344_minimum_support_pair_selector/_refutation|counterexample to L10344]]
rotates to the fourth row. The
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rotation_pairs/_index|rotation pair study]]
distinguishes minimum support from the unrestricted question.
[[theory/g0_cycles/L10345_three_disagreement_pair_selector/_index|L10345]]
gives sharp unrestricted ratios through four disagreements.
Its proof compares pairs at common cuts. Such a change preserves
the disagreement count, so the argument also bounds failures at
the minimum. Here each exceptional class comes with the least
number of disagreements needed to repair it.

**The search behind "new".** The ledger and the cycle theory and
research pages were searched on 2026-12-23 for L10344 and
minimum-support pairs. This is a corpus comparison only.

## Standing

Proved at tier 0. Plasma AI working notes on the three-disagreement
selector give the four classes and separate the two shorter examples.
A GPT-6.2-Astra reader checked the classification in those notes, including
the distinction between two and three disagreements. Independence
from the writer and the card author is unconfirmed. The card author
derived the reduction from the gap proof of L10345, wrote and ran
the census and minimized the repair counts. The reduction does
not use the case analysis in the notes.

**Dependency roles.** The tier 1
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
supplies the effective lower bound for $E/K-\log_2 3$ with
its published input. Only the length cutoff uses it.

## How to verify

Check the preservation of the marked set in the [proof](_proof.md).
Run the [integer enumeration](evidence/_index.md) and compare the
least core at minimum disagreement with the shortest repair in each row.

## Roadmap

The corresponding classification at four disagreements would need
a larger census. L10345 gives an example requiring thirteen.
