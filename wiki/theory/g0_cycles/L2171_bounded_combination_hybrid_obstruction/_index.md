---
name: theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction
desc: >-
  L2171: a primitive 306-state positive rational cycle survives all
  four-value shared-context certificates and all full two-prime pair
  certificates, while none of its separation-length contexts is confined.
tags: []
sources: []
id: L2171
statement: >-
  The retained 306-exponent word of sum 485 defines distinct positive
  rational states y_i>1 with 3y_i+1=2^(e_i)y_(i+1) and reduced common
  denominator q=2^485-3^306. For every shared exponent context u and
  every nonzero V=y_a+y_b-y_c-y_d whose four starting positions share u,
  abs(V)/2^(1+sum(u))>13/10, allowing repeated positions. Every pair
  difference, after removing all powers of 2 and 3 from its numerator,
  has absolute value greater than 7/5. The least L with
  2*3^L>max(y)-min(y) is 26, and the smallest multiplicative walk range
  of its length-26 contexts is 81/16>21/10. Thus survival of those two
  certificate families does not force even one such confined context.
status: proved
tier: 0
depends_on: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/_proof|_proof]]: Defines the two necessary integer tests, verifies the counterexample's coverage, and gives two stronger certificates that reject it.

[[theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/_index|evidence/]]: Reconstructs the literal word, checks every common-context pair sum and every two-prime pair, checks all 306 strips, and preserves the six integer controls.

***

**Standing.** This is an author-recorded finite counterexample to a proposed
supplier in the [[research/g0_cycles/shared_integer_values/_index|shared-value
argument]]. The rational cycle is not a counterexample to L526. The result
does not obstruct arbitrary integer-domain propagation or every possible
adaptive combination certificate.

The tested supplier would place a configuration that survives the specified
certificates into the confined-context branch used by
[[theory/g0_cycles/L2170_narrow_integer_cycle_bound/_index|L2170]]. The
example has no confined context at the required separation length, although
it retains one exact value at each incident pair of rows and one primitive
successor cycle. Connectivity alone does not repair this implication.

Two stronger certificates reject the example. A six-value combination has
absolute value less than two. A four-value combination with additional
3-adic divisibility also yields a nonzero normalized value below one.
Their success supplies no uniform selection theorem. Exact equal sums also
occur in positive rational unit-offset cycles, so a count of combinations
cannot simply assume that all differences are nonzero.

## Evidence

```sh
uv run --no-sync python wiki/theory/g0_cycles/L2171_bounded_combination_hybrid_obstruction/evidence/main.py
```

The checker reconstructs the input and covers every finite clause. It uses
no discovery search or cached success, and retains the trivial cycle,
the two positive 3x-1 cycles, the two 5x+1 cycles, and the offset-59
integer clearing. No independent review or whole-target proof is claimed.

## Roadmap

The stated bounded supplier is false. A stronger supplier must control
additional arithmetic cancellation or exploit a different consequence of
the shared ordinary integers. The unrestricted exclusion remains open.
