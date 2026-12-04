---
name: theory/models_computation/pair_trace/L7839_negative_complementary_birth
desc: "Local integer donor certificates force a negative original birth coefficient at an actual complementary optimum."
tags: []
sources: []
id: L7839
statement: |
  In the FULL cap-64 model on the ordinary-cycle component, with
  boundary N=r=37748480 and the canonical complementary optimum of L7829,
  the original birth coefficient B_r from L7838 is strictly negative.
  Set v=147455 and r=256v. Complete local supplier censuses force
  U_r>0 and positive stock at every odd record from v through 28697813.
  The outgoing resource bound forces p_v>0. Thus d_r=0 but
  Delta_r=4^-8[p_v+(9/4)(1-a_221183)p_221183]>0, so B_r<0.
  This is an actual fixed-measure complementary counterexample, not
  merely an arbitrary feasible price selector or a divergence example.
status: proved
tier: 0
depends_on: [L7826, L7829, L7838]
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T19:59:47Z
---

# theory/models_computation/pair_trace/L7839_negative_complementary_birth

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L7839_negative_complementary_birth/_proof|_proof]]: Complete argument and precise limits for L7839.

***

The [complete argument](_proof.md) is author-recorded at tier 0.
No independent review or formal verification is claimed.

**Dependency roles.** [[theory/models_computation/pair_trace/L7826_coupled_paid_allocations/_index|L7826 gives the original-source payment constraints and complete local censuses]]; [[theory/models_computation/pair_trace/L7829_causal_escape_optimality/_index|L7829 gives canonical complementary prices and the outgoing resource bound]]; [[theory/models_computation/pair_trace/L7838_signed_original_birth_boundary/_index|L7838 identifies the original birth coefficient as reduced cost minus birth tails]].

## Verification

Read the full proof and the
[[research/spine_potential/reachable_pair_potential/evidence/_index|shared exact evidence and its declared scope]].
From the repository root, run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/reachable_pair_potential/evidence/main.py
```

The analytic proof supplies the infinite quantifiers; finite checks do not
establish any unproved source limit or no-divergence conclusion.

## Roadmap

The stated claim is closed at author standing. Its role and the remaining
fixed-source limit are explained in the
[[research/spine_potential/reachable_pair_potential/proof_sketch|complete conditional sketch]].
