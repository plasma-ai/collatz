---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts/evidence
desc: |
  Exact rational checks for Cayley and affine-pullback quotients,
  primitive remainder transport, and two natural selected-return
  controls certified against their entire futures.
tags: []
sources: []
created: 2026-10-20T19:00:00Z
updated: 2026-10-20T19:08:15Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts/evidence/main.py
```

Default and `--quick` have the same small coverage and take a few
seconds. Only integer and rational arithmetic is used; the program
requires the standard library and the repository's `tools` package.
It writes no output files.

The retained asset contains two actual selected-return controls.
Their starting values and first returns also appear among L825's
controls; the additional pullback fractions and denominators are
computed here from the positive carry recurrence. The checker
recomputes the orbit, pd status and both selected returns using
L825's infinite score bound, and compares the exact retained
quotients and denominators.

The other checks cover 2080 Cayley pairs from the displayed depth
and odd-core grid, 1907 consecutive post-odd odd-state pairs on the
first 64 steps of seeds 1 through 63, and 750 signed rational
primitive-transport pairs. Their domains and counts are explicit
in `main.py`; none is a finite H1 test. The universal arguments
and the failed source hypotheses are on the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/continued_fraction_lifts/_index|owning construction page]].

Every obligation uses the shared checker or an explicit exception;
optimized Python cannot remove the checks. The source theorem is
not being computationally verified, and no independent standing
is asserted.
