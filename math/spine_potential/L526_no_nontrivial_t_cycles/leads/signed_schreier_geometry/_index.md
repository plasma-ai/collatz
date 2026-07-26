---
name: spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry
desc: |
  Open lead: Kohl's three-involution Collatz group turns reaching one
  into transitivity, and the section map s bijects its orbits on Z
  with the undirected T-components. That exactness is also the
  obstruction: the orbit partition IS the component partition, and
  descent statistics project to undirected T-paths, so neither
  supplies an invariant the dynamics does not already carry.
tags: []
sources:
  - https://doi.org/10.1515/jgth-2017-0012
  - https://stefan-kohl.github.io/articles/collatzgroups.pdf
status: open
created: 2026-07-26T09:23:52Z
updated: 2026-07-26T09:40:56Z
---

# spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry

[[spine_potential/L526_no_nontrivial_t_cycles/leads/_index|..]]

[[spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/evidence/_index|evidence/]]:
Machine evidence for the signed Schreier geometry lead: the
complete residue-class replay of Kohl's identities, the
orbit/component correspondence checks, ball and descent profiles
for G_T and G_5, the negative BFS control, the orbit-count
corollary, and the descent-depth/stopping-time comparison.

[[spine_potential/L526_no_nontrivial_t_cycles/leads/signed_schreier_geometry/orbit_component_theorem|orbit_component_theorem]]:
The section map s bijects G_T-orbits on Z with undirected
T-components; corollaries: at least five G_T-orbits on Z with
equality iff Collatz plus the negative-side analogue, the explicit
five-word G_5 descent set, and the proved descent-depth bound
d(n) <= 3 sigma_T(s(n)) + 1. Lead-language support for the
signed_schreier_geometry entry; tier 0 by construction.

***

**Status: open.**

Kohl's group G_T = <a, b, c> with a = tau_{0(2),1(2)},
b = tau_{1(2),2(4)}, c = tau_{1(4),2(6)} (class transpositions,
each an involution; sources above) is transitive on N_0 exactly when
the Collatz conjecture holds. The third generator is the sign-site:
it is the unique generator whose moduli couple 2 and 3, and it
implements the 3n+1 intertwining. Replacing it by the sign-blind
tau_{0(3),2(3)} gives the control group G_5, which admits a finite
descent set; G_T provably has none (both statements Kohl's).

**The exact correspondence.** Write r(x) = 2x - 1 on 1(3) and
2x - 2 otherwise, with section s(n) = floor(n/2) + 1, so rs = 1 and
the s-fiber over x is {2x - 2, 2x - 1}, exchanged by a. Each
generator moves s(n) by at most one undirected T-edge; Kohl's
f-branches lift every T-edge off 0 mod 6, and r(x)^{ba} = r(Tx)
lifts the residual class. Hence s induces a bijection between
G_T-orbits on Z and undirected components of the shortcut functional
graph of T on Z. The assembled argument with its corollaries is
[orbit_component_theorem.md](orbit_component_theorem.md); every
identity it uses is re-checked as a complete residue-class case
analysis by evidence/main.py.

**Signed calibration.** T never joins a positive to a nonpositive
integer and {0} is a whole component, so components split by sign.
With the T-cycles {1,2}, {0}, {-1}, {-5,-7,-10} and the eleven-point
cycle at -17, and at most one cycle per component of a functional
graph, G_T has at least five orbits on Z -- four meeting the
negative integers, the fourth being {-1,-2}, the fiber over the
T-fixed point 0. Equality holds exactly when the Collatz conjecture
holds and every negative integer reaches one of the three negative
cycles. On the control side the explicit global G_5 descent set is
{a, b, c5, c5 b, a c5}: odd n descend by a, 2(4) by b, 2(3) by c5,
and the residual classes 0, 4 mod 12 by the two length-two words --
an unconditional five-word certificate (word length at most 2, all
n > 0) realizing the descent-set existence Kohl asserts for G_5.

**Why the exactness is the obstruction.** The orbit partition is
literally the T-component partition in lifted form, so orbit
language alone restates the component question. Descent is no
freer: each generator moves s by at most one undirected T-edge, so a
descending word of length l projects to an undirected T-path of
length at most l -- descent statistics are functions of the
fiber-decorated undirected T-graph, data the dynamics already
carries. Quantitatively, the per-step edge lifts cost at most three
letters, giving the proved bound d(n) <= 3 sigma_T(s(n)) + 1 for the
minimal descending word length d(n); so a stopping-time bound would
yield a finite descent set, and Kohl's no-finite-descent-set theorem
transfers back to the classical unboundedness of sigma_T. The
converse comparison is open, and pointwise it is false: every odd n
descends in one step (a: n -> n - 1), so only the envelope
max{d(n) : sigma_T(s(n)) = sigma} is informative -- measured at
2 sigma - 1 through the search radius by evidence/main.py, with no
proved lower bound in sigma. Raw ball growth does not discriminate
either: G_5 balls are larger while their below-seed fraction is
smaller.

**Reformulation grade: stronger.** Transitivity on N_0 is equivalent
to full Collatz (Kohl's theorem; the equivalence's residue tables
are re-verified by the fidelity leg of evidence/main.py), hence
implies [[spine_potential/L526_no_nontrivial_t_cycles/_index|the
L526 cycle kill]] and
[[spine_potential/L529_no_divergent_orbit/_index|the L529 divergence
kill]] at once. As an attack on L526 alone the statement is
therefore stronger, and the bridge obligation is real: until a
mechanism forces a positive periodic component to separate without
first proving both kills, this reformulation is two open problems,
and restating transitivity is not a reduction.

**Upgrade condition.** Exhibit an invariant of the G_T Schreier
graph that (i) separates the three negative cycle components,
(ii) degenerates on the G_5 control, (iii) implies the cycle kill --
and that is not a function of the component partition or of
T-dynamical statistics such as sigma_T, to which the correspondence
reduces descent depth and ball data.
