---
name: theory/models_computation/annular_gluing/L5736_finite_anchor_profile
title: "Finite construction of every anchor envelope"
desc: "Every exact occupied source cell through depth D queries the actual anchor profile only through max(H(z),17D), without a convergence assumption."
tags: []
sources: []
id: L5736
statement: "For the literal positive odd shortcut, let F_z(q)=max{19r-10A_r(z):A_r(z)<=q}, H(z)=floor(log2(z^16)), lambda=F_z(H(z)), 4<=G<=99 and D=floor((lambda+G-1)/3). The L5730 envelope on every nonempty original-source cell at depth t<=D is determined by F_z through Q=max(H(z),17D) and its finite incoming suffix options. The profile through Q is constructible in at most Q+1 odd steps, without assuming that z reaches 1."
status: proved
tier: 0
depends_on: [L5730]
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# Finite construction of every anchor envelope

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5736_finite_anchor_profile/_proof|_proof]]: Every exact occupied source cell through depth D queries the actual anchor profile only through max(H(z),17D), without a convergence assumption.

[[theory/models_computation/annular_gluing/L5736_finite_anchor_profile/evidence/_index|evidence/]]: Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim.

***

The [argument](_proof.md) establishes the displayed statement at author
standing. No independent review or proof of integer P16 is claimed.

**Dependency roles.** [[theory/models_computation/annular_gluing/L5730_signed_shell_envelope/_index|L5730 supplies the exact source-cell query and incoming suffix envelope]].

The [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/closure|source-height closure analysis]] explains the
uniform exclusion gap and the scope of the failed repairs.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5736_finite_anchor_profile/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact coverage.

## Roadmap

The stated result is author-recorded, tier 0. Uniform exclusion of all
coherent original-source cells remains open; it is not inferred from these
finite constructions or examples.
