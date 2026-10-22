---
name: research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/evidence
desc: |
  Retained feedback words and rows, exact overlapping-window primal
  and dual certificates, and the complete runtime input closure.
tags: []
sources: []
created: 2026-10-21T00:16:15Z
updated: 2026-10-21T00:16:15Z
---

# research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/evidence/main.py|main.py]]: ...

***

The entry point [main.py](main.py) checks
[[theory/g1_tower/L754_binary_feedback_relative_rows/_index|L754's
binary feedback construction]] and the
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/overlap_controls|exact
renewal controls]]. Its standing is an author check.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/relative_width/binary_feedback/evidence/main.py
```

Default and `--quick` have identical coverage and write no files.
The checker uses exact integers and rationals, with python-flint
limited to one thread. Explicit predicates remain active under
Python optimization. Runtime is a few seconds.

[feedback_rows.json](assets/feedback_rows.json) retains the full
transition words, binary feedback polynomials and sparse P,Q at
M=288 and the actual n=11 window M=1928. The checker reconstructs
them from the proved formulas and verifies contact, degrees, gcd,
the exact first forbidden ratio, coefficient height, normalized
integer-kernel price and relative escape. Additional formula cases
test a minimum-degree feedback, a delayed second term and a full
binary feedback block across rounding boundaries. The positive
root bracket and monic unit polynomial are checked exactly; the
exclusion from every binomial product is the written algebraic
argument, not a finite factorization search.

[overlap_controls.json](assets/overlap_controls.json) retains the
complete 25-bit word, both rational primal rows and both separating
duals, and the integral repairs for each next bit. The checker
verifies first rank, every dual inequality and its attained cost,
both repaired contacts and gcds, and the priced monomial lift to
M=33. It runs no linear optimizer and needs no discovery output.

Corruption controls alter a coefficient, a transition bit and a
dual scale. They must be rejected by the corresponding exact
predicates. The [runtime closure](assets/runtime_closure.json)
names the retained inputs, all loaded repository modules, external
modules and environment files. No private path or temporary file
is a runtime dependency.

The unbounded feedback family is established by its proof. The
renewal controls have their literal finite scope and do not refute
cofinal weak-cone selection for arbitrary infinite words.
