---
name: theory/models_computation/annular_gluing/L5721_prefix_tail_completion
title: "Sharp prefix envelope and simultaneous rational completion"
desc: "A sharp bound on later record gain from an observed prefix; in the open-original-horizon regime its non-certifying cases admit coherent rational failures."
tags: []
sources: []
id: L5721
statement: "For a finite positive valuation prefix through ell>=1, 1<=t<=ell, and integer horizons K0>=0, Kt>=A_t, the largest record difference mu_t-mu_0 over unrestricted finite valuation extensions closing both horizons equals min(9 max(0,Kt-K0), F_t-M0), with M0, Mt and F_t defined below. Moreover, for an actual literal 3n+1 prefix of an odd integer m>1 with every observed n_s>=3 and A_ell<=H16(m), if none of the observed times satisfies b_t(m)^10 2^E_(ell,t)<m^10 2^(19t), positive rationals q<m with odd numerator and denominator exist arbitrarily close to m, sharing that prefix, whose complete P16 windows strictly fail every rank-descent comparison."
status: proved
tier: 0
depends_on: [L5720]
created: 2026-10-27T09:49:39Z
updated: 2026-10-27T09:49:39Z
---

# Sharp prefix envelope and simultaneous rational completion

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/_proof|_proof]]: Proof of the sharp observed-prefix envelope, its simultaneous attainment, and literal rational realizability from below.

[[theory/models_computation/annular_gluing/L5721_prefix_tail_completion/evidence/_index|evidence/]]: Deterministic exact evidence for L5721, with explicit finite coverage and no private inputs.

***

The [proof](_proof.md) gives both the exact free-tail optimum and a common
all-ones continuation attaining every observed optimum when the original
horizon is still open. The rational completion is realized by one exact
odd numerator and denominator, with every supporting horizon retained.

**Standing.** Author-recorded proof, tier 0. This says which information a
prefix alone supplies. It does not assign a free continuation to the
unchanged integer source, and it does not refute integer P16.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5721_prefix_tail_completion/evidence/main.py
```

The [evidence specification](evidence/_index.md) includes all 3128 short
free-tail optimizations, four late rational completions, two certificate
boundaries, and native cycle controls.

## Roadmap

The prefix envelope is sharp in its stated relaxation. Its eventual
success for every unchanged positive integer remains open in the
[[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/_index|source-height sketch]].
Long all-ones rational completions fail a valid integer run-height test.
The stronger period-coverage repair is separately
[[theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/_index|refuted by L5722]].
