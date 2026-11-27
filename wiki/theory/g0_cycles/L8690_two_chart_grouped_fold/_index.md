---
name: theory/g0_cycles/L8690_two_chart_grouped_fold
desc: "L8690: A joined two-chart fold covers every cyclic padding word over 0, 1, 5 and a larger common-chart group language."
id: L8690
statement: >-
  For P_a(X)=[3^(a+4)(X+1)+2^(a+1)]/2^(a+8), every cyclic padding word over {0,1,5} has the two-chart literal fold in the proof, with total target length k=sum(a+4) and exponent sum e=sum(a+8). The common B chart also folds every cyclic concatenation of 0^r1 and 0^r5 (r>=0), and the seven groups 200001, 200002, 211204, 212104, 212113, 400001, 400002. For an odd number of actual R_B returns of one positive unit integer source of least odd period 2k and minimum at least five, each construction gives a nontrivial positive ordinary integer unit target of least period at most k.
status: proved
tier: 0
depends_on: ["L8678"]
created: 2026-10-28T19:04:57Z
updated: 2026-10-28T19:16:36Z
---

# theory/g0_cycles/L8690_two_chart_grouped_fold

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8690_two_chart_grouped_fold/_proof|_proof]]: A joined two-chart fold covers every cyclic padding word over 0, 1, 5 and a larger common-chart group language.

***

The [argument](_proof.md) gives the exact scope.

**Dependency role.** [[theory/g0_cycles/L8678_localized_return_descent/_index|L8678 supplies closed localized integrality and strict period descent]].

**Standing.** Author-recorded, tier 0. No independent review, keystone ruling or proof of L526 is claimed.

## How to verify

Read the argument and run the [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/evidence/_index|self-contained exact coefficient and source checks]].

## Roadmap

The stated construction is complete at author standing. The [[research/g0_cycles/shared_integer_values/adaptive_grouped_returns/_index|compatible supplier for every remaining actual integer source]] remains open.
