---
name: theory/models_computation/annular_gluing/L9305_mixed_motif_finite_clock
title: "Finite mixed-word clock by monotone source pruning"
desc: "Exact exhaustive pruning proves the mixed clock through weight 84 and bounds every initial mixed word from p+5 below 2^84."
tags: []
sources: []
id: L9305
statement: "For every native odd 3n+1 valuation word made of f=(1,2) and g=(1,1,2,2), of weight h=#f+2#g<=84, every compatible positive odd source p satisfies p+5>=2^h. Moreover every positive odd p with p+5<2^84 has a finite maximal initial mixed word of completed weight at most 35, and the same inequality holds on all its complete motif prefixes. Weight 35 is attained at p=12886656725813105623599943 by word ggfgfgfgfggffffgfggffffg."
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:00:00Z
updated: 2026-10-28T12:12:59Z
---

# Finite mixed-word clock by monotone source pruning

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L9305_mixed_motif_finite_clock/_proof|_proof]]: Least sources are monotone under word extension, allowing a finite tree to cover all small originals without a censor.

[[theory/models_computation/annular_gluing/L9305_mixed_motif_finite_clock/evidence/_index|evidence/]]: Exact retained checks with the finite domain and conditional scope stated on the owning claim.

***

This is an author-recorded computational theorem with the full finite
reduction in the [proof](_proof.md). The native source range does not
assert convergence: a path can leave the mixed language and continue.

The result supplies the stated finite premise of
[[theory/models_computation/annular_gluing/L9304_mixed_motif_payment/_index|the stopped mixed bank]],
including its first incompatible edge. It leaves
[[theory/models_computation/annular_gluing/L9302_mixed_motif_clock/_index|uniform MC2]]
open for unbounded weight and larger sources.

## Standing and verification

Author-recorded, tier 0. Integer arithmetic only, with no independent review
or Lean warrant. From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L9305_mixed_motif_finite_clock/evidence/main.py
```

The driver regenerates the full search; no cached success is read. The [[research/models_computation/annular_gluing/coupled_payment/evidence/_index|evidence specification]]
states runtime and implementation scope. Quick mode retains this theorem's
entire finite domain.

## Roadmap

The stated finite domain is complete. Extending a numerical cutoff alone
does not establish the uniform source exclusion; the
[[research/models_computation/annular_gluing/coupled_payment/mixed_motifs|mixed-word lattice construction]]
records the remaining arithmetic task.
