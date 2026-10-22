---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass/evidence
desc: |
  Exact finite checks of guarded Green and ancestor recurrences,
  inverse stopping probabilities, a strict original-height mass
  certificate, and the nonunique bounded-potential control.
tags: []
sources: []
created: 2026-10-21T20:00:00Z
updated: 2026-10-21T20:21:14Z
---

# research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass/evidence

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass/_index|..]]

[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass/evidence/main.py
```

The standard library and the repository's `tools.Checker` are the
only dependencies. The program reads `assets/controls.json` and
writes nothing. Default and `--quick` have identical finite coverage;
the check is expected to take a few seconds and less than 1 GiB.
Explicit failure checks work under `python -O` too.

All 64 starts are followed to their first repeated state, with an
explicit step ceiling whose exhaustion fails. Exact geometric sums
handle repeated cycle visits. The 141 reached states test the Green
recurrence with forcing 3 on starts 1 through 64 and zero elsewhere.
The 139 nonperiodic states test the ancestor recurrence, finite
power bound and normalized stopping law. Every retained ancestral
path tests the stopping-probability telescope.

The source 27 at time 64 reaches 20. Its finite reciprocal-square
mass exceeds `B_2(27)`, certifying a smaller actual ancestor. The
input retains the exact smaller-ancestor list; the driver recomputes
it from the trajectories. Truncating that target's inverse depth
below 64 retains an omitted mass of at least `1/27^2`. These are
finite controls of the exact interfaces, not a test of H1.

The transient stem from 3 checks the no-smaller-source control:
neither 1 nor 2 reaches it. The indicator of powers of two at least
4 satisfies the homogeneous inverse recurrence over the displayed
finite range outside 1 and 2. Its all-integer proof is on the
[[research/spine_potential/reaching_one_iff_kills_l315/outside_methods/global_inverse_mass/_index|owning mathematical account]],
as are the convergence arguments and the uniform-tail equivalence.
No finite check supplies those infinite conclusions or a tier.
