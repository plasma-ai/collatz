# Lot 1 — S1/S2/Corollary D

## Independence

The frozen author checker uses a pinned continued-fraction prefix certified by
integer power comparisons; its S1 window uses `math.log2`, and its independent
S2 checker decides 100th-power inequalities using a truncated integer
mantissa. This harness shares none of those code paths:

1. it encloses `log_2(3)` between exact rational bounds obtained from the
   positive atanh series for `ln(3/2)` and `ln 2`;
2. it extracts only continued-fraction digits common to both rational
   endpoints, failing if the enclosure does not decide the requested prefix;
3. it encloses every logarithm by exact rational atanh-series bounds applied to
   a directed top-bit enclosure of the integer;
4. it constructs the matching sum by recursive matching enumeration rather
   than the author's cumulative-product implementation.

All searches are statically bounded: S1 and Corollary D use the 78 pairs
`2 <= j <= 13`, S2 uses `2 <= j <= 14`, and every logarithm uses a fixed
56-term rational series after a 160-bit directed integer enclosure.

## Rerun

From the repository root, using the node-local standard-library-only venv:

```sh
.fractal/main.collatz.g0.verify_de_pool5/tmp/venv/bin/python \
  .fractal/main.collatz.g0.verify_de_pool5/harness/lot1/run_all.py \
  --frozen-root .fractal/main.collatz.g0.verify_de_pool5/tmp/frozen
```

The runner exits `0` only if all four clean/finding legs pass and all four
planted controls/repairs fail:

- `s1_exact.py --control x_constant_1` replaces the proved `8` in
  `x_n <= 8/(a_{n-1}a_n)` by `1`;
- `s2_interval.py --control upper_offset_1` replaces the upper offset
  `3/100` by `1`;
- `corollary_d.py --control eps_cap_5` replaces the claimed universal
  `eps_{j-2} < 8` by the false strengthening `eps_{j-2} < 5`.
- `evidence_gate_gap.py` reads the frozen primary checker and exhibits the
  exact witness `d=9/10`: its weak `(-1,1)` gate accepts this value while the
  page's asserted upper edge `d < alpha-1` rejects it because
  `alpha-1 < 3/5`. The `exact_gate` planted repair removes that defect, so the
  finding leg must then return nonzero.

Individual clean and mutated commands are printed by `run_all.py`.
