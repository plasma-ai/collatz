---
name: theory/models_computation/annular_gluing/L5729_joint_critical_bounds
title: "Joint rank and signed-suffix bounds for a critical source"
desc: "Necessary joint source, gain, depth and rank inequalities retain one original source and every positive-time suffix profile."
tags: []
sources: []
id: L5729
statement: "Use the literal c=16 P16 notation of L5724. If m is a positive odd integer P16 failure with first shifted-window support s,z and gain g, then its exit e=j_0+1 exceeds (4689/500)log2(m), mu_0>(9091/500)log2(m)-19, and n_t^225 2^(19t+15)>m^225 for 1<=t<=T. Put x_j=n_(s-j), B_j=A_s-A_(s-j), c_j=19j-10B_j. Each B_j>=11 gives g<=c_j. For any j<s and any Q equal to the minimum of actual ranks at a nonempty set of positive times <=s, and G>=g, one has 3s<lambda(x_j)-16j+10B_j+g, x_j^10 2^(c_j+3(s-j))<Q 2^G, and m^225 x_j^95 2^(152j-95B_j)<Q^8 2^(8G)."
status: proved
tier: 0
depends_on: [L5724, L5014]
created: 2026-10-27T16:00:00Z
updated: 2026-10-27T16:03:29Z
---

# Joint rank and signed-suffix bounds for a critical source

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5729_joint_critical_bounds/_proof|_proof]]: Necessary joint source, gain, depth and rank inequalities retain one original source and every positive-time suffix profile.

[[theory/models_computation/annular_gluing/L5729_joint_critical_bounds/evidence/_index|evidence/]]: Exact deterministic evidence for the stated claim; author standing only.

***

The bounds keep one unchanged positive integer source and one common gain across all reverse states. They supply sound depth and height pruning, including when the power of two has a negative exponent.

**Dependency roles.**
[[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|L5724 supplies the original shell and first support]];
[[theory/models_computation/annular_gluing/L5014_finite_rank_cutoff/_index|L5014 supplies core avoidance]].
The exact boundary condition is essential: a state's rank constrains strict reverse extensions, after that state has been tested as the possible original source.

**Standing.** Author-recorded proof, tier 0. No independent review, P16 proof or Collatz solution is claimed.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5729_joint_critical_bounds/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact scope and limitations.

## Roadmap

The stated claim is closed at author standing. The remaining uniform construction is described in
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/critical|the critical-source argument]].
