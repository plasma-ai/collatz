---
name: theory/g1_tower/L3195_h1_subpolynomial_carry
desc: Grouping complete pd gaps and summing over distinct integer odd parts gives a subpolynomial carry ceiling under H1.
tags: []
sources: []
id: L3195
statement: |
  Let x_t be the divergent shortcut-3x+1 orbit of one positive integer M,
  Y=M+1, y_t=x_t+1, P_t=3^{number of odd steps before t}/2^t, and
  Omega_t=y_t/(Y P_t). A time t is pd when
  3 v_2(y_t)-2t=max_{s>=t}(3 v_2(y_s)-2s). Assume H1: the depths
  at all sufficiently late pd times exceed every fixed bound.
  If t_n is the zero-indexed n-th odd time, then for every epsilon>0
  there is C_{M,epsilon} with Omega_{t_n}<=C_{M,epsilon}(n+2)^epsilon.
  In particular the complete carry-kernel width b_{Y,n,N} is at most
  Y C_{M,epsilon}(n+2)^epsilon, uniformly in N>n. At each rank-two
  image, every primitive integer z with ell_Y(z)=Yz_1+z_2!=0 satisfies
  2^{v_2 ell_Y(z)}/h_{n,N}(z)<=Y C_{M,epsilon}(n+2)^epsilon,
  where h is the full content-normalized quotient gauge of L3184.
status: proved
tier: 0
depends_on: [L577, L1453, L3181, L3184]
created: 2026-10-26T20:10:00Z
updated: 2026-10-31T20:58:55Z
---

# theory/g1_tower/L3195_h1_subpolynomial_carry

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L3195_h1_subpolynomial_carry/_proof|_proof]]: Grouping complete pd gaps and summing over distinct integer odd parts gives a subpolynomial carry ceiling under H1.

[[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/_index|evidence/]]: Focused carry-to-width reading, exact finite normalization fixtures, and retained source subjects.

***

**Standing.** Author-recorded proof, tier 0. The [proof](_proof.md)
is complete at the stated scope; the finite checks are author evidence,
not an independent verification of the infinite argument.

The [[theory/g1_tower/L3195_h1_subpolynomial_carry/evidence/verify/carry_width_reading|focused carry-to-width reading]]
checks this upper-bound argument and the normalization of a stronger
constant ceiling conditional on L6000's author-recorded reciprocal bound.
It preserves the nonzero-evaluation exception and the rational-lattice
convention; it awards no tier and supplies no cofinal lower gain. The
L3184 statement now explicitly requires a full lattice compatible with its
rational structure; the broader examined wording is preserved in the
frozen subject, and that qualification changes neither this proof nor
the report's stated scope. The L6000 statement now names its natural-log
carry convention, and its card adds attribution and standing prose; the
examined text is preserved in the frozen subject, and these changes touch
neither the L6000 proof, nor the reciprocal-sum clause and the step
ln(1+u)<=u that this reading uses, nor the report's stated scope.

**Dependency roles.** [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 supplies recurrent pd anchors, their exact run law and tending clearance]].
[[theory/g1_tower/L1453_pd_exit_mass_uniformity/_index|L1453 identifies the next pd anchor and bounds its full arrival gap]].
[[theory/g1_tower/L3181_weighted_carry_ceiling/_index|L3181 supplies the original-prefix evaluation inequality]], and
[[theory/g1_tower/L3184_primitive_quotient_width/_index|L3184 identifies its full-content optimum with the quotient gauge]].

The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/_index|integer-carry sketch]] states how this result
changes the remaining primitive-height problem and what it does not prove.

## How to verify

Read the proof and the [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/_index|exact finite coverage and controls]].
From the repository root, run:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/integer_ceiling/evidence/main.py
```

## Roadmap

The ceiling is proved at tier 0. A cofinal nonzero gain of any fixed
positive power of $n$ would contradict this bound. Under the stronger
conditional constant transfer, unbounded gain already suffices. Neither
lower supplier is established.
