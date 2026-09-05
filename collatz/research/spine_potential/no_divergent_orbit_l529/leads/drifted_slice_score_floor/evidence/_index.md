---
name: research/spine_potential/no_divergent_orbit_l529/leads/drifted_slice_score_floor/evidence
desc: |
  Two-profile exact-integer control on word profiles alone (no
  orbits computed): the exponent certificate 81/80 < gamma < 80/79
  by exact integer powers; the just-summable profile fails the floor
  test at every i >= 2^1681 (bandwise closure, divergent margin,
  exact summability majorant); the deferred-jump realization along
  the double-step floor sites of log2 3 is admissible with bounded
  deficit; the greedy tracker survives. Exit 0 = green.
tags: []
sources: []
created: 2026-08-05T22:39:01Z
updated: 2026-09-05T00:54:50Z
---

# research/spine_potential/no_divergent_orbit_l529/leads/drifted_slice_score_floor/evidence

[[research/spine_potential/no_divergent_orbit_l529/leads/drifted_slice_score_floor/_index|..]]

[[research/spine_potential/no_divergent_orbit_l529/leads/drifted_slice_score_floor/evidence/main.py|main.py]]: ...

***

`main.py` runs the two-profile control of the parent lead entirely on
word profiles — no orbits are computed, stdlib `int`/`Fraction` only,
every `log2` decision a bit-length or integer power comparison:

- **A** — the exponent certificate: `gamma = log(3/2)/log(597/400)`
  lies strictly in `(81/80, 80/79)`, checked as the recorded facts
  `(200/199)^80 < 3/2 < (200/199)^81` and directly as
  `(3/2)^80 > (597/400)^81`, `(3/2)^79 < (597/400)^80`; the 80-side
  mutation (`gamma > 80/79`) must fail — 81 is least admissible.
- **B** — the excluded profile `t(i) = fl(i) + fl(fl(i)^2)`,
  `fl(m) = bitlen(m) - 1`: monotone; the floor test
  `80 t(i) < 81 log2 i` holds at every `i >= 2^1681` (last violating
  band value `L = 1680`; all bands `m >= 22` closed by the exact
  induction `6400 m^2 < 2^m`); the margin diverges along a doubling
  ladder; `Sigma 2^(-t(i))` is finite by exact blockwise sums with a
  telescoping tail majorant; `t = o(i)`.
- **C** — admissibility: along the true double-step floor sites of
  `mu = log2 3` (bit lengths of `3^i`; no two consecutive singles),
  the greedy deferred-jump realization gives strictly increasing
  placements with deficit `t - d` bounded (reported; `<= 4` past
  burn-in) up to `i = 50000`, so `delta = t + O(1)` — the emptied
  slice is inhabited by admissible drifted words.
- **D** — the survivor control: the annex tracker's running max
  `>= 2 floor(log2(i+1)) - 3` beats the `81/80` floor for all
  `L >= 5` (exact onset, linear closure), and the named mutation
  `slice_c_5half` confirms a hypothetical `5/2` floor would exclude
  the tracker — the survival check is constant-sensitive, not
  vacuous.

Expected runtime a few seconds. Exit 0 = green; committed outputs
carry no weight — re-run to verify.
