---
name: theory/g1_tower/L3304_two_phase_prefix_transition/evidence
desc: |
  Exact source, prefix, image, inverse and coefficient-norm checks
  for adjacent four-phase cuts and compatible integer realizers.
tags: []
sources: []
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:12:58Z
---

# theory/g1_tower/L3304_two_phase_prefix_transition/evidence

[[theory/g1_tower/L3304_two_phase_prefix_transition/_index|..]]

[[theory/g1_tower/L3304_two_phase_prefix_transition/evidence/main.py|main.py]]: ...

***

From the repository root run

    uv run --no-sync python wiki/theory/g1_tower/L3304_two_phase_prefix_transition/evidence/main.py

The calculation reconstructs the full L3299 source and the complete
original prefix at each cut. It checks the two rational image maps,
their integer restrictions, Smith factors, inverse denominators,
and both operator-norm bounds. It evaluates the full weighted
polynomial cost on coordinate combinations and on reduced filtered
rows. Each tested escaping row retains its full evaluated gcd.
Compatible positive finite realizers test the original affine forms
for both signs; each is a separate integer, not an infinite realization.
The unreduced basis also checks the exact primitive root divisor,
its integral source coordinates, filter membership and zero character.

The entry point reuses the retained source routines under
`wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/integral_sources/`.
No scratch or cached output is an input. Exact inequalities, not
floating logarithms, decide checks. The default finite domain takes
seconds; `--quick` selects fewer adjacent cuts. Finite success does
not establish a cofinal balance or escaping-height bound.
