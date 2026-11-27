---
name: theory/g0_cycles/L13144_native_repeated_minima
desc: "Exact native minima at counts (17,27) coexist with thirty-nine smaller returns at two through four laps."
tags: []
sources: []
id: L13144
statement: |
  Among positive odd integer cycles for 3x+14303 represented
  by length 17 and total exponent 27, the least minimum is
  385057, attained by (1^10,2,1,1,3,2,3,5). For forcing 355
  at the same counts, the least minimum is 11293, attained
  by (1^6,2,2,2,1^5,2,2,6). For forcing 14303 and minima
  strictly below 385057, the numbers of primitive cycles
  at counts (34,54), (51,81) and (68,108), up to rotation,
  are respectively 23,13,3, with least minima 186401,
  209185,145441. The retained thirty-nine targets have
  nonnegative normalized integer carries from the corresponding
  repeated seventeen-letter source; they pay the entire new
  determinant 2^(27n)-3^(17n), n=2,3,4. No assertion covers
  larger periods or unit forcing.
status: proved
tier: 0
depends_on: ["L13141"]
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:12:20Z
---

# theory/g0_cycles/L13144_native_repeated_minima

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13144_native_repeated_minima/_proof|_proof]]: Exact native minima at counts (17,27) coexist with thirty-nine smaller returns at two through four laps. Complete argument and exact finite domain.

***

**Standing.** Complete author argument with exact finite evidence, tier 0.
No independent examination or proof of L526 is claimed.

The [proof](_proof.md) establishes the stated scope. The
[[research/g0_cycles/source_context_carries/profile_selection/_index|profile-selection sketch]] gives its role in
ordinary minimum descent; the
[[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|portable evidence]] gives the complete
declared input domains and command.

## Roadmap

The native one-lap minima and finite repeated-return census are
complete. A useful return on a hypothetical globally least-minimum
ordinary source remains unproved; none of these cycles has forcing one.
