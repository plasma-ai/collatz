---
name: theory/g0_cycles/L2449_mixed_recovery_literal_descent
desc: "Two complete mixed recovery windows through reversed P blocks share the normal affine state and strictly reduce primitive exits."
tags: []
sources: []
id: L2449
statement: |
  Put P=(1,2), J=(2,1), Q=(1,2,2), V=P^3 Q^2 P Q^2 P Q^2,
  B2=P J P^2 Q V and B3=P J P^3 Q V. Suppose one primitive
  turn of a positive ordinary odd 3x+1 cycle admits a complete
  cyclic parsing by P,Q,B2,B3 with at least one Q, B2 or B3.
  Then there is a nontrivial positive ordinary target cycle
  with the same presented odd-step count K and exponent sum A
  and strictly fewer primitive exits, where an exit is an
  exponent greater than one. Every boundary uses H(x)=(9x-11)/8.
  The B2 and B3 replacements have totals (39,62) and (41,65)
  and save eleven and twelve presented exits respectively.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:19:39Z
updated: 2026-10-27T18:19:39Z
---

# theory/g0_cycles/L2449_mixed_recovery_literal_descent

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2449_mixed_recovery_literal_descent/_proof|_proof]]: Exact complete window identities, full-conductor integrality and a strict primitive exit comparison.

[[theory/g0_cycles/L2449_mixed_recovery_literal_descent/evidence/_index|evidence/]]: Exact macro identities, complete ordinary window replay and four sign or multiplier comparison cycles.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the complete target words, composition, ordinary closure transfer and
primitive comparison. The parsing is a hypothesis. It is not proved
for arbitrary P/J/Q sources, even for a single J followed by P.

This supplies a restricted part of the
[[research/g0_cycles/integral_return_folding/_index|whole-source
least-exit sketch]]. Its two recovery windows have coprime K,A;
they use full affine closure rather than an equal-total charge partition.
The [[research/g0_cycles/integral_return_folding/defect_transport/_index|guarded
state account]] supplies their construction and the unresolved j=1 branch.

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2449_mixed_recovery_literal_descent/evidence/main.py
```

## Roadmap

The stated conditional descent is complete at author standing. An
ordinary cyclic supplier covering all remaining return words is open;
this theorem alone is not an unconditional cycle exclusion or L526.
