---
name: theory/g1_tower/L10442_integer_companion_cut
title: A paid integer companion for every complete carry
desc: Cutting a complete carry at its denominator-clearing odd step produces a terminating integer 3x-minus-1 trajectory and a logarithmic correction.
id: L10442
statement: |
  Let w be a finite binary word starting and ending with 0, with length
  G, odd count o, and Car(w)=S=3^e C, where 3 does not divide C.
  If e>=o, the shortcut 3x-1 trajectory from z=3^(e-o) C+1 follows w
  and first hits 1 at time G. Put T=log2(3^(e-o) C/(3^(e-o) C+1)).
  If e<o, cut immediately after the (o-e)-th odd letter, at length j,
  and put B=Car(w[0:j]), H=C+2^j-B. Then C>B, 2^j divides C-B,
  H>=2^(j+1), and the shortcut 3x-1 trajectory from H/2^j follows
  the suffix and first hits 1 at its end. Put T=log2(C/H).
  In both cases log2(S)-G=T+Lambda, where Lambda is the sum of
  -log2(1-1/(3z)) over the odd states of that integer trajectory.
  If ell=o in the first case and ell=e in the second, then
  0<=Lambda<=(1/6)log2(3ell+1). In the first case -1<=T<0 and
  S^6<(3o+1)2^(6G). In the second T>-1 and
  (3^e H)^6<=(3e+1)2^(6G); T need not be bounded above.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T15:31:21Z
updated: 2026-10-28T15:31:21Z
---

# A paid integer companion for every complete carry

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L10442_integer_companion_cut/_proof|_proof]]: A rational negative trajectory becomes integral at an exact cut; distinct odd states bound its remaining multiplicative correction.

***

Here $\operatorname{Car}(w)=\sum_{j:w_j=0}
2^j3^{\#\{i>j:w_i=1\}}$. The companion map is
$z\mapsto(3z-1)/2$ at odd $z$ and $z\mapsto z/2$ at even $z$.
All logarithms are base two. The result constructs a finite trajectory;
it assumes no general convergence theorem for this map.

The [[theory/g1_tower/L10442_integer_companion_cut/_proof|proof]]
is author-recorded, tier 0. The
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/evidence/_index|exact evidence]]
checks every boundary-zero word through length 15 for the full cut,
the integer-start face through length 18, and complete normalized actual
positive-integer rows. Its multiplier-five check uses the correct companion
$z\mapsto(5z-3)/2$, not $z\mapsto(5z-1)/2$.

## Roadmap

The finite companion theorem is proved at author standing. Relating the
separate companions to the one original positive source remains open in the
[[research/spine_potential/g1_tower_kill_l527/raw_stretch_ancestry/_index|cumulative charge sketch]].
