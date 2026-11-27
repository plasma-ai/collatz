---
name: theory/g0_cycles/L2451_finite_memory_defect_descent/_proof
desc: "Two complete finite state tables, cyclic synchronization, and boundary-aware exit saving with full-conductor transfer."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/g0_cycles/L2451_finite_memory_defect_descent/_proof

Use shortcut bits P=110, Q=11010 and O=1. For a bit word v of
length A and weight K, chronological branch composition is

    f_v(x)=(3^K x+N(v))/2^A,
    N(v)=sum_i v_i 2^i 3^(sum_(j>i) v_j).

Its conductor is Delta=2^A-3^K. In the odd-denominator rationals,
the fixed point N(v)/Delta has exactly this parity word. One elementary
way to check the last assertion is to observe that the wrong branch
introduces an even denominator that no later branch can remove.

## State identities and ordinary transfer

For a fixed odd positive mu use states

    sigma_(d,c)(x)=(mu x+c)/3^d,
    d in Z, c/3^min(d,0) in Z.

The next source bit e forces f=(e+c) mod2, and substitution gives

    d'=d+e-f,
    c'=(3^e c-mu e+3^d' f)/2,
    sigma_(d',c') f_e=f_f sigma_(d,c).              (1)

Parity is taken in the odd-denominator rationals. Normalized integrality
is preserved, so the rule needs no rounded carry or omitted decoration.
All states below have d>=0 and integral c.

A closed state walk emits A target bits. Telescoping d'=d+e-f
gives target weight K. Both affine coefficients of (1) give

    3^d N(target)=mu N(source)+c Delta.             (2)

The ordinary source supplies Delta dividing N(source). Since
gcd(Delta,6)=1, (2) transfers divisibility to the target. Its fixed
point is an integer. All its rotations are integers as well: a
one-bit rotation satisfies 2N(rotated)=3^f N(target)+f Delta.
The fixed-point branch argument then makes every target step literal.
As K>0 and Delta>0, every target vertex is positive. Converting the
cyclic bits into gaps between ones gives positive odd-map exponents.

An exit in that exponent word is exactly a cyclic bit pair 10. Thus
the comparisons below must include exits crossing macro boundaries.

## The Q O P Q grammar

Set mu=23 and a=(2,-50), b=(2,-65), e=(3,-74), g=(3,-68).
Group each O with the following P,Q into B=OPQ. These groups are
disjoint, even when an O immediately follows the Q of an earlier group.
The resulting blocks are P,Q,B, with B permitted only after Q or B.
Here is the entire allowed state table:

| Input state | Source block | Target bits | Output state |
| --- | --- | --- | --- |
| a | P | 110 | b |
| a | Q | 11001 | a |
| a | B | 111000011 | g |
| b | P | 001 | e |
| b | Q | 00111 | a |
| e | P | 101 | e |
| e | Q | 10111 | a |
| g | P | 110 | e |
| g | Q | 11011 | a |
| g | B | 111010011 | g |

Assign state a after Q, g after B, b after a P immediately preceded
by Q, and e after every other P. This assignment is valid cyclically
and obeys every table row. In particular the walk closes after exactly
one source turn, without powering the source to obtain a fixed state.

For a target block t let i(t) be its internal number of pairs 10.
If u is the preceding target block, its full charged exit count is
i(t)+[last(u)=1 and first(t)=0]. For each allowed pair of rows this
quantity is at most the source exits in the second row minus [B].
This follows directly from the table: only rows beginning 0 can incur
the additional boundary exit, and their internal count has the needed
slack. Summing around the circle proves saving at least the number
of B blocks, which is the original number of O symbols.

## Mixtures of Q O Q and Q O P Q

Set mu=71 and name the five states

    a=(3,73), b=(3,85), c=(3,100), d=(4,46), e=(4,58).

The input blocks are P,Q,U=QOPQ,V=QOQ. The table lists the target
bits; every Q ends at d, every U at c, and every V at a. The
P-successor is given separately. The final four columns are potentials
attached to rows, in the order P,Q,U,V.

| State | P target | Q target | U target | V target | P-successor | Row potentials |
| --- | --- | --- | --- | --- | --- | --- |
| a | 010 | 01010 | 01010111100111 | 01010111101 | e | -1,-1,-2,0 |
| b | 011 | 01100 | 01100111100111 | 01100111101 | b | -1,-1,-2,0 |
| c | 110 | 11000 | 11000111100111 | 11000111101 | b | -2,-1,-2,0 |
| d | 110 | 11010 | 11010111100111 | 11010111101 | e | -1,-1,-2,0 |
| e | 111 | 11100 | 11100111100111 | 11100111101 | b | 0,0,-1,0 |

Three consecutive P blocks send every state to b. Any Q,U,V resets
the state to its specified value. It follows that the state after
three blocks depends only on those three blocks. For a cyclic word,
assign the state at each cut by its last three blocks. The table then
gives a closed walk after one turn; words shorter than three blocks
use their periodic continuation to define these last three blocks.

For consecutive rows r,s let gain(r,s) equal the source exit count
of s minus i(target(s)) minus the boundary indicator above. The
source counts are 1,2,5,4 for P,Q,U,V. With p the listed potential,
the finite table verifies on every allowed row pair that

    gain(r,s)-3[s has source U]+p(r)-p(s) >= 0.    (3)

There are twenty rows and eighty allowed row pairs. Direct integer
substitution verifies (3); the evidence checks the complete list.
Summing it around a cycle cancels every potential and proves saving
at least three times the number of U blocks.

## Primitive comparison and controls

Every source in either grammar has A<2K, and the target has the same
totals. It cannot be a presentation of the odd fixed point 1, whose
exponent is 2. More directly, (2^a-3)x=1 has only the positive
integer solution x=1,a=2. The primitive root of the target has no
more exits than its presentation, so either strict presented saving
gives strict saving against the original primitive source.

Only full ordinary closure supplies the divisibility used in (2).
Rational periodic words and finite ordinary paths do not supply it.
The tables use multiplier 3 and forcing +1 through (1). Negating the
forcing changes offsets; the positive 3x-1 base cycles are retained.
For example the negative 3x+1 cycle through -5 has P coding and the
mu=23 P-fixed state e sends it to its rotation through -7 with no
saving. Multiplier 5 changes the table identities. The comparison
cycles through 13 and 17 remain literal cycles of their own map.
No ordering of unfurled paths, bounded post-cut continuation, or
maximum-height bound is used.
