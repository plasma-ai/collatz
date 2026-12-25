---
name: theory/spine_potential/L15000_depth_count_threshold_one_half/evidence
desc: |
  Exact checks of steps of the proof: the constants, the exponent of the
  count at explicit sizes, the side branch, the shortened starts, the
  construction on planted lists whose surplus is just enough, and the
  number of targets in the double count. The claim is asymptotic and
  no instance of it is tested.
tags: []
sources: []
created: 2026-12-24T08:49:58Z
updated: 2026-12-24T08:49:58Z
---

# theory/spine_potential/L15000_depth_count_threshold_one_half/evidence

[[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|..]]

[[theory/spine_potential/L15000_depth_count_threshold_one_half/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
      wiki/theory/spine_potential/L15000_depth_count_threshold_one_half/evidence/main.py

Exit status 0 means that every check passed. All arithmetic is in
integers and fractions, and the sampled paths come from a fixed seed.
The run takes about ten seconds. With `--quick` the ranges are smaller
and it takes about a second.

1. **The constants.** `4 - 9/a = 1/16` at `a = 16/7` and more above it;
   `9/4 < 16/7 < 7/3`; `4j - 9g >= j/16` exactly when `16g <= 7j`;
   `1 - tau` exceeds the two exponents of L13529(b) at 999 values of
   `tau`; the exponent `H_0 + 2^27 = 3884217728 < 2^32` of the constant
   of L13795; and `27 < 32`, which gives the clock `3 log2 X`.
2. **The count at explicit sizes.** At `tau = 1/2`, three values of
   `eta` and roots of `10^11` to `10^18` bits, the bound (11) of the
   proof is computed with the constant of L13795. It rises to
   `1 - tau/eta` and passes `21/64`. With the count of L5432 it stays
   below `21/64`. A root of `10^9` bits is too small for the condition
   `2^(H-1) >= D v`.
3. **The side branch.** For every odd `y < 2000` prime to 3: the two
   parents, their size, and that at most one is periodic. For
   `Y = 1, 6, 31, 100`: the branch has `2^r > Y` distinct members, no
   odd `x <= Y` meets two of them, and one is met by none.
4. **The shortened starts.** For every `H <= 19`, over all odd
   `x < 2^(H-1)`: the shortened start is prime to 3 and below `2^H`,
   and at most H of the x give the same one.
5. **The construction on real orbits.** Twelve planted lists of 1080 to
   2100 odd terms, made of runs of 3 and 2 odd terms with one gap after
   each, pass at the slope 3, 5/2 or 7/3 and not at a slope 1/20 higher.
   Three of them follow a run of 120 odd terms, so that the first root
   moves down to the start of that run. At the last root 40 predecessor
   paths are taken. Every second path has a gap at each arc, all the
   arcs that (10) of the proof allows, and a start of nearly `2^(H-1)`.
   For each head the program checks that no state repeats, that every
   suffix has a positive score, that `16 G <= 7 j`, and that every term
   has more than `3/5` of the bits of the head. These checks are tight:
   three more arcs with a gap break `16 G <= 7 j`, a longer path breaks
   the suffix scores, and both are run as controls. A last control is a
   list that runs around the cycle of 1, which the test for a repeat
   rejects.
6. **The targets of the double count.** For every real V from 6 to
   `10^5`, at least `max(V/3 - 1, V/6)` odd integers up to V are prime
   to 3. This is the lower side of the count in section 7 of the proof.

**What the run does not show.** Clauses (a) and (b) start from a slope
that fails, and none is known, so no instance is tested. The heads of
check 5 are not counted by `D_tau`: their lists are shorter than 16 odd
terms per bit, and the paths are sampled rather than supplied by L13795.
The input L13795 is taken as stated and is not tested. The upper side of
the double count is not run: a start meets one term at each clock, so
such a check could not fail. The limits in sections 5 and 7 are proved
on paper only.
