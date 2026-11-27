---
name: theory/models_computation/pair_trace/L6035_required_excursion_height/evidence
desc: "Exact whole-head checks, fixed-endpoint source pools and complete finite corridor graphs for the required-excursion theorem."
tags: []
sources: []
created: 2026-10-27T12:14:27Z
updated: 2026-10-27T12:14:27Z
---

# theory/models_computation/pair_trace/L6035_required_excursion_height/evidence

[[theory/models_computation/pair_trace/L6035_required_excursion_height/_index|..]]

[[theory/models_computation/pair_trace/L6035_required_excursion_height/evidence/main.py|main.py]]: ...

***

From the repository root, run:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6035_required_excursion_height/evidence/main.py
```

The default run uses exact integers and fractions, Python's standard
library and the repository `tools` package. It takes about one minute
and less than 2 GiB. `--quick` omits the two largest corridor graphs
and explicitly reports the reduced coverage. All failed obligations
raise or return nonzero, including under `python -O`.

The [written proof](../_proof.md) establishes the universal theorem.
The executable checks six constructions, at $C=1,2,4,8,16,32$, their
literal parities, unit sources, full ternary guards, first exits and
small final anchors. `assets/guarded_sources.json` retains the exact
1211-bit source, donor, complete word and 1268-bit binary lift, generated
by the stated construction. The checker reconstructs them and also
replays the retained word directly. It does not read a saved success log.

The complete inverse graph recomputes its anchor from the endpoint and
whole clock. It records every exit and stops with an error if its
one-million-state resource brake is reached. It tests both sharp
strict/inclusive anchor thresholds at $1567,t=7$, and the finite
guard-transfer certificates at caps 1211, 4844, 19376, $1211^2$ and
$1268^2$. A separate complete source-pool enumeration proves the
all-length endpoint-46 counterexample. The mathematical reductions
and exact scopes of these finite tests are in the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/center_bridge_supply/negative_anchor_corridors|corridor research page]].

Control checks retain the failed epsilon monotonicity on the minus
cycle, the finite five-map corridor and the failure of the new heads'
literal second symbol on both controls. No universal JOIN, convergence,
unrestricted absence from a finite search, independent tier or Lean
proof is certified by this executable.
