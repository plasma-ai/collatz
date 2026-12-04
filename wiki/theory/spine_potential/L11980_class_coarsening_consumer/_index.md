---
name: theory/spine_potential/L11980_class_coarsening_consumer
desc: "The uniform class-coarsening estimate would give a complete Green bound and polynomial nondivergence."
tags: []
sources: []
id: L11980
statement: |
  If L11981 holds, F_X^n(N)<=beta_X for every real N>=1,integer n>=0,
  with beta=(70,95,95,129). Consequently G^n(K)<400 for every K,n,
  L529 holds, and the first repetition time and maximum orbit value
  are at most C E^6 for some absolute finite C.
status: proved
tier: 0
depends_on: ["L11979", "L11986", "L11956"]
created: 2026-10-29T13:45:00Z
updated: 2026-10-29T13:52:31Z
---

# theory/spine_potential/L11980_class_coarsening_consumer

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11980_class_coarsening_consumer/_proof|_proof]]: Author argument for L11980 at its stated scope.

***

**Standing.** Proved, author tier 0. No independent review or formal verification is claimed.

The complete author argument is [[theory/spine_potential/L11980_class_coarsening_consumer/_proof|the retained argument]].

**Dependencies.** These premises keep their recorded author scope.

- [[theory/spine_potential/L11979_guarded_residual_interval_transfer/_index|L11979]] supplies the interval conventions and the complete finite-clock transfers.
- [[theory/spine_potential/L11986_scaled_green_base_and_charges/_index|L11986]] pays the continuum finite base and uniform source charges.
- [[theory/spine_potential/L11956_uniform_band_moment_consumer/_index|L11956]] supplies the distinct-positive-integer nondivergence consumer.

**Significance.** [[research/spine_potential/late_source_green/class_coarsening/_index|The source-class Green sketch]] locates the result, its controls and the remaining uniform input.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/class_coarsening/evidence/_index|the evidence scope]]; run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/class_coarsening/evidence/main.py
```

## Roadmap

The stated scope is resolved at author standing. The uniform supplier remains open; these finite statements and conditional implications do not prove L529. No quantitative converse, original valuation-weight bound or weaker-keystone classification is asserted.
