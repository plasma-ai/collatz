---
name: theory/spine_potential/L10876_tilted_even_resolvent_domination
desc: "An exact moving valuation family defeats a completed even-resolvent profile despite its contracting homogeneous mean."
tags: []
sources: []
id: L10876
statement: |
  On positive integers set (P_e f)(y)=(10/11)f(2y),
  (P_o f)(y)=(12/11)f((2y-1)/3) when y=2 mod 3 and zero otherwise,
  K=sum_(i>=0)P_e^i P_o, and
  U(y)=sum_(j>=0)(10/11)^j(5/2)^v_3(2^j y+1)/(2^j y+1)^(7/5).
  There exists C<infinity with (K U)(y)<=C U(y) for all positive y.
status: refuted
tier: 0
depends_on: []
created: 2026-10-29T04:27:30Z
updated: 2026-10-29T04:27:30Z
---

# theory/spine_potential/L10876_tilted_even_resolvent_domination

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L10876_tilted_even_resolvent_domination/_refutation|_refutation]]: Author argument for L10876 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete argument is in [_refutation.md](_refutation.md).

**Significance.** [[research/spine_potential/late_source_green/source_paid_returns/_index|The source-paid return sketch locates this result, its controls and its remaining gap]].

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/source_paid_returns/evidence/_index|the exact scope of the portable evidence]]. From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/source_paid_returns/evidence/main.py
```

Finite diagnostics do not prove uniform suppliers or confer independent standing.

## Roadmap

The stated claim is resolved at author standing. The aggregate supplier in [[theory/spine_potential/L10872_fixed_source_return_power_bound/_index|L10872]] remains open.
