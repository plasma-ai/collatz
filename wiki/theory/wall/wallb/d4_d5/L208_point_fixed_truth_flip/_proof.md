---
name: theory/wall/wallb/d4_d5/L208_point_fixed_truth_flip/_proof
title: Proof of L208 (the point-fixed truth-flip at p_3 = -1/3)
desc: |
  Proof of L208: the coordinate identity in one line; Lemma S (the
  shell as the clopen coset 3 + 4 Z_2); the q = 3 core (i)-(iii)
  with the closed form and exit count; general-q scoping (universal
  reversal iff q = 3, exact witnesses); the dual ball; the
  covariant controls with the x = 1 fence; the mirror-control
  delineation of bookkeeping from content; the absorption
  statement.
tags: []
sources: []
created: 2026-07-24T03:02:31Z
updated: 2026-10-07T20:38:14Z
---

# Proof of L208 (the point-fixed truth-flip at p_3 = -1/3)

***

Conventions of
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]]; shortcut
map T_{q,c}(x) = (qx + c)/2^{e_{q,c}(x)} with
e_{q,c}(x) = nu_2(qx + c) on positive odd integers, full extraction.

## 0. The coordinate identity

For odd x and the map's odd pole p_{q,c} = -c/q:
v_2(x - p_{q,c}) = v_2(x + c/q) = v_2((qx + c)/q) = nu_2(qx + c) =
e_{q,c}(x), since v_2(q) = 0 (q odd). The next division depth of a
map at x is the 2-adic distance from x to that map's own pole. This
is the identity stated at
[[theory/wall/wallb/d4_d5/L207_q7_sign_variance/_index|L207]]'s
cross-reference (b), re-derived here in one line.

## 1. Lemma S (the shell as a clopen coset)

Normalize |2|_2 = 1/2. Claim:
{xi in Q_2 : |xi + 1/3|_2 = 1/2} = 3 + 4 Z_2.

*Proof.* v_2(xi + 1/3) = v_2(3 xi + 1) since v_2(3) = 0. For xi
outside Z_2, v_2(xi) < 0 gives v_2(3 xi + 1) = v_2(xi) < 0, so
|xi + 1/3|_2 > 1 and no such xi is in the set. For xi in Z_2:
v_2(3 xi + 1) = 1 iff 3 xi + 1 == 2 mod 4 iff 3 xi == 1 mod 4 iff
xi == 3 mod 4 (3 is its own inverse mod 4). That is the single
clopen coset 3 + 4 Z_2. QED

The positive odd integer points of this coset are exactly
S_3 = {x odd > 0 : x == 3 mod 4} = {x odd > 0 : nu_2(3x + 1) = 1}
(by the coordinate identity). Every climb anchor
x = 2^t(2w+1) - 1 with t >= 2 satisfies x == -1 == 3 mod 4, so the
anchor families lie in the shell. The theorem below reads verbatim
with hypothesis "x in 3 + 4 Z_2, x a positive odd integer" and the
point p_3 = -1/3 held fixed cross-map.

## 2. The theorem (q = 3 core)

Throughout, x is a positive odd integer with x == 3 mod 4.

**(i) (c = +1: single-letter ascent).** x == 3 mod 4 gives
3x + 1 == 10 == 2 mod 4, so e_{3,+1}(x) = 1 and
T_{3,+1}(x) = (3x+1)/2. Then T_{3,+1}(x) - x = (x+1)/2 > 0. The
per-step multiplicative response on the shell is exactly 3/2:
log-gain log 3 - log 2 > 0, strict because 3 > 2.

**(ii) (c = -1 on the SAME shell: descent, universal).**
3x - 1 = (3x + 1) - 2 with 3x + 1 == 2 mod 4 gives
3x - 1 == 0 mod 4, so e_{3,-1}(x) >= 2 and
T_{3,-1}(x) <= (3x-1)/4. For every x >= 1, 3x - 1 < 4x, so
T_{3,-1}(x) < x. The per-step response is at most 3/4: log-gain
<= log 3 - 2 log 2 < 0, strict because 3 < 4.

**(iii) (forced-orbit consequence).** Write x = 2^s u - 1 with u
odd and s = nu_2(x + 1) >= 2 (s >= 2 is exactly x == 3 mod 4).

*Plus side.* Claim: x_i = 3^i 2^{s-i} u - 1 for 0 <= i <= s - 1,
where x_0 = x and x_{i+1} = T_{3,+1}(x_i) while x_i stays in the
shell. Induction: if x_i = 3^i 2^{s-i} u - 1 with s - i >= 2 then
x_i == -1 == 3 mod 4 (in the shell), and
3 x_i + 1 = 3^{i+1} 2^{s-i} u - 2 = 2(3^{i+1} 2^{s-i-1} u - 1)
with the parenthesis odd exactly when s - i - 1 >= 1; so e = 1 and
x_{i+1} = 3^{i+1} 2^{s-(i+1)} u - 1. The run continues while
s - i >= 2, i.e. for i = 0, ..., s - 2: exactly s - 1 =
nu_2(x+1) - 1 in-shell steps. At i = s - 1,
x_{s-1} = 3^{s-1} 2 u - 1 == 1 mod 4 (since 3^{s-1} 2 u == 2
mod 4): the orbit has exited the shell. Each in-shell step
strictly increases (by (i)), so the first-exit value x_{s-1}
exceeds x; directly, x_{s-1} + 1 = 2*3^{s-1} u > 2^s u = x + 1
since 3^{s-1} > 2^{s-1} for s >= 2.

*Minus side.* By (ii) every in-shell step of T_{3,-1} strictly
decreases and stays positive and odd. A strictly decreasing
sequence of positive odd integers is finite, so the orbit exits the
shell after finitely many steps, and the exit value -- the first
iterate not in S_3 -- is below the entry value by the strict chain.
(The orbit may exit at the first step; "finitely many" includes
zero further in-shell steps beyond the first.)

The first-exit comparison against the entry value is therefore
**> x at c = +1 and < x at c = -1, with the point p_3 = -1/3 and
the shell S_3 held fixed**: the truth of "the orbit first exits
above its entry" flips under map sign-swap. QED

## 3. General q: the flip is charted, the universal reversal is q = 3

Let q be odd, S_q = {x odd > 0 : nu_2(qx + 1) = 1} the 1/2-shell
of p_q = -1/q.

*The letter statement flips at every q.* On S_q, e_{q,+1} = 1 by
definition of the shell; and qx + 1 == 2 mod 4 forces
qx - 1 == 0 mod 4, so e_{q,-1} >= 2. (Same one-line argument as
(ii).)

*The order statement flips at every charted q.* c = +1 ascends on
S_q for every odd q >= 3: (qx+1)/2 > x iff (q-2)x > -1, true.
c = -1 has descent witnesses at every charted q:
T_{5,-1}(5) = 3 < 5 (5 in S_5: nu_2(26) = 1; 24 = 2^3 * 3) and
T_{9,-1}(9) = 5 < 9 (9 in S_9: nu_2(82) = 1; 80 = 2^4 * 5). So
"T > x on S_q" is TRUE at +1 and FALSE at -1 for q in {3, 5, 9}.

*The universal reversal holds iff q = 3.* On S_q the minus map has
e >= 2, so T_{q,-1}(x) <= (qx-1)/4; (qx-1)/4 < x for ALL x >= 1
iff (q-4)x < 1 for all x >= 1 iff q < 4. At q = 3 the reversal is
universal (part (ii)). At q = 5: x = 17 is in S_5
(nu_2(86) = 1) with 5*17 - 1 = 84 = 2^2 * 21, e = 2,
T_{5,-1}(17) = 21 > 17. At q = 9: x = 5 is in S_9 (nu_2(46) = 1)
with 9*5 - 1 = 44 = 2^2 * 11, e = 2, T_{9,-1}(5) = 11 > 5. Every
odd q > 4 has such an ascent: take x == 5 q^(-1) mod 8 with x > 1,
so qx == 5 mod 8; then qx + 1 == 6 mod 8 puts x in S_q,
qx - 1 == 4 mod 8 gives e = 2 exactly, and
T_{q,-1}(x) = (qx-1)/4 > x since (q-4)x >= x > 1. So for
q > 4 the shell mixes descent and ascent under the minus map: the
FLIP (truth-value change of the universal order statement) persists
at every charted q, while the UNIVERSAL REVERSAL (every shell point
descends) is exactly the q = 3 phenomenon. The scoping is by
integer comparisons only.

## 4. The dual ball

The complementary class {x odd > 0 : x == 1 mod 4} is the 1/4-ball
{v_2(x - p_3) >= 2} of the same point. There the roles swap:
e_{3,-1} = 1 (3x - 1 == 2 mod 4) and, for x > 1,
T_{3,-1}(x) = (3x-1)/2 > x; while 3x + 1 == 0 mod 4 gives
e_{3,+1} >= 2 and T_{3,+1}(x) <= (3x+1)/4 < x for x > 1. The
partition {shell, ball} swaps ascent and descent the same way --
the flip is a property of the point's partition, not of one cell.
Both ball clauses carry the printed guard x > 1: x = 1 lies in the
ball for the plus map's reading (T_{3,+1}(1) = 1) and on the
+1/3 shell for the minus map (below).

## 5. The covariant controls and the x = 1 fence

*Controls (no flip when the point transports).* The covariant
partner of (i) reads the minus map at ITS own pole
p_{3,-1} = +1/3: on the 1/2-shell of +1/3, which is
{x odd > 0 : nu_2(3x - 1) = 1} = {x == 1 mod 4}, the letter is 1
by the coordinate identity, at every charted q likewise
("e_{q,-1} = 1 on the shell of +1/q"). At q = 3 the order clause:
T_{3,-1}(x) = (3x-1)/2 > x iff x > 1 -- TRUE for every shell
member x > 1, matching (i)'s ascent exactly, so the covariant pair
is sign-blind; the flip of the theorem is carried by holding the
POINT fixed, not by any covariant reading.

*The fence.* x = 1 IS on the 1/2-shell of +1/3
(v_2(3 - 1) = 1) and T_{3,-1}(1) = (3-1)/2 = 1: the trivial fixed
point does not ascend. It is the sole exception: for x == 1 mod 4
with x > 1 the inequality (3x-1)/2 > x is strict. The control
sentence therefore carries the printed fence "x > 1"; an unfenced
form of the sentence is FALSE at x = 1 and was refuted exactly
there. The core theorem (i)-(iii) is untouched by the boundary:
its class S_3 = {x == 3 mod 4} excludes x = 1, whose class is
1 mod 4 -- one coset away, which is why the adjacency is stated
rather than hidden (precedent: L234's boundary note that x = 1 is
the trivial cycle's fixed point, noted not hidden).

## 6. Mirror control: bookkeeping vs content

The known trap for sign claims in this terrain is family-indexed
mirror bookkeeping. On the family F_- = {2^t(2w+1) - 1 : t >= 2}
(inside S_3): nu_2(3x + 1) = 1 uniformly (that is Lemma S plus the
anchor membership). The naive swap quantity nu_2(3x - 1) on the
SAME family is NOT uniform: it is 2 for every t >= 3 and w-varying
at t = 2 (values {3, 4, 5} occur -- x = 8w + 3 gives
3x - 1 = 8(3w + 1), and nu_2(3w + 1) varies with w). The
mu-mirrored family F_+ = {2^t(2w+1) + 1} restores
nu_2(3x - 1) = 1 uniformly. The full mu-table (map sign x family
tail) -- (+1, F_-): letters {1}, ascent; (-1, F_-): {>= 2}, descent;
(+1, F_+): {>= 2}, descent; (-1, F_+): {1}, ascent -- shows the
simultaneous swap of map and family preserves all letter/order
data: the sign-blind transport.

Delineation: "F_- sits at distance 1/2 from p_3" mentions no map
and flips under mu of the family ALONE -- bookkeeping. The theorem
of section 2 quantifies over the fixed SHELL, a set of 2-adic
points with no family in the statement; its flip is under map-swap
with the point held fixed; and under simultaneous mu it transports
covariantly, as any honest statement must. The sign content is the
order/orbit consequence at the fixed point, not family-pole
incidence.

## 7. The absorption statement

The binding face of the dsc1 kill -- the climb families of L167,
with odd-step log-gain +K(log 3 - log 2) along their K-windows --
lives inside S_3 (section 1: every climb anchor is a shell member,
and by (iii) it stays in the shell for t - 1 >= K steps). At the
fixed point p_3, sign-swap does not transport that gain, it
REVERSES it: the per-step response log 3 - log 2 > 0 of (i) becomes
<= log 3 - 2 log 2 < 0 of (ii), both strict by the integer
comparisons 2 < 3 < 4. A sign-consuming argument must read exactly
this pairing -- the orbit's order behavior relative to a FIXED
2-adic reference point. Every transport-covariant reading is
sign-blind (section 5); hence this theorem is terrain for the
door's residue, not a kill of it: non-covariant readings exist
(this row), covariant ones are blind, and the raw point-coordinate
scalar consumed as a bare potential fails the bar by reduction
(v_2(x -+ 1/q) = nu_2(qx -+ 1) are nu_2 of affine forms -- standard
potentials of the killed class; verdict data row-adjacent in
[[theory/wall/wallb/d4_d5/L209_word_only_kill/_index|L209]]'s evidence).
