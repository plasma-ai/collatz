---
name: theory/g0_cycles/L2294_closed_cycle_lookahead_trap
desc: "Zero-value padding on an actual closed rational cycle creates a norm-one vector immune to every two-step short canonical addition."
tags: []
sources: []
id: L2294
statement: "On the primitive positive rational 3x+1 cycle W1 held with L2289, the explicit primitive vector C=6^747(3e_1+e_2-4e_3)+Z_1+...+Z_7, with seven disjoint primitive zero-value vectors specified in the proof, annihilates the constant and literal lowbit columns and has nonzero two-prime norm one. Every vector obtained by at most two successive primitive reductions C'=prim(pC+qR), with nonzero integers |p|,|q|<=3 and any canonical triangle R of the same cycle, has nonzero value and norm at least one. No overlap condition is needed. Thus one-step-neighborhood minimization does not furnish a universally strictly decreasing lookahead potential on all primitive kernel vectors, even on a closed positive rational 3x+1 cycle that has strict four-point certificates. The statement does not assert that this large vector is reached from a minimum canonical seed by a specified search."
status: proved
tier: 0
depends_on: []
created: 2026-10-26T23:40:00Z
updated: 2026-10-27T01:54:05Z
---

# theory/g0_cycles/L2294_closed_cycle_lookahead_trap

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2294_closed_cycle_lookahead_trap/_proof|_proof]]: Seven disjoint zero relations force unit normalizers, and a uniform size bound excludes every one- or two-step short certificate.

[[theory/g0_cycles/L2294_closed_cycle_lookahead_trap/evidence/_index|evidence/]]: Exact zero blocks, unit value and uniform arithmetic bounds for a two-step lookahead obstruction on a closed rational cycle.

***

The [[theory/g0_cycles/L2292_short_circuit_descent_traps/_index|short-addition trap]]
on W2 admits a two-move uphill escape. This result tests a uniform
lookahead repair on a larger, explicitly stated domain: every primitive
kernel vector. It supplies a counterexample on an actual closed cycle,
using exact zero relations and a two-prime-unit value. The universal
two-step assertion follows from an arithmetic bound, not an enumeration
of all pairs of triangles.

The construction is author-recorded. It does not refute the existence
of a global four-point certificate, a seed-specific search invariant,
or a procedure allowing arbitrary two-prime-unit rescaling. Its precise
scope and the proof of the universal bound are in the proof page.

## How to verify

From the repository root run:

```
uv run --no-sync python -O wiki/theory/g0_cycles/L2294_closed_cycle_lookahead_trap/evidence/main.py
```

The replay reconstructs W1, verifies all seven zero blocks, the literal
heights, the unit value, the primitive padded vector, and every numerical
inequality used by the universal bound. It also checks 324 illustrative
two-step paths; these samples do not replace the proof's quantifier.
It reads the retained word and shared reconstruction helper, writes no
files, and finishes in under a second.

## Roadmap

[[theory/g0_cycles/L2296_canonical_reachable_padding/_index|The compressed
canonical path]] reaches this endpoint without visiting a certificate,
so bare canonical reachability is insufficient to protect local descent.
A specified greedy or minimum-seeded invariant is not refuted by that path.
[[theory/g0_cycles/L2297_lifted_formal_annular_module/_index|The formal image
construction]] supplies justified representatives after removing free-input
identities. The unrestricted localized value ideal still requires a strict
inequality against the common denominator; ideal generation alone does not
supply it.
