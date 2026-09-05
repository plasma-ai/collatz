---
name: theory/wall/drift/L64_zero_state_carry_defect/_proof
desc: |
  Proof of L64 (zero-state carry defect): (i) by the 2-adic
  conjugation T_-(x) = -T_+(-x) and the exact affine form of l
  Terras steps on a residue class; (ii) by counting the two rigs'
  refined sets through the involution psi; (iii) by the order
  argument on 3^a === 1 (mod 2^j); (iv) by exhaustive exact
  computation, carried by the machine evidence.
tags: []
sources: []
created: 2026-07-23T20:35:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/wall/drift/L64_zero_state_carry_defect/_proof

[[theory/wall/drift/L64_zero_state_carry_defect/_index|..]]

***

Notation as in the statement: T_eps is the Terras map of sign eps,
state_l^eps(s) = (3^{a_l(s)}, T_eps^l(s)) on residues s in
[0, 2^l), S_eps(l) the reachable-state set, S' = S_+(l) \ {(1,0)},
psi(A, u) = (A, A - u).

## (i) Mirror algebra

The two rigs are conjugate by negation on the 2-adics: for every
x in Z_2, T_-(x) = -T_+(-x) (even x: x/2 = -((-x)/2); odd x:
(3x - 1)/2 = -((3(-x) + 1)/2), and -x is odd iff x is). Iterating,
T_-^l(s) = -T_+^l(-s), and since negation preserves parity at every
step, the parity path of s under T_- equals that of -s under T_+;
hence a_l^-(s) = a_l^+(-s mod 2^l).

The zero input is special: both rigs fix 0 through l even steps,
giving the state (1, 0) in each. Moreover (1, 0) is the *unique*
state of either rig with first component 1: A = 1 iff a_l = 0 iff
the path is all-even, which forces the input residue 0 (any other
all-even residue class would contain an odd value before depth l is
exhausted — an input residue s != 0 has some bit set, and the step
consuming that bit branches odd).

For 0 < s < 2^l put r = 2^l - s in (0, 2^l), so that
-s = r + 2^l(-1) in Z_2. The exact affine form of l Terras steps on
the residue class of r (each step consumes one input bit) is
T_+^l(r + 2^l t) = 3^{a_l(r)} t + T_+^l(r) for all t in Z_2; with
t = -1 this gives T_+^l(-s) = T_+^l(r) - 3^{a_l(r)}. Therefore

state_l^-(s) = (3^{a_l(r)}, -T_+^l(-s)) = (3^{a_l(r)}, 3^{a_l(r)} -
T_+^l(r)) = psi(state_l^+(r)).

As s runs over (0, 2^l), r = 2^l - s runs over (0, 2^l)
bijectively, and the plus-rig states over nonzero inputs are
exactly S'. This is the displayed set identity
S_-(l) = psi(S') U {(1,0)}. psi is an involution on exact pairs
(A - (A - u) = u); the same formula reduced mod 2^j is well-defined
(componentwise reduction commutes with (A, u) -> (A, A - u)) and
involutive, hence injective on residue pairs for every j. Taking
cardinalities, |S_-(l)| = |S'| + 1 = |S_+(l)|. QED (i).

## (ii) Difference formula

Write S'm = S' mod 2^j. By (i) and the injectivity of psi on
residue pairs, S_-(l) mod 2^j = psi(S'm) U {(1,0)} and
S_+(l) mod 2^j = S'm U {(1,0)}, so

|S_-(l) mod 2^j| = |S'm| + [(1,0) not in psi(S'm)],
|S_+(l) mod 2^j| = |S'm| + [(1,0) not in S'm].

Since psi(1, u) = (1, 1 - u) fixes the first component, (1,0) lies
in psi(S'm) iff (1,1) lies in S'm. Subtracting,

|S_-(l) mod 2^j| - |S_+(l) mod 2^j| = [(1,0) in S'm] - [(1,1) in
S'm],

an integer in {-1, 0, +1}. QED (ii).

## (iii) Column support law

A state (A, u) in S' has A = 3^a with 1 <= a <= l (a = 0 occurs
only at the excluded zero state). A === 1 (mod 2^j) iff
ord_{2^j}(3) divides a. If l < ord_{2^j}(3) no admissible a exists,
both indicator sets in (ii) are empty, and the difference vanishes:
no deviation cell (l, j) with l < ord_{2^j}(3). The orders are
ord_2(3) = 1, ord_4(3) = 2, ord_8(3) = 2, and ord_{2^j}(3) =
2^{j-2} for j >= 3 (3 has order 2 in (Z/8)^* and the order doubles
with each further factor of 2; re-verified exactly for j = 1..8 in
the machine evidence, covering the j = 7, 8 prediction levels).
QED (iii).

## (iv) Verified table and sign

Exhaustive exact computation, carried by the
[[theory/wall/drift/L64_zero_state_carry_defect/evidence/_index|machine
evidence]]: both rigs' exact state layers to l = 18 (one guard row
beyond the last deviation at l = 17), refined counts for j <= 6,
the deviation set compared cell-by-cell to the 12-cell table with
signs, the formula of (ii) recomputed independently at every (l, j)
in range (deviated or not), and the saturation clause checked at
every (l, j). The sign is uniform: every difference is +1
(minus-count minus plus-count), the reachable defect being
(1 mod 2^j, 0) without (1 mod 2^j, 1) — the minus rig is richer at
every deviation cell. QED (iv).

## First-opportunity tightness at j = 7

The support law gives l >= 32 for j = 7; tightness holds at the
first opportunity. At l = 32 = ord_{128}(3), any (A, u) in S' with
A === 1 (mod 128) forces ord_{128}(3) = 32 | a and a <= 32, so
a = 32: the all-odd class, and it is reachable — the residue
s === -1 (mod 2^32) rides 32 odd steps (under T_+ the value -1 is
odd and fixed: (3(-1) + 1)/2 = -1). No state enumeration is needed:
the order argument collapses the whole fiber to this one class. Its
u-component satisfies u === 0 (mod 128) on the plus rig (checked
exactly in the machine evidence, full mode), so (1,0) is reachable
and (1,1) is not: the first j = 7 deviation cell sits at exactly
l = 32, with the same sign as every verified cell. The j = 8 twin
(first opportunity l = 64) and the j = 9 twin at l = 128 are settled
by the same one-class collapse (see the
[[research/wall/drift/zero_state_carry_defect_l64/doors/j8_twin/_index|j8_twin]]
door).

## Stratum reading

The deviation support lives exactly on the stratum where the
multiplier is level-j-trivial: 3^a === 1 (mod 2^j). There the
mirror's multiplicative content is invisible at level j and the
count difference is carried purely by the additive +-1 channel —
the u-fiber over A === 1, where psi acts as u -> 1 - u and the
defect is always the zero-state pair {(1,0), (1,1)}. Sign-blindness
of the two rigs dies precisely on the 2-adic marginal stratum, the
non-archimedean analogue of the archimedean marginal band
(multiplier M = 6^D in [1/6, 6]; L44 terrain, interpretation only —
nothing here consumes it).
