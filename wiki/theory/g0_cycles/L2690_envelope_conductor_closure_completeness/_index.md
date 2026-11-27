---
name: theory/g0_cycles/L2690_envelope_conductor_closure_completeness
desc: "An occupied forcing-2617 strip traps envelope, nearest-conductor and meet/join corrections in eighteen words without a target."
tags: []
sources: []
id: L2690
statement: |
  Let X be a primitive positive ordinary forcing-f cycle, f positive
  and coprime to six, with totals (2t,2a), 3^t<2^a<4^t, nonconstant H,
  min(X_i/f)>1 and every unit-normalized U_i integral. Assume f is the
  reduced denominator of the unit source, f divides D=2^a-3^t and G=D/f>1.
  Let V={N(q):q is legal periodic in 0<=q<=H}, and assume V meets G*Z.
  For each periodic envelope B=min(P,Q) and C=max(P,Q), form its edge
  forcing, floor/ceiling binary heights, greatest legal minorant and least
  legal majorant. Seed a family with these four legal words, the nearest
  legal numerators to D*B_0 and D*C_0, and every legal word visited by
  alternating nearest projection onto V and G*Z from those two starts.
  Every nearest tie is resolved toward the smaller number. Close the family
  under componentwise minimum and maximum and under nearest projection
  onto V of both neighboring G-multiples of each member's numerator.
  Then the resulting family contains a q with G dividing N(q).
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T15:35:48Z
updated: 2026-10-27T15:35:48Z
---

# theory/g0_cycles/L2690_envelope_conductor_closure_completeness

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2690_envelope_conductor_closure_completeness/_refutation|_refutation]]: An occupied forcing-2617 strip traps envelope, nearest-conductor and meet/join corrections in eighteen words without a target.

***

The [refutation](_refutation.md) gives the complete argument.

**Standing.** Author-recorded, tier 0; no independent verification.

**Scope.** The refuted selection rule permits changed forcing and does not assume leastness. Full unit U and normalized size hold, while unit S remains fractional.

From the repository root run the shared exact checks:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/main.py
```

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/evidence/_index|evidence owner]] states the finite coverage and
separates general mathematical arguments from finite witness verification.

## Roadmap

The rule is refuted. [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/integer_transport/periodic_correction|The periodic-carry sketch]] preserves the actual unit input gate and the exact acceptance gap; changing an algorithm without an acceptance argument does not close it.
