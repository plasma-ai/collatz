---
name: theory/spine_potential/paid_excursion/L9023_long_gadget_bounded_ancestry_shadow
desc: "A longer native primitive gadget and a finite positive shadow obstruct every fixed output word budget."
tags: []
sources: []
id: L9023
statement: |
  With A=1 and B=110, put W=AABBBBAABAAAABABA and
  V=11011101111111101111010010001010011100. V is primitive and
  F_W(x)=F_V(128x+219) for every native W input.
  Let A^(K),D^(K) count and rank ancestors using at most K odd steps
  per primitive edge. For every K>=6 and r>=K+8, choose positive
  x=-1 mod 3^r and x=1379671151 mod 2^31. Then W is admitted,
  D(x)>=r, but A^(K)(128x+219)=6 and D^(K)(128x+219)=4.
  Any deeper image ancestry must use an edge with more than r-8
  odd steps. No bound on full ancestry or refutation of the mixed
  source-paid supplier is asserted.
status: proved
tier: 0
depends_on: [L9003]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:05:38Z
---

# theory/spine_potential/paid_excursion/L9023_long_gadget_bounded_ancestry_shadow

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9023_long_gadget_bounded_ancestry_shadow/_proof|_proof]]: Author proof of L9023 with complete native admission and scope.

***

Author-recorded result. No independent verification is asserted.
Read [the proof](_proof.md); the uniform source price and L529 remain open.

## Verification

Run `uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/evidence/main.py` from the repository root.
The [[research/spine_potential/paid_excursion/paid_ancestry/evidence/_index|evidence owner specifies the finite coverage and its limitations]].

## Roadmap

[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 supplies primitive rank and strict positive edge increase]].
The [[research/spine_potential/paid_excursion/paid_ancestry/transport|transport analysis]] separates this bounded-output
counterexample from the still-open conditional mixed supplier.
