---
name: g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law
desc: |
  The elementary gap-cost dlog law, probed exact: ord(3 mod 2^k) =
  2^(k−2); a gap g ≥ 3 forces m ≡ 1,3 (mod 8) and pins d in ONE
  class mod 2^(g−2); on 2-tame source anchors with 2^g > m the
  mantissa is exactly the least representative of 3^(−d) mod 2^g —
  deep tame gaps ARE small-representative events at 2-power
  conductors. Fence: the fitted polylog zero-run coefficient 2 is
  FALSE beyond 64 bits (exact witness at d = 5); no polylog claim
  without a theorem-level p-adic source.
tags: []
sources: []
status: open
created: 2026-07-29T22:15:27Z
updated: 2026-07-29T22:15:27Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law

[[g2_divergence/L568_coset_minimum_reduction/leads/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/_index|evidence/]]: Integer-exact order checks k ≤ 64, congruence forcing on 18,435
gap-≥-3 anchor hops, 14,323/14,323 tame deep-gap events as
small-representative events, the million-depth zero-run scans at 64
and 256 bits, and the exact coefficient-2 falsification witness.

***

**Status: open.**

**The law.** Three exact clauses, all order arithmetic:

- `ord(3 mod 2^k) = 2^(k−2)` for `k ≥ 3` (with the half-order controls
  firing on explicit witnesses);
- at an anchor hop with gap `g ≥ 3`, the hop congruence forces
  `m ≡ 1, 3 (mod 8)` and pins the depth `d` in ONE residue class
  mod `2^(g−2)` — a deep gap is a rigidity event, not a free choice;
- on 2-tame source anchors with `2^g > m`, the mantissa is exactly
  `rep_{2^g}(3^(−d))`, the least positive representative: deep tame gaps
  ARE small-representative events at 2-power conductors.

This is the mirror of the coset-minimum reduction's 3-power conductors —
the same "small representative at a prescribed conductor" species, read
on the 2-adic side, complementary to
[[g2_divergence/L568_coset_minimum_reduction/leads/dlog_avoidance_count/_index|dlog_avoidance_count]]'s
relocation of the minimum to dlog position. The sign datum enters at the
`−1` of `2^g − 1` in the hop congruence; the ghost carries no mantissa
stream at all.

**The fence (what died).** The preregistered diagnostic "internal
zero-runs of `3^(−d)` are ≤ `2·ceil(log2(d+1))`" survives a 64-bit
horizon on all `d ≤ 10^6` but is FALSE at 256 bits: for `d = 5`, bits
74–80 of `3^(−5)` vanish with bits 73 and 81 set — run `7 > 6` —
equivalently the 74-bit integer `m = 9950006745799417075771` satisfies
`3^5·m ≡ 1 (mod 2^81)`. Six failures of the coefficient appear in range
once the horizon is honest. No polylogarithmic zero-run or
event-frequency law may be cited from this substrate; such a claim needs
a theorem-level specialization of p-adic linear-forms bounds (the
library's two-log and n-log rows), which this probe deliberately did not
import.

**What would sharpen it.** The hypothesis-fit of those p-adic rows at
this exact site (zero-runs of `3^(−d)` = near-vanishing of a two-term
linear form), done as statement work with constants; or a census of the
rigidity clause on divergence-conditioned schedules, where the pinned
`d`-class meets the financing demands the break-ledger prices.
