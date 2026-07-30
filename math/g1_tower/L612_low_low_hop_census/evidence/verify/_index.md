---
name: g1_tower/L612_low_low_hop_census/evidence/verify
desc: |
  The keeper harness of the pooled independent docket pass whose
  adversarial audit adjudicated the pre-repair card refuted-as-stated
  -- the density-onset note derived its scale from B_1 while the
  display's own K_epsilon = ceil(2/epsilon) >= 2 pulls
  B_2 = exp(6*30^15) into every N_epsilon -- while the fixed-span
  count, cumulative census, uniform upper-Banach-density-zero theorem
  with its actual B_{K_epsilon} modulus, return-gap quantile, and
  no-onset cut survived; the repaired card consumed those findings.
tags: []
sources: []
created: 2026-07-30T19:22:50Z
updated: 2026-07-30T19:22:50Z
---

# g1_tower/L612_low_low_hop_census/evidence/verify

[[g1_tower/L612_low_low_hop_census/evidence/_index|..]]

[[g1_tower/L612_low_low_hop_census/evidence/verify/main.py|main.py]]: The structurally disjoint checker: generates each anchor hop from
the closed endpoint formula rather than raw-state walking, certifies
the rank-(2W+1) group through an explicit valuation left inverse
rather than Gaussian elimination, and enumerates low positions by
cardinality rather than bit masks; checks the bridge and normalized
identities, nondegeneracy, ratio recovery, ESS constants, window
packing, the exact B_{K_epsilon} density modulus, and the return-gap
distribution, with four named mutation failing inputs.

***

Exact rerun from this directory:

```sh
python3 main.py --saturation-max-n 2000 --max-width 4 \
  --max-window-n 14 --max-window-k 4 \
  --max-block 10 --late-index 10000
```

GREEN prints `checks: 12/12` and `RESULT PASS` with exit code 0,
listing all twelve saturation rows 2^N-1, 2^N-3, 2^N-5 for
N in {64, 257, 1024, 2000}. The named failing inputs — `--mutation
carry-sign` (reverse every Mersenne-carry pair), `--mutation
drop-ceiling` (floor(M/2) for ceil(M/2); M = 1, 3, 17 witness),
`--mutation quantifier-swap` (initial-prefix density for the uniform
window order; the growing sparse-block family witnesses), `--mutation
shrink-modulus` (budget B_1 at epsilon = 1 where C_M(2) includes B_2)
— each print `RESULT FAIL` and exit nonzero. All decisions use exact
`int` or `fractions.Fraction`.
