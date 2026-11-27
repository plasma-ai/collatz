---
name: theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation
title: "Complete signed exit cancellation and its finite-certificate consumer"
desc: "Actual forward mergers give monotone local upper bounds; a uniform subcubic cancellation ceiling would supply the complete critical Green estimate."
id: L5286
statement: "Fix a block length m>=1 and either ternary sign. For masks vanishing at 1, expand the unrestricted auxiliary block as g(x)(h-P^m h)(x)=sum_n d_{x,m}(n)f(n), with finite support. For K above that support and all intermediate auxiliary states, group these signed coefficients by the actual first exit from [1,K), killing internal cycles, and let C_m(x,K) be the sum of positive grouped coefficients. Then g(x)(r_m^H(x))_+<=C_m(x,K) whenever H>=K, and C_m is nonincreasing as K increases. For fixed m, the assertion that every x>=2 has some finite K with C_m(x,K)=0 is equivalent to boundedness of all positive integer orbits. If such ceilings can be chosen <=C(x+1)^alpha for fixed 1<=alpha<3 and C>0, then U_{m,+}(R-1,R^3)=O(log R R^(-3/alpha))=o(1/R). No uniform cancellation-ceiling hypothesis is established here."
status: proved
tier: 0
depends_on: [L5449, L5979]
created: 2026-10-27T11:15:00Z
updated: 2026-10-27T18:55:49Z
---

# Complete signed exit cancellation and its finite-certificate consumer

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_clocked|_clocked]]: A first-turn rewrite can have zero-clock loops; positive-clock transport repairs that loop but does not contract every signed packet or size potential.

[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_coalescence|_coalescence]]: A ternary first-turn identity couples a source to a smaller integer; a terminating packet rewrite retains the exact unpaid roots and their complete futures.

[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_history|_history]]: Keeping complete paths makes finite zero-certificate search complete; disjoint original-source triples cancel, but their residual need not renew.

[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_profiles|_profiles]]: Whole-vector halving and odd-image formulas expose the residual; one-run partners and smaller positive-cone closure have precise limitations.

[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_proof|_proof]]: A deterministic positive-part contraction retains whole futures and connects finite cancellation certificates to the complete spatial sum.

[[theory/models_computation/moving_scale_hubs/L5286_signed_exit_cancellation/_reserve|_reserve]]: A zero positive certificate cannot be negated for free; exact incremental and common-exit identities retain the negative charge needed by a valid repair.

***

The [proof](_proof.md) gives the exact local operation, its complete consumer,
and two disjoint affine cancellation families. All implications are
author-recorded, tier 0. Their uniform hypotheses remain open; neither a
boundedness theorem nor a keystone is claimed.

The [whole signed profiles](_profiles.md) give the exact delayed merger
credit, all halving-chain coefficients, the first odd-image asymptotic,
an inverse-run family and its scoped coverage limitation. The full residual
still needs a complete weighted estimate. The
[[theory/models_computation/moving_scale_hubs/L5297_complete_weighted_residual/_index|one-step dyadic occupation consumer]]
removes the logarithmic loss for that one-step vector; it does not alter the
fixed-block statement above. The
[[theory/models_computation/moving_scale_hubs/L5298_finite_prefix_certificate/_index|finite-prefix maximum implication]]
states the distinct quantitative consequence of supplied zero ceilings.

The [signed reserve and common-exit comparisons](_reserve.md) price both
orientations and expose a finite negative core that an isolated cheap
comparison leaves unpaid. The
[variable-length coalescence construction](_coalescence.md) gives exact
smaller-source path equalities and applies them to the whole signed packet.
Its terminal roots retain their complete futures; a joining-height bound
is not an upper bound on those futures. These supporting lemmas also have
author standing only and supply no uniform ceiling.

The [clocked first-turn analysis](_clocked.md) distinguishes a zero-clock
rewrite loop from an actual cycle. The [actual-path search](_history.md)
keeps every certificate path and proves completeness as a search for any
existing finite zero certificate. It also gives disjoint ternary triples
with distinct original negative sources and full-source counterexamples
to immediate or three-round credit. Its surviving unit packets still need
bounded-component absorption or another global argument. These are
author-recorded supporting results, not an all-state success theorem.

## Roadmap

The packet-only evidence mode recomputes the reserve, rational-dual,
coalescence and terminal-packet witnesses. The
[[research/models_computation/moving_scale_hubs/packet_transport|current packet argument]]
states the remaining credit and absorption supplier, including actual unit
packets, and the distinct affine-pair alternative frame. The evidence mode
`--history-only` checks the path graphs, complete signed replays, original
source memberships and disjoint matching witnesses.

The signed operations and conditional implications have author standing.
Their all-scale arithmetic upper supplier is open. The evidence command
with `--residual-only` checks the profile and delayed-merger witnesses;
`--density-only` retains the original fixed-block construction checks.

**Dependency roles.**
[[theory/models_computation/moving_scale_hubs/L5449_spatial_escape_resolvent/_index|L5449]]
supplies the auxiliary normalization and finite complete stopping bound.
[[theory/models_computation/moving_scale_hubs/L5979_fixed_block_cost_consumer/_index|L5979]]
supplies positivity of some fixed block charge under an unbounded orbit and
the critical upper-bound consumer.

The [[research/models_computation/moving_scale_hubs/signed_cancellation|research argument]]
records tested positive and negative exit fibres, literal failures of two
linear ceilings, and the remaining uniform-construction gap. The
[[research/models_computation/moving_scale_hubs/evidence/_index|finite evidence]]
retains original source multiplicities throughout. It is not independent
verification or a proof of any asymptotic upper bound.
