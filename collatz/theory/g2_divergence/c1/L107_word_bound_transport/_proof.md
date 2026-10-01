---
name: theory/g2_divergence/c1/L107_word_bound_transport/_proof
title: Proof of L107 (word-bound transport)
desc: |
  Proof of L107 (word-bound transport): the size-trajectory
  inequality behind the exponent ceiling (E doubles, O multiplies
  by at least 1/3 on sizes >= 1), the tuple-counting word bound via
  a surjection from E-run tuples onto skeleton elements, and the
  ray-multiplicity sum with the two-case logarithm split giving the
  class-wide depth divergence; a closing section on what the proof
  does not use (k, cl, schedules) and where tightness stands.
tags: []
sources: []
created: 2026-07-23T21:50:00Z
updated: 2026-07-23T21:50:00Z
---

# Proof of L107 (word-bound transport)

***

The statement is in [_index.md](_index.md); the element-model
conventions (Definition R1's size laws, words, skeletons) are named
there and used here without change. Throughout, M = (X, size, cl,
E, O) is an element model for the sign eps in {+1, -1},
n in X, x >= 1 is rational, and d >= 1 is an integer. Write
lg(x) = floor(log2 x).

## 1. The exponent ceiling (a)

**Claim (a).** Every applicable word w from n with |w|_O = d whose
endpoint has size <= x has E(w) <= 2d + lg(x).

*Proof.* Follow the size trajectory along w from s_0 = size(n) >= 1.
Each E-step multiplies the current size s by exactly 2. Each O-step
maps s to (2s - eps)/3, and since every size in the model is >= 1,

    (2s - eps)/(3s) >= (2s - 1)/(3s) >= 1/3    for s >= 1

(the first inequality is eps <= 1; the second is 2s - 1 >= s). So
every O-step multiplies size by at least 1/3, and

    size(w(n)) >= 2^(E(w)) 3^(-d) s_0 >= 2^(E(w)) 3^(-d).

If size(w(n)) <= x, then 2^(E(w)) <= 3^d x < 4^d 2^(lg(x) + 1), so
E(w) < 2d + lg(x) + 1; since E(w) is an integer,
E(w) <= 2d + lg(x). QED.

## 2. The per-depth word bound (b)

**Claim (b).** #{v in Sk_d(n) : size(v) <= x} <=
(2d + lg(x) + 1)^d, and sharper, <= binom(2d + lg(x) + d, d).

*Proof.* A word with |w|_O = d ending in O is determined by the
tuple (g_1, ..., g_d) of its E-run lengths: g_i >= 0 E-steps
precede the i-th O, and there is no terminal E-run. Set
B = 2d + lg(x). By (a), a word whose endpoint has size <= x has
g_1 + ... + g_d = E(w) <= B; in particular each g_i <= B, so at
most (B + 1)^d such words exist, and counting tuples by their sum
gives the sharper count binom(B + d, d) (weak compositions of at
most B into d parts).

The evaluation map w -> w(n), restricted to these words, is a
surjection onto {v in Sk_d(n) : size(v) <= x}: every element of
Sk_d(n) is w(n) for at least one applicable word with d O's ending
in O by definition, and if its size is <= x that word's E-runs
satisfy the tuple bound by (a). Hence the element count is at most
the word count. Injectivity of the evaluation map is not needed for
this direction (it would tighten the count toward the lower-bound
side, which is not claimed). QED.

## 3. The transported residual obstruction (c)

**Claim (c).** For every integer D >= 1,

    #{E^t v : v in Sk_d(n), d <= D, t >= 0, size(E^t v) <= x} <= (lg(x) + 1)(D + 1)(2D + lg(x) + 1)^D,

polylog in x for fixed D. Consequently, if a family drawn from
depths <= D(x) of a single element, or of at most polylog-many
source elements, has counting function >= delta x at scale x for
some delta > 0, then D(x) >= c(delta) log x / log log x for an
explicit c(delta) > 0 and all large x.

*Proof.* Ray multiplicity: size(E^t v) = 2^t size(v) >= 2^t, so
size(E^t v) <= x forces t <= lg(x) -- at most lg(x) + 1 values of
t per skeleton element. Counting the skeleton elements of size
<= x by (b) for each d <= D (the d = 0 term is the single element
n) and using that each term is at most (2D + lg(x) + 1)^D gives at
most (D + 1)(2D + lg(x) + 1)^D elements, whence the display.

For the divergence, let the family be drawn from depths <= D of at
most P_1(x) source elements with P_1 polylog. By the display,

    delta x <= P(x) (2D + lg(x) + 1)^D,

where P(x) = P_1(x) (lg(x) + 1)(D + 1) is polylog in x for
D <= log2 x (the only case where the factor (D + 1) needs
absorbing; see the case split). Take logarithms:

    log x - log(1/delta) - log P(x) <= D log(2D + lg(x) + 1).

Case D <= log2 x: the base satisfies 2D + lg(x) + 1 <=
3 log2 x + 1, so D >= (log x - o(log x)) / log(3 log2 x + 1),
which is >= c(delta) log x / log log x for all large x. Case
D > log2 x: log2 x itself exceeds c log x / log log x for all
large x, so the conclusion holds outright. QED.

## 4. What the proof does not use

Three absences, each a uniformity in the statement.

1. **The level k and the class data cl never appear.** Steps 1-3
   consume exactly two facts: size(E n) = 2 size(n) and
   size(O n) = (2 size(n) - eps)/3 on a size codomain bounded below
   by 1. Whatever cl is (any modulus 3^k, any class law), the
   bounds are unchanged: the transport is level-uniform because the
   argument cannot see the level.
2. **The sign enters only through the inequality eps <= 1.** Both
   signs give the O-step factor >= 1/3, so every bound is
   sign-uniform verbatim.
3. **No schedule, lift, or adversary choice appears.** The bounds
   quantify over ALL applicable words from n; any game played over
   the class realizes some subset of them.

On tightness, the converse discipline: (b) is an upper law only.
Within the class, R1's E class law combined with the exact O-domain
text entails the parity of every pre-O E-run (the class-entailment
result recorded under the claim number L132), improving the
attainable base to roughly d + lg(x)/2; and the true backward tree
(one member of the class) has each odd step's exponent parity fixed
by the parent's class mod 3, giving the base of the true-tree bound
on [[theory/g2_divergence/c1/L56_anchored_ray_family/_index|L56]] -- about
half of (b)'s. Neither improvement is consumed here, and neither
disturbs (a)-(c): the proofs above never used E-run freedom. What
the exact R1-internal ceiling is remains open -- the
r1_internal_tightness door records that question.
