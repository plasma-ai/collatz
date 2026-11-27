---
name: theory/models_computation/moving_scale_hubs/L8710_exact_scale_return
title: "Exact source births and complete scale returns"
desc: "A two-step band decomposition gives an exact reinforced return graph; direct new exits have only linear quadratic cost."
id: L8710
statement: "Let T(n)=n/2 for even n and (qn+c)/2 for odd n, with (q,c) in {(3,1),(3,-1),(5,1)}, and let A>=8 be an integer. For the complete first-exit atom masses v_A, every source in [A,2A) leaves that band in at most two steps. Its multiplicity of first landing at u<A is k_A(u)=1[2u>=A]+1[q=3,4u>=3A+c,u congruent c mod3]. The multiplicity d_A(f) of direct band exits f>=2A is at most d0=2 for q=3 and d0=1 for q=5. Put c_A(e)=sum over u in Atom_A(e) of k_A(u), and let G_A be the completed boundary-return map defined in the proof, discarding exactly its trapped components. Then v_(2A)=G_A(v_A+c_A)+d_A. For H=G_A(v_A+c_A) and any weights h(f) in [1,4], 0<=sum_f h(f)[v_(2A)(f)^2-H(f)^2]<=16 d0 A. All masses count distinct original positive integer sources."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T22:27:07Z
updated: 2026-10-27T22:27:07Z
---

# Exact source births and complete scale returns

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L8710_exact_scale_return/_proof|_proof]]: Classify each new source at its first band departure, then close the finite old-boundary graph without dropping mergers or absorption.

***

The [argument](_proof.md) constructs the graph using only the complete
smaller-scale partition and literal arithmetic in the intervening band.
Every discarded component has an actual boundedness certificate. No universal
absorption estimate is assumed.

**Standing.** Author-recorded, tier 0. The identities are proved here; finite
checks illustrate them and detect incorrect boundary or multiplicity handling.
There is no independent verification or proof of an asymptotic upper bound.

## How to verify

Read the [proof](_proof.md). From the repository root, run:

~~~sh
uv run --no-sync python wiki/research/models_computation/moving_scale_hubs/evidence/main.py --scale-only
~~~

The [[research/models_computation/moving_scale_hubs/evidence/_index|evidence index]]
declares all finite domains and exact inputs. Its return graph is checked
against independent complete classification at the larger cutoff.

## Roadmap

The identity has no remaining author-proof gap. The
[[research/models_computation/moving_scale_hubs/exit_returns|whole-target scale-return sketch]]
uses its linear direct price to isolate
[[theory/models_computation/moving_scale_hubs/L8711_reinforced_return_bound/_index|the open reinforced quadratic cost]].
The full coalescing mass is retained; a local contraction is not inferred.
