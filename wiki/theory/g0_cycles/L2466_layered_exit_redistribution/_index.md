---
name: theory/g0_cycles/L2466_layered_exit_redistribution
desc: "A complete exit-redistribution language, its full-conductor guard, and exact failures and repairs of bounded selectors."
tags: []
sources: []
id: L2466
statement: |
  Let a positive 3x+1 exponent cycle have K rows, total A, E exits,
  blocks 1^k_j b_j with b_j>=2, conductor Delta=2^A-3^K,
  numerator N, and g=gcd(N,Delta). Put W_j equal to the sum of
  the numerator terms in block j. Normalized nonnegative integer
  block labels s_j with b_j+s_(j+1)-s_j>=1 give exactly all positive
  redistributions of A-K+E divisions among the old exit positions.
  The target numerator is 2^(-s_0) sum_j W_j 2^s_j; g divides it
  exactly when g divides the weighted sum. Label height H bounds
  every aligned positive target/source ratio between 2^(-H) and 2^H.
  For a primitive ordinary source, any nonconstant admitted binary
  source redistribution strictly reduces primitive exits. A proper
  admitted bit labeling for a general source gives a complementary
  target improving (primitive exits, minimum). Universal admission
  is not asserted. The specified primitive rational K25 and K29
  sources admit only identity under the full-donor and bit selectors,
  but admit respectively 60 and 293 normalized height-two profiles.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T06:36:52Z
---

# theory/g0_cycles/L2466_layered_exit_redistribution

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2466_layered_exit_redistribution/_proof|_proof]]: Complete cumulative-label construction, primitive rank comparison, and counterexample-and-repair certificates.

[[theory/g0_cycles/L2466_layered_exit_redistribution/evidence/_index|evidence/]]: Complete donor and bit selectors for the specified words, complete height-two joins, the compact repair, and every native exit redistribution.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) gives
the complete constructor, its exact admission and rank hypotheses, and
the finite counterexamples. The [evidence](evidence/_index.md) rebuilds
every declared finite domain and all native controls. No ordinary
countercycle, independent verification, or proof of L526 is claimed.

**Dependency roles.** The algebra and finite checks are derived here.
[[theory/g0_cycles/L2465_coordinated_exponent_surgery/_index|Coordinated
interval transfers]] are related context: cumulative labels combine
overlapping transfers and expose their complete operation language.
The [[research/g0_cycles/integral_return_folding/layered_selection|whole-source
sketch]] keeps the unproved ordinary admission theorem separate from
coverage of the operation itself.

## Roadmap

The stated conditional construction and finite facts are complete at
author standing. The linked sketch retains ordinary-source selection
and the nonbinary rank comparison as separate open obligations.
