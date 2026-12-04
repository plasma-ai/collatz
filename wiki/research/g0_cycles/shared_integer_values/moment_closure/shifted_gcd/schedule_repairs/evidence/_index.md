---
name: research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/schedule_repairs/evidence
title: "Exact cyclic schedule checks"
desc: "Rerunnable complete-word tests for cyclic schedule and valuation bounds."
tags: []
sources: []
created: 2026-10-28T20:59:09Z
updated: 2026-12-04T04:00:12Z
---

# Exact cyclic schedule checks

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/schedule_repairs/_index|..]]

[[research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/schedule_repairs/evidence/main.py|main.py]]: ...

***

This finite evidence uses exact Python integers and fractions. It replays the
532 schedule records from `assets/schedules.json`, verifies all literal rows and
primitivity, and corrects their minimum-greater-than-one coverage to 277. The
records are inputs, not cached success certificates. It also checks two-defect
identities, coefficient-pattern controls, selected-root correlations, complete
radius-six and radius-seven source tests, lattice controls, 14,676,306 peak
equations, 25,964 rotation schedules, 18,244 contracting-coast words and 2800
block-cover tests. Outputs are disposable and ignored. Default and `--quick`
perform the same checks; expected runtime is under two minutes.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/moment_closure/shifted_gcd/schedule_repairs/evidence/main.py
```

The main page supplies the proofs and limitations. These finite computations
neither prove the global shifted-gcd bound nor certify a universal minimum.

`assets/README.md` and `util/README.md` describe the files in those
folders.
