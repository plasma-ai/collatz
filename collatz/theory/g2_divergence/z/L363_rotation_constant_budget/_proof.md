---
name: theory/g2_divergence/z/L363_rotation_constant_budget/_proof
title: 'Proof of L363 (rotation-constant budget: M2 at A = 3 strict)'
desc: |
  Proof of L363: Lemma A by telescoping/periodicity of the
  half-integer-shifted floor, Lemma B by the never-integer unit
  interval and half-integer endpoints plus mod-q residue counting,
  the A = 3 strict Theorem from the deviation block against the
  convergent bound, Prop P from the 2^(1/q)-scaling brackets, and
  Prop L in closed form.
tags: []
sources: []
created: 2026-07-24T00:38:53Z
updated: 2026-07-24T00:38:53Z
---

# Proof of L363 (rotation-constant budget: M2 at A = 3 strict)

***

Everything below is exact integer and rational arithmetic; L3 =
log2 3 appears only through integer power comparisons and the two
classical convergent facts re-derived in step 0.

## 0. Setting and the two classical facts

L3 = log2 3 is irrational: 2^a = 3^b for positive integers is
impossible by parity, so the continued fraction of L3 is infinite.
Let h_k/q_k be its convergents (h = numerator, q = denominator;
h/q >= 1 so q <= h always, with equality only at the convergent
(1,1)). A rung (h, q) is *supercritical* when 3^q > 2^h,
equivalently h/q < L3.

Two classical facts about consecutive convergents p/r, p'/r' of an
irrational x, re-derived here in the form used:

- (C1, determinant and straddle) p' r - p r' = +-1, and x lies
  strictly between p/r and p'/r'. Consequently
  |x - p/r| < |p/r - p'/r'| = 1/(r r').
- (C2, previous-convergent inverse) If (h, q) is a supercritical
  rung of L3 with previous convergent (h-, q-), then
  h- q - h q- = +1. Indeed |h- q - h q-| = 1 by C1, and the
  straddle puts the fraction h-/q- on the opposite side of L3 from
  h/q; supercriticality means
  h/q < L3 < h-/q-, so h-/q- - h/q > 0, i.e. h- q - h q- > 0.
  Hence q h- == 1 (mod h), and since 0 <= h- < h (numerators
  strictly increase), h- IS the residue q^{-1} mod h. (For the
  first rung (1,1) use the standard convention h- = p_{-1} = 1,
  i.e. r* = 0 mod 1 -- everything at h = 1 is trivial.)

The profile: for coprime (h, q) with q <= h,

    w_mid(h,q)[n] = floor((2q(n+1)-1)/(2h)) - floor((2qn-1)/(2h)),
    n = 0, ..., h-1.

Ones count: the sum telescopes to floor((2qh-1)/(2h)) -
floor(-1/(2h)) = (q-1) - (-1) = q. Rotations are left rotations
rot_r(w)(n) = w[(n+r) mod h]. For a binary word w of length h with
one-positions j_0 < ... < j_{q-1},

    c_w = sum_{i=0}^{q-1} 3^{q-1-i} 2^{j_i}
        = 3^{q-1} sum_{i=0}^{q-1} 2^{j_i - i L3}      (3 = 2^{L3}).

## 1. Lemma A (intercept shift)

*For every r in [0, h) and every n in Z (extending w_mid
h-periodically),*

    rot_r(w_mid(h,q))(n) = floor((n+1)q/h + phi_r) - floor(nq/h + phi_r),
    phi_r = (2qr - 1)/(2h).

*Proof.* Set F(x) = floor((2qx-1)/(2h)), so w_mid(n) = F(n+1) - F(n)
on [0, h). F(n+h) = floor((2qn - 1 + 2qh)/(2h)) = F(n) + q, so the
difference F(n+1) - F(n) is h-periodic in n and the definition
extends to all of Z. Hence

    rot_r(w_mid)(n) = w_mid((n+r) mod h) = F(n+r+1) - F(n+r),

and (2q(n+r) - 1)/(2h) = nq/h + (2qr-1)/(2h) = nq/h + phi_r. QED

Two features of phi_r carry the rest of the proof: the numerator
2qr - 1 is ODD, so nq/h + phi_r = (2qn + 2qr - 1)/(2h) has odd
numerator over the even denominator 2h and is NEVER an integer; and
h phi_r is a half-integer.

## 2. Lemma B (deviation-multiset closed form)

Fix r; write phi = phi_r, c0 = floor(phi), theta = phi - c0 in
(0, 1), and define

    m_r = ((qr - 1) mod h) + 1  in  [1, h].

First, (1 - theta) h = h - m_r + 1/2: writing qr - 1 = ah + b with
b in [0, h), we get 2qr - 1 = 2ah + (2b + 1) with 0 <= 2b + 1 < 2h,
so theta = (2b+1)/(2h) and (1-theta)h = h - b - 1/2 = h - m_r + 1/2
(m_r = b + 1). The map r -> m_r is a bijection [0, h) -> [1, h]
(r -> (qr - 1) mod h is affine with gcd(q, h) = 1), with m_r = 1
exactly at r = r* := q^{-1} mod h, and m_0 = h.

*Let j_0 < ... < j_{q-1} be the one-positions of rot_r(w_mid) in
[0, h). Then*

    { j_i q - i h : i = 0..q-1 } = { h - m_r - q + 1, ..., h - m_r }

*(exactly q consecutive integers), and within the block, j_i q - ih
is the unique element congruent to -ih (mod q). In particular*

    max_i (j_i q - ih) = h - m_r,  min_i (j_i q - ih) = h - m_r - q + 1,
    |j_i - i h/q| <= (h-1)/q  for all i and all r,

*with the global maximum (h-1)/q attained at exactly one (r, i) pair
per pair (h, q): at the rotation r = r* and no other.*

*Proof.* By Lemma A the prefix ones-count of v = rot_r(w_mid) is
S(n) = floor(nq/h + phi) - c0 (telescoping; S(0) = 0, S(h) = q).
v is binary because the interval (nq/h + phi, (n+1)q/h + phi] has
length q/h <= 1 and contains at most one integer. The i-th
one-position (i = 0..q-1) is characterized by S(j_i) = i,
S(j_i + 1) = i + 1:

    floor(j_i q/h + phi) = i + c0,  floor((j_i + 1) q/h + phi) = i + 1 + c0.

Since nq/h + phi is never an integer (odd numerator over 2h), both
floors give STRICT inequalities:

    j_i q/h + phi < i + 1 + c0 < (j_i + 1) q/h + phi,

i.e. beta - 1 < j_i < beta with beta = (i + 1 + c0 - phi) h/q. Over
the common denominator 2q,

    beta = (i+1+c0) h/q - (2qr-1)/(2q) = (2h(i+1+c0) - (2qr-1)) / (2q),

with the numerator ODD (even minus odd), so beta is not an integer,
and j_i is the UNIQUE integer in the open unit interval
(beta - 1, beta). Subtracting i h/q:

    j_i - i h/q  in  ( (1-theta) h/q - 1, (1-theta) h/q ).

Multiplying by q: d_i := j_i q - ih is an integer in the open
interval I = ((1-theta)h - q, (1-theta)h) whose endpoints are
HALF-INTEGERS ((1-theta)h = h - m_r + 1/2), so I contains exactly q
integers and they are consecutive: {h - m_r - q + 1, ..., h - m_r}.
The d_i have pairwise distinct residues mod q (d_i == -ih (mod q)
and gcd(h, q) = 1), and q consecutive integers realize each residue
class mod q exactly once; an injection between two q-element sets is
a bijection. This gives the set equality and the residue
characterization.

Bounds: m_r >= 1 gives d_i <= h - 1; m_r <= h gives d_i >= 1 - q >=
-(h - 1) (q <= h). So |d_i| <= h - 1, i.e. |j_i - i h/q| <= (h-1)/q.
Attainment of d_i = h - 1 requires m_r = 1, i.e. r = r*
(bijectivity), where h - 1 lies in the block and is hit by exactly
one i (the unique element of its residue class); for every other r,
m_r >= 2 caps d_i at h - 2. QED

**Corollary B1 (bracket forms).** d_i/q in [-(q-1)/q, (h-1)/q]
subset (-1, h/q) for every rotation; at r = 0 (m_0 = h) the block is
{-(q-1), ..., 0} -- the aligned phase has deviations in (-1, 0] with
j_i = floor(ih/q).

**Corollary B2 (the equidistribution clause, sharpened and scoped).**
|j_i - i h/q| <= (h-1)/q for every rotation of every w_mid(h,q), for
ALL coprime pairs q <= h -- convergent or not (Lemmas A and B nowhere
use the convergent property). At supercritical rungs h/q < L3, so
(h-1)/q < h/q < L3 < 2 -- the splice program's asked-for clause
"|j_i - i h/q| <= 2" holds there WITH room. Scope loud: the < 2 form
is supercritical-only; for a general coprime pair only (h-1)/q holds
(counterexample to <= 2: (h, q) = (7, 2), where (h-1)/q = 3).

**Corollary B3 (the measured extremes are theorems).** The maximum
of |j_i - i h/q| over all rotations and positions is exactly
(h-1)/q, attained exactly once per pair, at rotation r* = q^{-1} mod
h. Nothing below cites any measured value.

**Corollary B4 (extremal rotation = previous convergent numerator).**
At every supercritical convergent rung, r* = h-. *Proof.* C2 gives
q h- == 1 (mod h) with h- in [0, h). QED

## 3. Theorem (M2 at A = 3, strict, with margin)

*For every supercritical convergent rung (h, q) and EVERY rotation w
of w_mid(h,q):*

    3^{q-1} <= c_w,
    (q/2) 2^{-1/q'} 3^{q-1} < c_w < 3q 3^{q-1} 2^{-1/q}.

*Proof.* c_w = 3^{q-1} sum_i 2^{e_i} with e_i = j_i - i L3 =
d_i/q - i (L3 - h/q). By C1, 0 < L3 - h/q < 1/(q q'), so for
i in [0, q-1]:

    0 <= i (L3 - h/q) <= (q-1)(L3 - h/q) < (q-1)/(q q') < 1/q'.

By Lemma B:

- Upper: e_i <= d_i/q <= (h-1)/q = h/q - 1/q < L3 - 1/q, so
  2^{e_i} < 3 * 2^{-1/q}, and summing q terms,
  c_w < 3q 3^{q-1} 2^{-1/q}.
- Lower: e_i > d_i/q - 1/q' >= -(q-1)/q - 1/q' > -1 - 1/q', so
  2^{e_i} > 2^{-1} 2^{-1/q'}, and c_w > (q/2) 2^{-1/q'} 3^{q-1}.
- Trivial lower: every term of c_w = sum_i 3^{q-1-i} 2^{j_i} is a
  positive integer and the i = 0 term is >= 3^{q-1} 2^0. QED

The budget consumption downstream is verbatim with A = 3: bits(c_w)
<= h + ceil(log2(3q)) for every rotation, since (q-1) L3 =
q L3 - L3 < h + 1/q' - L3 <= h - 0.58 at every supercritical rung.
The margin 2^{-1/q} is free sharpening; nothing downstream needs it.

## 4. Proposition P (the complete profile order)

*Let (h, q) be a supercritical rung with q' > q -- every rung except
(1,1), where h = 1 makes all claims trivial (q' > q fails only
there: q' = q a' + q- >= q + 1 whenever q- >= 1, and q- = 0 only at
the first convergent). Write c_r for the rotation constant of
rot_r(w_mid) and m_r as in Lemma B. Then c_r is STRICTLY DECREASING
in m_r: m_r < m_s implies c_r > c_s. Hence the h rotation constants
are pairwise distinct, the unique maximizer is r* = q^{-1} mod h =
h-, the unique minimizer is r = 0, and the sorted order of the
profile is the order of m_r.*

*Proof.* From the Theorem's exponent decomposition and Lemma B's set
equality, for any rotation with index m := m_r,

    2^{-1/q'} S(m) < c_r / 3^{q-1} <= S(m),
    S(m) := sum_{d = h-m-q+1}^{h-m} 2^{d/q},

where the right inequality uses i (L3 - h/q) >= 0 and the left uses
i (L3 - h/q) < 1/q' strictly (the pairing of i to d is irrelevant to
both bounds). The bracketing sums scale by exactly 2^{1/q} per unit
decrease of m: S(m) = 2^{(h-m)/q} S_0, S_0 = sum_{t=0}^{q-1}
2^{-t/q}. So for m_r < m_s:

    c_r / c_s > 2^{-1/q'} S(m_r) / S(m_s) = 2^{(m_s - m_r)/q} 2^{-1/q'}
              >= 2^{1/q - 1/q'} > 1,

since q' > q. QED

**Corollary P1 (proven integer lower form).** 2 c_w > q 3^{q-1} for
every rotation at every supercritical rung. *Proof.* For rungs with
q' >= 2: by Proposition P's bracket, c_w/3^{q-1} > 2^{-1/q'} S(h)
for every rotation (S is smallest at m = h), and S(h) =
sum_{t=0}^{q-1} 2^{-t/q} = (1/2)/(1 - 2^{-1/q}) (geometric sum with
ratio 2^{-1/q}, first term 2^0, last 2^{-(q-1)/q}; the closed form
follows from (1 - 2^{-1/q}) sum = 1 - 2^{-1} = 1/2). Using
1 - 2^{-x} <= x ln 2 (convexity of 2^{-x} above its tangent at 0):
S(h) >= q/(2 ln 2). Hence

    c_w/(q 3^{q-1}) > 2^{-1/q'} / (2 ln 2) >= 2^{-1/2} / (2 ln 2)
                    = 0.5100... > 1/2.

At (1,1): c = 1 and q 3^{q-1} = 1, and 2 > 1 directly. QED

## 5. Proposition L (closed-form extremal ratios)

*Along the supercritical ladder (q -> infinity),*

    max_r c_r/(q 3^{q-1}) -> 3/(2 ln 2) = 2.16404256...,
    min_r c_r/(q 3^{q-1}) -> 1/(2 ln 2) = 0.72134752... .

*Proof.* By Proposition P the maximum is at m = 1 and the minimum at
m = h; by its bracket, each ratio lies in (2^{-1/q'} G(m), G(m)]
with G(m) = (1/q) 2^{(h-m)/q} (1/2)/(1 - 2^{-1/q}). As q ->
infinity along supercritical rungs: 2^{-1/q'} -> 1; for m = 1,
2^{(h-1)/q} = 2^{h/q - 1/q} -> 2^{L3} = 3 (h/q -> L3 since
|L3 - h/q| < 1/(q q') -> 0); for m = h, 2^{(h-h)/q} = 1; and
q (1 - 2^{-1/q}) -> ln 2 gives (1/q)(1/2)/(1 - 2^{-1/q}) ->
1/(2 ln 2). QED

## 6. Where each hypothesis is used (audit trail)

- gcd(h, q) = 1: Lemma B's residue bijection and the r -> m_r
  bijection. q <= h: the binary property of the profile and the
  |d_i| <= h - 1 merge of the two one-sided bounds.
- The convergent property: NOT used in Lemmas A/B (they hold at
  every coprime pair). Used at: B4/C2 (r* = h-), the Theorem
  (0 < L3 - h/q < 1/(q q') needs h/q a convergent, supercritical
  for the sign), Prop P (q' > q), Prop L (h/q -> L3).
- Supercriticality (3^q > 2^h): the sign of L3 - h/q (drift
  direction) in the Theorem and P; the < 2 refinement in B2; the
  straddle direction in C2.
- Irrationality of L3: infinitude of the ladder (Prop L's limit is
  along an infinite sequence); never-integer values are carried by
  the ODD NUMERATOR of phi_r, not by irrationality.
