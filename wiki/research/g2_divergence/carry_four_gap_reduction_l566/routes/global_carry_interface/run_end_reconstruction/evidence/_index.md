---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction/evidence
desc: |
  Exact finite checks of the paired carries, run compression, rational
  marker controls, endpoint denominator growth and odd-denominator
  reconstruction spikes, including globally checked pd convergent controls.
tags: []
sources: []
created: 2026-10-21T07:33:41Z
updated: 2026-10-21T07:33:41Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/run_end_reconstruction/evidence/main.py`.
The full and quick modes run the same small deterministic controls,
using exact integers and fractions, the standard library and `tools`.
Expected runtime is a few seconds. Nothing is written.

The driver compares literal positive iteration with both carry recurrences,
their defect and reduced denominators; checks run compression; evaluates
specified convergent marked origins and a denominator tower; tests the
`11010` maximal-power controls; enumerates small odd-denominator minima;
and verifies the positive `(1110)^r` endpoint-splice family.
The eight starts `12*8^k-5`, `1<=k<=8`, are followed to `1`, with
the pd inequality at time zero checked along the whole finite path.
The `1,2` tail finishes that check. The height minima are enumerated
only for `k<=5`; the arithmetic lower bound is checked for all eight.

All witnesses are constructed explicitly in `main.py`. These are finite
controls, not positive divergent orbits, and they establish no rationality
preservation, cofinal forcing, or general odd-denominator height bound.
The noncomputational arguments are on the owning page. Author checks
confer no independent verification tier.
