---
name: research/models_computation/affine_annotation_kill_l127/doors/all_degrees_defeat
desc: |
  OPEN: extend the fixed-modulus AFFINE defeat to EVERY
  finite-modulus-keyed limit representation of p -> N_p, consuming
  the denominator-realization engine (L108, which treats only the
  m = 3 rigs) under L127's three binding caveats: pump same-class
  unbounded d_p along a forced component and show the threshold
  cannot be keyed on p mod M because rho_p grows on a strictly
  different exponential scale.
tags: []
sources: []
status: open
created: 2026-07-23T17:40:00Z
updated: 2026-10-07T21:07:09Z
---

# research/models_computation/affine_annotation_kill_l127/doors/all_degrees_defeat

[[research/models_computation/affine_annotation_kill_l127/doors/_index|..]]

***

**Open** (specified, unstarted from this page's
perspective; an all-degrees annotation-kill claim,
[[theory/models_computation/L109_all_degrees_annotation_kill/_index|L109]],
stands in the area and is owned elsewhere — it kills the FORMULA
reading, polynomial forms of any degree in (j, a_p, val(p)), and
does not discharge the keyed-limit reading this door targets, which
is the same open target as L109's
[[research/models_computation/all_degrees_annotation_kill_l109/doors/keyed_limit_representations/_index|keyed_limit_representations]]
door; this door records the construction as it consumes L108's
engine under L127's caveats).

Goal: extend the fixed-modulus affine defeat to EVERY
finite-modulus-keyed limit representation of the threshold
p -> N_p (the least class element n >= 1 with n d_p > rho_p; for
rho_p >= 0 the least one at or above floor(rho_p/d_p) + 1) —
functions of the signature alone plus limit structure, a class
incomparable with the polynomial forms L109 kills. The specified
route consumes the denominator
realization engine
([[theory/models_computation/L108_denominator_realization/_index|L108]], a
sibling cluster's claim): along any
linear Parikh component of an automatic family with infinitely many
valid words, the denominators d_p meet each residue class they
touch past the floors infinitely often with pairwise-distinct
unbounded values. L108 treats only d = 2^j - 3^a, so the route as
specified covers the m = 3 rigs; for odd m >= 5 it needs an analog
of L108 for 2^j - m^a, which the corpus does not hold.
Binding caveats from
[[theory/models_computation/L127_affine_annotation_kill/_proof|_proof]]
sec. 6: quantify over the REALIZED residue set of the component
only (possibly proper in the admissible set); the parity-prefix
word class is assumed by the forcing clause; and the rho side is
load-bearing (d is sign-blind, so a denominators-only argument
would be unsound against the b = -1 mirror). First move: fix M;
take a component forced by the unbounded-ones clause; pump one
compatible period to get same-class unbounded d_p; show
N_p cannot be keyed on p mod M because rho_p grows
on a strictly different exponential scale — the two-exponential
structure of _proof.md secs. 2-3. Expected artifact: a proof page plus
exact certificates for m in {3, 5}, b = +-1 (the m = 5 leg waiting
on the L108 analog above).
