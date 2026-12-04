---
name: research/models_computation/annular_gluing
title: "Annular gluing with exact integer ports"
desc: "A whole-C proof sketch with a proved conditional non-return payment and an open bound on cumulative return corrections."
tags: []
sources: []
created: 2026-10-26T06:28:43Z
updated: 2026-10-28T14:27:56Z
---

# Annular gluing with exact integer ports

[[research/models_computation/_index|..]]

[[research/models_computation/annular_gluing/affine_exchange|affine_exchange]]: Two anchored center forms give a resultant constraint; a cumulative exchange-cost bound remains open.

[[research/models_computation/annular_gluing/annular_geometry|annular_geometry]]: Naive gluing, fixed-label payment, and first-return order fail at explicit integer witnesses.

[[research/models_computation/annular_gluing/coupled_payment/_index|coupled_payment/]]: One-original reserves, a stopped falling-tail extension, binary clock obligations and exact real-window reductions with uniform escape still open.

[[research/models_computation/annular_gluing/evidence/_index|evidence/]]: Deterministic integer screens for exact charts, finite envelopes, center transport, and the retained obstruction families.

[[research/models_computation/annular_gluing/finite_horizon/_index|finite_horizon/]]: A whole-conjecture sketch with exact unpaid costs, a refuted rate-three supplier, and open rank-descent and global cost estimates.

[[research/models_computation/annular_gluing/renewal_and_infinity|renewal_and_infinity]]: Immediate deep renewal, rational and non-atomic shadow models, and the exact limitation of the empirical escape reformulation.

[[research/models_computation/annular_gluing/separation_obstructions|separation_obstructions]]: Exact burst paths refute additive depth/unit, affine depth, and additive ternary-quotient potentials.

[[research/models_computation/annular_gluing/shadow_corrections|shadow_corrections]]: Exact center transport loses compatibility under scalar selection; tested normalization and rebate repairs do not glue.

***

The target is that every positive integer reaches 1 under Collatz.
The frame here is deterministic first-exit elimination on actual positive odd
integers. The target remains open. A finite chart is not a global potential,
and none of the results below is presented as a proof of the conjecture.

## Exact addresses and the proof sketch

Write

\[
S(n)=\frac{3n+1}{2^{v_2(3n+1)}},\qquad
j(n)=\lfloor\log_2 n\rfloor,\qquad
D_j=[2^j,2^{j+1})\cap(2\mathbb Z+1)
\]

on positive odd integers. For a finite chart, let \(\tau(n)\) be the first
exit time from \(D_{j(n)}\) and \(E(n)=S^{\tau(n)}n\) its actual exit address.
Set \(\tau(1)=0\), \(E(1)=1\). An interior cycle is retained as an obstruction,
not assigned a finite exit time. A chart with no cycle visits distinct integers,
so \(\tau(n)\le 2^{j(n)-1}\) for \(n>1\).

Starting at a port p, concatenate charts whose exits are upward, stopping at
the first chart whose exit is downward, or at 1. If this climb is finite,
write q(p) for its final port and L(p) for its total number of odd-map steps.
Thus L(p)=0 and q(p)=p when the chart at p already exits downward.
Upward exits for S are skip-free in the annular index. A downward port p in
D_J, with e=E(p), is a non-return when h=j(q(e))<J, and a return when h>=J.
These definitions concern one actual positive integer trajectory.

A real-valued V bounded below with V(n)>=1+V(S(n)) for every n>1 proves
the target by telescoping. Conversely, the hitting time is such a V if the
target holds. This is an equivalent criterion, not a weaker milestone.

1. **Local charts.** Conditional on no cycle inside one annulus, every chart
   is finite with the distinct-state bound above. Part (i) of
   [[theory/g0_cycles/L368_locked_block_exclusion/_index|L368 supplies the author-recorded exclusion of a single-annulus cycle]].
   Its tier is 0. The finite-domain formulation below can instead retain
   cycles explicitly and does not need this premise to be defined.
2. **Exact elimination.** Set V(n)=tau(n)+beta(E(n)) and V(1)=beta(1).
   Internal chart edges then have exact unit decrease. At an exit into p,
   the remaining inequality is beta(p)>=tau(p)+beta(E(p)). A lower-bounded
   beta satisfying all these inequalities would prove the target.
3. **Finite non-return payment.** [[theory/models_computation/annular_gluing/L5000_cardinality_escrow/_index|L5000]] proves the uniform
   cardinality escrow. It pays upward transitions and all non-return drops,
   conditional on finite charts and climbs. [[theory/models_computation/annular_gluing/L5006_fixed_linear_escrow_obstruction/_index|L5006]] shows why
   a fixed price per lost annulus is insufficient even for non-returns.
4. **[GAP 1: global gluing.]** Pay the exact positive return deficits while
   retaining a finite value and a lower bound. Infinite climbs must also be
   excluded or handled. [[theory/models_computation/annular_gluing/L5001_anchored_boundary_tightness/_index|L5001]] makes this obligation precise
   through increasing finite domains: the envelope at each fixed starting
   integer must stay bounded. This remaining condition is equivalent to the
   original target, and is not claimed as a weaker keystone.
5. **Telescoping.** A bound completing step 4 would supply the global V and
   terminate every odd trajectory; an even start first divides to an odd one.

This is an editable whole-conjecture sketch. No random exit law, density,
independent word choices, or 2-adic point replaces the one integer orbit.
Positivity supplies lower bounds; exact valuations and integer carry
identities supply compatibility between successive charts.

## What the gluing attack establishes

The uniform non-return repair is a held conditional result. All tested
returns still have positive deficits. Full finite-domain elimination absorbs
every finite interior return, but has no proved bound as the domain expands.
[[research/models_computation/annular_gluing/annular_geometry|The exact port tests]] preserve the naive failure at
7->11, the fixed-residue obstruction, the control cycles, and the failure of
cyclic order and injectivity for first-return maps.

The [[research/models_computation/annular_gluing/renewal_and_infinity|shadow-renewal analysis]] gives an actual
same-annulus return with arbitrarily deep immediate renewal. It also shows why
a finite catalogue of negative cycles does not cover low-rate boundary
measures. The affine error in the odd map cannot be dropped when unit descent
is needed.

[[theory/models_computation/annular_gluing/L5002_integral_shadow_transport/_index|L5002]] transports a negative integer center exactly through
every actual return, but spends one ternary compatibility digit per step.
[[research/models_computation/annular_gluing/shadow_corrections|The correction tests]] separate this true identity
from scalar gluing. [[theory/models_computation/annular_gluing/L5004_center_height_rebate_pole/_index|L5004]] rules out an unbounded center-height
rebate, and [[theory/models_computation/annular_gluing/L5005_carried_center_gluing/_index|L5005]] refutes a finite whole-block repair.
[[theory/models_computation/annular_gluing/L5003_unbounded_additive_logarithmic_delay/_index|L5003]] implies that even a bounded correction to an arbitrary
finite scalar precision gauge cannot suffice. These obstructions do not
cover all unbounded full-address corrections.

The [[research/models_computation/annular_gluing/separation_obstructions|finite burst certificates]] also rule out
additive depth/unit ranks, unit-dependent affine depth ranks, and additive
ranks on the exact ternary quotient. A replacement must retain interactions.

## Named missing input and next construction

The attempted arithmetic supplier stalls at **paid exchange of compatible
centers**. An unrestricted terminal optimizer may not pull back integrally.
There is no bounded selector loss, and nonempty integer center sets cannot
be perfectly closed under every predecessor path. The pointwise finiteness
of a local repair does not imply the boundary inequality.

The [[research/models_computation/annular_gluing/affine_exchange|coupled affine-form construction]] retains two
center forms and their common original integer, using their exact resultant
to constrain simultaneous ternary bonuses. Its identities and control tests
are proved; a bound on the cumulative unpaid exchange costs is open. The
construction has not supplied anchored boundary tightness.

The [[research/models_computation/annular_gluing/finite_horizon/unit_carry/_index|finite-window replacement]]
specifies the true unpaid cost and reduces a sufficient global bound to
an open integer rank predicate. Uniform word-information estimates and
a finite core interface are proved at author standing. Primitive
periodic height and real-interval repairs meet an exact compact
counterexample to their relaxed coverage; the unresolved input is a
uniform bound on the least positive source residue of the literal carry
word. The global cost series remains convergence-equivalent.

## Controls and scope

For the odd 3n-1 map, the cycle 5,7 obstructs local charts, while the cycle
through 17 obstructs global payment. The odd 5n+1 cycles through 13 and 17
also obstruct payment. Exact failed inequalities are retained with the
claims and the [[research/models_computation/annular_gluing/evidence/_index|rerunnable finite evidence]]. All new
closed claims are author-recorded, tier 0. No solution, independent review,
formal proof, or strict weakening of the target is claimed.
