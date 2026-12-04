---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence
desc: "Reconstruct all finite quotient, seam, correction and signed controls from exact inputs."
tags: []
sources: []
created: 2026-10-28T16:58:29Z
updated: 2026-10-28T16:59:30Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/joint_returns/evidence/main.py
```

The program uses Python integers, Fraction and the repository Checker.
It runs in a few seconds with less than 1 GiB memory. Quick mode has
the same coverage. All failed obligations exit nonzero, including
under Python optimization; no bare assert carries a mathematical check.

The only external input is the sibling
`affine_prefix/evidence/assets/sources.json`, resolved relative to the
script. It retains the original native source words, which are
reconstructed and checked rather than trusted as success records.
The two quotient witnesses, the finite-lift base word and the scheduled
unit word are explicit exact inputs in `util/closed_modes.py` and
`util/sum_repairs.py`. No private or disposable input is needed.

Checked domains:

- Every positive half word for the 59 and 2741 fixtures, with all
  cyclic coordinates and reduced unit denominators; complete minimum
  exclusions for the 125 and 251 native cells.
- Both quotient witnesses, every cyclic phase and sign at the failed
  scales and the first successful scale, including ordinary native
  target equations, canonical envelope, upper carries and ranks.
- The paired unit lifts at K=1,2,3,8 and every edge of both paths;
  the complete (9,15) unit half-cell exclusion.
- Every conservative orientation at both seams, every constant shift
  in the proved finite ranges, and all row pairs in the proved bounds
  for the global correction minima.
- Scalar exception and dyadic checks, four midpoint-family instances,
  and the seven negative or altered-multiplier/sign cycle controls.

`output/checks.json` is ignored and disposable. It contains the
recomputed witnesses, denominators, counts and minima; reading it is
not a substitute for running `main.py`. The infinite claims are
proved in L7936-L7938. Finite checks do not prove the ordinary unit
supplier or promote these author-recorded results beyond tier 0.
