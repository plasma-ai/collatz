---
name: collatz_cycles
desc: |
  Cycle arithmetic: rational parity words, descent and block restrictions,
  Diophantine bounds, and published finite verification inputs.
tags: []
sources: []
created: 2026-07-25T02:24:57Z
updated: 2026-10-05T06:03:24Z
---

# collatz_cycles

***

Begin with [[lagarias_1990_rational_cycles/_index|rational cycles]]:
a periodic parity word constructs a rational point, and integrality requires
extra divisibility; [[bohm_sontacchi_1978_cycles_given_length/proposition_5|Böhm–Sontacchi]] state the same
criterion for integer cycles of a given length. Compare [[brox_2000_cycles_few_descents/_index|few
descents]], [[simons_2005_no_two_cycles/_index|two-block exclusion]],
[[simons_de_weger_2010_mcycles_bounds/_index|general block bounds]], and
Hercher below. Block count, odd period, and shortcut period are separate
parameters. [[rozier_2023_abc/_index|Rozier's abc-conditional bound]]
concerns a restricted finite parity family and can motivate height estimates;
it does not assert that abc proves Collatz. A productive comparison asks which
arithmetic restriction remains effective as word complexity grows.

[[barina_2025_improved_verification_limit/_index|The 2025 verification
paper]] supplies a newer published finite baseline than the 2020 source below;
any use in cycle exclusion still needs the explicit bridge from interval
coverage to a cycle bound.

## Source catalog

Sources in this subject are cataloged individually:

- [[hercher_2023_no_mcycles_91/_index|hercher_2023_no_mcycles_91]]
- [[bohm_sontacchi_1978_cycles_given_length/_index|bohm_sontacchi_1978_cycles_given_length]]
- [[knight_2026_high_cycles/_index|knight_2026_high_cycles]]
- [[halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds/_index|halbeisen_hungerbuhler_1997_optimal_rational_cycle_bounds]]
- [[barina_2020_convergence_verification/_index|barina_2020_convergence_verification]]
