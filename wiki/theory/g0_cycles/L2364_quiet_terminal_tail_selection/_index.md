---
name: theory/g0_cycles/L2364_quiet_terminal_tail_selection
desc: "High-step order preservation and sign-flipping reversals do not force a seed-generated terminal mean tail."
tags: []
sources: []
id: L2364
statement: |
  For every primitive positive ordinary constant-height 3x+f source
  with H>=21, positive odd f and repeated primitive normalized sum root,
  suppose every step with alpha>H preserves the absolute order of every
  pair of equal-sum rows and every individual reversal flips its W sign.
  Then some differing-flag group has a seed-generated negative normal
  mean tail to its terminal letter, with a crossing 0<3V<f*(2^H-1)
  strictly before that letter and after the last common reversal.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:05:28Z
---

# theory/g0_cycles/L2364_quiet_terminal_tail_selection

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2364_quiet_terminal_tail_selection/_refutation|_refutation]]: Complete changed-forcing sources at heights 21 and 37 refute the two sign-only selection repairs.

***

**Significance.** The H21,k7 template has no such tail. It retains all ordinary phases and rank504 with explicit changed forcing, but its mean denominator fails forcing-one height divisibility and its sum guard is1.

**Dependency roles.** The argument is derived directly from the stated arithmetic or the reconstructed complete counterexample.

**Standing.** Author-recorded, tier 0. No independent verification and no solution of E_min is asserted.

**How to verify.** Run
`uv run --no-sync python -O wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/main.py`.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/_index|The evidence contract distinguishes exact source checks, finite certificates and the written uniform arguments]].

## Roadmap

[[research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return/valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/_index|The complete-source argument retains the remaining arbitrary-prefix and full-conductor gaps]].
Primitive-sum actual-difference-conditioned cancellation remains separate.
