---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/evidence
title: "Replay guarded departures and complete-depth exits"
desc: "Exact finite evidence for guarded completion, phase failures, nested bursts and conditional exit costs."
tags: []
sources: []
created: 2026-10-27T02:59:36Z
updated: 2026-10-27T03:08:42Z
---

# Replay guarded departures and complete-depth exits

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/integer_orbit_operations/pole_excursions/off_language_exits/evidence/main.py
```

The entry point uses exact integers and fractions, the repository Checker,
and deterministic ordinary trajectories. It defaults to the complete finite
check; allow a few minutes and less than 2 GiB. No quick mode is provided.

`assets/half_phase_comparison_inputs.json` holds seven exact positive inputs
and their words: the four -25/9 comparison fixtures and three -1801/9
comparison fixtures defined by L4611. Each source is reconstructed as its
word residue plus 2^wordlength and compared to the retained integer. No
cached envelope or success record is consumed. All other words, sources,
shadow histories and residue lifts are recomputed from the displayed formulas.

The modules check the following finite domains:

* `guarded_departure.py`: all 618 ternary-unit integers through 927, all 127
  words of length at most 7 ending in one at original residues 0, 6, 102,
  and the four G departures r=32,64,128,256. This includes literal original
  payment, complete input/output envelopes, later exits and absence of later
  synchronous G returns through both complete eventual cycles.
* `half_phase.py` and `later_exits.py`: the seven retained comparisons,
  the -47 counterfamily r=128,256,512 at all 40 selected cuts, and its
  same-original paid later exits.
* `phase_palette.py`: the complete finite negative histories of all 11
  phases, ordinary r=32,64 fixtures, exact cousin residuals, the excess
  ternary guard example and 12 finite Haar permutation checks.
* `nested_exits.py`: the exact 79-step bridge, weights 52/59, original
  q=32,64,128,256 positive fixtures, ternary valuation 48 at the first
  candidate, all actual 011/111 blocks, whole source costs and later exits.
* `first_exit.py`: full ordinary cutoff decisions for thresholds 12 and 1440,
  every skipped-cut assertion, independent comparison with complete
  convergent trajectories, first-exit price checks and cousin/rational controls.

Outputs are regenerated into ignored `output/` before any dependent module
reads them. The run fails on an unmet obligation, including under python -O.
The general claims use their mathematical reductions, not extrapolation
from these finite domains. Neither input or companion convergence in the
listed fixtures nor a finite search supplies cofinal exits on one fixed
divergent source. The terminal-completion theorem guarantees convergence
of its input only; companion convergence is checked only on the stated fixtures.
