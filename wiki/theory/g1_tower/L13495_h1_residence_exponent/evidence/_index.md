---
name: theory/g1_tower/L13495_h1_residence_exponent/evidence
desc: |
  Certified constants and finite checks for the residence exponent: the
  constants the pages print, the steps of the proof that hold on every
  orbit, the collision chain on stretches of real orbits, the H1 step on
  a formal word that satisfies H1, and controls that fail when a
  hypothesis is dropped.
tags: []
sources: []
created: 2026-11-29T09:30:19Z
updated: 2026-11-29T09:30:19Z
---

# theory/g1_tower/L13495_h1_residence_exponent/evidence

[[theory/g1_tower/L13495_h1_residence_exponent/_index|..]]

[[theory/g1_tower/L13495_h1_residence_exponent/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13495_h1_residence_exponent/evidence/main.py

The full run takes a few seconds; `--quick` reads fewer orbits and
shorter formal words. Exit status 0 means every check passed.

Integers are exact. Real constants are balls at 256 bits, and a
comparison counts only when it is certain for every real number in the
balls.

**What is checked.**

1. The constants of [the claim](../_index.md) and of
   [the proof](../_proof.md): `p`, `q`, `H2(q)`, `s*`, `1/s*`, the
   identity behind `s*`, the root `f*` of `g(f) = 1/2` and the weight
   `mu*`, the price per letter of the finite lemma, and the constants of
   the formal word.
2. The steps that hold on every orbit, on real orbits and exactly: the
   run law, the recursion for the score maximum, the count of
   present-dominated times on every interval, the product formula and
   the bound on the number of odd steps; and, exhaustively for short
   words, that equal parity words give congruent starts.
3. The collision chain on stretches of real orbits: distinct windows,
   the coding inequality, the two counts on every offset class, and the
   final inequality.
4. The midpoint congruences of the finite lemma on real orbits, and by a
   second construction on every pair of six-letter words.
5. The formal word of the proof page at base depth 4000: its schedule,
   its margins and its present-dominated positions, by a direct scan.
6. Controls. At base depth 1000 the same word has present-dominated
   positions of depth at most 2, so the H1 step fails there. On the
   cycle through 1 and 2 the windows repeat and the coding inequality
   fails. For a map without the `3x+1` form, two starts with the same
   parity word are not congruent.

**What is not checked.** The claim itself. No divergent orbit is known,
and on every orbit a computation can follow H1 fails and every stretch
below a ceiling is short, so no run can meet the claim's hypotheses. The
limits taken in the proof, the reduction to the finite lemma and the
finite lemma, which is open, are not checked either. The finite checks
accompany the proof and do not replace it.
