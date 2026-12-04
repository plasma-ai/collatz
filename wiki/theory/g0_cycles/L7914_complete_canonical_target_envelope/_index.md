---
name: theory/g0_cycles/L7914_complete_canonical_target_envelope
desc: "Every canonical target is dominated by one of finitely many explicit extreme words, giving exact complete phase bounds."
tags: []
sources: []
id: L7914
statement: |
  Let alpha_i>=1 be a periodic integer t-word of total a with D=2^a-3^t>0,
  and let d>0. Put beta_i=alpha_i-1 and B=a-t. For each j define
  Q_i^(j)=sum of beta on the forward cyclic interval [i,j), of length
  less than t. Let R^(j) be the unique periodic solution of
  2^alpha_i R_(i+1)=3R_i+d*2^Q_i^(j). Every legal canonical integer q,
  min q=0 and alpha_i+q_(i+1)-q_i>=1, has some zero anchor j and
  its periodic row R satisfies R_i<=R_i^(j) at every phase.
  Thus max_j R_i^(j) is the exact maximum over all rational canonical
  target words. Ordinary targets satisfy 1<=R_i<=floor(max_j R_i^(j)).
  If S has forcing d*(1+2^H_i), H_i>=0, then R_i<2^(a-t-1)*S_i.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:45:00Z
updated: 2026-10-27T18:54:03Z
---

# theory/g0_cycles/L7914_complete_canonical_target_envelope

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L7914_complete_canonical_target_envelope/_proof|_proof]]: Every canonical target is dominated by one of finitely many explicit extreme words, giving exact complete phase bounds.

***

The envelope bounds any ordinary targets that exist; it does not supply
integrality or nonemptiness. Its vertices correspond to target words with
one letter a-t+1 and every other letter 1. The inclusive integer upper
endpoint matters.

The [[theory/g0_cycles/L7915_forcing_general_source_box_completeness/_index|refuted source-box assertion]] explains why the stricter R<S condition
cannot justify a forcing-general complete search.

**Standing.** Author-recorded proof, tier 0;
no independent verification is claimed. See the [argument](_proof.md).

**How to verify.** Read the argument and run the [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact executable evidence]].

## Roadmap

The [[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/complete_bounds|complete-bound formulation]] explains the
remaining ordinary unit target-existence obligation. This result does not
discharge it.
