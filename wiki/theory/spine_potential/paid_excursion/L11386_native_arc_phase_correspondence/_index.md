---
name: theory/spine_potential/paid_excursion/L11386_native_arc_phase_correspondence
title: "L11386: Restricted integer orbits and symmetric arcs with phase"
desc: "An exact eventual arc correspondence retains the residue phase and the original integer's interval."
tags: []
sources: []
id: L11386
statement: |
  Let p,q be coprime integers with 1<q<p<2q, d=p-q, and
  0<=r<d. An infinite positive integer sequence satisfying
  q v_(n+1)=p v_n+r+e_n, e_n in {0,1}, exists if and only if
  some eta>0 satisfies ||eta(p/q)^n||<=1/p eventually and,
  with nearest integers a_n and e_n=1_(eta(p/q)^n-a_n<0),
  q a_n-e_n is congruent to r modulo d at one index of that
  full arc tail. This phase is then constant along the tail.
  The forward correspondence at a given v_0 has
  (d v_0+r)/q <= eta <= (d v_0+r+1)/q.
  Existential shifts are fixed shifts, not horizon-dependent
  changes of the original. No nonexistence assertion is made.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:24:15Z
---

# L11386: Restricted integer orbits and symmetric arcs with phase

[[theory/spine_potential/paid_excursion/_index|..]]

[[theory/spine_potential/paid_excursion/L11386_native_arc_phase_correspondence/_proof|_proof]]: The infinite-tail boundary lemma and the forward and converse phase reconstruction.

***

This is an author-recorded theorem, tier 0. Read the
[complete proof](_proof.md). The
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/_index|native specializations]]
retain the literal block guards and the original's entry cost.

## Verification

The [[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact evidence]]
checks 1,524 finite phase realizations, actual native originals and
terminals, and the finite boundary exception. These tests do not
verify an infinite quantifier. No independent examination is claimed.

## Roadmap

The equivalence has no remaining proof obligation at author standing.
Excluding its phase-constrained positive arc orbits remains open.
