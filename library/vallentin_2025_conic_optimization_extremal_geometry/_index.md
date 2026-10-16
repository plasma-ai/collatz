---
name: vallentin_2025_conic_optimization_extremal_geometry
title: "Vallentin (2025): Conic optimization for extremal geometry"
desc: |
  Surveys conic optimization bounds for packing: kissing numbers,
  angle-avoiding spherical sets, sphere packing and measurable one-avoiding
  sets, with a section on rounding high-precision numerical SDP solutions to
  exact points of the optimal face; a possible technique for the exact
  certification of the Krasikov-Lagarias k = 11 linear program.
tags: []
sources: []
license: CC-BY-4.0
created: 2026-09-04T09:21:15Z
updated: 2026-10-15T23:40:39Z
---

# Vallentin (2025): Conic optimization for extremal geometry

[[_index|..]]

[[vallentin_2025_conic_optimization_extremal_geometry/vallentin_2025_conic_optimization_extremal_geometry.pdf|vallentin_2025_conic_optimization_extremal_geometry.pdf]]: ...

***

Frank Vallentin, Conic Optimization for Extremal Geometry. arXiv preprint
(2025). arXiv:2510.06960. The held file is arXiv:2510.06960v1 of 8 October 2025.
The arXiv record (https://arxiv.org/abs/2510.06960, read 2026-10-02) names the
Creative Commons Attribution 4.0 license.

This is a survey, not a new-results paper: it explains how conic optimization
(linear, semidefinite and copositive/completely positive hierarchies) gives
upper bounds for four geometric packing problems — the kissing number,
measurable π/2-avoiding sets on the sphere, sphere packing in Euclidean space,
and measurable one-avoiding sets in R^n — by formulating each as an independence
number of a finite or infinite geometric graph and relaxing it through
theta-type bounds over cones such as PSD and the Boolean quadratic cone. Section
1 frames the thirteen-sphere problem as a sentence in the first-order theory of
real closed fields to motivate why automated real-algebraic decision procedures
are impractical and why relaxation hierarchies are used instead; Section 5.4
treats measurable one-avoiding sets and Erdős's conjecture that the measurable
independence density of G(R^2,{1}) is below 1/4. It reports, without improving
it, the interval between Croft's tortoise-on-hexagonal-lattice lower bound
0.22936 and the upper bound 0.2470 of Ambrus, Csiszárik, Matolcsi, Varga and
Zsámboki, whose bound the survey interprets as a completely positive
formulation strengthened by Boolean-quadratic-cone inequalities found by beam
search. The survey also notes that comparatively little work has gone into
lower bounds for one-avoiding sets and that, for the pi/2-avoiding and
one-avoiding problems, the conic bound is tight in no case except the trivial
case of S^1.

Source: <https://arxiv.org/abs/2510.06960v1>.

**Results.**

- Section 5.4: Measurable one-avoiding sets: records Croft's lower bound 0.22936
  for the measurable independence density of G(R^2,{1}) and the 0.2470 upper
  bound of Ambrus-Csiszárik-Matolcsi-Varga-Zsámboki resolving Erdős's conjecture
  that the density is below 1/4.
- Section 1.1: Frames the thirteen-sphere problem as an existential sentence
  over the reals, says that computers of its day are far from able to apply
  Tarski-style decision procedures to it, and so motivates conic relaxation
  hierarchies.
- Table 1 (p. 18): Lists the best known lower and upper bounds on the
  kissing number in each dimension from 3 to 24, updating Table 1.5 of
  Conway and Sloane.
- Section 5.5: Notes the conic framework extends beyond geometric graphs to
  geometric hypergraphs.

## Bears on

**Bears on.** A possible technique, not a consumed result. Section 4.2
describes how computer-assisted bounds of this kind are made exact: a
high-precision interior-point solver returns a numerical point near the
relative interior of the optimal face of a semidefinite program, the LLL
algorithm detects the kernel that face shares, a facial reduction makes the
face full-dimensional in a smaller cone, and the reduced point's entries are
replaced by close approximations in a fixed number field (usually Q or
Q(sqrt 2)) before an exact least-squares solve lands on the face. The survey
calls this a heuristic that works well in practice, says it would be desirable
to understand when and why it succeeds, and cites Monniaux and Corbineau
(2011), Dostert, de Laat and Moustrou (2021) and Cohn, de Laat and Leijenhorst
(2024) for implementations. The open door
[[../wiki/research/g2_divergence/b1/asymptotic_size_floor_l83/doors/exact_lp_certification/_index|exact LP certification of L83's x^0.84 floor]]
asks for an exact rational feasible point of the Krasikov-Lagarias linear
program at k = 11, whose printed data are numeric only; the pipeline, stated
here for semidefinite programs and applying to a linear program as the
diagonal case, is one route to such a point.
[[../wiki/theory/g2_divergence/c2/L58_window_schedule_certificates/_index|L58 (window-schedule certificates)]],
[[../wiki/theory/wall/format/L175_windowed_format_infeasibility/_index|L175 (windowed format infeasibility)]]
and
[[../wiki/theory/g2_divergence/div/L278_welded_lp_feasibility_verdict/_index|L278 (the welded LP feasibility verdict)]]
already rest on certificates found by search and checked in exact arithmetic,
so the survey adds nothing to them; the method would matter where a successor
program of theirs can be solved only in floating point. The survey proves
nothing about these programs, the rounding step can fail, and no claim or lead
cites the source.
