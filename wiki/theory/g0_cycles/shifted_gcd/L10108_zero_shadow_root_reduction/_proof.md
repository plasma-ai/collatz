---
name: theory/g0_cycles/shifted_gcd/L10108_zero_shadow_root_reduction/_proof
title: "Complete first-repeat covers and their coalescing targets"
desc: "Independent physical-row replay reduces the two roots to held states and three residual signatures."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Complete first-repeat covers and their coalescing targets

***

The exact asset `consumer_first_repeats.json` in the closing-depth evidence
specifies dyadic input cylinders u=r+2^b*k. The two physical numerator
forms at S(6,a) are

    14*2^b*k+14r-5,
    14*8^6*2^b*k+14*(8^6*r-a)-5.

The checker advances these affine forms through every retained exponent,
testing divisibility and an odd resulting constant after each row. Thus
the valuation is exact throughout that entire cylinder. A rejected leaf
has a forced forbidden exponent. Other leaves have an actual repeated
signature, with both equal-clock prefixes and the intervening affine map
verified. Pairwise disjointness and total mass one make each finite
partition exhaustive for ordinary input u.

At a=67210 there are 78 leaves and eight first repeats. Three repeats
have signature (4,1575), two (1,0), and three (3,295). All three signatures
belong to the base set C in L2766. Any pair of infinite positive ordinary
allowed paths must avoid a rejecting leaf, so it reaches one of these
states. L2766 then forces the paths to coincide at equal clock. That
theorem's general sibling-lifting clause applies to this new base
signature, giving every h in the statement. Distinct phases of a
primitive cycle cannot coalesce at equal clock because the map permutes
its cycle, proving the cycle exclusion.

At a=66280 there are 297 leaves and 26 first repeats. Six repeats have
signature (4,1575), three (3,295), and eleven (1,0); L2766 absorbs them.
The remaining six cylinders have signatures (3,215), (2,40), (2,60),
twice each. All other leaves reject. This proves the second reduction.

No conclusion about the future of those six cylinders follows merely
from their return slopes being less than one. They need their complete
exits and re-entries or a further whole-path consumer. In particular the
base reduction does not classify mixed components throughout the cell.
