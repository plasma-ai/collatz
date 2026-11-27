---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence
desc: "Exact complete cell checks, ordinary path witnesses, signed interior weights, recursive residues and least-period controls."
tags: []
sources: []
created: 2026-10-27T10:00:13Z
updated: 2026-10-27T10:00:13Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/main.py|main.py]]: ...

***

`main.py` is the deterministic entry point for the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/_index|weighted-count argument]],
the exact formulas L2830 and L2832, and the finite refutation L2833.
It checks the following mathematical domains:

- All positive words in the eight cells tabulated on the owning page;
  ordinary-$S$ cuts are oriented by first-half total at least $a$.
  Every positive integer lift is checked against direct exact
  trajectories, including its reversal indicator.
- The explicit inhabited unit pair, the forcing-187 nonclosed
  reversal and the failure of coarse boundary parity. Prefix
  recursion is checked against the full modular formula on 5975
  specified ordinary-$S$ instances. Natural $3x-1$ and $5x+1$
  cycle controls test the limits of the prefix property.
- All legal periodic paths in the five retained source strips,
  including interior interpolation, exact denominator clearing,
  the seven forcing-47 targets and the four false acceptances when
  the clearing factor is dropped. The exact numerator inverse is
  checked on every path in these strips and on 171041 possible
  ordinary unit target values over 22 retained control words.
- Every odd minimum below the proved complete bounds for periods
  one through six at forcing 59 and one through twelve at forcing
  1753. The all-Jacobi-one cycle and all 126 failed half words are
  checked directly. This finite reduction proves the least-period
  property; the general cycle conjecture is not being tested by a
  bounded-orbit substitute.
- The order and centered-rounding counterexamples, the imprimitive
  twisted-word witness, the minimum-root and uniform-size failures,
  the full/half counts 36/0 and 8/0 and their
  unit counterparts, and both boundary involutions with their
  complete fixed-term counts on the nonconstant source strips.

All arithmetic uses Python integers or `Fraction`; the shared
`tools.Checker` records obligations and is unaffected by optimization.
The helper code is in `util/arithmetic.py`. Required exact words,
starts and expected counts are in `assets/witnesses.json`. These are
explicit mathematical witnesses and count pins, retained from finite
word and path searches; no saved success output is consumed.
The decoder also reads the nineteen exact words already retained at
`../evidence/assets/near_source_words.txt`, relative to the owning
`unit_weighted_counts/` directory, in the surrounding carry-selection
evidence. No private path, source PDF or network access is required.

From the repository root, in the repository Python environment:

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/evidence/main.py
```

The default runs all declared checks. `--quick` omits only the
$(7,12)$ and $(8,13)$ word cells; all witness, character and complete
least-period checks still run. Runtime is normally on the scale of
seconds for this finite standard-library calculation. A failed
obligation raises an error or returns a nonzero status, including
under `python -O`. The driver writes no outputs.

**Limits and standing.** These are author checks. They do not establish
the unit reversal exclusion L2831 or a nonzero unit target count, and
they confer no independent verification tier. The mathematical
reductions and their remaining gaps are on the owning claim pages.
