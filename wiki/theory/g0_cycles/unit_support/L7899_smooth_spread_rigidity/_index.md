---
name: theory/g0_cycles/unit_support/L7899_smooth_spread_rigidity
desc: |
  Removing the common factors supported on the multiplier and two yields an all-alphabet rigidity criterion and a unit-offset half-window exclusion.
tags: []
sources: []
id: L7899
statement: |
  In the setting of L7897, suppose the block numerators are not all equal.
  Put C_0=min C_u, R=max C_u-C_0, g=gcd_u(C_u-C_0), H=R/g, and
  c_u=(C_u-C_0)/g. On every ordinary periodic concatenation the normalized
  boundary t=(Dn-qC_0)/(qg) lies in [0,H] and satisfies
  X t_next=Y t+(X-Y)c_u. All such t on one periodic boundary orbit have
  the same reduced denominator r, with gcd(r,XY)=1 and r dividing |qg|.
  Let g_s and q_s be the largest divisors of g and |q| supported on primes
  dividing XY. If (|q|/q_s)R/g_s<max(X,Y), every periodic concatenation
  repeats one block throughout. In particular, at a unit offset, if all
  blocks have the form P U S with fixed prefix P and suffix S and a variable
  window of common length l and exponent sum e satisfying 2l<=L and
  2e<=E, then every ordinary periodic concatenation repeats one block.
  An individually integral block is not excluded.
status: proved
tier: 0
depends_on: [L7897]
created: 2026-10-28T00:00:00Z
updated: 2026-12-04T04:00:22Z
---

# theory/g0_cycles/unit_support/L7899_smooth_spread_rigidity

[[theory/g0_cycles/unit_support/_index|..]]

[[theory/g0_cycles/unit_support/L7899_smooth_spread_rigidity/_proof|_proof]]: A periodic valuation argument fixes the normalized denominator and converts a bounded spread into exact equality.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) is complete
at the stated scope. Failure of its sufficient inequality does not imply
the existence of an ordinary cycle.

**Dependency roles.**
[[theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/_index|L7897 supplies the interval and the variable-window numerator bound]].

**How to verify.** Read the proof and run, from the repository root:

    uv run --no-sync python wiki/theory/g0_cycles/unit_support/L7897_equal_budget_block_graph/evidence/main.py

The shared entry point checks the common denominators, both unit signs,
multiplier-five controls, exact offset counterexamples and a global
family outside this exclusion.

## Roadmap

The proposition is complete at author standing. The
[[research/g0_cycles/outside_cycle_mechanisms/unit_support_completion/block_normalization|global normalization gap]]
remains outside the local-window theorem; no source-forced cycle or
prime-rank excess follows from it.
[[research/g0_cycles/uniform_gcd_cycle_exclusion/block_norms_and_family_census|A report uses the criterion at a unit offset to show where a norm bound for block words stops, and gives the same rigidity for blocks that need not begin with an odd step]];
that argument is not derived there and has no tier.
