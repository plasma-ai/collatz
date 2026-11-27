---
name: theory/g2_divergence/L11561_zero_charge_full_depth
title: "Zero relative charge with large same-source complete depth"
desc: "Four fixed positive ordinary pairs preserve finite original and ancestor floors through a deep zero-charge source run while complete depths separate."
tags: []
sources: []
id: L11561
statement: "For each k in {8,16,32,64}, the retained exact positive three-divisible original n and m=(459(n+1)-312)/1024-1 satisfy J9(m)<J9(n), D(n)=9 and D(m)=7k+16. Both original forward and entire odd-ancestor floors hold through input clock14k. At input7k/source7k-8 the pair is on G, with respective full D values6 and21k; the next7k source steps are odd and have zero positive log relative-carry charge. The corresponding slope increases are3^24,3^46,3^94,3^187 with all original gain factors retained. This is a four-witness finite result, not an infinite minimum counterexample."
status: proved
tier: 0
depends_on: []
created: 2026-10-29T16:00:00Z
updated: 2026-10-29T16:13:17Z
---

# Zero relative charge with large same-source complete depth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L11561_zero_charge_full_depth/_proof|_proof]]: Complete author argument with ordinary guards and original-source scope.

***

The [complete author argument](_proof.md) has tier0 standing. No
independent review, target proof or all-positive alphabet exclusion is asserted.

The [[research/g2_original_source_carry/forced_outputs/evidence/_index|local exact evidence]] replays the
integer guards, prices and finite obligations. Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g2_original_source_carry/forced_outputs/evidence/main.py
```

The [[research/g2_original_source_carry/forced_outputs/_index|whole-source sketch]] identifies the missing arbitrary-H2
acquisition and same-source infinite continuation. Finite evidence does not
discharge those hypotheses.


## Roadmap

The stated result has a complete author argument. The remaining research
obligation is the whole-source acquisition and joint full-depth bound under
the complete minimum, beyond these restricted hypotheses and finite witnesses.
