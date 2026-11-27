---
name: theory/spine_potential/L11966_linear_raw_reset_clock
desc: "The retained positive source 63728127 refutes the proposed raw reset at total age eleven times its band index."
tags: []
sources: []
id: L11966
statement: |
  For q=1/4 and the raw reset cost of L11965, every K>8 satisfies
  C0(K,10K)<=9/10; that is, total age H=11K always pays a contracting
  positive dyadic reset of the complete band B_K.
status: refuted
tier: 0
depends_on: ["L11965"]
created: 2026-10-29T07:10:00Z
updated: 2026-10-29T07:27:25Z
---

# theory/spine_potential/L11966_linear_raw_reset_clock

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11966_linear_raw_reset_clock/_refutation|_refutation]]: Complete author argument for L11966 at its stated scope.

***

**Standing.** Refuted, author tier 0. No independent review or formal verification is claimed.

The complete argument is [[theory/spine_potential/L11966_linear_raw_reset_clock/_refutation|the author refutation]].

**Dependencies.**

- [[theory/spine_potential/L11965_delayed_band_renewal_consumer/_index|L11965]]: An explicitly paid positive remainder of the transported signed defect yields a delayed renewal with both clocks earlier than the target.

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
