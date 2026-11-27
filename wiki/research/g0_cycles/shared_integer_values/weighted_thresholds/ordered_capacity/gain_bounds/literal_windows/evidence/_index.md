---
name: research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence
desc: Exact replay of literal-window counterexamples, source-placement words, signed carries, controls and finite residue domains.
tags: []
sources: []
created: 2026-10-28T11:45:01Z
updated: 2026-10-28T11:50:52Z
---

# research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/_index|..]]

[[research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/ordered_capacity/gain_bounds/literal_windows/evidence/main.py
```

The default checks all declared domains, with no quick mode. Allow a few
minutes. Only the repository Python environment, exact integers and
fractions are used. There is no network, external checkout, Lean build or
cached-success input. The `Checker` entry point and explicit exceptions
remain effective under optimized Python and propagate failed obligations.

`assets/words.json` retains exponent words discovered by deterministic
word modifications and prescribed-source constructions. They are inputs,
not success summaries: `main.py` reconstructs their fixed points, exact
records and every required comparison. The three construction keys retain
the words with 60,38,2772 source violations; the two search words have
36 and 26. The discovery trajectories need not be replayed to validate
these exact words. The 83 run-occupancy words also receive fresh checks
of every rank, gap, run-start lower bound and product minorant.

`util/model.py` implements exact word arithmetic. `util/windows.py`
checks those words, the 85 product comparisons, the ordinary-31 transient,
three closed auxiliary carry excursions, two record envelopes and seven
native controls at depths 1,2,5,13. `util/three_runs.py` checks:

- All 2,949,120 cylinders with $1\le a,b,c\le32$, $2\le e\le16$
  and $f\in\{2,3,4,6,10,16\}$. There are 1,451,520 eligible
  instances with $b+c>2a$, of which 1,268,342 are settled by the exact
  occupancy ceilings. All eligible actual residues pass, with maximum
  ratio $27/4232$ at $(a,b,c,e,f;v)=(1,2,3,2,2;23)$.
- Ordinary small-cofactor tests with $1\le a\le256$ and odd
  $1\le v\le4095$. They produce 131,001 three-run prefixes, 609
  eligible, with the same exact maximum. They are not uniform-residue
  samples and give no assertion outside their finite domain.
- Complete primitive composition cells $(5,8),(6,10),(7,12),(8,13),
  $(8,16),(9,15)$ for the stated flat numerator distributions.

The prose proofs of the occupancy region, the conditional abc implication
and the sharp record envelope are not inferred from these tests. In
particular the finite domains do not check the possible abc exceptions,
prove L10323, exclude flat integer cycles or settle L526. The evidence is
author work and confers no independent verification tier.
