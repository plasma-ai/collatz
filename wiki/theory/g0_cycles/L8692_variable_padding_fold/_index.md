---
name: theory/g0_cycles/L8692_variable_padding_fold
desc: "L8692: A common localized chart joins unbounded small-padding groups, arbitrary terminal padding, and two variable-chart recoveries."
id: L8692
statement: >-
  For P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8), set K=(1888X-197)/729. Let S be any finite concatenation, including the empty one, of 11, 1(01)^r1 (r>=1), 0^(4+3r)1 (r>=0), 010^(2+3r)1 (r>=0), 142003, 16002003. Let C be either one padding b>=2 or the pair 12. Every SC, and hence every cyclic concatenation of these blocks, has a literal K-to-K fold preserving k=sum(a+4) and e=sum(a+8). For an odd number of actual R_B returns of one positive unit integer source of least odd period 2k and minimum at least five, the fold gives a nontrivial positive ordinary integer unit target of least period at most k.
status: proved
tier: 0
depends_on: ["L8678"]
created: 2026-10-28T19:04:57Z
updated: 2026-10-28T19:16:36Z
---

# theory/g0_cycles/L8692_variable_padding_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8692_variable_padding_fold/_proof|_proof]]: A common localized chart joins unbounded small-padding groups, arbitrary terminal padding, and two variable-chart recoveries.

***

The [argument](_proof.md) gives the exact scope.

**Dependency role.** [[theory/g0_cycles/L8678_localized_return_descent/_index|L8678 supplies closed localized integrality and strict period descent]].

**Standing.** Author-recorded, tier 0. No independent review, keystone ruling or proof of L526 is claimed.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/evidence/_index|self-contained exact coefficient and source checks]].

## Roadmap

The stated construction is complete at author standing. The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/_index|compatible supplier for every remaining actual integer source]] remains open.
