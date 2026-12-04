---
name: theory/g1_tower/L13513_fixed_depth_hop_bounds
desc: |
  Lower bounds for a positive integer X that follows k near-critical
  blocks of one depth d. For every word, log2 X > 4(k - d) through
  k <= a^2/8 blocks at large depth. For words made of the pairs 01 and
  10, the same through 2^(5d/3) blocks, which covers the plateau length
  2^(d-6). For plateau words of locally bounded spread, a bound above
  the plateau's own multiplier; for plateau words of width below one,
  4(k - 1 - d). So no positive integer follows a member of the
  logarithmic-depth family whose plateaus are paired at unbounded
  depths, or of locally bounded spread at all large depths.
tags: []
sources: []
id: L13513
statement: |
  T is the shortcut map: T(x) = x/2 for even x and T(x) = (3x + 1)/2 for
  odd x. All logarithms have base two, and alpha = log 3. Fix an integer
  d >= 7 and put h = alpha d, a = floor(h) - 2 and M_d = 2^(d-6). A word
  is b_0 ... b_(k-1) with letters 0 and 1; B_i = b_0 + ... + b_(i-1) and
  Lambda = (h - a) k - B_k. A follower of the word is a positive integer
  X whose parity word under T begins
  1^d 0^(a-d+b_0) ... 1^d 0^(a-d+b_(k-1)).
  (a) If d >= 256 and k <= a^2/256, or d >= 2^14 and k <= a^2/8, then
  every follower of every word of k letters has log X > 4 (k - d).
  (b) Let k be even and b_(2i+1) = 1 - b_(2i) for every i < k/2. If
  d >= 256 and 100 <= k <= 2^d, every follower has
  log X >= (gamma/2) (2 alpha - 1/2) k - 250 k/d - 150 d - 305, with
  gamma = 2 (h - a) - 1. If d >= 10^7 and 2 <= k <= 2^(5d/3), every
  follower has log X > 4 (k - d).
  (c) Let d >= 10^6, k = M_d and W = ceil(30 k/d) + 100, and suppose
  that for every contiguous factor of the word of at most W letters
  there is rho in [0, 1] such that every prefix of that factor, of
  length j and with b' ones, has |b' - rho j| <= d/100. Then every
  follower has log(X + 2) > (101/100) Lambda.
  (d) Let d >= 512. The width of a word of k letters is the minimum
  over rho in [0, 1] of max_i (B_i - rho i) - min_i (B_i - rho i), the
  maximum and the minimum over 0 <= i <= k. Every follower of a word of
  M_d letters and width less than 1 has log X > 4 (M_d - 1 - d). The
  width of a word of M_d letters is never strictly between 1 - 1/M_d
  and 1, and the word 0^(M_d - 1) 1 has width 1 - 1/M_d.
  (e) In the logarithmic-depth family, block j >= 0 is 1^(d_j) 0^(g_j)
  with d_j = floor(log(j + 1)) + 6 and
  g_j = floor((alpha - 1) d_j) - 2 + b_j, for an infinite sequence of
  letters b_j; the blocks of depth d form the plateau of depth d, of
  M_d blocks. No positive integer has as its parity word under T a
  member of the family whose plateau words satisfy the hypothesis of
  (b) at an unbounded set of depths, or the hypothesis of (c) at every
  sufficiently large depth.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-11-30T21:48:00Z
updated: 2026-12-04T03:27:45Z
---

# theory/g1_tower/L13513_fixed_depth_hop_bounds

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13513_fixed_depth_hop_bounds/_proof|_proof]]: Proofs of five lower bounds for a positive integer that follows k
near-critical blocks of one depth d: for every word through about
a^2/8 blocks, for words made of the pairs 01 and 10 through 2^(5d/3)
blocks, for words of locally bounded spread and for words of width
below one on a whole plateau, with the consequences for the
logarithmic-depth family. The setting, the five proofs, where the
hypotheses are needed, and what the proofs do not give.

[[theory/g1_tower/L13513_fixed_depth_hop_bounds/evidence/_index|evidence/]]: Exact checks for the bounds on followers at one depth: the setting on
actual followers at depths 7 to 11, the polynomial pairs of section 2
and the grouped variable of section 4 where they can be run, the
divisibility and the widths of section 7, the constants at the ends
of their ranges, and controls. The bounds themselves begin at depth
256 and cannot be tested by enumeration.

***

## Statement

**The setting.** `T(x) = x/2` for even x and `T(x) = (3x + 1)/2` for
odd x. All logarithms have base two, and `alpha = log 3`. Fix an
integer `d >= 7` and put

    h = alpha d,    a = floor(h) - 2,    M_d = 2^(d-6).

A **word** is `b_0 ... b_(k-1)` with letters 0 and 1. Put
`B_i = b_0 + ... + b_(i-1)` and `Lambda = (h - a) k - B_k`. A
**follower** of the word is a positive integer X whose parity word
under T begins with the k blocks `1^d 0^(a-d+b_i)`. Nothing is asked of
its parity after them. `Lambda` is the logarithm of the factor by which
the k blocks multiply a large follower, and it lies between k and 3k.

**Claim.**

- **(a), every word, a quadratic range.** If `d >= 256` and
  `k <= a^2/256`, or `d >= 2^14` and `k <= a^2/8`, then every follower
  of every word of k letters has `log X > 4 (k - d)`.
- **(b), paired words.** Let k be even and `b_(2i+1) = 1 - b_(2i)` for
  every `i < k/2`: the word is made of the pairs 01 and 10. If
  `d >= 256` and `100 <= k <= 2^d`, every follower has
  `log X >= (gamma/2) (2 alpha - 1/2) k - 250 k/d - 150 d - 305`, with
  `gamma = 2 (h - a) - 1`. If `d >= 10^7` and `2 <= k <= 2^(5d/3)`,
  every follower has `log X > 4 (k - d)`.
- **(c), locally bounded spread.** Let `d >= 10^6`, `k = M_d` and
  `W = ceil(30 k/d) + 100`. Suppose that for every contiguous factor of
  the word of at most W letters there is a slope `rho` in `[0, 1]` such
  that every prefix of that factor, of length j and with `b'` ones, has
  `|b' - rho j| <= d/100`. Then every follower has
  `log(X + 2) > (101/100) Lambda`.
- **(d), width below one.** Let `d >= 512`. The **width** of a word of
  k letters is the minimum over `rho` in `[0, 1]` of
  `max_i (B_i - rho i) - min_i (B_i - rho i)`, with `0 <= i <= k`.
  Every follower of a word of `M_d` letters and width less than 1 has
  `log X > 4 (M_d - 1 - d)`. The width of a word of `M_d` letters is
  never strictly between `1 - 1/M_d` and 1, and `0^(M_d - 1) 1` has
  width `1 - 1/M_d`.
- **(e), the logarithmic-depth family.** In the family, block `j >= 0`
  is `1^(d_j) 0^(g_j)` with `d_j = floor(log(j + 1)) + 6` and
  `g_j = floor((alpha - 1) d_j) - 2 + b_j`, for an infinite sequence of
  letters `b_j`. The blocks of depth d form the plateau of depth d, of
  `M_d` blocks. No positive integer has as its parity word a member of
  the family whose plateau words satisfy the hypothesis of (b) at an
  unbounded set of depths, or the hypothesis of (c) at every
  sufficiently large depth.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. No claim of the corpus is used: the
[proof page](_proof.md) derives the relation between consecutive heads
and builds its own polynomials. What stands behind each part:

- **Checked by program** (the [evidence](evidence/_index.md)): the
  setting on actual followers at small depths; the constructions of
  sections 2 and 4 on words where they can be run; the divisibility of
  section 7 and the widths of every word of ten letters; the
  inequalities between the constants at the ends of their ranges; and
  the controls of section 8.
- **Derived again by hand for this card:** section 1; section 7;
  Corollaries 4.2 and 6.2; and the two examples of section 8.
- **Read once and not derived again:** the constructions and the
  estimates of sections 2 to 6.
- **On record:** one adversarial reading of the whole argument, made on
  2026-11-30, accepted clauses (a) to (c) and (e) as stated here and
  the argument for clause (d). The reader wrote its own checker. That
  reading is not a filed review, so it gives no tier.

A reader who needs the claim as a premise should treat the third item
as unverified and commission a review of the proof page.

**What it says.** A block of depth d and gap `a - d + b` multiplies a
head by `3^d / 2^(a+b)`, a factor between 2 and 8. A positive integer
that follows k such blocks must have the right residue modulo a power
of 2 with about `a k` bits. The trivial bound is `X >= 2^d - 1`. The
claim says that X must in fact be large: about `4k` bits, in the ranges
of (a), (b) and (d), and more than the `Lambda` bits that the blocks
themselves add, in (c).

Clause (a) is for every word, and its range is quadratic in the depth.
The plateau of depth d has `2^(d-6)` blocks, far more. Clauses (b), (c)
and (d) reach the plateau length for three classes of words: those made
of the pairs 01 and 10, of which there are `2^(k/2)`; those whose ones
are evenly spread on every window of about `30 k/d` letters; and those
of width below one, which are the factors of the mechanical words
`floor(rho (i + 1) + u) - floor(rho i + u)`.

**Relation to the corpus.**

- [[theory/g1_tower/L824_normalized_cluster_seed_irrationality/_index|L824 leaves open the seeds of the logarithmic-depth family]].
  Clause (e) excludes two parts of the family. A member whose plateau
  words avoid both hypotheses at infinitely many depths is not reached.
- [[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|L13487 excludes plateau words of bounded spread at entering heights up to a computed bound]],
  on
  [[theory/g1_tower/L13486_consecutive_convergent_criterion/_index|the criterion of L13486]].
  Clause (c) needs the spread bound only on short windows, with a slope
  that may change from window to window, and has no ceiling on the
  entering height; it holds from depth `10^6`. The two statements are
  proved separately, and the tier of L13486 and L13487 does not pass to
  this claim.
- [[theory/g1_tower/L13507_plateau_contact_row_lattice/_index|L13507 bounds a follower by the last minimum of the lattice of rows of a window]],
  and shows that this minimum can have about `N^2/64` bits. Clause (a)
  is a bound of that kind in which the row is built for the word at
  hand; its range `k <= a^2/8` is where a row of the needed degree is
  cheap enough. In L13507's notation the follower is y, `q = s` and
  `C = c`.
- [[theory/g1_tower/L13514_finite_entry_price_and_box_capacity/_index|L13514 gives a bound of about a^2 bits for every word of at least about 2 a^2 blocks, and shows that boxes of digits chosen without the word hold at most a^2 bits]].
- [[research/spine_potential/g1_tower_kill_l527/log_depth_case/amplification_and_count|A report, repaired and judged by a second reader, bounds from below the positive integer that enters a plateau whose word contains a long factor made of two words of one length, with every other letter free]].
  It stands beside clause (b), where the whole word is made of two
  words of two letters. It does not reach de Bruijn words, apart from
  one explicit family of cycles.
- [[research/spine_potential/g1_tower_kill_l527/log_depth_case/excluded_word_classes|Report 9 of a page of reports has, for a realizer of the logarithmic-depth family, the asymptotic threshold `((alpha - 1)/2) d` where clause (c) has `d/100`]].
  A second reader judged its two main results correct as written, and
  neither statement contains the other.

**What must not be concluded.**

- **No bound for every word at the plateau length.** Clause (a) stops
  at `a^2/8` blocks.
- **Not the logarithmic-depth family.** Clause (e) is for two classes
  of members.
- **Nothing for followers that are negative or not integers.**
  Section 8 of the proof page has a negative rational that follows a
  constant word for ever and positive rationals below 1 that follow any
  prefix.
- **Clause (c) is not a bound `4k`.** It prices the multiplier
  `Lambda`, which can be as small as k.

**How to verify.** Read the [proof page](_proof.md); sections 2 to 7
can be read separately after section 1. Then rerun the evidence from
the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13513_fixed_depth_hop_bounds/evidence/main.py

The [evidence page](evidence/_index.md) says what the checks can and
cannot show. The ranges of the claim begin at depth 256, and a follower
there has tens of thousands of bits; the run exercises the
constructions at small depths and the constants at the ends of their
ranges.

## Roadmap

No gap is known. The claim stands at tier 0 until an independent review
of the proof page is filed. The first things such a review should test
are the estimates of sections 3 and 5, where a contact is continued
step by step. What stays open:

- a bound `log X > 4 (k - d)` for every word at lengths beyond
  `a^2/8`, in particular at `k = M_d`;
- the members of the logarithmic-depth family that clause (e) does not
  reach.
