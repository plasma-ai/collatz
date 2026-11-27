---
name: theory/g0_cycles/L2934_paired_count_transfer_component
desc: "An eight-state paired-word descent with changing counts and a surviving seven-residual word."
tags: []
sources: []
id: L2934
statement: |
  Let the primitive exponent word of a positive ordinary odd 3x+1
  cycle be a cyclic concatenation of R_s=(1^s,2,2), s in {0,1,2},
  with a nonzero label.
  At each boundary put w=(x-1)/18. Let G14 have the eight states
  and all literal edges specified in the proof, with state value
  Z_(h,j,b)(w)=14*2^h*3^j*w+b. If one source lap labels a closed
  G14 path with an output exponent at least three, its output is
  a positive nontrivial ordinary cycle of strictly smaller primitive
  rank (A-K, number of exponents above one). The presented K and A
  are unchanged. For a positive rational source, the same construction
  has reduced denominator dividing that of the source.
  In particular, the conditional ordinary descent applies to cyclic
  concatenations of 0, 1, 2^a0, 2^a12, and 2^a110^b1, where a,b>=1,
  provided a nonzero label occurs. Here powers in the label strings
  denote repeated labels, not exponent values. The graph has 37
  literal edges and accepts the S2 word displayed in the proof.
  No assertion of arbitrary paired-source coverage or of a rank
  decrease for a target using several source laps is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T20:14:54Z
updated: 2026-10-27T20:14:54Z
---

# theory/g0_cycles/L2934_paired_count_transfer_component

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2934_paired_count_transfer_component/_proof|_proof]]: Complete phase-edge algebra, denominator containment and strict one-lap block rank.

[[theory/g0_cycles/L2934_paired_count_transfer_component/evidence/_index|evidence/]]: Exact edges, uniform-generator checks, the S2 output, seven-residual failures and native controls.

***

**Standing.** Author-recorded proof and exact executable checks, tier 0.
The graph gives a conditional target construction, not L526 or an
independent verification warrant.

The [proof](_proof.md) gives every state, the complete edge rule, the
full-denominator argument and the original primitive rank. The
[count-transfer argument](../../../research/g0_cycles/dyadic_hole_lifting/reset_height/paired_count_transfer.md)
states the ordinary local repairs and the remaining cyclic selection gap.
The complementary finite component in
[[theory/g0_cycles/L2930_paired_phase_state_descent/_index|L2930]]
uses a different slope class; the research account explains why their
local successes cannot simply be concatenated.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L2934_paired_count_transfer_component/evidence/main.py
```

## Roadmap

The scoped construction is complete at author standing. A strict target
for every remaining ordinary source, the half-target suppliers, and
coverage outside the paired grammar remain open.
