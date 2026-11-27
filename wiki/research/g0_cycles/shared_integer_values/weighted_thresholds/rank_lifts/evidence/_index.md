---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/evidence
desc: Exact reconstruction of rank lifts, commuting carry refinements, residue-depth counterexamples, large rational sources and eight literal integer controls.
tags: []
sources: []
created: 2026-10-27T18:40:00Z
updated: 2026-10-27T18:45:46Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/evidence/main.py
```

The default is the complete finite check; no reduced mode is offered.
It checks 800 comparisons with direct all-pair enumeration, the
offset-13 local-floor counterexample, the exact 899 depth failure,
three sign-pattern fixtures, the eight-row depth table and single-floor
height bounds, record-phase failures, and 34010 phase identities for
the truncated forward and backward residue formulas.

The carry check compares the direct minimal residue profile, every
shared integer row, the rank-loss condition, both orders of refinement
and the selected threshold increments. It tests 24 stages for six
nonintegral sources and eight integer controls, plus eight stages for
each of two long ordinary-prefix shadows. The expected first failed
or zero stages are explicit finite obligations. The exact scope and
control interpretations are on the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/rank_lifts/_index|owning
research page]]. These tests do not establish uniform zero exclusion
or independently review L2599 and L2600.

Every small word is reconstructed from the literal seed, multiplier,
forcing and length tuples in `main.py`. The long word is the existing
corpus input
`wiki/research/g0_cycles/shared_integer_values/adaptive_arity/evidence/assets/word.json`.
It is used as the large closed-source control of
[[theory/g0_cycles/L2185_all_rank_four_value_obstruction/_index|L2185]];
the present checker does not rerun that claim's exhaustive absence
test. The two shadows are reconstructed from the ordinary prefix
and the explicit tail counts. All profiles and residual vectors are
recomputed, so no separate cached dump is needed.

All decisions use integer arithmetic, and obligations remain active
under `python -O`. Dependencies are the standard library and the
repository's Checker and argument parser. The full run normally takes
less than one minute and uses less than 1 GiB. No scratch path,
external service, successful-output file or hash is a premise.
