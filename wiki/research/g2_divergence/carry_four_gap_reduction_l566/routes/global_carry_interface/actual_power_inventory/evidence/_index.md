---
name: research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory/evidence
desc: |
  Exact finite tests of the padded-run word, all-factor slope fence,
  and positive integer completions with certified global pd times.
  No fixed-orbit recurrence or DEEP forcing check is asserted.
tags: []
sources: []
created: 2026-10-20T23:51:08Z
updated: 2026-10-20T23:51:08Z
---

# research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory/evidence

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory/_index|..]]

[[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory/evidence/main.py|main.py]]: ...

***

From the repository root run
`uv run --no-sync python wiki/research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/actual_power_inventory/evidence/main.py`.
The default and `--quick` domains agree. The driver uses exact integers,
stdlib and `tools.Checker`, writes no files, and should finish in seconds.
It also runs under `python -O` without losing checks.

For each `1<=N<=16`, it checks the complete prefix `B_1...B_N`,
every factor's odd-count bound, all 136 named shallow checkpoints across
the domain, and the exceptional run lengths. It constructs the positive
integer completion by an exact congruence and checks every actual branch,
the whole prefix's depth profile, the endpoint identity and the strict
inequality used by L829's proof to control every later pd score.

The tail inequality has a universal proof; no finite lookahead is called
an infinite-tail verification. The completed seeds are distinct. The
controls check that short factors can violate the proposed slope fence
and that changing a seed by one destroys its first actual branch.

The finite evidence does not classify the 2-adic realizer of the infinite
word or prove any member divergent. It does not supply cofinal H2 or DEEP
on one fixed integer, any repeated mechanical event, or a physical-window
floor. L883's separate driver checks the bounded-return restriction and
the primitive-power boundary.
