---
name: theory/g0_cycles/L11059_affine_anticycle_half_targets
desc: "Explicit ordinary boxed half targets for two full-U anticycle languages, with arbitrary orders and arbitrary numbers of fixed edges."
tags: []
sources: []
id: L11059
statement: |
  Choose either literal template in evidence/assets/templates.json, whose
  (alpha,H) pairs and target words are displayed in the proof. Form a cyclic
  half path by concatenating J>=1 copies of that template, each preceded by
  an arbitrary integer l_j>=0 of fixed edges (alpha,H)=(1,H_0). Let t and a
  be its length and alpha sum, with 3^t<2^a<4^t. Suppose positive integers
  S_i satisfy 2^alpha_i*S_(i+1)=3*S_i+1+2^H_i cyclically. Then the explicit
  concatenated profile q in the proof is periodic, 0<=q_i<=H_i, and
  v_i=alpha_i+q_(i+1)-q_i>=1. With A_i=sum_(j<i)alpha_j and D=2^a-3^t,
  D divides N(q)=sum_i 3^(t-1-i)*2^(A_i+q_i), and N(q)/D at the displayed
  q_0=0 root generates a positive ordinary odd unit cycle of period at most t.
  At block boundaries its value is (65*S-191)/1296 for the sixteen-edge
  template and (13*S-45)/162 for the seven-edge template. Consequently a
  globally least nonfixed primitive positive ordinary cycle of period 2t
  cannot have one of these half paths. No claim covers arbitrary anticycles.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T01:58:43Z
updated: 2026-12-04T02:12:50Z
---

# theory/g0_cycles/L11059_affine_anticycle_half_targets

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11059_affine_anticycle_half_targets/_proof|_proof]]: A common affine factor turns each literal anticycle and its fixed loops into ordinary legal target words.

[[theory/g0_cycles/L11059_affine_anticycle_half_targets/evidence/_index|evidence/]]: Exact template data, common affine factors, boxed profiles, ordinary finite windows, and rational cyclic controls.

***

The [_proof.md](_proof.md) constructs an ordinary target before using
leastness. It applies to every order and every fixed-edge count in either
of the two stated languages. No minimum upper bound, occupancy restriction,
context-length bound, or finite period cutoff is a premise.

**Conventions and scope.** The templates are used separately, not mixed.
The sixteen-edge template is the literal paired path underlying
[[theory/g0_cycles/L2729_one_exception_s_conductor/_index|the full-U A/B construction]]:
A and B prepend eleven and twelve fixed edges, respectively. The
seven-edge template underlies the
[[research/g0_cycles/full_u_weighted_selection/local_contexts|positive near-cell context control]].
All finite data needed here are displayed and checked directly; those
contextual results are not proof premises. For a physical source, the
reflected copies have the same absolute-height and alpha data.

**Standing.** Author-recorded proof, tier 0. The evidence checks the exact
templates, affine factors, legal profiles, smooth conductor divisibility,
ordinary local realizers, and rational cyclic controls. It is not independent
review and does not exhibit a nonfixed ordinary source.

**Area frame.**
[[theory/g0_cycles/_index|The cycle chapter places this conditional descent toward exclusion of nonfixed positive cycles]].
The distinction between target admission and its leastness consumer is
spelled out in the
[[research/g0_cycles/full_u_weighted_selection/target_admission|ordinary half-target sketch]].

## How to verify

Read the proof and run the evidence from the repository root:

    uv run --no-sync python -O wiki/theory/g0_cycles/L11059_affine_anticycle_half_targets/evidence/main.py

The [evidence index](evidence/_index.md) states the exact finite coverage.

## Roadmap

The two language-specific suppliers have complete author arguments.
Supplying a legal target for an arbitrary same-source ordinary S/full-U
path remains open; no decomposition of every source into these templates
is asserted.
