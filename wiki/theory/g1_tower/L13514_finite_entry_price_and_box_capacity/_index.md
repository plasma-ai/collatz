---
name: theory/g1_tower/L13514_finite_entry_price_and_box_capacity
desc: |
  Every positive integer that follows enough near-critical blocks of
  one depth d, of the order of d^2 of them, has about a^2 bits,
  whatever the word. The proof counts a box of digits chosen without
  the word; no such box holds more than a^2 bits, so the method stops
  there. Grouping the blocks does not help: an explicit word passes
  many exact contacts and the next divisibility with a wrong next
  coefficient.
tags: []
sources: []
id: L13514
statement: |
  T is the shortcut map: T(x) = x/2 for even x and T(x) = (3x + 1)/2 for
  odd x. All logarithms have base two, and alpha = log 3. Fix an integer
  d >= 7 and put h = alpha d, a = floor(h) - 2, D = 3^d and s = 2^a / D.
  A word is b_0 ... b_(L-1) with letters 0 and 1, and
  B_i = b_0 + ... + b_(i-1). A follower of the word is a positive
  integer X whose parity word under T begins
  1^d 0^(a-d+b_0) ... 1^d 0^(a-d+b_(L-1)).
  (a) Put p = a - ceil(log(2a + 2)) - 2, m = 2p,
  k = floor((p^2 - 1)/a) and n = m + k + 1. For every word of L >= n
  letters with 2^L > 2^(a+1) D^m, every follower has
  log(X + 1) > a k - (h - a)(m + 1) - a - 1 + B_(n-p).
  (b) Let a >= 1 be an integer, J a finite set of integers, and for
  each j in J let v_j be an integer and Z_j >= 1 an integer. If there
  are integers e_0 and e_1 such that for every choice of integers
  0 <= z_j <= Z_j both sum_j 2^(v_j - e_0) z_j and
  sum_j 2^(v_j - j - e_1) z_j are integers in [0, 2^a), then
  sum_j log(Z_j + 1) <= a^2.
  (c) Let a >= 60 and l >= 8, m = floor(a/3) and S = (m + 2) l + a. For
  a word g of l letters let H_g = sum_(i<l) 2^(B_i(g)) s^i and |g| its
  number of ones. Let V = 0^(l-2) 0 1, U = 0^(l-2) 1 0 and W = 1^l, let
  g_0, ..., g_(2m-1) be the groups of the word V^(m-1) U W^m,
  C_i = 2^(|g_0| + ... + |g_(i-1)|), and Q_0 = 1, Q_1 = -2^l,
  Q_m = 2^S, Q_(m+1) = -2^(S+1), Q_j = 0 otherwise. Then 2^(l j)
  divides Q_j, sum_j |Q_j| < 2^(a l / 2), the numbers
  R_i = sum_j Q_j C_(i-j) H_(g_(i-j)) / C_i vanish for
  i = m + 1, ..., 2m - 2, and R_(2m-1) = 2^(S - 1 - (m-1) l) s^(l-1),
  which is not 0 and has 2-adic valuation a l + 3 l - 1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-11-30T22:00:00Z
updated: 2026-11-30T22:04:39Z
---

# theory/g1_tower/L13514_finite_entry_price_and_box_capacity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_proof|_proof]]: Proofs of a lower bound of about a^2 bits for every positive integer
that follows enough blocks of one depth, whatever the word; of the
ceiling a^2 for the number of bits in a box of digits chosen without
the word; and of an example in which the continuation step of the
first proof fails for grouped blocks. The setting, the three proofs,
and what they do not give.

[[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/evidence/_index|evidence/]]: Exact checks for the entry price, the capacity of a box and the
grouped example: the proof of the entry price run step by step at
depths 7 to 10, the capacity bound on every small box, and the
grouped example at three pairs of depth and group length.

***

## Statement

**The setting.** `T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for
odd x. All logarithms have base two, and `alpha = log 3`. Fix an
integer `d >= 7` and put

    h = alpha d,    a = floor(h) - 2,    D = 3^d,    s = 2^a / D.

A **word** is `b_0 ... b_(L-1)` with letters 0 and 1, and
`B_i = b_0 + ... + b_(i-1)`. A **follower** of the word is a positive
integer X whose parity word under T begins with the L blocks
`1^d 0^(a-d+b_i)`.

**Claim.**

- **(a), the entry price.** Put `p = a - ceil(log(2a + 2)) - 2`,
  `m = 2p`, `k = floor((p^2 - 1)/a)` and `n = m + k + 1`. For every
  word of `L >= n` letters with `2^L > 2^(a+1) D^m`, every follower has
  `log(X + 1) > a k - (h - a)(m + 1) - a - 1 + B_(n-p)`.
- **(b), the capacity of a box.** Let `a >= 1` be an integer, J a
  finite set of integers, and for each j in J let `v_j` be an integer
  and `Z_j >= 1` an integer. Suppose there are integers `e_0` and `e_1`
  such that for every choice of integers `0 <= z_j <= Z_j` both
  `sum_j 2^(v_j - e_0) z_j` and `sum_j 2^(v_j - j - e_1) z_j` are
  integers in `[0, 2^a)`. Then `sum_j log(Z_j + 1) <= a^2`.
- **(c), grouped blocks.** Let `a >= 60` and `l >= 8`, and put
  `m = floor(a/3)` and `S = (m + 2) l + a`. For a word g of l letters
  let `H_g = sum_(i<l) 2^(B_i(g)) s^i`, and let `|g|` be its number of
  ones. Let `V = 0^(l-2) 0 1`, `U = 0^(l-2) 1 0` and `W = 1^l`, let
  `g_0, ..., g_(2m-1)` be the groups of the word `V^(m-1) U W^m`, put
  `C_i = 2^(|g_0| + ... + |g_(i-1)|)`, and let `Q_0 = 1`,
  `Q_1 = -2^l`, `Q_m = 2^S`, `Q_(m+1) = -2^(S+1)` and `Q_j = 0`
  otherwise. Then `2^(l j)` divides `Q_j`, `sum_j |Q_j| < 2^(a l / 2)`,
  the numbers `R_i = sum_j Q_j C_(i-j) H_(g_(i-j)) / C_i` vanish for
  `i = m + 1, ..., 2m - 2`, and
  `R_(2m-1) = 2^(S - 1 - (m-1) l) s^(l-1)`, which is not 0 and has
  2-adic valuation `a l + 3 l - 1`.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. No claim of the corpus is used. The
three proofs on the [proof page](_proof.md) were derived again by hand
for this card, and the [evidence](evidence/_index.md) runs each on
data.

**On record:** one adversarial reading of the argument, made on
2026-11-30, accepted the three clauses; the reader wrote its own
checker. That reading is not a filed review, so it gives no tier.

**What it says.** Clause (a) is a bound for every word. The condition
on L holds from `floor(a + 1 + m h) + 1` blocks on, a number of the
order of `d^2`, and the right side is then at least
`a^2 - O(a log a)`, about `(alpha d)^2` bits. Its proof finds, by
counting, two vectors of digits whose weighted sums against the word
agree at k consecutive times, and continues the resulting relation
block by block, each time by a divisibility by `2^a` and a size below
`2^a`.

The vectors of clause (a) come from a box that is chosen before the
word is seen: fixed lags, fixed powers of 2 as weights, and independent
ranges for the digits. Clause (b) says that such a box holds at most
`a^2` bits, as soon as its sums are integers below `2^a` on the two
constant words. So the count of clause (a) is within `O(a log a)` bits
of the best a box of this kind can give.

Clause (c) is about one way round that ceiling: take l blocks as one
step, so that a step supplies about `a l` bits of divisibility. The
example passes `m - 2` exact contacts, and its next number is divisible
by `2^(a l + 3 l - 1)`, more than a step supplies, with coefficients of
fewer than `a l / 2` bits. It is not zero. The grouped numbers have the
denominator `D^(l-1)`, and the size test of clause (a) has no analogue.

**Relation to the corpus.**

- [[theory/g1_tower/L13513_fixed_depth_hop_bounds/_index|L13513 (a) gives log X > 4(k - d) for every word of k <= a^2/8 blocks]],
  by choosing the polynomial from the word and from the hypothetical
  height. Clause (a) here is weaker at those lengths and holds at every
  length, with one box for all words.
- [[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507 bounds a follower by the shortest rows of the lattice of a window]].
  The difference of two vectors of the box of clause (a) is a row of
  that lattice, of degree `m = 2p` and contact n; clause (b) limits how
  short a row a count of this kind can produce, and says nothing of the
  lattice itself.
- [[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|The plateau of depth d of the logarithmic-depth family of L824]]
  is entered at a height of about `2^(d-6)` bits. Clause (a) gives
  about `(alpha d)^2` and does not reach it.

**What must not be concluded.**

- **Nothing about the plateau.** The bound of clause (a) is quadratic
  in d, and the plateau needs a bound exponential in d.
- **Clause (b) is not a ceiling for polynomial methods.** It bounds
  boxes with fixed lags and fixed dyadic weights. A polynomial built
  for the word, correlated digits, and a normalisation chosen after the
  digits are outside it.
- **Clause (c) refutes a step, not a bound.** It gives no follower of
  small height.

**How to verify.** Read the [proof page](_proof.md); its three proofs
are independent. Then rerun the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13514_finite_entry_price_and_box_capacity/evidence/main.py

The [evidence page](evidence/_index.md) says what the checks can and
cannot show.

## Roadmap

No gap is known. The claim stands at tier 0 until an independent review
of the proof page is filed. What stays open is a bound for every word
that grows faster than `d^2`, by any method.
