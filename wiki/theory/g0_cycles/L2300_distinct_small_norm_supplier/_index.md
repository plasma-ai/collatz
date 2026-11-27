---
name: theory/g0_cycles/L2300_distinct_small_norm_supplier
desc: "Two near-critical rational cycles refute the strict-member-or-distinct-small-norm-sum selector; its exact arithmetic successors survive."
tags: []
sources: []
id: "L2300"
statement: "For every primitive positive literal rational 3x+1 odd cycle with minimum above one, its family of all ordinary odd-state pair differences and canonical annular triangles contains either a nonzero value of two-prime norm below one, or two nonzero values of different two-prime norms whose norms sum to less than six. Canonical triangles use the literal normalized lowbits and primitive lowbit-canceling coefficients, with (1,-2,1) for three equal lowbits in increasing-annular-value order. All periods and positive literal exponents are included, without assuming a proper rational denominator."
status: refuted
tier: 0
depends_on: []
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T02:21:20Z
---

# theory/g0_cycles/L2300_distinct_small_norm_supplier

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2300_distinct_small_norm_supplier/_refutation|_refutation]]: Two near-critical rational cycles with every member of norm at least one and two smallest distinct norms summing above six.

[[theory/g0_cycles/L2300_distinct_small_norm_supplier/evidence/_index|evidence/]]: Exact replay of two refuting words: every member passes, the two smallest distinct norms sum above six, and their unit combination still certifies.

***

This sufficient supplier is false. Two explicit primitive positive
rational 3x+1 odd cycles, W3 and W4, each with K=306 and exponent total
485, have minimum above one. On each of them every odd pair difference
and every canonical annular triangle is nonzero with two-prime norm at
least one, and the two smallest distinct norms sum to at least six, so
neither alternative of the statement holds. The words, the exact checks,
the construction and what survives are in
[_refutation.md](_refutation.md).

The counterexamples have a 476-bit reduced denominator; they say nothing
about positive integer cycles or L526. On both words the actual unit
combination of the two smallest members still has norm below one. What
fails is the specific size inequality that two distinct norms have sum
below six. Their two smallest distinct norms differ by less than two,
which supplies a separate sufficient unit-difference certificate. The
refutation does not rule out every selection condition based on sizes.

The result is author-recorded, tier 0; no independent review or Lean
proof is claimed.

## Conventions and scope

Put $N(z)=|z||z|_2|z|_3$ for $z\ne0$; zero is never a certificate.
Use literal exponents $2^{a_i}x_{i+1}=3x_i+1$ and the literal
$l_i=2^{H-\lfloor\log_2x_i\rfloor}$, $u_i=l_ix_i$.
The original family consists of every odd pair difference $x_i-x_j$
and every canonical annular triangle. For a triple ordered by increasing
$u$, the latter uses the primitive coefficients
$(l_j-l_k,l_k-l_i,l_i-l_j)$, or $(1,-2,1)$ if all lowbits agree.
Triples may have a zero coefficient; their labels remain part of the
definition. All periods, exponent totals, noncoprime cases and larger
exponents are quantified. There is no assumption $d>1$.

## Why it would have sufficed

If two different norms $A/d,B/d$ have sum below six,
[[theory/g0_cycles/L2298_two_register_unit_descent/_index|the unit combination lemma]]
produces a nonzero actual integer-coefficient zero-sum value of norm at
most $(A+B)/(6d)<1$. Thus the assertion would have excluded every
nontrivial positive integer cycle, since a nonzero integer has norm at
least one. It was a sufficient condition stronger than the integer
target, not a strictly weaker keystone.

## Controls

For 3x-1 through 5 there is only one distinct nonzero original-family
norm. The smallest two distinct norms on the other controls are
$1,5$ for 3x-1 through 17, $5,25$ for 5x+1 through 13, and $1,5$
for 5x+1 through 17. All fail the strict sufficient condition, as
integer cycles must; the boundary equality $1+5=6$ is not enough.
All 1097 positive primitive rational cycles of periods 2 through 9
with minimum above one pass the single-member alternative, so they do
not test the size alternative. W1 and W2 of
[[theory/g0_cycles/L2289_global_lowbit_selector/_index|L2289]] pass it:
on W1 the two smallest distinct norms are about 1.284381 and 2.036409.

## How to verify

From the repository root run:

```
uv run --no-sync python -O wiki/theory/g0_cycles/L2300_distinct_small_norm_supplier/evidence/main.py
```

This replays the refutation. The controls and the W1/W2 first tests
are checked by
`wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/main.py --section unit_pair_supplier`.
The
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/_index|whole-target sketch]]
records the surviving arithmetic selectors and their standing.

## Roadmap

The stated supplier is refuted. Uniform bounded-family selection and
selection by a gap between distinct norms are separate open questions
on the linked whole-target sketch.
