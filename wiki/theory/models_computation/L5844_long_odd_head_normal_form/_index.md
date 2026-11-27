---
name: theory/models_computation/L5844_long_odd_head_normal_form
desc: "Residual odd reserve and an eventual normal form for each fixed tail."
tags: []
sources: []
id: L5844
statement: |
  Fix a word g starting u or p, with counts (a,b), g(0)=-D/2^b, D odd,
  and c=b-a. Put T_g=2c+1+floor(log_(3/2)(6^c(1+D/2^b))). For every t>=2
  with t>T_g, every reduced strictly paying dyadic cycle head for o^t g factors
  as H0 V^(t-e-s) J, where H0 g(0)=0 has counts (a+e,b), e>=2, s>=0,
  t>=e+s and J sends 3^s/2^(e+s-1) to 2. After absorbing leading V letters
  of J, s<=e-2+floor(log_(3/2)(3^(e-2))) when s>0. Thus every fixed tail
  has a complete finite eventual description. Literal guards, sufficient ternary
  reserve and comparison with the unchanged original are separately required.
status: proved
tier: 0
depends_on: [L5840, L5843]
created: 2026-10-27T22:57:11Z
updated: 2026-10-27T22:57:11Z
---

# theory/models_computation/L5844_long_odd_head_normal_form

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5844_long_odd_head_normal_form/_proof|_proof]]: Residual compiler identities, a fixed-tail cutoff and a complete bound on residual odd reserve.

[[theory/models_computation/L5844_long_odd_head_normal_form/evidence/_index|evidence/]]: Exact reproducible checks for L5844, with their stated finite scope.

***

Fix a word g starting u or p, with counts (a,b), g(0)=-D/2^b, D odd,
and c=b-a. Put T_g=2c+1+floor(log_(3/2)(6^c(1+D/2^b))). For every t>=2
with t>T_g, every reduced strictly paying dyadic cycle head for o^t g factors
as H0 V^(t-e-s) J, where H0 g(0)=0 has counts (a+e,b), e>=2, s>=0,
t>=e+s and J sends 3^s/2^(e+s-1) to 2. After absorbing leading V letters
of J, s<=e-2+floor(log_(3/2)(3^(e-2))) when s>0. Thus every fixed tail
has a complete finite eventual description. Literal guards, sufficient ternary
reserve and comparison with the unchanged original are separately required.

[[theory/models_computation/L5844_long_odd_head_normal_form/_proof|The proof gives the complete scope and deductions]].

**Dependency roles.** [[theory/models_computation/L5840_rough_unit_boundary_grammar/_index|L5840 supplies the exact canonical normalization and boundary offsets]]; [[theory/models_computation/L5843_affine_count_decoder/_index|L5843 supplies the complete count decoder and cycle-head decision]].

[[theory/models_computation/_index|The models and computation chapter frames the literal integer grammar]].

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/_index|The head-compiler sketch identifies the remaining occurrence and outer-termination gap]].

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is claimed.
The finite evidence is described in [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/evidence/_index|the shared evidence contract]].

```sh
uv run --no-sync python wiki/theory/models_computation/L5844_long_odd_head_normal_form/evidence/main.py
```

## Roadmap

The stated local result is proved. Universal original-preserving capture remains open.
