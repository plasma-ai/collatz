---
name: theory/models_computation/L7964_critical_return_exclusions
desc: |
  L7964: Exact finite exclusion of critical integer gap returns below 14936 and primitive square periods below 190537.
tags: []
sources: []
id: L7964
statement: |
  Let G_A(d)=2d/3 for integer d divisible by 3, and
  G_B(d)=floor((4d+1)/3). A critical word codes rotation by
  alpha=log2(3)-1, with A on [0,1-alpha) and B on [1-alpha,1),
  including both limiting boundary codings. No critical word of length
  1<=p<14936 fixes an integer d>=4 under its native composition.
  If v is primitive, vv is critical and |v|<190537, G_v has no
  ordinary-integer periodic point d>=4, of any finite period.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T21:14:19Z
updated: 2026-10-27T21:14:19Z
---

# theory/models_computation/L7964_critical_return_exclusions

[[theory/models_computation/_index|..]]

[[theory/models_computation/L7964_critical_return_exclusions/_proof|_proof]]: Return ceilings, complete native residue lifting and a rigorous finite list of primitive square periods.

***

**Standing.** Author-recorded finite theorem, tier 0. The complete
arithmetic certificate and its mathematical coverage argument are retained;
no independent review or formal verification is claimed.

The maps retain every divisibility guard. A periodic point here means
iteration of the same partial integer composition, with every step defined.
It is not a statement about periodic points of its rational or 3-adic
extension. The infinite critical driver itself is not periodic.

**How to verify.** Read the [proof](_proof.md) and run
`uv run --no-sync python wiki/research/record_depth_duality/evidence/main.py`
from the repository root. The complete residue-lifting checks use integer
and rational arithmetic. No large scan or cached discovery output is needed.

## Roadmap

The stated finite ranges are closed at author standing. The all-period
[[theory/models_computation/L7967_critical_square_gap_cycles/_index|square-return exclusion]]
is open. The [[research/record_depth_duality/return_spacing|return-spacing analysis]]
explains why these finite exclusions do not give a uniform visit bound.
