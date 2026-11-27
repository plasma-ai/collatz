---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/binary_repairs
desc: "Exact binary interfaces and inverse branches distinguish local repairs from global ordinary closure."
tags: []
sources: []
created: 2026-10-27T09:25:43Z
updated: 2026-10-27T09:25:43Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/binary_repairs

***

Use the coordinates and target consumer in
[[theory/g0_cycles/L7900_cyclic_unit_rectification_identity/_index|L7900]].
Here a unit target edge is
$$2^{\alpha_i}R_{i+1}=3R_i+2^{q_i},
\qquad q_i=\nu_2(R_i).$$
The unknown is a complete ordinary periodic row R, not an
independently chosen rational solution or a finite orbit segment.

## A complete cut has three states

Write R=sum b_k2^k, q=nu_2(R). The binary full adder for
3R+2^q obeys
$$b_k+b_{k-1}+[k=q]+c_k=d_k+2c_{k+1},\qquad c_0=0.$$
The binary carry is always 0 or 1. At q the previous bit and carry
are zero; above q the extra injection vanishes, so the assertion
follows inductively. The complete interface at cut k is
C_k=b_(k-1)+c_k in {0,1,2}. Above the injection its transition is
$$d_k=(3b_k+C_k)\bmod2,\qquad
C_{k+1}=\lfloor(3b_k+C_k)/2\rfloor.$$
Just after the lowest bit, C=2. An ordinary positive integer
has an eventually zero bit string and terminal state zero.

Matching only c_k loses the previous bit. At P=24,Q=5,
alpha=4, the source successors are 5 and 1. A cut at b=4
has equal binary carries 1 but complete carries 2 and 1.
The splice R=21 has actual successor (3*21+1)/16=4,
whereas the uncorrected splice of the successors is 5.
The complete carry formula in
[[theory/g0_cycles/L7901_compatible_one_cut_seam_obstruction/_index|L7901]]
keeps exactly this missing correction.

Negative unit cycles through -1,-5,-17 have a nonzero terminal
high state 2. The 3x-1 cycles through 5,17 start with post-injection
state 1; the 5x+1 cycles through 13,17 start with state 3 and have
states in {0,1,2,3,4}. The scaled forcing-59 and forcing-2741
sources exhibit complete state 3. Thus literal positive unit
rows have a useful exact local restriction. The named control
cycles do not satisfy the primitive changing-height odd-half
antecedent; their absence is a scope check, not a proof that
unit sources possess a global rectification.

## Bit selection and conservative splitting are insufficient

A positive ordinary forcing-5063 source has word
(1,1,1,1,1,5,1,1,1,3,1,1,2,4), t=7,a=12,D=1909, and

$$P=(12274,23474,40274,32737,51637,79987,30628),$$
$$Q=(14017,23557,37867,29666,49562,79406,31043).$$

Its unique strip target at that same forcing is
$$R=(13298,25010,42578,34465,54229,83875,32086),$$
with q=(1,1,1,0,0,0,1) and v=(1,1,1,1,1,4,3).
Every phase changes at least one bit where P and Q agree;
the disagreement masks are
(1024,14336,12544,61760,4672,29056,16).
Selecting donor bits, even with multiple cuts, cannot produce it.

Small signed corrections do produce this target from donor-band
seeds: the successive corrections are
1024; 512; -256+2048; -64-256+2048; 32+512+2048;
-128+4096; and -1+4+16.
These are exact witnesses, not a uniform sparsity theorem.

If both R and T=S-R were literal branches at the same forcing,
adding their equations would force
$$2^q+2^r=1+2^H.$$
Uniqueness of binary expansion gives {q,r}={0,H}, including H=0.
Consequently a sum-preserving pair of literal branches cannot
use an interior height. In the displayed target, T at phase 6
equals 29585 with forcing 15189=3*5063, not its literal
forcing 5063. Allowing the discarded branch's forcing to change
is necessary for this example.

## Inverse unit switches

Given a positive successor Z, the possible ordinary unit
predecessors are
$$R(q)=\frac{2^\alpha Z-2^q}{3}.$$
It is positive and has valuation q precisely when
$$q\le\alpha+\nu_2(Z)-1,\qquad
2^q\equiv2^\alpha Z\pmod3.$$
Any imposed strip bound adds q<=H. The congruence fixes one parity.
If q+2 is also allowed, then
$$R(q+2)=R(q)-2^q.$$
This changes an agreement bit when necessary and escapes pure
bit selection. Two such available predecessors cannot both be
divisible by 3. But there may be only one: Z=5,alpha=1,H=3
has just R=3, forbidden on a unit cycle. With Z=5,alpha=3,
the two choices are 13 and 12; the smaller odd part is 3.
Thus a greedy descent or a local choice avoiding 3 does not
supply a globally closing branch.

For comparison, 3x-1 at Z=5,alpha=4 has predecessors 27 and 28;
the change is an increment. For 5x+1 at Z=13,alpha=5,
the allowed q=0,4 give 83 and 80, a decrement of 3.
All edges of the named positive control cycles reconstruct
under their respective inverse rule.

A branch anchored to any original odd source value follows that
same deterministic cycle forward. It cannot form the required
smaller cycle. An inverse construction must choose a complete
new cycle simultaneously.

## Rational prefixes and the missing finite boundary

The unit rationalizations of the two empty-half-cell fixtures
satisfy the same three-state unit equations. Their odd
denominators 59 and 2741 have binary orders 58 and 2740.
Checking all source phases through 244 and 5608 bits,
respectively, exhibits nonzero high bits and returns to interface
state zero above bit 128. State zero at one cut is not the
eventually zero tail required for an ordinary integer.

More generally let x_0 be such a rational unit periodic value,
w its exact word, and E=sum w. For every K choose an odd positive
integer n_0>x_0 with
$$n_0\equiv x_0\pmod{2^{E+K}}.$$
The congruence means reduction using the inverse of the odd
denominator. Iterating the ordinary unit map realizes every
valuation in w and matches every rational phase modulo 2^K.
The affine word formula gives the exact nonzero defect
$$n_{|w|}-n_0
=-\frac{(2^E-3^{|w|})(n_0-x_0)}{2^E}.$$
It is divisible by 2^K and negative. For K=8, the forcing-59
rationalization admits the ordinary unit segment
17775 to 12655, defect -5120. The forcing-2741 rationalization
admits 4150947217887 to 93607348447, defect -4057339869440.

These segments each come from one positive integer, but are
not cycles. They refute replacing exact closure by a fixed
finite congruence test. They do not rule out a proof using the
entire finite support of the closed ordinary source.

## Complete finite inverse tests

For each rational unit fixture, form the graph of all states
(i,R) with 0<R<S_i, nu_2(R)<=H_i, 3 not dividing R and
oddpart(R)>1. Keep every ordinary unit edge into the next phase
that remains in this set. This retains all inverse branches,
not a greedy choice.

The forcing-59 rationalization gives 27 states and 12 edges,
15 states with no predecessor, and no directed cycle of any
length. A longest path has four edges:
(0,14),(1,11),(2,17),(0,13),(1,10).
The forcing-2741 rationalization gives 53 states and 16 edges,
37 with no predecessor and no directed cycle. A longest path is
(6,11),(7,17),(8,26),(0,5).
Both sources have ordinary S but nonordinary U. Thus these
computations decide only the weakened ordinary-S premise.

## The full cyclic correction

For a forcing-d ordinary source and a unit target let E=R-P.
The exact charge in L7900 is
$$D E_0=\sum_i c_i(2^{q_i}-d2^{\ell_i})-2^aU_0.$$
For q=0 and q=H the respective E_0 values are
-2951/5 and -2904/5 in the forcing-59 source, and
-1977246411/111389 and -1976506144/111389 in the
forcing-2741 source. Ordinary local corrections still have to
solve this full cyclic divisibility condition.

For the same-forcing 5063 target, the charge is 1954816
=1909*1024. Raising q at phase 5 or 6 by one preserves strip
legality but changes R_0 to 317566/23 or 368318/23, respectively.
In general, changing a single q_i by one or two changes N by
$$\pm c_i2^{\min(q_i,q_i')}(2^{|q_i-q_i'|}-1),$$
which is a unit modulo D because gcd(D,6)=1. If D>1, a sequence
of these isolated changes cannot connect integral closed
targets while preserving integrality after every change.
This is a restriction on that update protocol. Simultaneous
changes, or updates through diagrams that are temporarily
nonclosed, are outside it and remain candidates for GAP R.

All stated finite tests are recomputed by the
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/evidence/_index|exact evidence]].
