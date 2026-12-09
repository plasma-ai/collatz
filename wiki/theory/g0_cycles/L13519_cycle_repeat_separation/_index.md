---
name: theory/g0_cycles/L13519_cycle_repeat_separation
desc: |
  On a rational cycle of the shortcut map whose word has least period n,
  two different positions that begin with the same l letters have states
  whose difference, times the common denominator q, is at least 2^l. So
  the longest repeat of the word is below log2 of q times the spread of
  the cycle, and the word of an integer cycle has no repeat as long as
  log2 of its largest element.
tags: []
sources: []
id: L13519
statement: |
  T is the shortcut map: T(x) = x/2 at an even step and (3x + 1)/2 at an
  odd step. Let w = w_0 ... w_(n-1) be a word of letters 0 and 1 with K
  ones, at the positions j_0 < ... < j_(K-1), with 2^n > 3^K, and suppose
  that no rotation of w by 0 < s < n fixes it. Put Delta = 2^n - 3^K and
  rho(w) = sum over r < K of 3^(K-1-r) 2^(j_r), and let
  x_s = rho(sigma^s w) / Delta, where sigma^s w is w rotated to begin at
  its letter s. These are the states of the one rational cycle on which
  the letters of w say which branch is taken; they are positive, they
  are n different numbers, and they have one denominator q in lowest
  terms, q = Delta / gcd(Delta, rho(w)). If the cyclic positions s and
  s' are different and the l letters of w from s on equal the l letters
  from s' on, a of them being 1, then q |x_s - x_s'| >= 2^l and
  q |x_(s+l) - x_(s'+l)| >= 3^a. Consequently, if l_rep is the greatest
  such l and x_max and x_min are the greatest and the least state, then
  q (x_max - x_min) >= 2^(l_rep). For a cycle of T in the positive
  integers, where q = 1, this gives 2^(l_rep) < x_max. [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-01T02:28:29Z
updated: 2026-12-09T08:08:24Z
---

# theory/g0_cycles/L13519_cycle_repeat_separation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13519_cycle_repeat_separation/evidence/_index|evidence/]]: Exact checks of the separation on every primitive word of 2 to 14
letters with a positive cycle, on 94 cycles of the maps with an odd
additive constant, and on a word of 73 letters, with the word 1010 as
the control for the least period.

***

## Statement

`T(x) = x/2` at an even step and `T(x) = (3x + 1)/2` at an odd step. A
word `w = w_0 ... w_(n-1)` of letters 0 and 1 has K ones, at the
positions `j_0 < ... < j_(K-1)`. Suppose `2^n > 3^K`, and that w has
least period n: no rotation by `0 < s < n` fixes it. Put

    Delta = 2^n - 3^K,    rho(w) = sum_(r<K) 3^(K-1-r) 2^(j_r),
    x_s = rho(sigma^s w) / Delta    (0 <= s < n),

with `sigma^s w` the word rotated to begin at its letter s. The `x_s`
are the states of the one rational cycle on which w says which branch
is taken. They have one denominator in lowest terms,
`q = Delta / gcd(Delta, rho(w))`.

**Claim.** Let `s` and `s'` be different cyclic positions such that the
`l` letters from s on equal the `l` letters from `s'` on, and let a of
these letters be 1. Then

    q |x_s - x_s'| >= 2^l    and    q |x_(s+l) - x_(s'+l)| >= 3^a.

So, with `l_rep` the greatest such l,

    q (x_max - x_min) >= 2^(l_rep).

For a cycle of T in the positive integers, `q = 1` and
`2^(l_rep) < x_max`: no two positions of its word agree on
`ceil(log2 x_max)` letters.

## Proof

**The states.** Composing the n steps named by w sends x to
`(3^K x + rho(w)) / 2^n`: the 1 added at the odd step `j_r` is later
multiplied by 3 at each of the `K - 1 - r` odd steps that follow and
divided by 2 at each of the `n - j_r` steps from `j_r` on. The fixed
point is `rho(w) / Delta`, which is positive. Its state after s steps
is the fixed point for the rotated word.

**One denominator.** `Delta` is odd and prime to 3, so the denominator
q of a state `a/q` in lowest terms is too. At a letter 0 the next state
is `a/(2q)`; it is again a state, with an odd denominator, so a is even
and the next state is `(a/2)/q`, in lowest terms. At a letter 1 the
next state is `(3a + q)/(2q)`; likewise `3a + q` is even, and
`gcd((3a + q)/2, q) = gcd(3a, q) = 1`. So every state has the
denominator of its predecessor.

**Different states.** If `x_s = x_s'` then the two rotations of w name
the branches of the same cycle from the same point, so they are equal,
and `s = s'` since w has least period n.

**The separation.** Put `D_i = x_(s+i) - x_(s'+i)`. Both states take
the same branch at each of the first l steps, so the constants cancel:
`D_(i+1) = D_i / 2` at a letter 0 and `D_(i+1) = 3 D_i / 2` at a
letter 1. Hence

    2^l D_l = 3^a D_0.

The numbers `q D_0` and `q D_l` are integers, and they are not zero. As
`2^l` is prime to `3^a`, it divides `q D_0`; write `q D_0 = 2^l c`.
Then `q D_l = 3^a c`, and c is a non-zero integer. So
`q |D_0| >= 2^l` and `q |D_l| >= 3^a`. ∎

The last two assertions follow: `x_max - x_min >= |D_0|`, and for
`q = 1`, `x_max >= x_min + 2^l > 2^l`.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. The proof is above; it uses no claim
of the corpus and no published result.

**On record:** one adversarial reading, made on 2026-12-01, accepted the
claim for positive cycles indexed by their least period, and showed that
the least period is needed: the word `1010` has `q = 1` and two
positions that agree on every letter. The reader's check is in the
[evidence](evidence/_index.md) as a control. That reading is not a
filed review, so it gives no tier.

**What it says.** A long repeated factor of the word forces two states
of the cycle far apart: their difference carries the whole power of 2
of the repeated stretch. On an integer cycle this caps every repeat by
the binary length of the largest element: read cyclically, the n
positions of the word begin with n different words of
`ceil(log2 x_max)` letters.

**Relation to the corpus.**

- [[research/g0_cycles/integer_root_arithmetic/roots_and_repeats|The research page on roots and repeats]]
  has the same subtraction, in its section "Exact repeated-factor
  separation", for integer states and for a common odd denominator,
  with a word of 73 letters on which a stronger spacing holds. This
  claim records the statement with its hypotheses.
- [[theory/g0_cycles/L2939_two_edit_ordinary_cycle_rigidity/_index|L2939 compares two different integer cycles along a common arc]],
  in the accelerated presentation: an aligned common arc of L letters
  forces the two cycles to coincide when both maxima are below `3^L`.
  Here the two arcs lie on one cycle.
- [[theory/g0_cycles/L13520_saturated_words_below_linear_denominator_floor/_index|L13520 builds words with `q > 1` whose repeats are shorter than `log2 x_max`]],
  so the property this claim gives to integer cycles does not single
  them out among rational ones.
- [[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|The section "A repeated context inside a plateau" of the page on amplification and a count has reports that apply this principle to one plateau of a realizer of the logarithmic-depth family]];
  no second reader has read them.
- [[research/g0_cycles/binary_circuit_tower/valleys_and_cut_count|A page on the binary circuit tower uses the same subtraction for words in the circuits `110` and `10`]],
  where two valleys differ by a multiple of `24/q` in the
  coordinate `(x - 1)/6`; a second reader judged that statement to
  stand.
  [[research/g0_cycles/binary_circuit_tower/limits_of_later_methods|Another page of that folder reports rational cycles at coprime n and K on which every pair of cuts passes the test]];
  no second reader has read that report.

**What must not be concluded.**

- **No bound on the cycle.** The claim relates the repeats of the word
  to the size of the states. It bounds neither.
- **Nothing without the least period.** For a word that is a proper
  power, positions one period apart have the same state.
- **Not a criterion for `q = 1`.** Rational cycles with `q > 1` can have
  `2^(l_rep) < x_max` too; see L13520.
  Reports, not derived here, of saturated words with `q > 1` that pass
  further tests (on four phases, on the small prime powers of `Delta`)
  are in the section "What a proof at saturation must use" of
  [[research/g0_cycles/integer_root_arithmetic/roots_and_repeats|the research page on roots and repeats]].

**How to verify.** The proof is the four paragraphs above. Rerun the
evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/g0_cycles/L13519_cycle_repeat_separation/evidence/main.py

## Roadmap

The stated repeat-separation bound is closed at author standing (tier 0; no independent review or Lean formalization). Combining repeat separation with an integrality-sensitive obstruction beyond saturated rational cycles in [[research/g0_cycles/integer_root_arithmetic/roots_and_repeats|the roots-and-repeats analysis]] remains open.
