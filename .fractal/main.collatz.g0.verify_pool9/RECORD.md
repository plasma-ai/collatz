# Frozen pooled verification record

- Vehicle: `main.collatz.g0.verify_pool9`
- Pin: `fcd08fb40b8834aa267eda51b37269f495dc6fba`
- Frozen merge-base: `1e851280c914a128a068a7a82fccfd129f5d9e4b`
- Last completed EXECUTE pass: `108.4`
- Report: `report/report.md`

## Filed

1. **degree_two_carry_forms — refuted-as-stated.** Theorem D has no
   prime-modulus qualifier, but at ((K,A)=(4,8)), (N=175), partition
   ((4,2)+(4,2)), the homogeneous coefficient kernel vanishing on
   (\operatorname{proj}Z=\{7,14\}) is
   (\{0,25,50,75,100,125,150\}), a seven-element nonfree
   (mathbb Z/175mathbb Z)-module. The exact witness and limitations are in
   `report/report.md` under “Lot 1 — (d)”. Runnable exhibit:
   `harness/lot1_degree_two_carry_forms/rerun.sh`.
2. **relative_phase_wall — refutation-failed.** The full cyclic dual follows
   from containment plus equal covolume; the hit set is exactly
   `phi(P)-C_m`; the exact corner scarcity, density, canonical partition,
   Fourier normalization, and strengthened W6 epsilon certificate survive;
   and a disjoint state-first/residue-automaton replay gives 32,444 realized
   signed-state triples, 31,939 residues modulo 44,835,377,399, and zero
   residues in the width-203,490 window. Five verifier controls and all eight
   author controls flip their intended legs. Full audit:
   `report/report.md` under “Lot 2 — (a)” through “Lot 2 — verdict”. Runnable
   exhibit: `harness/lot2_relative_phase_wall/rerun.sh`.
3. **certificate_admission_price + state-interval law — refuted-as-stated.**
   The mathematical core survived: direct gap scans confirm
   `SUM_i max(0,d_i-W)`, exhaustive bit-mask matching reproduces the
   (7,5)/(9,5)/(9,6) figures, and the `r >= 1` interval proof closes. The exact
   refutation is the page's claim of four planted verdict-flipping author
   controls: `--control twin` changes no mathematical payload and merely maps
   the clean `all_inhabited=true` fact to `control_detected=true`; after removing
   only mode/status fields its JSON equals the clean JSON. Full audit:
   `report/report.md` under “Lot 3 — (a)” through “Lot 3 — verdict”. Runnable
   exhibit: `harness/lot3_certificate_admission_price/rerun.sh`.
4. **small_order_strata_sieve succinct identity + corner elimination —
   refuted-as-stated.** The mathematical core survived: the arbitrary-divisor
   proof retains prime powers, a determinant-first scan independently finds
   `G_d = 1` for every `1 <= d <= 20000`, the all-prime joint-order inference
   has the stated scope, and the `p = 17218217` anchor reproduces. The exact
   refutation is frozen `succinct_gcd_identity.py:142`: its success predicate
   gates only toy/grid failures. Incrementing only `CORNER_A` produces
   `G_6 = 7` with empty toy/grid failures and process exit 0. Full audit:
   `report/report.md` under “Lot 4 — (a)” through “Lot 4 — verdict”. Runnable
   exhibit: `harness/lot4_small_order_strata_sieve/rerun.sh`.

## Pending

5. `routes/wrap_undershoot_stratification/` m=3 corner pin.
