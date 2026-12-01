---
name: theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/evidence
desc: |
  Exact checks of the finite facts of the proof: the criterion of four
  sets, the integers of the growth argument, the identities of dimension
  one, the two families of integer segments with an adverse member, the
  division test, the loop identities, the four control maps, and a
  search for a counterexample on finite sets of rational parameters.
tags: []
sources: []
created: 2026-12-01T02:11:43Z
updated: 2026-12-01T02:14:21Z
---

# theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/evidence

[[theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/_index|..]]

[[theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/models_computation/weak_proper_interpretations/L13518_signed_affine_low_dimension_obstruction/evidence/main.py

Exit status 0 means every check passed. All arithmetic is exact, in
integers and rationals. With `--quick` the adverse member and the grid
of the last check are smaller.

**What the checks can and cannot show.** The claim is about all real
parameters, and its proof takes limits in the length of the words and
in the depth of the integer families. No finite run tests those. The
run checks what the proof builds on: that the four-tuple of the Setting
obeys its recursion and that its two inequalities are the two
comparisons of the value; that the integers of each construction exist
and are joined by the steps the proof names; the exact identities of
dimension one and of the loops of section 5.5; and the changed
arithmetic on the four control maps. It also confirms the example of
section 4.5: one admissible member of the second family whose
proportion of ones is 30003/155098 and not near one half.

The last check is a direct search for a counterexample. On all 59,049
scalar parameter tuples with entries in `{-2, -3/2, ..., 2}` the value
rises at some `n <= 12`, and on random rational pairs in dimensions two
and three at some small n. A tuple on which the value did not rise
below the limit of the search would not refute the claim, and these
finite sets say nothing about other parameters.
