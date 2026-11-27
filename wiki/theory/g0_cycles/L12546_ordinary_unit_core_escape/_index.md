---
name: theory/g0_cycles/L12546_ordinary_unit_core_escape
desc: "A positive ordinary orbit cannot remain in the normalized unit-core fibre outside the base."
tags: []
sources: []
id: L12546
statement: |
  Let S(x)=(3x+1)/2^v2(3x+1) on positive odd integers, and let
  W={1+2^h*3^s : h>=1,s>=0}. Starting at any x in W, its actual orbit
  reaches 1 or leaves W after at most two boundary steps, where a boundary
  step has v2(x-1) in {1,2}; intervening steps with v2(x-1)>=3 are finite
  and have exact exponent two. Consequently no nontrivial positive
  ordinary cycle lies wholly in W. Every such cycle would contain a phase
  whose odd part after removing all factors two and three from x-1 is at
  least five. No monotonicity of that part is asserted.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T17:32:49Z
updated: 2026-10-29T17:32:49Z
---

# theory/g0_cycles/L12546_ordinary_unit_core_escape

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L12546_ordinary_unit_core_escape/_proof|_proof]]: Proof and exact scope of L12546.

***

**Standing.** Author-recorded proof, tier 0; no independent examination or standing promotion is claimed.

The [_proof.md](_proof.md) contains the argument and exact scope. The [[research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/_index|source-normalization argument]] places it in the complete ordinary-cycle sketch.

**How to verify.** Read the proof and run the full exact replay:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/ordinary_cycle_surgery/source_profiles/integer_returns/joint_selection/source_normalization/evidence/main.py
```

## Roadmap

The stated uniform construction is proved at author standing. It does not exclude arbitrary nontrivial ordinary cycles; the remaining source-conditioned selector is open.
