---
name: theory/wall/wallb/d4_d5/L250_anchor_product_law/_proof
title: Proof of L250 (anchor-product law)
desc: |
  Proof of L250: sign confinement and the anchored margin identity
  by telescoping; the law's four clauses (negation intertwining with
  the same letter, s-form bar attainment via Lemma B of L206, the
  final-step criterion with its odd-quotient converse, and the full
  (c, a) ~ (-c, -a) datum transport); the 3511 order structure and
  the four-cell table (odd order kills s = -1; the certificate-only
  s = +1 witness); the mirror verdict and the q = 7 unification.
tags: []
sources: []
created: 2026-07-24T03:04:11Z
updated: 2026-07-24T03:04:11Z
---

# Proof of L250 (anchor-product law)

***

Conventions as on the claim page: charter family
M_{q,c}(v) = (q v + c)/2^{nu_2(q v + c)} at an odd prime power q,
sign c in {+1, -1}, over odd nonzero integers; INTO-a chains are
realized forward orbits v_0 -> ... -> v_r = a with every value odd
and nonzero; words in ORBIT order; E_i = e_0 + ... + e_i,
E = E_{r-1}; rho(V) = sum_{i=0}^{r-1} q^{r-1-i} 2^{E_{i-1}}
(E_{-1} = 0); bar_q(r) = (q^r - 2^r)/(q - 2).

## Preliminaries

**Sign confinement.** For odd v with |v| >= 1,
|q v + c| >= q|v| - 1 >= q - 1 > 0, and q v + c differs from q v by
1, so q v + c has the sign of v. Division by the positive quantity
2^e preserves sign; inductively every value of a chain has the sign
of its last value, the anchor a. In particular INTO-(+1) chains
consist of positive odd values: the INTO-1 inventory of the door-5
conventions is exactly the a = +1 case, verbatim.

**Anchored margin identity.** Unfold v_{i+1} = (q v_i + c)/2^{e_i}
as q v_i + c = 2^{e_i} v_{i+1} and telescope from i = 0 to r - 1,
multiplying the i-th equation by q^{r-1-i} 2^{E_{i-1}}: the interior
terms cancel and

q^r v_0 = 2^E v_r - c sum_{i=0}^{r-1} q^{r-1-i} 2^{E_{i-1}}
= a 2^E - c rho(V).

The final step reads q v_{r-1} + c = 2^{e_{r-1}} a. (At a = +1 this
is the margin identity m'(V) = 2^E - q^r v_0 = c rho(V) of the
door-5 conventions.)

## The law

Set s := c*a throughout.

**(i) Negation intertwines with the same letter.** For odd nonzero
v, nu_2(-(q v + c)) = nu_2(q v + c) since nu_2(-x) = nu_2(x); and
-(q v + c) = q(-v) + (-c). Hence with e = nu_2(q v + c) = 
nu_2(q(-v) - c),

N(M_{q,c}(v)) = -(q v + c)/2^e = (q(-v) + (-c))/2^e
= M_{q,-c}(N(v)),

with the SAME letter e. Applying N valuewise to a realized INTO-a
chain of (q, c) therefore yields a realized chain of (q, -c) with
the identical word, ending at -a: an INTO-(-a) chain. N is an
involution, so this is a word-preserving bijection between the two
inventories.

**(ii) Bar attainment depends on s.** Multiply the anchored identity
by a (a^2 = 1):

q^r (a v_0) = 2^E - (c a) rho(V) = 2^E - s rho(V).

A chain attains rho(V) = bar_q(r) iff q^r (a v_0) = 2^E - s bar_q(r)
for some realized chain, which forces 2^E == s bar_q(r) (mod q^r).
Conversely, given E with 2^E == s bar_q(r) (mod q^r), Lemma B of
L206 — read with its sign parameter set to s, which is the only way
the sign enters its statement and witness construction — produces a
realized chain attaining the bar at the cell with product s; its
negation image (i) realizes the partner cell. The criterion form is
Lemma B's verbatim: attainment iff u*_q(s) := -s (q-2)^{-1} mod q^r
lies in the cyclic subgroup <2> of (Z/q^r)^*, via the identity
s bar_q(r) == u*_q(s) 2^r (mod q^r).

**(iii) Final-step realizability depends on s.** The final step is
q v_{r-1} + c = 2^{e} a with v_{r-1} odd. Multiplying by a and
reducing mod q: 2^e == c a = s (mod q), with e >= 1. Conversely,
given e >= 1 with 2^e == s (mod q), set u := (2^e - s)/q. The
numerator is even-minus-odd, hence odd, so u is odd (an odd integer
divided by its odd divisor q) and nonzero. Put v := a u, odd and
nonzero; then q v + c = a (q u + s) = a 2^e (using c = s a), and
since a is odd, nu_2(q v + c) = e >= 1 exactly. So M_{q,c}(v) = a in
one step: the final step is realizable. Note the emptiness reading
consumed by the four-cell table is the forward direction alone: if
no e has 2^e == s (mod q), no chain into a exists at ANY depth,
because its last step would exhibit such an e.

**(iv) Every datum depends on (q, r, s).** By (i) the negation
bijection identifies the full inventory (values, words, letters,
rho, E — everything word- and value-determined, transported by
x -> -x with words fixed) of (q, r, c, a) with that of
(q, r, -c, -a). The two cells of a given s are exactly such a pair,
so every inventory or attainment datum is a function of (q, r, s),
and (ii)/(iii) exhibit the attainment and last-step criteria in
their s-forms.

## The four-cell table at (3511^2, 2)

**Order structure.** d := ord_3511(2) = 1755 = 3^3 * 5 * 13
(machine-verified minimal: 2^d == 1 and 2^{d/l} != 1 mod 3511 at
each prime l | d). 3511 is a Wieferich prime:
2^d == 1 (mod 3511^2), so ord_{3511^2}(2) = 1755 as well (the
stall). Above the stall the order law (proved as Theorem S(a) of
L251; verified directly here to k = 4) gives
ord_{3511^k}(2) = 1755 * 3511^{k-2} for k >= 2. Every factor is odd,
so ord_{3511^k}(2) is ODD at every level k.

**Emptiness at s = -1.** -1 in <2> mod m requires the order of 2 mod
m to be even (an element of odd order generates a group of odd order,
which cannot contain the involution -1 unless -1 = 1). At every
level 3511^k the order is odd, so -1 is not in <2>; in particular
2^e == -1 (mod 3511^2) is unsolvable, so by the emptiness direction
of (iii) the s = -1 cells of (3511^2, r) are inventory-EMPTY at
EVERY depth r — including r = 2, the two table cells (-1, +1) and
(+1, -1).

**Attainment at s = +1.** By (ii) attainment at s = +1 holds iff
2^E == bar_{3511^2}(2) = 3511^2 + 2 (mod 3511^4) is solvable. It is:
E = 1 + 19148594400 satisfies the congruence exactly (the evidence
checks pow(2, E, 3511^4) == 3511^2 + 2 — an exact modular
computation; the corresponding witness start
v_0 = (2^E - bar)/3511^4 is a ~19-gigabit integer, so the chain is
carried by the certificate plus Lemma B's construction, never by a
materialized replay). The witness word is ORBIT (1, E - 1)
= (1, 19148594400) — all-ones prefix of length r - 1 = 1 and final
letter E - 1, per Lemma B's construction; rho = bar. The cell
(+1, +1) is
therefore NONEMPTY and ATTAINED, and its negation image (-1, -1)
carries the same word with values negated.

**Mirror verdict.** Fix the anchor a = +1: the cells (c = +1) and
(c = -1) have s = +1 and s = -1 — attained vs empty, a genuine
two-cells-differ flip at a fixed anchor. Read at the anchor a = -1
the SAME two verdicts appear with the roles of c reversed. Under
simultaneous negation (map and anchor together) the table transports
covariantly, as (i) forces. So the flip at a fixed anchor is real
and survives; the labeling "c = -1 is the special sign" does not —
which map sign carries the emptiness is a function of the anchor the
inventory is read at, and the invariant is s = c*a. This is the
point-fixed cross-map truth-flip pattern (L208): the anchor is a
2-adic point held fixed while the map varies, and the statement
contains the map. No map-free incidence carries the asymmetry.

**Unification with q = 7.** ord_7(2) = 3 is odd, so -1 is not in <2>
mod 7 and the s = -1 cells at q = 7 are empty at every depth, while
s = +1 attains (L207's dichotomy, re-read through (ii)/(iii)). The
q = 7 dichotomy and the 3511^2 emptiness are the same s-law branch:
odd order kills s = -1. The door's two emptiness asymmetries are one
law. QED.
