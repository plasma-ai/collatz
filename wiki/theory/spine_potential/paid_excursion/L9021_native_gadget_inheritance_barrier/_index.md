---
name: theory/spine_potential/paid_excursion/L9021_native_gadget_inheritance_barrier
desc: "Actual primitive side parents do not uniformly inherit the ancestry of their inputs."
tags: []
sources: []
id: L9021
statement: |
  Let A be the native-three parity word 1, B the word 110, and J(x)=2x+1.
  For every admitted positive input,
  F_ABA(x)=F_111100(J(x)) and F_AABB(x)=F_111110010(J(x)); the alternative
  words are primitive and native. There is no constant c>0 such that
  A(J(x))>=c A(x) for all admitted ABA inputs, where A(z) counts distinct
  positive primitive ancestors including z. Indeed n_r=12*9^r-5 admits
  ABA and has D(n_r)>=r, A(n_r)>=r+1, while A(J(n_r))=1 and D(J(n_r))=0.
status: proved
tier: 0
depends_on: [L9003]
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T17:05:38Z
---

# theory/spine_potential/paid_excursion/L9021_native_gadget_inheritance_barrier

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L9021_native_gadget_inheritance_barrier/_proof|_proof]]: Author proof of L9021 with complete native admission and scope.

***

Author-recorded result. No independent verification is asserted.
Read [the proof](_proof.md); the uniform source price and L529 remain open.

## Verification

Run `uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/paid_ancestry/evidence/main.py` from the repository root.
The [[research/spine_potential/paid_excursion/paid_ancestry/evidence/_index|evidence owner specifies the finite coverage and its limitations]].

## Roadmap

[[theory/spine_potential/paid_excursion/L9003_primitive_predecessor_rank/_index|L9003 supplies the positive primitive graph and its rank]].
The [[research/spine_potential/paid_excursion/paid_ancestry/transport|transport analysis]] tests longer words and
relabeled ancestry. Only the unconditional inheritance assertion is refuted.
