---
name: research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill
desc: |
  Door (open): kill integer realizability of the delta-geometric
  minima towers T-real(m). A kill forces polynomially confined
  spread and collapses the SdW family ceiling m delta^m to m log m
  via the flat-case theorem. L118 proves the joint local layer
  cannot do it -- realizers of every tower exist at every scale --
  so any kill must consume the closure congruence; the live route
  is L118's closure-coupled profile constraint door.
tags: []
sources: []
status: open
created: 2026-07-23T17:10:00Z
updated: 2026-12-04T04:00:22Z
---

# research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill

[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/_index|..]]

[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/rational_towers_and_integer_join/_index|rational_towers_and_integer_join/]]: Four reports beside the tower-kill door, none derived here. Rational
cycles with spread 2^(c sqrt m) pass the divisibility tests at any
prescribed finite set of primes, at every rotation; a second reader
judged that this stands. In one range the kill reduces to one
candidate integer at a halfway cut, with an exact criterion and two
finite failures. A divisibility between two circuits of one orbit
extends a display of L1450. A table of the reach of a ceiling
against a floor.

***

**Status: open.**

**The question.** Part A localizes the exponential-in-m character of
the SdW ceiling family in exactly one object: the real-admissibility
of delta-geometric minima towers, the profile family T-real(m). Can
integer T-cycles be shown NOT to realize such towers -- any bound
R <= m^c on the minima spread of a nontrivial positive cycle? By the
flat-case theorem, such a kill converts the family ceiling
m delta^m to K = O(m log m) outright.

**Why not a sharper chaining estimate.** Simons-de Weger's own
assessment (Sec. 8, p. 16) is that the chained ceiling is close to
sharp for the worst case: "at best we expect that the factor m c_m
may be improved to a constant, but the exponential dependence on m
in the term 2^{-((delta-1)/(delta^m-1))K} seems unavoidable." Within
the real-variable frame the worst case IS the delta-geometric tower;
the only way past it is to show integer cycles cannot realize it --
this door, not a better Lemma 7.

**What is already closed.** The kill cannot come from the joint
local layer: [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]
proves that the conjunction of all m run conditions, gap
coordinates, and interior descent exactness (trailing run >= e_m) is
exactly one congruence class mod 2^{n(w)}, and that every circuit pattern -- ascending towers
included -- is realized by integer orbit segments at every scale,
with no spread bound even m-dependently. The Archimedean layer is
equally blind (L5), and the identity layer holds word-universally
([[theory/g0_cycles/L117_rotation_identity_catalog/_index|L117]]).

**The live route.** Whatever kills towers must consume the cyclic closure -- the
divisibility D(w) | rho(w) that selects the one forced solution and demands it
be a positive integer in the size window. That residual object is recorded once,
on
[[research/g0_cycles/joint_local_blindness_l118/doors/closure_coupled_profile_constraint/_index|L118's
closure-coupled profile constraint door]]; this door is the ceiling-side reading
of the same opening, not a second object. A partial kill (R <= f(m) for any
subexponential f) already improves the family ceiling proportionally -- the
flat-case proof runs verbatim with log_2 R = log_2 f(m).

[[theory/g0_cycles/L13501_subexponential_odd_step_ceiling/_index|L13501 (tier 0) removes the exponential base from the ceiling without a tower kill]]:
it gives ln K < 1070 m / ln(2 + m), and for the spread only
log_2 R <= exp(O(m / ln m)), which is not a partial kill in the sense
above.
[[theory/g0_cycles/L13550_deepest_half_crossing_ceiling/_index|L13550 (tier 0) lowers the constant 1070 to below 49 at large m, and is below m ln(log_2 3) from ln m >= 159]];
it gives no more for the spread.

**Reports beside this door.**
[[research/g0_cycles/sdw_ceiling_anatomy_l116/doors/tower_kill/rational_towers_and_integer_join/_index|A page of reports restates four working results that bear on this door, none derived there]]:
rational cycles with `log2 R` of order `sqrt m` that pass the test of
D(w) | rho(w) at any prescribed finite set of primes, at every
rotation, which a second reader judged to stand; a reduction of the
kill, for cycles with at most two odd steps per circuit on average
and height at least `m^(1/3)`, to one candidate integer at a halfway
cut, with an exact criterion and two finite failures; a divisibility
between two circuits of one orbit that extends display (1) of the
proof of L1450; and a table of how far a ceiling against a floor can
reach.
[[research/g0_cycles/cycle_completion_separation/_index|A second page reports the separation of the completions of a cycle word, which leaves that one candidate]].
For cycles whose circuits are all `110` or `10`,
[[research/g0_cycles/binary_circuit_tower/_index|the pages on the binary circuit tower report what restricts an integer closure for every order of the letters, and the one case those reports leave]].
