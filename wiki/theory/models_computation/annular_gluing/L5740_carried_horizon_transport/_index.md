---
name: theory/models_computation/annular_gluing/L5740_carried_horizon_transport
title: "Exact profile transport and failure of native-horizon reset"
desc: "Carrying a horizon gives an exact profile identity, but two explicit smaller predecessors lose profile and source-cap control when reset to their native heights."
tags: []
sources: []
id: L5740
statement: "For the literal shortcut x->z with valuation a and every integer B>=0, F_x(B+a)=max(0,19-10a+F_z(B)). For odd x>=33, the extended ranks x^10*2^F_x(B+a) and z^10*2^F_z(B) have ratio greater than 8. Resetting to H(x) need not preserve the carried profile: at x=1224961663 and 2081751768559, a=1, the lost profiles are respectively 29 and 21. With M(y,G)=iroot_225(floor((2^(8*(F_y(H(y))+G))-1)/y^15)), both examples satisfy M(z,12)>M(x,3). Thus the raw native-profile cap transfer is false."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T18:00:00Z
updated: 2026-10-27T18:14:49Z
---

# Exact profile transport and failure of native-horizon reset

[[theory/models_computation/annular_gluing/_index|..]]

[[theory/models_computation/annular_gluing/L5740_carried_horizon_transport/_proof|_proof]]: Carrying a horizon gives an exact profile identity, but two explicit smaller predecessors lose profile and source-cap control when reset to their native heights.

[[theory/models_computation/annular_gluing/L5740_carried_horizon_transport/evidence/_index|evidence/]]: Exact finite replay with explicit coverage, integer arithmetic and no independent-verification claim.

***

The [argument](_proof.md) establishes the displayed statement at author
standing. No independent review or proof of integer P16 is claimed.

The [[research/models_computation/annular_gluing/finite_horizon/unit_carry/source_height/closure|source-height closure analysis]] explains the
uniform exclusion gap and the scope of the failed repairs.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/annular_gluing/L5740_carried_horizon_transport/evidence/main.py
```

The [evidence specification](evidence/_index.md) states the exact coverage.

## Roadmap

The stated result is author-recorded, tier 0. Uniform exclusion of all
coherent original-source cells remains open; it is not inferred from these
finite constructions or examples.
