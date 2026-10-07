---
name: theory/wall/wallk/L223_ola1_face_identification/_proof
desc: |
  Proof of L223 (face identification): the suffix margin identity by
  downward induction, the annotation formula with the parity lemma,
  the two exact periodicities (the 2-power tower for ord_{2^k}(3),
  LTE for ord_{3^j}(2)), the word-level window lemma, the face
  theorem via the ultrametric trichotomy, the sign-at-one-point
  reading, and the forced one-bit-skeleton remark that is part of
  the claim.
tags: []
sources: []
created: 2026-07-23T21:05:00Z
updated: 2026-10-07T20:44:17Z
---

# theory/wall/wallk/L223_ola1_face_identification/_proof

[[theory/wall/wallk/L223_ola1_face_identification/_index|..]]

***

Notation as on the claim page: q = 3, sign c in {+1, -1}, Syracuse
block form v -> (3v + c)/2^e with e = v_2(3v + c) >= 1, INTO-1 odd
chain v_0 -> ... -> v_r = 1, word (e_0, ..., e_{r-1}) in orbit
order. At step t: m = r - t, suffix word (e_t, ..., e_{r-1}),
rho_t = rho of the suffix word, S_t = e_t + ... + e_{r-1},
D_t = 3^m - c rho_t. For a word W = (f_0, ..., f_{m-1}) of length m,
rho(W) = sum_{i=0}^{m-1} 3^{m-1-i} 2^{F_{i-1}} with
F_i = f_0 + ... + f_i, F_{-1} = 0.

**Lemma 1 (suffix margin identity).** At every step t of every
realized chain: 3^m v_t + c rho_t = 2^(S_t).

*Proof.* Downward induction on t (upward on nothing: the anchor is
the chain's end). At t = r the suffix is empty, m = 0, rho_r = 0,
S_r = 0, and the identity reads v_r = 1, which is the INTO-1
condition. For the step, split the i = t term off rho_t: that term
is 3^{m-1} 2^0, and every later term of rho_t carries the common
factor 2^{e_t}, so rho_t = 3^{m-1} + 2^{e_t} rho_{t+1}. Using
3 v_t + c = 2^{e_t} v_{t+1}:

3^m v_t + c rho_t = 3^{m-1} (3 v_t + c) + c 2^{e_t} rho_{t+1} =
2^{e_t} (3^{m-1} v_{t+1} + c rho_{t+1}) = 2^{e_t} 2^(S_{t+1}) =
2^(S_t).

QED. (Equivalently: the margin identity of
[[theory/wall/wallk/L186_realized_class_congruence/_index|L186]] applied to the
suffix chain v_t -> ... -> v_r = 1; its mod-3^r face at t = 0 is
exactly L186's congruence. In the backward-tree formalism it is the
tower identity (i) of L176 at root N = 1, cited corroboratively.)

**Lemma 2 (annotation formula).** At every step t < r (so m >= 1;
the anchor t = r has rho_r = 0), rho_t is odd, D_t is even, and
v_2(v_t + 1) = v_2(2^(S_t) + D_t).

*Proof.* Parity: rho_t has exactly one odd term (the split-off
3^{m-1} 2^0; every later term carries a positive power of 2), so
rho_t is odd, and D_t = odd - c*odd is even. By Lemma 1,
v_t = (2^(S_t) - c rho_t)/3^m, so
v_t + 1 = (2^(S_t) + D_t)/3^m, and 3^m is odd, so the 2-adic
valuations of v_t + 1 and 2^(S_t) + D_t agree. QED.

The annotation is therefore a pure 2-adic comparison of the halving
budget S_t against the sign-indexed object D_t = 3^m - c rho_t.
What remains is to make the comparison finite (Lemmas 3-5) and to
read off the cases (the theorem).

**Lemma 3 (P2 periodicity, exact).** ord_{2^k}(3) = 2^(k-2) for
k >= 3 (and 1, 2 at k = 1, 2).

*Proof.* First the tower: v_2(3^(2^j) - 1) = j + 2 for j >= 1. Base
j = 1: v_2(9 - 1) = 3. Step: 3^(2^(j+1)) - 1 =
(3^(2^j) - 1)(3^(2^j) + 1); since 2^j is even, 3^(2^j) == 1 mod 8,
so the second factor is == 2 mod 4 exactly and v_2 gains exactly 1.
Hence 3^(2^(k-2)) == 1 mod 2^k (the tower at j = k - 2 gives
valuation k), while 3^(2^(k-3)) - 1 has valuation k - 1 < k for
k >= 4 (k = 3 directly: 3 != 1 mod 8). The order is a power of 2
dividing 2^(k-2) but not 2^(k-3). QED.

**Lemma 4 (P3 periodicity, exact).** ord_{3^j}(2) = 2*3^(j-1) for
j >= 1; that is, 2 is a primitive root mod 3^j.

*Proof.* ord_3(2) = 2 and v_3(2^2 - 1) = 1, so LTE gives
v_3(2^(2*3^(j-1)) - 1) = 1 + (j - 1) = j exactly and no proper
divisor of 2*3^(j-1) works (an odd order would force
2^(odd) == 1 mod 3, false; a shorter even order 2*3^i with i < j - 1
has valuation i + 1 < j). The order divides phi(3^j) = 2*3^(j-1)
and equals it. QED. (This is the same primitive-root fact that
drives the completion congruence of
[[theory/wall/wallk/L185_blind_bar_attainment/_index|L185]]; it is recorded here
because the mod-3-power face of the transfer mechanism runs on it.)

**Lemma 5 (window lemma; word-level -- free words allowed).** For
every word W of length m and every k >= 3, rho(W) mod 2^k is
determined by (i) the initial letters of W whose cumulative exponent
prefix is < k -- at most k letters, since the cumulative sums
strictly increase -- and (ii) m mod 2^(k-2). Explicitly, rho(W) ==
sum over that window of 3^((m-1-i) mod 2^(k-2)) 2^(F_{i-1})
(mod 2^k).

*Proof.* Every term of rho(W) with F_{i-1} >= k vanishes mod 2^k;
because every letter is >= 1 the prefix sums strictly increase, so
the surviving indices form an initial window of length at most k.
On the survivors, reduce the coefficient 3^{m-1-i} mod 2^k through
Lemma 3. QED. (The lemma is word-level and proved here in full; it
has no counterpart at L176, and nothing below depends on a
citation.)

**Theorem (face identification via the transfer table).** Fix
k >= 3 and let T_k(a, u) = v_2((3^a - u) mod 2^k) for a in
Z/2^(k-2) and odd u in Z/2^k, with the flag value k when the residue
is 0 (meaning v_2 >= k). At every step of every realized INTO-1
chain at either sign, with d = T_k(m mod 2^(k-2), c rho_t mod 2^k):

1. if d < k and S_t != d, then v_2(v_t + 1) = min(S_t, d);
2. if d < k and S_t = d, then v_2(v_t + 1) > d, and its exact value
   is v_2(2^(S_t) + D_t), computable by the same read at any k'
   large enough;
3. if d = k (flag), then v_2(D_t) >= k; escalate k.

The index pair is computable from the letter window of Lemma 5
alone, and neither T_k nor the window reads r or t: one finite
object serves all depths, and the uniformity is structural,
inherited from the exactness (no error term) of Lemma 1.

*Proof.* The index is well-defined: 3^m mod 2^k depends on m only
through m mod 2^(k-2) (Lemma 3), and c rho_t mod 2^k is odd
(Lemma 2) and determined by the window (Lemma 5). For an integer n,
v_2(n) equals v_2 of its residue mod 2^k whenever that residue is
nonzero -- so d < k forces v_2(D_t) = d exactly, and the flag case
d = k means precisely v_2(D_t) >= k. The rest is the ultrametric
trichotomy applied to 2^(S_t) + D_t: when v_2(2^(S_t)) = S_t and
v_2(D_t) = d differ, the sum has valuation min(S_t, d); when they
agree, the sum has valuation strictly greater than the common value.
Lemma 2 converts each case into the annotation. QED.

**The sign-reading statement.** The sign c enters the entire
mechanism at exactly one point: which of the two odd numbers
+rho_t, -rho_t is compared 2-adically against 3^m -- the index sign
c rho_t. At fixed word data (m, rho_t), flipping the sign flips the
index; on the census (r <= 8, E <= 20, both signs) 5289 of the 5370
realized steps read a different table value under the flip. The
annotation ladder is sign-consuming at fixed word data.

**Remark (forced one-bit skeleton -- the skeptic caveat; part of
the claim).** For odd x, y, exactly one of v_2(x - y), v_2(x + y)
equals 1: their sum is 2x with v_2(2x) = 1, so they cannot both be
>= 2, and if both were = 1 the sum would have valuation >= 2. Taking
x = 3^a mod 2^k, y = u: EVERY cell of the transfer table satisfies
T_k(a, u) != T_k(a, -u) -- 8192 of 8192 cells at k = 8 -- by
elementary 2-adic force, before any dynamics is consulted. The mere
cell-level sign-asymmetry of the face is therefore bookkeeping, of
exactly the genre of
[[theory/wall/wallk/L186_realized_class_congruence/_index|L186]]'s forced
minima-variance: a one-bit skeleton that any sign-blind skeptic
should refuse to count as content. The sign-consuming content of
the face, if any exists, lives in the value distribution of the
>= 2 branch -- which sign receives the deep valuation at a given
window, and how deep -- and that is the object a builder consuming
this face must actually read.
