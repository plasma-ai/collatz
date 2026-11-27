---
name: theory/g0_cycles/L2591_ordinary_prefix_rational_shadows
desc: 'L2591: every finite positive ordinary prefix above one is approached by primitive closed rational unit sources retaining its local affine zero roots.'
tags: []
sources: []
id: L2591
statement: >-
  Let a finite positive odd 3x+1 prefix have all vertices greater
  than one, initial value a, final value b, exponent word w, and
  affine endpoint b=u*a+beta. There exist sequences of positive
  integers t and M tending to infinity such that the word formed
  by w followed by t exponents 1 and one exponent M has contracting
  full gain, is primitive, and defines a positive rational unit
  cycle whose every value exceeds one. Its initial value x is
  different from a and tends to a. Every fixed nonzero-slope affine
  relation supported in the retained prefix that vanishes at a
  therefore has nonzero values tending to zero on these cycles,
  with the same affine zero root a. Both incident exponent windows
  contained in the prefix remain unchanged. No coprimality of the
  total length and exponent sum is asserted for this sequence.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T14:56:00Z
updated: 2026-10-27T15:08:19Z
---

# theory/g0_cycles/L2591_ordinary_prefix_rational_shadows

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2591_ordinary_prefix_rational_shadows/_proof|_proof]]: An expanding exponent-one tail and one long division close arbitrarily near a genuine ordinary prefix without preserving its integer closure.

***

The [proof](_proof.md) uses an explicit closing formula and an elementary
irrational-rotation approximation. It explains why genuine ordinary
local zero relations can persist inside closed rational comparison
objects. It does not construct a nontrivial ordinary integer cycle.

**Verification record.** Complete author-recorded proof, tier 0; no
independent review or formalization. The explicit coprime example in
[[theory/g0_cycles/L2592_integral_root_antichain_example/_index|L2592 tests
the construction with a large common-root class]]. Its finite check runs
from the repository root with
`uv run --no-sync python wiki/research/g0_cycles/shared_integer_values/weighted_thresholds/evidence/main.py`.
That computation does not replace the approximation proof or assert
coprimality throughout the infinite family.

## Roadmap

The shadow construction is proved. Its role in the
[[research/g0_cycles/shared_integer_values/weighted_thresholds/root_continuation|global
root problem]] is to delimit what local compatibility alone can supply.
