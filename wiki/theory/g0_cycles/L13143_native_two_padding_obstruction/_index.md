---
name: theory/g0_cycles/L13143_native_two_padding_obstruction
desc: "No nonempty all-two insertion at arbitrary positions and lengths is integral on two forcing-14303 sources."
tags: []
sources: []
id: L13143
statement: |
  Let c=14303 and let W be either (1^8,2,2,1^5,3,7) or
  (1^10,2,1,1,3,2,3,5), with its least positive native integer
  cycle for 3x+c. Their respective minima are 386593 and 385057.
  Insert an arbitrary run of r_i>=0 exponent-two letters after
  each original row, with sum r_i>0. No resulting word has a
  positive integer cycle at forcing c, for any choice of the r_i.
  Separately, inserting a single arbitrary word of the same
  counts (17,27) at any source phase cannot give an integer
  target whose value at that splice phase is strictly smaller
  than the source value. This second statement is restricted
  to strict affine contraction at the splice.
status: proved
tier: 0
depends_on: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:12:20Z
---

# theory/g0_cycles/L13143_native_two_padding_obstruction

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13143_native_two_padding_obstruction/_proof|_proof]]: No nonempty all-two insertion at arbitrary positions and lengths is integral on two forcing-14303 sources. Complete argument and exact finite domain.

***

**Standing.** Complete author argument with exact finite evidence, tier 0.
No independent examination or proof of L526 is claimed.

The [proof](_proof.md) establishes the stated scope. The
[[research/g0_cycles/source_context_carries/profile_selection/_index|profile-selection sketch]] gives its role in
ordinary minimum descent; the
[[research/g0_cycles/source_context_carries/profile_selection/evidence/_index|portable evidence]] gives the complete
declared input domains and command.

## Roadmap

The two stated insertion obstructions are complete. General
repeated-source height profiles, including expanding splices,
remain outside them.
