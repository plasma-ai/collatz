---
name: theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels
desc: |
  Extended-level census package (even j = 16-30, exhaustive, exact
  integer enumeration, two agreeing instruments sharing one forward
  core): the registered non-dipping filter excludes nothing at any
  enumerated level, the 0.66j+1 chained-run display fails at every
  enumerated level (violation share 25-40%, both proxies agreeing),
  and neither hypothesized count shape shows onset of decay
  through j = 30. Computational evidence at the enumerated levels;
  the crossover display (j ~ 44-46) is a display, not a theorem.
tags: []
sources: []
created: 2026-07-31T15:45:00Z
updated: 2026-10-07T22:39:51Z
---

# theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/_index|..]]

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/class_aggregates_26_30.json|class_aggregates_26_30.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/class_aggregates_to24.json|class_aggregates_to24.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_10_12_14.json|rs_10_12_14.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_16.json|rs_16.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_18.json|rs_18.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_20.json|rs_20.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_22.json|rs_22.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_24.json|rs_24.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_26.json|rs_26.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_28.json|rs_28.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_30.json|rs_30.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_census.py|rs_census.py]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/rs_class_aggregates.py|rs_class_aggregates.py]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/verdict_18.json|verdict_18.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/verdict_20.json|verdict_20.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/verdict_22.json|verdict_22.json]]: ...

[[theory/g2_divergence/L565_ks_mass_closing_composite/evidence/st_free_charge_financing/extended_levels/verdict_24.json|verdict_24.json]]: ...

***

Tier 0, author-recorded; computational evidence at the enumerated
levels. Exact integer enumeration (the normalized count shapes in the
class-aggregate outputs are stored as three-decimal floats); two
instruments sharing one forward-enumeration core; no tier moves. The
halving, independence and feasibility sentences below are corrected to
the findings of the verification report's subject (d)
(`../verify/report.md`), which refuted them as stated while the
numerical core survived its disjoint sampled recount.

## What this package establishes

1. **The registered non-dipping filter excludes nothing at any
   enumerated level** (j = 16, 18, 20, 22, 24, 26, 28, 30): the
   per-level global minimum interior (703, 1819, 4255, 14495, 26623,
   69535, 77671, 159487) always exceeds the registered dip floor
   (1, 2, 4, 16, 32, 128, 256, 1024); the min-interior/floor ratio
   narrows from about 832 to about 156 over j = 24 to 30 (832, 543,
   303, 156: falling by a factor between 1.5 and 1.95 every two
   levels, not halving exactly).
   Structural reason: a window interior must climb back above 2^j, so
   interiors are bounded below by the peak-record floor (~2^(0.55 j)
   measured; the observed minima are the familiar record holders),
   while the dip floor grows like 2^j/j^4; the measured growth puts
   the first possible exclusion near j ~ 44-46, beyond the enumerated
   levels (display, not a theorem). Hence the operational corridor
   class COINCIDES with the unfiltered beyond-threshold class at every
   enumerated level: the census has not engaged the corridor
   restriction (no theorem shows that no feasible census could), and
   the finite falsification data covers the operational class.
2. **The 0.66j+1 chained-run display fails at every enumerated
   level** (even j = 16-30),
   with violation share 25-40% of the qualifying class and maximum
   chains 29-92 against display bounds 11.6-20.8 (both registered
   proxies agree on every violation count). The j = 12 zero of the
   first-probe run is the anomaly, not the pattern.
3. **No onset of the hypothesized count shapes in the enumerable
   range**: the LOW count times j^4/2^j rises monotonically
   (78 to 1326 over j = 10-30); the HIGH-class chain-weighted sum
   times j^3/2^j rises from j = 20 (163 to 404 through j = 30).
   The clause-(ii)/(iii) hypotheses are eventual and remain
   uncontradicted; the honest sentence is "rising throughout the
   enumerated range, no onset of the hypothesized decay visible".

## Instruments and re-runs

- `verdict_<j>.json` (j = 18, 20, 22, 24): the registered census
  instrument (`../probe.py` as it stood on 2026-07-31, then at path
  `math/g2_divergence/L565_ks_mass_closing_composite/routes/st_free_charge_financing/evidence/probe.py`;
  the probe has since gained the output-only LOW/HIGH
  columns `low_chain_count`, `high_chain_count`,
  `high_chain_weighted_sum`, with the window enumeration, classification,
  and verdict logic unchanged) run at
  `--levels <j>`; every level returns
  `DISPLAY-FAILS-AT-j`. The baseline `--levels 10 12 14` run reproduced
  every recorded number of the first-probe evidence
  (`rs_10_12_14.json` holds the independent baseline agreement).
- `rs_census.py`: a second implementation of FORMULATION.md's
  registered convention, written from that text rather than from the
  probe (streaming, no row storage; tracks the per-level global
  interior minimum and the unfiltered-class aggregates). It is not
  independent of the probe: both walk each odd exit forward with the
  same Syracuse step, valuation, gap and chain predicates, so their
  agreement does not guard against a bug in that shared core; the
  verification's reverse-enumeration sample is the disjoint check.
  Exact agreement with the probe on every shared
  statistic at every co-run level, both proxies; carried alone to
  j = 26, 28, 30 (`rs_<j>.json`). Re-run: `python3 rs_census.py
  --levels <j> --output-json out.json`; each level runs to completion,
  and an optional `--stop-file PATH` ends the run at the next polled
  exit with status `incomplete` and exit code 2.
- `rs_class_aggregates.py`: per-level LOW/HIGH aggregates under the
  claim page's three-way split (slope_A proxy);
  `class_aggregates_to24.json` and `class_aggregates_26_30.json` are
  its completed outputs. Re-run:
  `mkdir -p census && python3 rs_class_aggregates.py 10 12 14 16 18 20 22 24`
  (the script writes `census/class_aggregates.json` beneath the
  working directory and does not create that directory itself, so the
  `mkdir` is required for a clean-tree run to exit 0).

The j = 30 census walked all 2^29 odd exits of B_30 (72.8M returned
windows) exhaustively. Nothing in this package is an asymptotic claim;
the consuming statements live on the route page's graved-leg section
and the claim page's clause-(2) adjudication.
