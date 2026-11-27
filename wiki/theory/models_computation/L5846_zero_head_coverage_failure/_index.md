---
name: theory/models_computation/L5846_zero_head_coverage_failure
desc: "An all-tail failure of the unshifted compiler and an asynchronous repair."
tags: []
sources: []
id: L5846
statement: |
  The unshifted zero-head compiler H0 V^(t-e) J does not cover every literal
  tail after a complete odd run, even allowing unbounded tail depth: for original
  13, boundary 15 and odd-run peak 80, no later literal prefix has a productive
  zero-head excess. Terminal signatures exclude all prefixes after reaching 0.
  Nevertheless original 13 has the retained literal owner 9, lifting to the whole
  cylinder n=13+2^63 k, m=9+2^7*3^35 k, k>=0. That fixed suffix cannot pay
  arbitrary initial packet lengths: it fails from packet count 5 onward.
  This refutes only the specified compiler's coverage, not the capture target.
status: proved
tier: 0
depends_on: [L5843, L5844]
created: 2026-10-27T22:57:11Z
updated: 2026-10-27T22:57:11Z
---

# theory/models_computation/L5846_zero_head_coverage_failure

[[theory/models_computation/_index|..]]

[[theory/models_computation/L5846_zero_head_coverage_failure/_proof|_proof]]: Complete-prefix and terminal-signature exclusion, followed by a retained-offset capture cylinder.

[[theory/models_computation/L5846_zero_head_coverage_failure/evidence/_index|evidence/]]: Exact reproducible checks for L5846, with their stated finite scope.

***

The unshifted zero-head compiler H0 V^(t-e) J does not cover every literal
tail after a complete odd run, even allowing unbounded tail depth: for original
13, boundary 15 and odd-run peak 80, no later literal prefix has a productive
zero-head excess. Terminal signatures exclude all prefixes after reaching 0.
Nevertheless original 13 has the retained literal owner 9, lifting to the whole
cylinder n=13+2^63 k, m=9+2^7*3^35 k, k>=0. That fixed suffix cannot pay
arbitrary initial packet lengths: it fails from packet count 5 onward.
This refutes only the specified compiler's coverage, not the capture target.

[[theory/models_computation/L5846_zero_head_coverage_failure/_proof|The proof gives the complete scope and deductions]].

**Dependency roles.** [[theory/models_computation/L5843_affine_count_decoder/_index|L5843 supplies the complete count decoder and cycle-head decision]]; [[theory/models_computation/L5844_long_odd_head_normal_form/_index|L5844 supplies the residual compiler and its exact payment conditions]].

[[theory/models_computation/_index|The models and computation chapter frames the literal integer grammar]].

[[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/_index|The head-compiler sketch identifies the remaining occurrence and outer-termination gap]].

## Standing and verification

Author-recorded, tier 0. No independent review or formal verification is claimed.
The finite evidence is described in [[research/basin_section_rigidity/stateful_descent/shadow_grammar/exact_cofactors/head_compiler/evidence/_index|the shared evidence contract]].

```sh
uv run --no-sync python wiki/theory/models_computation/L5846_zero_head_coverage_failure/evidence/main.py
```

## Roadmap

The stated local result is proved. Universal original-preserving capture remains open.
