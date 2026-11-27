---
name: theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound
desc: "Conditional reciprocal control gives a sublinear future-carry tail at coefficient ladder minima."
tags: []
sources: []
id: L8999
statement: |
  Assume L6000 and L6001. On a positive native-three orbit with every
  coefficient prefix at least one, Gamma_u=(x_u+1)/lambda_u increases to
  a finite positive Gamma_infinity and lambda_u tends to infinity.
  Let t_u=lambda_u*sum_(v>=u,x_v even) 1/lambda_v.
  Then x_u+1=Gamma_infinity*lambda_u-t_u, with updates t_(u+1)=3t_u/2
  at odd inputs and (t_u-1)/2 at even inputs. At every future ladder
  minimum u, meaning lambda_v>=lambda_u for all v>=u,
  Gamma_infinity-Gamma_u<=K*Gamma_infinity*x_u^(-1/40), where
  K=8/(1-2^(-1/40)). For sufficiently large such states,
  t_u<=4K*x_u^(39/40).
status: proved
tier: 0
depends_on: [L6000, L6001]
created: 2026-10-28T04:56:08Z
updated: 2026-10-28T04:56:08Z
---

# theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L8999_survivor_future_tail_bound/_proof|_proof]]: Proof of L8999.

***

**Dependency roles.**
[[theory/models_computation/pair_trace/L6001_coefficient_stopping_divergence_bridge/_index|L6001 supplies distinctness and divergence]];
[[theory/models_computation/pair_trace/L6000_finite_prefix_reciprocal_bound/_index|L6000 supplies the uniform reciprocal tail]].
The result is conditional on those author-recorded premises.
The [[research/spine_potential/paid_excursion/survivor_charges|positive rational branch-prescribed control]]
shows why this small relative tail does not itself bound coefficient growth.

## Verification

Author-recorded proof; no independent verification tier is asserted. Read [the complete argument](_proof.md). The [[research/spine_potential/paid_excursion/evidence/_index|shared exact evidence]]
checks the stated finite witnesses and controls; finite checks do not
replace the proof. From the repository root run
`uv run --no-sync python -O wiki/research/spine_potential/paid_excursion/evidence/main.py --quick`.
This mode runs all retained witness and repetition checks, while reducing the
separate small-source and symbolic-source scans.

## Roadmap

The stated proposition has no open proof obligation at author standing. The [[research/spine_potential/paid_excursion/_index|whole-target sketch]] keeps the
unproved bound for one unchanged positive original separate from this result.
