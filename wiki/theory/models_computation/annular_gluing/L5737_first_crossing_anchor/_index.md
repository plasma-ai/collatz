---
name: theory/models_computation/annular_gluing/L5737_first_crossing_anchor
title: "A common first-crossing anchor with gain at most twelve"
desc: "Every P16 failure has a first gain-four crossing with gain 4 through 12, a common actual profile for all earlier failed comparisons, and exact finite source and depth caps."
tags: []
sources: []
id: L5737
statement: "Use the literal c=16 rank and notation of L5724. For a positive integer P16 failure, s=min{1<=t<=T:w_t>=mu_0+4} exists. Set z=n_s, g=w_s-mu_0, h=A_s-H(m), B_j=A_s-A_(s-j), c_j=19j-10B_j. Then 4<=g<=12, 1<=h<=11, z=2 mod 3, c_j>=g-3>0 and c_j>=g when B_j>=h. Also m^225*z^15<2^(8*(lambda(z)+g)) and 3s<lambda(z)+g. For every 1<=t<=s, K_t>=A_s and mu_t-mu_0=g+F_z(K_t-A_s). These are necessary conditions, not uniform exclusion."
status: proved
tier: 0
depends_on: [L5724, L5730]
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# A common first-crossing anchor with gain at most twelve

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5737_first_crossing_anchor/_proof|_proof]]: Every P16 failure has a first gain-four crossing with gain 4 through 12, a common actual profile for all earlier failed comparisons, and exact finite source and depth caps.

[[theory/models_computation/annular_gluing/L5737_first_crossing_anchor/evidence/_index|evidence/]]: Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim.

***

The [argument](_proof.md) establishes the displayed statement at author
standing. No independent review or proof of integer P16 is claimed.

**Dependency roles.** [[theory/models_computation/annular_gluing/L5724_critical_support_bounds/_index|L5724 supplies the literal core, first-comparison formula and source-cap argument]];
[[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_index|L5730 supplies the finite incoming-suffix envelope refined below]].

The [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/closure|source-height closure analysis]] explains the
uniform exclusion gap and the scope of the failed repairs.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5737_first_crossing_anchor/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact coverage.

## Roadmap

The stated result is author-recorded, tier 0. Uniform exclusion of all
coherent original-source cells remains open; it is not inferred from these
finite constructions or examples.
