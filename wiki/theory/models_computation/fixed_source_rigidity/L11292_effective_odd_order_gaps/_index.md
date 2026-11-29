---
name: theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps
title: "L11292: effective gaps between odd digit Hankel orders"
desc: "Finite-field recurrence states and ordinary source repetitions give explicit first-order and next-order bounds, without a height estimate."
tags: []
sources: []
id: L11292
statement: "Let 2<=q<p<2q be coprime integers and suppose one positive ordinary integer y0 has an infinite integral path q*y_(j+1)=p*y_j+(p-q)*e_j with e_j in {0,1}. Put B=bitlen(y0), and for s>=0 let D_(s,d)=det(e_(s+i+j+1))_(0<=i,j<d). At each s the positive orders with D_(s,d) odd are unbounded. Their first order is at most B+s+1. If d is such an order, the next such order is at most 2^(d+1)+B+s+2. The bounds retain one unchanged original source and all its endpoints. They bound locations of odd orders, not locations of orders satisfying an additional height estimate, and give no survivor exclusion."
status: proved
tier: 0
lean: Collatz.L11292.claim
depends_on: []
created: 2026-10-29T08:54:35Z
updated: 2026-11-25T01:24:40Z
---

# L11292: effective gaps between odd digit Hankel orders

[[theory/models_computation/fixed_source_rigidity/_index|..]]

[[theory/models_computation/fixed_source_rigidity/L11292_effective_odd_order_gaps/_proof|_proof]]: A first discrepancy makes an anti-triangular Hankel block; a repeated finite-field state bounds how late that discrepancy can occur at one ordinary source.

***

**Standing.** Author-recorded proof, tier 0. No independent verification or
survivor-exclusion conclusion is claimed. The argument is self-contained in
[_proof.md](_proof.md). The declaration named in the `lean:` field,
`Collatz.L11292.claim`, exists in the Lean corpus and passes the axiom audit
(propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, so the tier stays as recorded.

The [[research/models_computation/source_arithmetic_tools/rigidity/quotient_height|paid quotient sketch]]
uses the bound to locate ordinary odd contact orders. A height-good subsequence
can still have an uncontrolled first occurrence or spacing. Thus this theorem
does not supply the open L11291 upper bound or an explicit GE root credit.

## How to verify

Read the finite-field first-discrepancy identity and the ordinary repetition
bound in the proof. From the repository root, run:

    uv run --no-sync python wiki/research/models_computation/source_arithmetic_tools/rigidity/evidence/main.py --normal-gaps-only

The [[research/models_computation/source_arithmetic_tools/rigidity/evidence/_index|finite checks]]
exhaust length-12 binary words for the determinant indexing, then use complete
finite native histories and genuine positive 3/2 control histories. They test
the formulas; the infinite assertion rests on the written argument.

## Roadmap

The stated order bounds are proved at author standing. Their exponential
dependence on d and explicit shift term are retained. Uniform paid height,
effective selection of height-good orders, and the other orbit consumers remain
open on the linked research page.
