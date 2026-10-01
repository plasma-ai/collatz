---
name: theory/wall/wallb/d4_d5/L210_wieferich_collapse/_proof
title: Proof -- L210 (Wieferich collapse, Corollary P, the W4 sweep)
desc: |
  Proof of L210: Lemma W1 (order stall), W2/W3 (one p too few in
  every last value), Theorem W with the r = 1 sign conditional,
  Corollary P's complete case split, the W4 binomial sweep with the
  cell verdicts and the Lemma B consistency leg, and the terrain
  verdict -- the collapse does not open a gap.
tags: []
sources: []
created: 2026-07-24T03:22:19Z
updated: 2026-07-24T22:43:46Z
---

# Proof -- L210 (Wieferich collapse, Corollary P, the W4 sweep)

***

Conventions per
[[theory/wall/wallb/d4_d5/L206_completion_criterion/_index|L206]]: odd
v -> (pv + c)/2^e with full extraction; an INTO-1 chain of depth r
ends v_{r-1} -> v_r = 1, so its LAST pre-1 value satisfies
p v_last + c = 2^{e_{r-1}}, i.e. v_last = (2^e - c)/p with
2^e == c mod p. Throughout p is a Wieferich prime
(p^2 | 2^{p-1} - 1) and d = ord_p(2).

## 1. Lemma W1 (order stall)

ord_{p^2}(2) divides p - 1, because 2^{p-1} == 1 mod p^2 is the
Wieferich property. It is also a multiple of d = ord_p(2) and
divides d p (the general order-lift bound between levels), so it is
d or d p; d p > p - 1 rules out d p. Hence ord_{p^2}(2) = d and
p^2 | 2^d - 1. Machine: d = 364 at 1093, 1755 at 3511, both stalls
verified by divisor descent at both levels, and p^2 | 2^d - 1 on
the exact integers.

## 2. Lemmas W2 and W3 (one p too few in every last value)

**W2 (c = +1).** Admissible final exponents are exactly e = kd
(k >= 1), since 2^e == 1 mod p iff d | e. Then
v_last = (2^{kd} - 1)/p, and p^2 | 2^d - 1 | 2^{kd} - 1 gives
v_last == 0 mod p.

**W3 (c = -1, when -1 in <2> mod p).** Solvability of 2^e == -1
mod p forces d even with admissible exponents e == d/2 mod d. From
p^2 | 2^d - 1 = (2^{d/2} - 1)(2^{d/2} + 1) and
gcd(2^{d/2} - 1, p) = 1 (because 2^{d/2} == -1 != 1 mod p),
p^2 | 2^{d/2} + 1. For e = d/2 + kd:
2^e + 1 = 2^{d/2}(2^{kd} - 1) + (2^{d/2} + 1), both terms divisible
by p^2, so v_last = (2^e + 1)/p == 0 mod p.

At 1093: 2^182 == -1 mod 1093 (indeed mod 1093^2), so W3 applies.
At 3511: d = 1755 is odd, so -1 is not in <2> mod 3511 -- the
c = -1 final congruence is unsolvable and the inventory is EMPTY at
every r >= 1 outright. (The order stays odd up the tower: it is
1755 at levels 1 and 2 by W1 and 1755 * 3511^2 at level 4 by the
resumed lift of Section 4, all odd, so -1 is not in <2> at any
level -- used at the (3511^2, 2, -1) cell below.)

## 3. Theorem W (depth collapse) and Corollary P

**Theorem W.** A chain of depth r >= 2 reaches v_last from a
predecessor v: p v + c = 2^e v_last for some e >= 1, hence
2^e v_last == c mod p. By W2/W3, v_last == 0 mod p, so the left
side is 0 while c = +-1 is a unit: no predecessor exists. Therefore
the INTO-1 inventory at every r >= 2 is EMPTY -- for c = +1 always,
for c = -1 whenever -1 in <2> mod p (else the inventory is empty at
every r >= 1 by Section 2). Depth r = 1 is nonempty (c = +1 always;
c = -1 iff -1 in <2> mod p -- the sign conditional, with
(3511, 1, -1) its failing instance) and trivially ATTAINED: every
depth-1 chain has rho = 1 = bar_p(1). Machine: the depth-2
congruence is blocked by direct scan over ALL e in [1, d] at every
nonempty sign, and each nonempty (p, c) exhibits a depth-1 witness
replaying forward to 1.

**Corollary P.** A GAP CELL is a (q, r, c) with inventory NONEMPTY
and bar NOT attained -- only there is g_q(r; c) > 0 defined (at
empty cells the gap is an infimum over an empty inventory:
UNDEFINED, never "positive"). Let q be an odd prime. If q is
non-Wieferich, L206's Theorem D gives, per sign, attained-at-every-r
or empty-at-every-r -- no gap cell. If q is Wieferich, Theorem W
gives r = 1 attained-or-empty and r >= 2 empty -- no gap cell.
Hence no odd prime carries a gap cell at any (r, c); combined with
Theorem D at non-Wieferich prime powers, the gap terrain among odd
prime powers is confined to q = p^k, k >= 2, p Wieferich.

## 4. Lemma W4 (the level-2 sweep) and the cell verdicts

Let q = p^2, r = 2, and assume p is NOT super-Wieferich:
nu_p(2^{p-1} - 1) = 2 exactly, equivalently the level-2 Fermat
quotient b defined by 2^d == 1 + b p^2 mod p^4 is a unit mod p
(declared hypothesis of this lemma alone; machine-checked at both
primes). Admissible final exponents at level 2 are e = e_0 + kd
with e_0 = d (c = +1) or d/2 (c = -1, when -1 in <2> mod p^2),
since ord_{p^2}(2) = d by W1. Exactly, by the binomial theorem,
(1 + b p^2)^k = 1 + k b p^2 + (terms with p^4), so 2^{e_0 + kd} ==
2^{e_0}(1 + k b p^2) mod p^4 and the last value
v_last(k) = (2^{e_0 + kd} - c)/p^2 satisfies
v_last(k) == v_last(0) + k * (2^{e_0} b) mod p^2 -- an arithmetic
progression whose common difference 2^{e_0} b is invertible mod
p^2. As k runs over a period, v_last(k) mod p^2 SWEEPS all of
Z/p^2.

A depth-2 chain with predecessor letter e_pred exists iff some
admissible v_last satisfies 2^{e_pred} v_last == c mod p^2, i.e.
v_last == c 2^{-e_pred} mod p^2. The sweep hits every residue of
Z/p^2, in particular each of these unit targets, and the realized
v_last is a unit there (confirmed in the direct verification). The
target e_pred = 1 gives a realized depth-2 chain with ORBIT word
(1, e_1) and rho = q 2^0 + 2^{e_pred} = q + 2 = bar_{p^2}(2)
(identity (q^2 - 4)/(q - 2) = q + 2) -- the cell is ATTAINED.

**Verdicts (no linearity assumed in the decision).** Every
candidate k solved from the progression is re-verified by direct
modular exponentiation of 2^{e_0 + kd} mod p^4; the linearity
itself is separately cross-checked on consecutive k. The decided
cells: (1093^2, 2, +1) NONEMPTY ATTAINED, minimal witness
e_1 = 200246592; (1093^2, 2, -1) NONEMPTY ATTAINED,
e_1 = 417672710; (3511^2, 2, +1) NONEMPTY ATTAINED,
e_1 = 19148594400; (3511^2, 2, -1) EMPTY (-1 not in <2> mod
3511^2, Section 2). The witnesses exceed any literal replay cap
(the largest is a ~19-gigabit exponent) and are FENCED as
congruence certificates: integrality (2^{e_1} == c mod q) and the
letter-1 target (v_last == c 2^{-1} mod p^2), both exact.

**Consistency leg.** L206's Lemma B decides the same cells by
criterion membership u* = -c (q - 2)^{-1} mod q^2 in <2> mod p^4
(d_4 = ord_{p^4}(2) = d p^2 -- the order RESUMES growing above the
stall, verified by divisor descent). The inventory verdict equals
the criterion verdict at all three nonempty cells and at the empty
one -- a live double-check of Lemma B at exotic moduli; a mismatch
would refute Lemma B.

## 5. The terrain verdict

The mechanism is one structure seen from two levels. At q = p, the
Wieferich stall puts an extra p into 2^d - 1, so every last value
is divisible by p -- one p too few remains for a predecessor, and
depth >= 2 dies. At q = p^2, that same extra p is the level-2
Fermat quotient b; the stall having spent the level-1 growth, b
becomes the step of an invertible arithmetic progression in the
last values, which therefore sweep every predecessor residue --
attainment is restored, at the bar exactly. The collapse does not
open a gap: it moves the completion structure up one level and
hands it back intact.

After this row, no gap cell g_q(r; c) in (0, infinity) has been
exhibited anywhere: none in the 144-cell chart (L206), none at any
odd prime (Corollary P), none at the first confined cells (W4). The
remaining terrain -- q = p^k, k >= 2, at r >= 3 and higher k, where
ord_{p^4}(2) = d p^2 resumes the level lift with base p^2 -- is the
remainder door's; its closure (attain-or-empty at ALL (p^k, r),
both known primes) is L251's stabilization theorem, under the
standing known-primes fence. A fence-bounded "no gap found" is a
fence datum, never a non-existence theorem.
