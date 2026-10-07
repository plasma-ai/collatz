---
name: theory/wall/chains/L233_congruence_skeleton_corner/_proof
title: Proof of L233 (the blocked corner is congruence-skeleton-forced)
desc: |
  Proof of L233: the corner family's exact chain formulas and
  all-t realizability; the backward parity cascade; finiteness of
  the undercut region (d <= 4) and its t-free closure; the
  cost-ordered frontier derivation of the tail (1, 8, 26); the
  pairing law by direct valuation algebra with its pole-reflection
  reading; and the margin-Collatz addendum (loop iff q + c is a
  2-power, the general append law, the q = 3 margin map).
tags: []
sources: []
created: 2026-07-23T21:45:00Z
updated: 2026-10-07T20:19:07Z
---

# Proof of L233 (the blocked corner is congruence-skeleton-forced)

***

Conventions as in the statement: q = 3 except in the addendum,
INTO-1 odd chains, ORBIT words, rho = sum_i 3^{r-1-i} 2^{E_{i-1}},
margin identity 2^E - 3^r v_0 = c rho. At r = 4 the channel reads
rho(e_0, e_1, e_2, e_3) = 2^{e_0+e_1+e_2} + 3 2^{e_0+e_1} +
9 2^{e_0} + 27 — it never reads e_3.

## 1. The corner family

For t >= 1, evaluate rho on the two words: the source word
(2t+5, 1, 1, 1) gives 2^{2t+7} + 3 2^{2t+6} + 9 2^{2t+5} + 27 =
(128 + 192 + 288) 2^{2t} + 27 = 608 2^{2t} + 27; the partner word
(2t, 1, 8, 26) gives 2^{2t+9} + 3 2^{2t+1} + 9 2^{2t} + 27 =
(512 + 6 + 9) 2^{2t} + 27 = 527 2^{2t} + 27 =: R*. The gap is
(608 - 527) 2^{2t} = 81 2^{2t} = 3^4 2^{2t}, one step of the offset
lattice at (r, k) = (4, 2t).

Realizability for every t >= 1. Backward from the root 1, a step
v' = (2^e v - c)/3 is an odd integer iff 2^e v == c (mod 3), which
forces the letter's parity from v mod 3. At c = -1 the demands along
the source word are: odd letters on v == 1 (mod 3) — the walk
1 -> 1 -> 1 -> 1 (three letter-1 loop steps) then e_0 = 2t + 5 odd
all hold for every t. At c = +1 the partner word's walk is the
cascade run of section 3's survivor, whose terminal demand is e_0
even = 2t — t-free. The margin identity then gives, exactly,

81 v = 2^{2t+8} + 608 2^{2t} + 27 and 81 v_0 = 2^{2t+35} -
527 2^{2t} - 27,

both odd positive integers for every t >= 1. Source-side
per-residue minimality (608 2^{2t} + 27 minimal among realized
chains in the source's y_0 residue class) is an enumeration fact at
t <= 3 only (L214's fence); nothing below consumes it beyond that.

## 2. The skeleton

Backward from the root 1 at c = +1, each step v' = (2^e v - 1)/3
demands 2^e v == 1 (mod 3). Since 2 == -1 (mod 3), the demand reads:
v == 1 (mod 3) forces e even; v == 2 (mod 3) forces e odd; v == 0
(mod 3) is a leaf (no odd preimage exists; every backward value is
automatically odd). The depth-k letter parities are therefore
determined by the v mod 3^k backward trajectory, which is determined
by the tail letters read so far: a pure congruence cascade, reading
no value data beyond the mod-3^k trajectory.

The class pin: the partner's undercutters live in the y_0 residue
class mod 2^{2t}, and y_0 == v_0 (mod 2^{2t}) iff the first letter
is >= 2t — the coordinate identity of L234 read at the source (the
first letter is the 2-adic distance from y_0 to the pole, and v_0's
own first letter is exactly 2t). So the restriction pins
e_0 >= 2t ONLY; write e_0 = 2t + d, d >= 0. (Pinning e_0 = 2t
exactly would be false; the d > 0 remainder is closed by the cascade
below, which strengthens the theorem.)

## 3. Theorem 1: closure and the frontier

**Finiteness.** An in-class word (2t + d, e_1, e_2, e_3) has tail
sum e_1 + e_2 + e_3 = 35 - d (fixed E = 2t + 35), and rho =
2^{2t+d}(2^{e_1+e_2} + 3 2^{e_1} + 9) + 27. Strict undercut of R*
requires 2^d (2^{e_1+e_2} + 3 2^{e_1} + 9) < 527. The tail-cost
minimum is 19 (at e_1 = e_2 = 1), and 2^5 x 19 = 608 > 527, so
d <= 4: the undercut region is finite and t-free.

**Closure.** For each d in 0..4 and each tail (e_1, e_2, e_3) of
positive letters summing to 35 - d inside the undercut bound, run
the cascade backward from 1 along e_3, e_2, e_1 and then apply the
terminal demand on e_0: its parity is forced by v_1 mod 3, and
e_0 = 2t + d has parity d (mod 2) for every t (2t is even). A word
survives only if every parity demand along the tail is met, no leaf
is hit, and the terminal parity equals d mod 2. Machine enumeration
of the entire region finds ZERO survivors: the cascade alone closes
the class below R*, at every t simultaneously.

**Frontier.** At the frontier slice d = 0 (terminal demand: e_0
EVEN), enumerate all 561 tails (e_1, e_2, e_3) with sum 35 in exact
cost order (by 2^{e_1+e_2} + 3 2^{e_1} + 9). The 27 tails ahead of
the survivor all die; representative deaths: (1,1,33) — e_3 odd
where the root demands even; (1,2,32) — 32 == 14 (mod 18) puts
v_3 == 7 (mod 9), then v_2 = (4 v_3 - 1)/3 == 0 (mod 3), leaf;
(1,4,30) and every e_3 == 0 (mod 6) — v_3 == 0 (mod 3), leaf;
(2,2,31) — e_3 odd; (1,6,28) — 28 == 4 (mod 6) forces e_2 odd, but
6 is even. The first survivor
is exactly (1, 8, 26): e_3 = 26 even passes the root; 26 == 8
(mod 18) gives v_3 == 4 (mod 9), so e_2 even is demanded and 8
passes; 2^26 == 40 (mod 81) gives v_3 == 13 (mod 27), hence v_2 ==
2 (mod 9), so e_1 odd is demanded and 1 passes; then v_1 == 1
(mod 3) demands e_0 EVEN — matching e_0 = 2t for every t
simultaneously, which is exactly why the family's tail is
t-independent. Its cost is 512 + 6 + 9 = 527: the tail sits at the
exact cost frontier the closure theorem leaves standing.

**Cross-check.** Independent full enumeration over all compositions
of E' = 2t + 35 into 4 positive parts at t = 1..3: no realizable
INTO-1 word at (4, 2t + 35, +1) has rho below R* within the y_0
residue class mod 2^{2t} of the partner word — every cheaper word is
skeleton-blocked or lands in a different residue class. QED

## 4. Theorem 2: the pairing law

From section 1's exact formulas, for every t >= 1:

81 (v + v_0) = 2^{2t+8} + 608 2^{2t} + 2^{2t+35} - 527 2^{2t} =
2^{2t} (256 + 608 - 527 + 2^{35}) = 2^{2t} (337 + 2^{35}).

337 is odd, so v_2(v + v_0) = 2t EXACTLY (81 is odd). For the
difference: 81 (v_0 - v) = 2^{2t}(2^{35} - 527 - 256 - 608) - 54 =
2^{2t}(2^{35} - 1391) - 54, and v_2(54) = 1 < 2t + v_2(odd), so
v_2(v_0 - v) = 1. Reducing the two formulas mod 2^{2t}: 81 v == 27
and 81 v_0 == -27, i.e. (dividing by the odd unit 27) 3 v == 1 and
3 v_0 == -1: v == +3^{-1} and v_0 == -3^{-1} (mod 2^{2t}).

**Reading.** The matched residues are reflections through 0 — the
negation involution read at finite 2-adic depth. In the point
coordinates of L234, +3^{-1} and -3^{-1} mod 2^{2t} are the
depth-2t approximations of the two poles' inverse-of-3 values: the
corner's "residue structure" is the pole-reflection datum — WHICH
pole's inverse the value approximates, to depth exactly 2t —
localization data, not a new sign channel. The support for this
reading is the algebra above and its machine check alone; no
coding-data involution stronger than its own stated scope is
consumed. QED

## 5. Addendum: the margin-Collatz lemma

**Loop law (general odd q >= 3).** A trailing single-letter
self-loop at the anchor 1 is a step (2^e x 1 - c)/q = 1 backward,
i.e. 2^e = q + c: it exists iff q + c is a 2-power, and its letter
is then e = v_2(q + c). The c = +1 admitting set is {q odd : q + 1
a 2-power} = {2^e - 1 : e >= 2} = {3, 7, 15, 31, ...} — including
the composite q = 15; the c = -1 set is {q : q - 1 a 2-power} =
{3, 5, 9, 17, ...}. Since p_{q,c} = -c/q, we have 1 - p_{q,c} =
(q + c)/q, so |1 - p_{q,c}|_2 = |q + c|_2: the loop letter is the
2-adic distance from the anchor to the pole, read as an exponent.

**Append law (general).** Appending a trailing letter e_r to any
word (e_0, ..., e_{r-1}) shifts every channel term up one q-power
and adds the new top prefix term: rho' = q rho + 2^E (the appended
letter, like every last letter, is never read by rho'). If the
appended step is the anchor self-loop, the chain still ends at 1
and starts at the same v_0: v_0' = v_0. The margin s (= c on INTO-1
chains, by the margin identity with anchor 1) transforms by s' =
(q s + 1)/2^{v_2(q+c)}, and s' = s = c is a fixed point at every
loop-admitting (q, c) precisely because 2^{v_2(q+c)} = q + c there:
(qc + 1)/(q + c) = c for c = +-1.

**The q = 3 reading.** At q = 3 — and only at q = 3 — the margin
map s -> (3s + 1)/2^k is the Collatz step itself: c = -1 has
s = -1, the negative fixed point of (3s + 1)/2 (E-shift 1 per
loop); c = +1 has s = +1, fixed by (3s + 1)/4 (E-shift 2).
Interpretive fence: on INTO-1 chains s = c identically, so the
margin map is only ever evaluated AT its fixed point — no realized
nontrivial margin orbit exists in this scope; the naming is
structural, not dynamical.

**Ladder data.** The append injection proves the <= direction of
the trailing-loop ladder on every pair where both classes are
realized: mu_-(r+1, E+1) <= 3 mu_-(r, E) + 2^E and mu_+(r+1, E+2)
<= 3 mu_+(r, E) + 2^E. At the fence (q = 3, r <= 5, E <= 16,
letters <= 16) the two-sided census is: c = -1, 41 pairs, 21 with
exact equality; c = +1, 34 pairs, 9 exact. Equality — minima
preservation — is open; this split is its first two-sided data.
The +1 map pays TWO 2-adic units per anchor loop where the -1 map
pays one — the anchor sits at different distances from the two
poles — and every ladder-transported statement inherits that 2:1
pacing asymmetry as bookkeeping, not as sign consumption. QED

## 6. What this claim does not prove

The cascade closes ONE family's undercut region; the full cokernel
characterization (all blocked classes) is open. The two anchored
reads that meet on this family — the target-anchored 3-adic
last-letter read (L245's Lemma R) and the source-anchored 2-adic
first-letter pin (Theorem 1) — sit at opposite word ends with
disjoint formal supports, and no derivation of one from the other
is exhibited in either direction; a mechanism producing both from
one object would be an order-coupled pair of anchored reads, which
neither end forces alone. Minima preservation on the ladder is
open. Source-side per-residue minimality beyond t <= 3 is not
consumed anywhere above.
