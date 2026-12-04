---
name: theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor
desc: |
  Among the primitive words in the narrow window whose longest repeat is
  at most log2 of the largest state of their rational cycle, the reduced
  denominator q has no lower bound linear in the length n. One explicit
  word of 6,843,900 letters has log2 q below n/25 - 4 log2(2n), and an
  infinite family has log2 q = o(n) with q not dividing the least common
  multiple of the proper cell denominators. No word with q = 1 is built.
tags: []
sources: []
id: L13520
statement: |
  For a word w of n letters 0 and 1 with K ones at the positions
  j_0 < ... < j_(K-1) and Delta = 2^n - 3^K > 0, put
  rho(w) = sum over r < K of 3^(K-1-r) 2^(j_r), let
  x_s = rho(sigma^s w) / Delta be the states of its rational cycle of the
  shortcut map, q(w) = Delta / gcd(Delta, rho(w)) their common
  denominator, x_max(w) the greatest state, and l_rep(w) the greatest l
  for which two different cyclic positions of w begin with the same l
  letters. Call w primitive when no rotation by 0 < s < n fixes it, in
  the window when 0 < n - K log_2 3 < 1/4, and saturated when
  l_rep(w) <= log_2 x_max(w). (a) There is an explicit primitive
  saturated word in the window with n = 6843900, K = 4318020,
  l_rep = 3275, 2^5941 <= x_max < 2^5942 and 2^260717 <= q < 2^260718, so
  that log_2 q < n/25 - 4 log_2(2n). (b) For every j >= 3, with G the
  product of the first j odd primes, there are coprime b = 5S and k and a
  primitive saturated word in the window with n = bG and K = kG such
  that q(w) > 1, q(w) does not divide the least common multiple of the
  numbers 2^(bd) - 3^(kd) over the proper divisors d of G, and
  log_2 q(w) / n < (1 + 1/b) phi(G)/G + (sum of the primes dividing G)/G.
  The right side tends to 0 as j grows. Hence for every c > 0 and every
  C there is a primitive saturated word in the window with
  log_2 q(w) < c n - C log_2(2n). [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-01T02:32:23Z
updated: 2026-12-04T02:53:16Z
---

# theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_proof|_proof]]: Proof of the two clauses: an explicit primitive word of 6,843,900
letters in the narrow window whose longest repeat is below the binary
length of its largest state and whose reduced denominator is below
n/25 - 4 log2(2n) bits, and an infinite family of such words whose
denominators keep the cyclotomic factor of full order and have
log2 q = o(n). The setting, the word, its repeats, its height, the
cancellation by four periods, the family, the checks and what the
argument uses.

[[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/evidence/_index|evidence/]]: Exact checks of the two words: the word of 6,843,900 letters of clause
(a), with its window, repeats, denominator and whole cycle, and the
member of 604,275 letters of the family of clause (b), with its
cyclotomic factor of full order and a control with one pair of letters
exchanged.

***

## Statement

A word `w` of n letters 0 and 1 has K ones, at the positions
`j_0 < ... < j_(K-1)`, and `Delta = 2^n - 3^K > 0`. Put

    rho(w) = sum_(r<K) 3^(K-1-r) 2^(j_r),    x_s = rho(sigma^s w) / Delta,

the states of the rational cycle of the shortcut map on which w says
which branch is taken, and

- `q(w) = Delta / gcd(Delta, rho(w))`, the common denominator of the
  states;
- `x_max(w)`, the greatest state;
- `l_rep(w)`, the greatest l for which two different cyclic positions of
  w begin with the same l letters.

The word is **primitive** when no rotation by `0 < s < n` fixes it,
**in the window** when `0 < n - K log_2 3 < 1/4`, and **saturated**
when `l_rep(w) <= log_2 x_max(w)`.

**Claim.**

- **(a), one word.** An explicit primitive saturated word in the window
  has `n = 6,843,900`, `K = 4,318,020`, `l_rep = 3275`,
  `2^5941 <= x_max < 2^5942` and `2^260717 <= q < 2^260718`. So
  `log_2 q < n/25 - 4 log_2(2n)`, which is more than 273,660.
- **(b), a family.** For every `j >= 3`, with G the product of the first
  j odd primes, there are coprime `b = 5S` and k and a primitive
  saturated word in the window with `n = bG` and `K = kG` such that
  `q(w) > 1`, `q(w)` does not divide the least common multiple of the
  numbers `2^(bd) - 3^(kd)` over the proper divisors d of G, and

      log_2 q(w) / n < (1 + 1/b) phi(G)/G + (sum_(p | G) p) / G.

  The right side tends to 0 as j grows.

Hence for every `c > 0` and every C some primitive saturated word in the
window has `log_2 q(w) < c n - C log_2(2n)`.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The proof is on the
[proof page](_proof.md) and uses no claim of the corpus as a premise.

- **Clause (a) is checked completely by program.** The
  [evidence](evidence/_index.md) builds the word from the text of the
  proof page and finds every figure of the clause in exact arithmetic:
  the window, primitivity, `l_rep` by ranking every cyclic factor, q by
  a greatest common divisor with the full numerator, and the whole
  cycle, letter by letter, with its greatest and least states. It also
  finds `q = lcm(F_3, F_4, F_5, F_7)` exactly, with
  `F_d = 2^(16295 d) - 3^(10281 d)`.
- **Clause (b) rests on the proof.** The evidence checks one member,
  `G = 105` with `(b, k) = (5755, 3631)` and `n = 604,275`, in the same
  way, and finds every figure the proof gives for it. For that member
  `log_2 q / n` is 0.581. The other members and the limit are not
  checked by program.
- **On record:** one adversarial reading of the whole argument, made on
  2026-12-01 by gpt-6.2-astra, the model that wrote the proof, in a
  fresh session charged to break it. Its verdict was that the argument
  stands. It rebuilt the word of clause (a) and three members of the
  family with its own programs. Its one repair is applied on the proof
  page: the member `(5755, 3631)` is the first pair that an enumeration
  of upper mediants admits, and not the first that the rule with
  convergents admits. That reading is not a filed review, so it gives no
  tier.
- **Derived again for this card:** the Setting of the proof page and
  sections 1 to 4, which prove clause (a). **Read once and not derived
  again:** section 5, which proves clause (b).

**What it says.**
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 shows that the word of a cycle of T in the positive integers is saturated]].
So a lower bound `q(w) >= 2` for every primitive saturated word in the
window would exclude the cycles of T whose words lie in the window, and
one may ask for more: a bound for `log_2 q(w)` that grows with n. This
claim says that no such bound is linear in n. The two properties that
make a word saturated can be had cheaply: labels in every packet of the
word keep every repeat shorter than a packet and a few letters, and
three packets of ones raise the cycle above that length. The
denominator stays small because the block numerators are a sum of
functions of small period.

In clause (a) those periods are 3, 4, 5 and 7, all proper divisors of
the number 420 of blocks. In clause (b) one more term, of the full
period G, puts the cyclotomic factor of full order into q, so the words
of the family are not sums of proper periods. The price is the rate: for
the family `log_2 q / n` is about `phi(G)/G`, which tends to 0 only like
the reciprocal of the logarithm of the largest prime. The word of
clause (a) is the one word in hand that lies below `n/25`.

**Relation to the corpus.**

- [[theory/g0_cycles/L1143_decorated_denominator_family/_index|L1143 has the cancellation for sparse decorations on two coprime periods]],
  with a Lean proof. Its words repeat a base block, so their repeats are
  many blocks long and they are not saturated.
- [[theory/g0_cycles/L13061_paired_rational_period_superposition/_index|L13061 superposes two guarded macros]].
  Its words are not saturated either.
- [[theory/g0_cycles/L1052_large_minimum_nearfull_conductor_gcd/_index|L1052 has primitive words whose greatest common divisor is nearly all of `Delta`]],
  so that `log_2 q = o(n)` there too, with the greatest state less than
  16 times the least. The new point here is that the words are
  saturated.
- [[research/g0_cycles/integer_root_arithmetic/roots_and_repeats|The research page on roots and repeats]]
  has a family of rational cycles with light repeats, from de Bruijn
  cycles; its denominators are not bounded there.

**What must not be concluded.**

- **Nothing about the cycles of T.** Every word built has `q > 1`. The
  claim removes one way of excluding integer cycles in the window; it
  finds none.
- **No lower bound for q.** Whether `q(w) >= 2` on every primitive
  saturated word in the window is open, and so is every bound that
  grows more slowly than each linear function of n.
- **Nothing for coprime n and K.** The word of clause (a) has
  `gcd(n, K) = 420`, and the words of the family have `gcd(n, K) = G`.
- **Not a statement about most words.** The words are built for the
  purpose. Nothing is said about the denominator of a typical word.
- **The divisor property of clause (b) needs its construction.** The
  evidence has a control: exchanging one pair of letters of the member
  it checks puts the prime 1051, a factor of the cyclotomic part, into
  `gcd(Delta, rho)`.

**How to verify.** Read the Setting and sections 1 to 4 of the
[proof page](_proof.md) for clause (a), and section 5 for clause (b).
Then rerun the evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/evidence/main.py

## Roadmap

The open statement is the one this claim leaves: a prime power dividing
`Delta` that does not divide `rho(w)`, for every primitive saturated
word in the window, or a word with `Delta` dividing `rho(w)`. The case
of coprime n and K is untouched by the constructions here.

A report names the form of the floor that this claim does not refute:
DEN, `log_2 q(w) >= c n / gcd(n, K) - C log_2(2n)` on every primitive
word in the window. As reported, and not derived, DEN would give L526
when `C/c <= 2500`, and a quadratic form at `q = 1` would give it for
every constant up to 183.56;
[[research/g0_cycles/integer_root_arithmetic/denominator_floor|the page on the denominator floor has both thresholds with their argument]].

Further reports, not derived here, give primitive saturated words in
the window with `q > 1` and coprime n and K that pass a test on four
phases and a test on the small prime powers of `Delta`;
[[research/g0_cycles/integer_root_arithmetic/roots_and_repeats|the last section of the research page on roots and repeats has the statements, their arguments and what a second reader judged]].
None of this bounds q.
