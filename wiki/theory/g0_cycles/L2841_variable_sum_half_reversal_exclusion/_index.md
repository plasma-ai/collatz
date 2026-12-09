---
name: theory/g0_cycles/L2841_variable_sum_half_reversal_exclusion
desc: "Halving a positive integer sum cycle with forcing one plus a height power can reverse its normalized difference."
tags: []
sources: []
id: L2841
statement: |
  Let S_0,...,S_(2t)=S_0 be positive integers with all 2t
  initial values distinct. Let alpha_i be positive integers of
  even total 2a, with 3^t<2^a<4^t, and H_i nonnegative integers,
  cyclic modulo 2t, with alpha_i+H_(i+1)-H_i>=1.
  Suppose 3S_i+1+2^H_i=2^alpha_i*S_(i+1).
  Orient the halves so h=sum_(i<t)alpha_i-a>=0.
  Then (S_0-2^h*S_t)(2^h*S_t-S_(2t))>=0.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T13:00:00Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L2841_variable_sum_half_reversal_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2841_variable_sum_half_reversal_exclusion/_refutation|_refutation]]: Halving a positive integer sum cycle with forcing one plus a height power can reverse its normalized difference.

***

This is a proposed induction on positive integer sum coordinates.
Those coordinates may be even, as they are in the original coupled
source construction. No exact odd-map valuation is asserted for
$\alpha$ here. Requiring every $S_i$ to be odd would exclude legitimate
sum profiles rather than repair that induction. The witness does not
satisfy the original full unit difference-coordinate condition.

**Standing.** Author-recorded exact refutation, tier 0. The [refutation](_refutation.md)
contains the argument. The
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/_index|exact evidence]] checks the retained witnesses
and finite domains without asserting the open unit exclusion.

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|joint-defect and cyclic-phase sketch]] states the
remaining source-to-target gap and the scope of the controls.

## Roadmap

The stated refutation of the variable-sum half-reversal induction is closed at author standing (tier 0; no independent review or Lean formalization). Closing the full unit difference-coordinate exclusion in [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|the joint-defect and cyclic-phase sketch]] remains open.
