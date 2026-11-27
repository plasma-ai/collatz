---
name: theory/models_computation/L5845_guarded_long_packet_captures
desc: "Literal capture productions on unbounded odd-run and packet families."
tags: []
sources: []
id: L5845
statement: |
  Let x+3=2w3^K with gcd(w,6)=1, and keep its canonical original
  n+3=w2^(1+3 floor(K/2))3^(K mod 2) fixed. The literal tails uoppu and poppu
  following o^t have the exact inverse productions in the proof, for every
  t>=2,K>=1 and t>=3,K>=0 respectively, and yield actual owners below n.
  For w=1, K=2^h they cover h=41 and 42 modulo 128. Three retained full-head
  words also give all K in 2^12 mod 2^314, 2^35 mod 2^306 and 2^48 mod 2^539,
  with even-K canonical shifted ratios 3/524288, 3/32768 and 1/512 respectively.
  These are guarded infinite subfamilies, not universal capture or convergence.
status: proved
tier: 0
depends_on: [L5840, L5843, L5844]
created: 2026-10-27T22:57:11Z
updated: 2026-10-27T22:57:11Z
---

# theory/models_computation/L5845_guarded_long_packet_captures

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5845_guarded_long_packet_captures/_proof|_proof]]: Exact arbitrary-run productions, infinite exponent guards and three full-head packet certificates.

[[theory/models_computation/L5845_guarded_long_packet_captures/evidence/_index|evidence/]]: Exact reproducible checks for L5845, with their stated finite scope.

***

Let x+3=2w3^K with gcd(w,6)=1, and keep its canonical original
n+3=w2^(1+3 floor(K/2))3^(K mod 2) fixed. The literal tails uoppu and poppu
following o^t have the exact inverse productions in the proof, for every
t>=2,K>=1 and t>=3,K>=0 respectively, and yield actual owners below n.
For w=1, K=2^h they cover h=41 and 42 modulo 128. Three retained full-head
words also give all K in 2^12 mod 2^314, 2^35 mod 2^306 and 2^48 mod 2^539,
with even-K canonical shifted ratios 3/524288, 3/32768 and 1/512 respectively.
These are guarded infinite subfamilies, not universal capture or convergence.

[[theory/models_computation/L5845_guarded_long_packet_captures/_proof|The proof gives the complete scope and deductions]].

**Dependency roles.** [[theory/models_computation/L5840_rough_unit_boundary_grammar/_index|L5840 supplies the exact canonical normalization and boundary offsets]]; [[theory/models_computation/L5843_affine_count_decoder/_index|L5843 supplies the complete count decoder and cycle-head decision]]; [[theory/models_computation/L5844_long_odd_head_normal_form/_index|L5844 supplies the residual compiler and its exact payment conditions]].

[[theory/models_computation/_index|The models and computation chapter frames the literal integer grammar]].

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/_index|The head-compiler sketch identifies the remaining occurrence and outer-termination gap]].

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is claimed.
The finite evidence is described in [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/evidence/_index|the shared evidence contract]].

```sh
uv run --no-sync python wiki/theory/models_computation/L5845_guarded_long_packet_captures/evidence/main.py
```

## Roadmap

The stated local result is proved. Universal original-preserving capture remains open.
