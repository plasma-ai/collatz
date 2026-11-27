---
name: theory/models_computation/pair_trace/L6025_prefix_transport_supplier
desc: "A tight positive source refutes universal transport of the eleven-symbol gain cylinder by arbitrary incoming prefixes."
tags: []
sources: []
id: L6025
statement: |
  For T(x)=(3x+1)/2 at odd x and x/2 at even x, let kappa(z)
  be the supremum of clocks 3^P/2^M of actual positive integer heads
  into z, including the empty head. For every integer j>=0 put
  u_j=3815+4096*j and b_j=4075+4374*j. If kappa(u_j)=1,
  then kappa(b_j)>2187/2048. Equivalently, the one-odd head
  from b_j to x_j=6113+6561*j can be extended by an actual
  incoming prefix to beat the original twelve-step head from u_j,
  whose word is 111011101100 and clock is 6561/4096.
status: refuted
tier: 0
depends_on: []
created: 2026-10-27T00:50:00Z
updated: 2026-10-27T00:59:57Z
---

# theory/models_computation/pair_trace/L6025_prefix_transport_supplier

[[theory/models_computation/pair_trace/_index|..]]

[[theory/models_computation/pair_trace/L6025_prefix_transport_supplier/_refutation|_refutation]]: The source 7911 is tight but its legal terminal head starts at 8449, which has no incoming clock above one.

[[theory/models_computation/pair_trace/L6025_prefix_transport_supplier/evidence/_index|evidence/]]: Complete first descents and exact witness replays certify the unavailable incoming clock at 8449.

***

The [refutation](_refutation.md) uses `j=1`: `u=7911` is initially
tight, but `kappa(8449)=1`. The needed incoming clock is unavailable
at every word length and odd count. The original gains at its next
endpoint, so this does not refute time-adaptive JOIN.

The [[research/spine_potential/g2_prime_top_density_kill_l528/leads/post_floor_residual/source_conditioned_inverse_join/guarded_head_repair/endpoint_transport|paired-prefix construction]]
explains why this implication was needed and records the positive
guard calibration alongside the failure.

## Verification

Author-recorded, tier 0; no independent review or Lean proof.
The [evidence](evidence/_index.md) completes a finite-source
certificate and replays its witnesses with exact arithmetic.
The first-descent induction supplies its all-head-length scope.

## Roadmap

The stated incoming-prefix supplier is false. Changing the retained
suffix or the original endpoint remains possible; neither is excluded.
