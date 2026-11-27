---
name: theory/g0_cycles/L2921_uniform_sector_cycle_minimum/evidence
desc: "Exact continued-fraction coverage, finite minimum descents and signed or changed-multiplier controls for the uniform sector bound."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-27T00:04:30Z
---

# theory/g0_cycles/L2921_uniform_sector_cycle_minimum/evidence

[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/_index|..]]

[[theory/g0_cycles/L2921_uniform_sector_cycle_minimum/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2921_uniform_sector_cycle_minimum/evidence/main.py
```

The default run is complete and uses exact integers and fractions,
the repository Checker, and the already declared gmpy2 dependency.
It normally takes seconds to a minute. It writes no files and reads
no cached success. Explicit checks remain active under optimization.

The driver imports the retained
[continued-fraction checker](../../L2920_dyadic_prv_cycle_exclusion/evidence/continued_fractions.py)
by its repository path and recomputes its full certificate, including
the successor of every convergent below its denominator cap. That cap
is larger than the one needed in this corollary. The import also replays
the finite comparisons belonging to L2920; only the exact digit bound
and coverage are consumed here.

It separately verifies the rational constants, every odd start 3 through
31 until its first strict descent, the four positive comparison cycles,
and the nonordinary rational control (5,11)/7. The infinite-range bound
is the written theorem L2919, with its own
[[theory/g0_cycles/L2919_explicit_one_sided_log_bound/evidence/_index|analytic
certificates]]. This driver does not replace that proof or claim to
check infinitely many coefficient pairs by enumeration.
