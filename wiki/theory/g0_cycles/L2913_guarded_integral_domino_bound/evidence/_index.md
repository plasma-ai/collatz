---
name: theory/g0_cycles/L2913_guarded_integral_domino_bound/evidence
desc: "Exact inputs for the integral domino expansion, uniform context tail and two literal rational controls."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T19:32:14Z
---

# theory/g0_cycles/L2913_guarded_integral_domino_bound/evidence

[[theory/g0_cycles/L2913_guarded_integral_domino_bound/_index|..]]

[[theory/g0_cycles/L2913_guarded_integral_domino_bound/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2913_guarded_integral_domino_bound/evidence/main.py
```

The checker uses exact Python integers and fractions and runs in seconds.
It checks the integral expansion and residue order, all five base windows
and induction constants, a finite sanity check of the decorated language,
and both displayed rational cycles with every literal and virtual row.
It preserves the four signed or changed-multiplier cycle controls.
Inputs are the explicit word recipes and integer constants in the code;
no cached search, external file or private path is needed.

The [proof](../_proof.md) supplies the uniform combinatorial argument and
the source-qualified L328 premise. The finite language check does not
replace that argument. The program checks the numerical comparison to
Hercher's floor, not its unverified computational inputs or its proof.
