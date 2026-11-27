---
name: theory/g0_cycles/L2669_balanced_zero_binomial
desc: "Balanced virtual-zero windows supply fully admitted nonrotation binomials and exclude tails two through four for a least ordinary source."
tags: []
sources: []
id: L2669
statement: |
  In the setting and notation of L2668, suppose n>=1 and every
  cyclic n-position window contains r or r+1 members of Z, with no two
  members separated by n modulo K. Put j=2n-2r-1 and
  F=(Y^n+2^j)/3. Then FU consists of positive powers of two and has
  positive literal exponents. If 5 does not divide D, or if n+2r=1
  modulo 4, its target is a positive odd integer cycle. If n is not
  0,1,-1 modulo K, its maximum strictly decreases and original rank
  decreases. In particular, for tails t in {2,3,4}, n=7,r=1 works and
  the full multiplier from the original source is
  Gamma=(Y^7+2048)/(64Y^2(Y+2)), with block replacements
  1122->1221, 11222->21212, 112222->221122. The only positive primitive
  case in this shape where shift seven is adjacent is the single
  tail-four K=6 case, whose target is a rotation and whose ordinary
  starting value would be 221/59. Consequently a least nontrivial
  positive ordinary integer cycle cannot have only these tail types.
status: proved
tier: 0
depends_on: ["L2668"]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T10:29:46Z
---

# theory/g0_cycles/L2669_balanced_zero_binomial

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2669_balanced_zero_binomial/_proof|_proof]]: Balanced virtual-zero windows supply fully admitted nonrotation binomials and exclude tails two through four for a least ordinary source.

***

**Standing.** Author-recorded proof, tier 0. No independent
verification or Lean warrant is claimed. The argument is in
[_proof.md](_proof.md).

No inverse of the source forcing and no division by the period is used. Changed-forcing sources and the K=6 rotation exception are part of the stated scope.

**Dependency roles.** [[theory/g0_cycles/L2668_virtual_filter_descent/_index|L2668 supplies the virtual source, full-D admission and strict positive-filter rank law]].

The [[research/g0_cycles/trace_integrality/segment_filters/_index|source-conditioned filter sketch]] states the remaining
ordinary-source supplier and distinguishes changed-forcing controls from
ordinary integer cycles. The [[research/g0_cycles/trace_integrality/segment_filters/evidence/_index|evidence contract]]
states the exact finite domains. From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/segment_filters/evidence/main.py
```

## Roadmap

The stated result is complete at author standing. The general ordinary
supplier and source-shape coverage remain open in the linked research.
