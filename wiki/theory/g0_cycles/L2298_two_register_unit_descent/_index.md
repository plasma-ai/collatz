---
name: theory/g0_cycles/L2298_two_register_unit_descent
desc: "Two computed registers admit signed-unit descent to their value-ideal minimum; a fixed arbitrary increment need not do so."
tags: []
sources: []
id: "L2298"
statement: "Let R=Z[1/6] and let two integral coefficient vectors have nonzero rational values v/d,w/d with d positive and prime to six. If strip23(v) and strip23(w) differ, an explicit combination with nonzero signed 2,3-unit integer multipliers has nonzero norm at most the larger input norm divided by three. Replacing the larger register by this combination, with primitive reduction, terminates at equal normalized numerator magnitudes. When the initial registers are the two integral basis lifts supplied by L2297 and evaluation is nonzero, the operations preserve the formal-image basis over R and the terminal norm is exactly strip23(gcd(v,w))/d; evaluated-zero basis elements are set aside. Rank one is the single-generator case. In contrast, on Z^2 with values 1 and 73/5, starting from e_1 and repeatedly using only e_2 as the increment, with nonzero signed-unit current multipliers and primitive reduction, can never reach norm below one although the full value module has minimum 1/5."
status: "proved"
tier: 0
depends_on: ["L2297"]
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T02:21:20Z
---

# theory/g0_cycles/L2298_two_register_unit_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2298_two_register_unit_descent/_proof|_proof]]: Two computed registers admit signed-unit descent to their value-ideal minimum; a fixed arbitrary increment need not do so.

***

This is an explicit enlargement of a search whose second operand
must always be a canonical triangle: both registers here may contain
computed combinations. Applied to
[[theory/g0_cycles/L2297_lifted_formal_annular_module/_index|the lifted formal basis]],
it computes the annular value-ideal minimum. It does not prove that this
minimum is below one on every nontrivial positive 3x+1 cycle.

The result is author-recorded, tier 0; no independent review or Lean proof is claimed.

The full argument is in [_proof.md](_proof.md).

## How to verify

From the repository root run:

```
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/main.py
```

The shared [[research/g0_cycles/dyadic_hole_lifting/unit_selection/evidence/_index|evidence page]] specifies each checked
clause, exact inputs and finite ranges. The replay is supplementary author
evidence; the proof supplies the stated quantifiers.

## Roadmap

A strict norm requires Q_ann<d, or Q<d after ordinary pair generators are
admitted. L2300's bound on the sum of two distinct norms is refuted.
Bounded four-label selection, selection of two norms less than two apart,
and the actual-arithmetic successors remain open sufficient conditions.
