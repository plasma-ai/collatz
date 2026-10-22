---
name: theory/g2_divergence/L882_pd_separated_deep_bridge_growth
desc: |
  The bridge between maximal odd runs has an odd positive carry in
  the x+1 coordinate. A bounded-depth present-dominated checkpoint
  forces that carry to grow exponentially with the next run depth.
  This supplies a cofinal inventory but no DEEP exclusion.
tags: []
sources: []
id: L882
statement: |
  Let x_t=T^t(n), n>=1, for the shortcut Collatz map, and let
  d_t=v_2(x_t+1). Say pd(k) when 3d_k>=3d_(k+t)-2t for every
  integer t>=0. A maximal odd run starts at an odd point whose
  predecessor is even, or at time zero when n is odd. Suppose two
  such runs start at a<b, have depths d,d', and b>=a+d+1. Write
  x_a+1=2^d m and x_b+1=2^d' m', with m,m' odd positive integers.
  Let h be the actual parity word from time a+d through b-1,
  with length L, weight J and affine carry c_h. Then
  Q_h=c_h+2^L-3^J is a positive odd integer, Q_h>=2^L-1, and
  2^(L+d')m'-3^(J+d)m=Q_h.
  For any integer V>=0, if some k in [a+d,b) satisfies pd(k)
  and d_k<=V, then
  L>=ceil(3(d'-V)/2). In particular, when d'>V,
  Q_h>=2^ceil(3(d'-V)/2)-1.
  If pd points of depth at most a fixed V occur cofinally and the
  odd-point depths are unbounded, there is a sequence of disjoint
  selected maximal odd runs with strictly increasing depths tending
  to infinity, each consecutive selected pair separated by such a
  checkpoint. The associated Q_h tend to infinity. The selected
  runs need not be consecutive among all maximal odd runs.
  No divergence or global non-tameness hypothesis is needed for
  these implications; no orbit exclusion is asserted.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-10-20T21:30:00Z
updated: 2026-10-20T21:42:44Z
---

# theory/g2_divergence/L882_pd_separated_deep_bridge_growth

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_proof|_proof]]: Positive deposits in the x+1 coordinate give the exact bridge
identity and its lower bound. Cofinal H2 checkpoints and unbounded
depths select actual run pairs with unbounded bridge defect.

[[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/evidence/_index|evidence/]]: Exhaustive short-word deposit checks and exact positive-orbit
controls of run bridges, the full pd predicate and the depth-rise
bound. No convergent control is a divergent-orbit counterexample.

***

## Significance

The [[research/g2_divergence/carry_four_gap_reduction_l566/routes/global_carry_interface/temporal_bridge/_index|temporal-bridge
route]] needs an actual infinite-orbit inventory before it can apply
an arithmetic consumer. This claim constructs one inventory directly
from H2 and unbounded depth. Its bridge defects grow, so it does not
supply the proposed bounded-defect input.

The `pd` predicate is exactly the present-dominated predicate used in
[[theory/spine_potential/L527_g1_tower_kill/_index|L527's H2 vocabulary]].
This is a definitional comparison; no theorem from L527 is consumed.
Neither the CT face nor a general reciprocal-sum bound is an input.

## Proof

The [[theory/g2_divergence/L882_pd_separated_deep_bridge_growth/_proof|proof]]
conjugates the map by `U=x+1`. Odd steps multiply `U` by `3/2`;
even steps send `U` to `(U+1)/2`. The positive deposits of the
even steps determine `Q_h`. The first even step gives its oddness
and sharp lower bound; the forward pd cone bounds the bridge length.

## Scope and sign-site

The next deep run must lie after the bounded-depth pd checkpoint.
A depth cap at that checkpoint is not a depth cap along the bridge.
The inventory may skip arbitrary intermediate runs. In particular,
it is not an inventory of repeated mechanical words with growing
parent coordinates.

For the repeated word `1`, the signed lift is `-m`. The two parent
cells are fixed at `(1,1)`, and the bridge defect in
[[theory/g2_divergence/L881_bounded_lift_bridge_cells/_index|L881's exact
identity]] equals `Q_h`. Thus this claim diagnoses a specific failed
forcing construction; it does not contradict an inventory with
different words, nor the original interior-window forcing joint.

## How to verify

From the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L882_pd_separated_deep_bridge_growth/evidence/main.py
```

The driver checks the deposit formula on all binary words through
length twelve. It also checks actual positive orbits from seeds through
1000, including the entire periodic tail when deciding `pd`. These
orbits are convergent controls, not examples satisfying divergence.
The universal and cofinal assertions rest on the written proof.

## Current standing

Proved, tier 0: author-recorded by Plasma AI. The proof is elementary
and self-contained. No independent examination or formalization is claimed.

## Roadmap

The next forcing attempt must specify an inventory whose arithmetic
defect obeys a usable bound, or a consumer that tolerates the deposits
proved here. The arguments here supply neither bounded odd cores nor
the bounded defect required by the temporal-bridge consumer.
