---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/count_returns
desc: |
  Exact closed-count excursions, carry valuations and actual forward
  retiming. Positive completions certify whole-future pd while keeping
  the missing parity or lift estimate. All retained signed and maximal
  controls, and L886's physical halo, remain in scope.
tags: []
sources: []
created: 2026-10-21T12:46:06Z
updated: 2026-10-21T12:46:06Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/count_returns

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/count_returns/main.py|main.py]]: ...

***

This is author evidence for the
[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/count_return_transport|closed-count
transport and forward-retiming tests]]. From the repository root run
`uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/nonlocal_deep_supply/evidence/count_returns/main.py`.
The owning evidence entry point runs the same probe. It uses exact
stdlib integer and rational arithmetic and the repository Checker;
all obligations remain active under Python -O. Default and --quick
have identical scope, normally taking seconds to tens of seconds.
The program writes no files.

The retained input `assets/cases.json` gives the six critical count
cells, four forward mechanical cells, four padding offsets, the two
selected physical lags, the explicit forward-repair seed and the exact
selected interval pins. Its finite choices were obtained by the stated
selector and are checked again from actual iteration. The sibling
`../assets/control_cases.json` supplies the existing ten maximal and
six signed controls. No private file or saved success output is an input.

The checked scope is:

- All 21844 ordered pairs of binary words of the same length from one
  through seven. Independently composed normalized carries must have
  the valuation of their first differing bit, and zero difference only
  for identical words. This includes both equal and unequal weights.
- The six (P,K) cells (5,3),(19,11),(65,41),(84,52),(485,306),
  (1054,664), with padding offsets 0,1,7,31: 24 literal positive
  completions. The selected excursion must be the first downward
  critical crossing and first return after the depth-one pd point;
  its complete interval has the prescribed count profile, independent
  carries and nonzero defect. Every gap is checked for magnitude and
  sign, and every first parity disagreement is checked against actual
  bits. No starting point in these excursions has a physical P-match.
- The four (P,Q) cells (19,12),(84,53),(485,306),(1054,665), with
  the same four padding offsets: 16 literal forward repairs from
  offsets three and two. The code checks the original odd endpoints,
  winding one, equal added odd counts, original matching length two,
  new matching length P, maximal square, odd signed lift and exact
  folded-gap formula. Exact integer powers verify the logarithmic
  error bounds; rational folded ratios are within 1/50 of one.
- Every completion has a whole-future pd certificate at time zero:
  the code checks all prescribed branches and finite scores, the
  padded endpoint in [1,3^O], and the universal bound
  (endpoint+1)^3<2^(2*padding). The proof uses the same decay factor
  27/32 as L829 to cover every subsequent actual point. No assumption
  that the completion converges is needed.
- The additional seed 501515438749, with its exact values at times
  3,20,22 and lift -4894, checks an actual bounded forward repair
  independently of the padded-family construction.
- All 17 small positive 11010 events, ten maximal lift-one events,
  six unbounded-lift samples and six signed (19,12) parent controls.
  At physical lags 5 and 19, selection starts after the old event.
  Every selected excursion retains both independently composed carries
  and the complete transport identity. The ten maximal controls and
  all six signed controls have exact selected-time, weight, matching
  length and value-scale pins. Full traces to the known 1,2 cycle
  include enough cycle letters to cover every crossing window. A null
  pin says no closed excursion exists for that fixed lag on that
  control's remaining future; it is not a statement about other lags.
- The L886 instance A=1054,K=665,r=3,H=131 retains its exact height
  inequality, literal old word and old lift greater than one. Both
  selected intervals start strictly beyond its right halo endpoint
  3424: the lag-five interval starts at 3428 and the lag-nineteen
  interval at 3437. The finite trace extends 2000 steps beyond that
  endpoint. Failure to find the pinned selections fails the check;
  an exhausted trace is never interpreted as an infinite absence.

These controls are not independent orbit samples. They test the specified
formulas and proposed finite-profile implications. The infinite assertions
about the completion families and the conditional cofinal selector rest
on the written derivations. No finite run proves Div, global NT,
cofinal event supply, a common lift bound, the source estimates behind
L887 or L926, or any DEEP exclusion.
