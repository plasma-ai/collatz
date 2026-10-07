---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/gap_cost_dlog_law
desc: |
  The elementary gap-cost dlog law, probed exact: ord(3 mod 2^k) =
  2^(k−2); a gap g ≥ 3 forces m ≡ 1,3 (mod 8) and pins d in ONE
  class mod 2^(g−2); on 2-tame source anchors with 2^g > m the
  mantissa is exactly the least representative of 3^(−d) mod 2^g —
  deep tame gaps ARE small-representative events at 2-power
  conductors. Fence: the fitted polylog zero-run coefficient 2 is
  FALSE beyond 64 bits; Bugeaud-Laurent gives a certified
  per-prefix cap but retains log(m) -- no offset-uniform polylog
  law.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T22:15:27Z
updated: 2026-10-07T20:52:21Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/gap_cost_dlog_law

[[research/g2_divergence/coset_minimum_reduction_l568/leads/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/gap_cost_dlog_law/evidence/_index|evidence/]]: Integer-exact order checks k ≤ 64, congruence forcing on 18,435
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

This is the mirror of the coset-minimum reduction's least representatives
of `<2>`-cosets at S-unit conductors `|2^A − 3^K|` — the same "small
representative at a prescribed conductor" species, read on the 2-adic
side, complementary to
[[research/g2_divergence/coset_minimum_reduction_l568/leads/dlog_avoidance_count/_index|dlog_avoidance_count]]'s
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
library's two-log and n-log rows), which the census probe deliberately did
not import; the two-log fit below imports one and finds it offset-linear.

**The published two-log fit (executed; Tier-0 statement work).**  For an
internal zero run in bits `j,...,j+r-1`, bracketed by one bits, let `m` be
the low-`j`-bit prefix.  Then exactly

    2^(j-1) <= m < 2^j,       v_2(3^d m - 1) = j+r.

For `m` not a power of 3 (so `3` and `1/m` are multiplicatively
independent),
[[../library/bugeaud_laurent_1996_padic_distance_powers/theorem_3|Bugeaud-Laurent (1996) Theorem 3]]
at `(p,D,f,g)=(2,1,1,1)` and
`(alpha_1,alpha_2,b_1,b_2,A_1,A_2)=(3,1/m,d,1,3,m)` gives

    j+r <= 48/(log 2)^4 *
      max(log(d/log m + 1/log 3) + log log 2 + 0.4,
          10 log 2, 10)^2 *
      log 3 * log m.

Power-of-3 prefixes are handled exactly by LTE.  The evidence leg uses
rational log intervals only and reproduces both prior censuses.  At the
64-bit maximum `(d,j,r,m)=(308414,9,26,265)`, the theorem caps total
valuation at 152935 and the run at 152926.  At the deep `d=5` witness the
caps are 1157122 and 1157048.  Thus the published theorem is valid but does
NOT deliver the desired offset-uniform polylog law: the bracketing bit forces
`log m` to scale with `j`, so the fitted cap remains offset-linear in shape.
The missing bridge is a new theorem controlling or eliminating the moving
prefix height, not merely another invocation of a two-log bound.

**What would sharpen it.** A PREFIX-HEIGHT theorem at this exact
Collatz-selected residue, or a census of the rigidity clause on
divergence-conditioned schedules, where the pinned `d`-class meets the
financing demands the break-ledger prices.
