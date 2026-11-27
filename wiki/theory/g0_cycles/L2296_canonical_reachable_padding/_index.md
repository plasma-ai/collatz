---
name: theory/g0_cycles/L2296_canonical_reachable_padding
desc: "The closed-cycle lookahead trap is reachable from a canonical seed by short additions that visit no strict certificate."
tags: []
sources: []
id: "L2296"
statement: "On the retained W1 cycle, the padded primitive annular vector C of L2294 is reachable from the canonical anchor triangle R_0, with anchors p=263 and q=261, by finitely many moves C_next=prim(C_current+tR_k), 1<=|t|<=3. Each increment is a canonical triangle up to sign and shares the two nonzero anchor support positions with the current vector. Every visited value is nonzero of two-prime norm at least one and every primitive normalizer is one. The endpoint therefore also has L2294's absence of a strict one- or two-step short canonical certificate. This refutes strict local lookahead decrease on all such canonical-reachable noncertificate states; it does not identify a path chosen by a specified greedy or minimum-seeded algorithm."
status: "proved"
tier: 0
depends_on: ["L2294"]
created: "2026-10-27T01:45:38Z"
updated: 2026-10-27T01:54:05Z
---

# theory/g0_cycles/L2296_canonical_reachable_padding

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2296_canonical_reachable_padding/_proof|_proof]]: The closed-cycle lookahead trap is reachable from a canonical seed by short additions that visit no strict certificate.

***

[[theory/g0_cycles/L2294_closed_cycle_lookahead_trap/_index|L2294 supplies
the padded endpoint and its universal two-step bound]]. This result adds a
compressed exact reachability proof. The number of unit steps has 583
decimal digits; the argument does not enumerate those steps.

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

Bare canonical reachability does not protect local descent. A fixed-cut formal quotient removes these seven padding directions; its construction is L2297, and its strict selection remains open.
