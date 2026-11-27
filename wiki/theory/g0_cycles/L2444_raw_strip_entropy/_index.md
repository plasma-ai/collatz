---
name: theory/g0_cycles/L2444_raw_strip_entropy
desc: "The abstract positive-exponent strip language has an exact entropy from disjoint forbidden bit transitions."
tags: []
sources: []
id: L2444
statement: |
  Put theta=log_2(3) and alpha=theta-1. For 0<d<1 and an integer
  l>=1, let p_(1+d)(l) count the words (a_0,...,a_(l-1)) of
  positive integers for which the numbers z_j=j theta-A_j,
  0<=j<=l, have range strictly less than 1+d, where
  A_0=0 and A_j=sum_(i<j)a_i. Then
  lim_(l->infinity) log_2(p_(1+d)(l))/l
  =d+max(d-alpha,0)log_2(3/4).
  This is an abstract word count, with no ordinary-source
  realizability or cyclic-closure condition imposed.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T15:17:26Z
updated: 2026-10-27T15:17:26Z
---

# theory/g0_cycles/L2444_raw_strip_entropy

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2444_raw_strip_entropy/_proof|_proof]]: Exact phase counts, finite coding multiplicity and uniform rotation discrepancy prove the abstract entropy formula.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) reduces
positivity to disjoint forbidden bit transitions and uses uniform
irrational-rotation discrepancy. The exact finite checks illustrate
the combinatorial identity; they are not a premise for the limit.
No independent verification is recorded.

The [[research/g0_cycles/integral_return_folding/strip_entropy|raw
spacing analysis]] consumes this abstract rate to identify the limits
of its scalar packing inputs. The count is not a lower bound on the
contexts realized by a single ordinary source and does not constrain
all folded or source-dependent languages.

Run the finite identity checks from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/integral_return_folding/evidence/strip_entropy.py
```

## Roadmap

The stated abstract entropy formula is complete at author standing.
Effective constants and additional source conditions needed for new
cycle exclusions are separate open obligations in the spacing analysis.
