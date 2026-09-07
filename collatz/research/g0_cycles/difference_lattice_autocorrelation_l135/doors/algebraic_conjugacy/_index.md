---
name: research/g0_cycles/difference_lattice_autocorrelation_l135/doors/algebraic_conjugacy
desc: |
  Door (walled): make the K rotations of a T-cycle conjugates of ONE
  algebraic object -- a polynomial dynamics frame or functional
  equation -- so a height-based input applies once with
  m-independent heights. Three implementations terminate: polynomial
  dynamics (2-adic contraction bars Z[X]), the gap-graded
  multi-Moebius system (the grading IS the word), the difference
  lattice itself (per-pair bounds trivially true). None of these
  implementations supplies the desired object; ascent control remains open.
tags: []
sources: []
status: walled
created: 2026-07-23T16:30:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g0_cycles/difference_lattice_autocorrelation_l135/doors/algebraic_conjugacy

[[research/g0_cycles/difference_lattice_autocorrelation_l135/doors/_index|..]]

***

**Status: walled.**

**The approach.** The rotation catalog (L117) leaves one algebraic
door on the cycle side: realize the K odd cycle elements -- the K
rotations of one closed word -- as conjugate solutions of a single
algebraic object, so that a height-based input (a lower bound on
heights of solutions of one equation) applies once, with heights
independent of the run count m. Three implementations, each run to
termination.

**Implementation 1: polynomial dynamics.** The odd cycle elements
are distinct, so there is a unique interpolant c in Q[X] of degree
at most K - 1 with c(y_j) = y_{j+1} cyclically: every T-cycle IS a
polynomial cycle of its interpolant. The classical polynomial-cycle
theorem (Narkiewicz school) says a polynomial with INTEGER
coefficients has no cycle in Z of length >= 3. [Self-contained
proof: with d_i := y_{i+1} - y_i, integrality of c gives
(a - b) | (c(a) - c(b)), so d_i | d_{i+1} cyclically, forcing all
|d_i| equal to some d > 0; if two consecutive steps had opposite
signs then y_{i+2} = y_i, impossible for K >= 3 with distinct
elements; so all signs agree and 0 = sum_i d_i = +-K*d,
contradiction.] The wall: c in Z[X] fails STRUCTURALLY for T.
Inside any 1-run of length >= 3, consecutive differences of cycle
elements have ratio exactly 3/2 (the odd step multiplies same-gap
differences by 3/2^g), so d_i | d_{i+1} already fails there --
machine witnesses on the orbit 7 -> 11 -> 17 and on the -17 cycle's
-17 -> -25 -> -37 in `evidence/main.py`. Consistency check: the
K = 2 cousin cycle (-5, -7) has interpolant c(X) = -X - 12 in Z[X],
exactly what the theorem permits at K = 2. Named obstruction: the
odd step 2-adically contracts the difference lattice wherever gaps
agree; no Z[X]-dynamics frame exists for T-cycles.

**Implementation 2: the gap-graded functional equation.** Grade the
odd elements by gap a := v_2(3y + 1); let Y_a be the elements with
gap a, K_a := |Y_a|, and P_a := prod_{y in Y_a} (X - y). On Y_a the
odd-to-odd step is the single Moebius map s_a(y) = (3y + 1)/2^a, and
closure makes the step permute the multiset of odd elements, giving
the exact multi-Moebius system P(X) = prod_a (3/2^a)^{K_a} *
P_a((2^a X - 1)/3) with P = prod_a P_a, sum_a K_a = K, and
sum_a a*K_a = n. The wall: evaluation at rational points reproduces
the rotation identities already cataloged (L117); the coefficient
system is a re-coordinatization with MORE unknown integers (the P_a
coefficients), whose heights grow with the run profile; and the
genuinely 2-adic content -- each Y_a lies in a single class mod
2^{a+1} -- is cylinder data, profile-blind without closure (L118).
The single-grade case (one a: the flat word) is the honest
one-Moebius functional equation, which is exactly the solved flat
territory. Named obstruction: the grading -- which K_a, which
pairing -- IS the word; the functional system is word-indexed, never
word-free, so no m-independent-height object appears.

**Implementation 3: the difference lattice itself.** Part A of the
claim is the one genuinely new closure-coupled object this door
produced: the 2-adic metric of the element set equals the word
autocorrelation. The wall: (1) per pair, 2^{A_ij} <= |y_i - y_j| is
trivially true for ANY distinct integers (a nonzero multiple of 2^A
has absolute value at least 2^A), so no summed variant -- in
particular comparing v_2(disc P) = 2 sum A_ij against
log_2 |disc P| -- can ever produce a contradiction by itself.
(2) The only non-vacuous shape is word-FORCED agreement against
window-ALLOWED sizes, whose strongest available instance is exactly
Part B (equal-run separation), whose window crossing is exactly
Part C -- the ceiling shape again, saturating at ascent control.

**The wall, summarized.** Each implementation terminates in an already-mapped
blind layer -- 2-adic contraction, cylinder data, or per-pair triviality -- or
at the missing ascent-control inequality. No conjugacy or functional-equation
structure with m-independent heights exists along any of the three
implementations. The brick is partly theorem (the locality barrier is L118; the
Z[X] exclusion is the inline polynomial-cycle theorem plus the 3/2-ratio
witness) and partly the recorded termination of the implementations themselves
-- a prose judgment, warranted by the analysis above, not by a walling claim.
The examined implementations leave the
[[research/g0_cycles/difference_lattice_autocorrelation_l135/doors/ascent_control/_index|ascent_control]]
door open. This analysis does not exclude other algebraic constructions.

**Wall non-re-entry.** Implementations 1 and 2 involve no S-unit
recast, no elimination of the unknown integer, and no
finitely-generated-group frame -- this door does not re-enter the
transcendence wall; Part B lives on the 2-adic run-start side, not
the prime-divisor side of 2^n - 3^K.
