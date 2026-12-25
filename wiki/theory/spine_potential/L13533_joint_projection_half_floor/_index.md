---
name: theory/spine_potential/L13533_joint_projection_half_floor
desc: |
  Odd H-bit starts whose first 16H odd terms stay above half their bit length
  number O(H^c 2^(0.9654 H)). Separating several parity-word pieces
  simultaneously and charging them jointly through projections (each piece via
  a moment of matching order) yields uniform bounds over every 2^h consecutive
  integers for starts with many odd terms in L h steps and for exponential
  sums in z; at tilt 8/5 this bounds horizons 133/100 and 181/100. Constants
  are ineffective.
tags: []
sources: []
id: L13533
statement: |
  T is the shortcut map on the integers: T(x) = x/2 for even x and
  (3x + 1)/2 for odd x. a_q(n) is the number of odd terms among
  n, T(n), ..., T^(q-1)(n). For odd x >= 1, y_0 = x, y_1, ... are the
  odd terms of its orbit in order. N(H) is the number of odd x with
  2^(H-1) <= x < 2^H and y_i >= 2^(floor(H/2)) for every
  0 <= i < 16 H. alpha = log2 3, H_2 is the binary entropy, and ||.|| is
  the distance to the nearest integer. For integers b, k >= 1 and real
  z >= 0, A_(k,b)(z) is the sum over the residues d modulo 2^b of
  (sum over the residues x modulo 2^b of z^(a_b(x) + a_b(x + d)))^k, and
  F_(k,b)(z) = log2 A_(k,b)(z)/(2 k b).
  Fix b >= 1, a finite set Z of positive reals and a finite set K of
  integers k >= 2; the orders are the elements of K, 1 and infinity.
  For 0 <= p <= 1: c(p) = max(1, alpha p); omega(p) = min(1, 2 alpha p);
  S_1 = H_2, S_infinity = H_2/2, and for k in K,
  S_k(p) = min({(k + 1) H_2(p)/(2k)} union {F_(k,b)(z) - p log2 z : z in Z});
  V_k(p) = (1 - omega(p)) H_2(p) +
  omega(p) S_k(p); W_k(p) = c(p) omega(p) (1 - 1/k), with 1/infinity = 0.
  A profile is a finite list of pairs (m_i, p_i) with m_i > 0 of sum 1
  and 0 <= p_i <= 1; its mean is sum m_i p_i; its value V_g at a budget
  g > 0 is the least sum of m_i lambda_ik V_k(p_i) over the arrays
  lambda >= 0 with sum over k of lambda_ik = 1 for each i and sum of
  m_i lambda_ik W_k(p_i) <= g. For real L > 1, g_L = 2 (1 - 1/L),
  R_L(p_0) is the supremum of V_(g_L) over the profiles of mean at least
  p_0, and R_L^z is the supremum over all profiles of
  V_(g_L) + mean * log2 z.
  (a) Let d >= 1 be an integer and C, c > 0 real. There is X_1,
  depending on them only, such that for every real X >= X_1: if
  0 <= s_1 < ... < s_d < s_(d+1) = q and 0 = e_0 <= e_1 <= ... <= e_d
  are integers with 2^q 3^(e_d) <= X^C, M >= 1 is real, Y_1, ..., Y_d >= 1
  are real with prod Y_j <= X^(-c) M and
  Y_j <= X^(-c) min(2^(s_(j+1) - s_j), 3^(e_j - e_(j-1))) for every j,
  and integers w_j with |w_j| <= Y_j satisfy
  || sum over j of D_j' w_j / 2^(q - s_j) || <= 2/M, where D_j' is an
  inverse of 3^(e_j) modulo 2^(q - s_j), then every w_j is 0.
  (b) Let t >= 0 and b, k >= 1, give the positions 0, ..., t - 1 real
  weights z_0, ..., z_(t-1) >= 0 and each of the positions
  t, ..., t + b - 1 one weight z >= 0, and give each residue the
  product G of the weights of the positions at which its word has an
  odd letter. Then the sum over d of (sum over x of G(x) G(x + d))^k
  over the residues modulo 2^(t+b) is at most A_(k,b)(z) times the same
  sum modulo 2^t for the first t positions. In particular
  A_(k,b+c)(z) <= A_(k,b)(z) A_(k,c)(z).
  (c) For every b, Z, K, real L > 1 and e > 0 there is h_0 such that for
  every h >= h_0, with q = floor(L h), and every set I of 2^h
  consecutive integers: for every 0 <= p_0 <= 1, at most
  2^(q (R_L(p_0) + e)) integers n in I have a_q(n) >= p_0 q; and for
  every real z > 0, the sum over n in I of z^(a_q(n)) is at most
  2^(q (R_L^z + e)).
  (d) N(H) <= C H^c 2^((9654/10^4) H) for every H >= 1, with absolute
  constants C and c.
  (e) For (L, eps) = (133/100, 9701/10^6) and (181/100, 69494/10^6)
  there is a constant C such that for every h >= 1, with
  q = floor(L h), and every set I of 2^h consecutive integers, the sum
  over n in I of (8/5)^(a_q(n)) is at most
  C 2^(eps h) 2^h (13/10)^q.
  The numbers X_1 and h_0 and the constants C of (d) and (e) are not
  effective. Clause (a) uses the finite-place rational Subspace theorem
  with d + 1 variables and the places infinity, 2 and 3, as published.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L118, L13528, L13531]
created: 2026-12-01T21:51:45Z
updated: 2026-12-24T10:51:36Z
---

# theory/spine_potential/L13533_joint_projection_half_floor

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L13533_joint_projection_half_floor/_proof|_proof]]: Proof of the claim: the separation of several pieces at once; two
groups of pieces and the bound of their pairs by projections; the
moments of a block and their lifting; regular blocks, the selection
and the local estimate; the dual form and what the program
certifies; the clock and the first failing head; the count; the two
bounds at a fixed tilt; the programs; and what the argument uses.

[[theory/spine_potential/L13533_joint_projection_half_floor/evidence/_index|evidence/]]: Exact checks for the claim on several pieces charged by one
projection: the moments of a block of 8 letters, clause (b) and the
finite lemmas of the proof at small sizes, the duality of the
budget, and the certificate with its retained tables: the rates at
the horizon 5/3, the clock, and the two bounds at the tilt 8/5.
Clauses (a), (c), (d) and (e) are asymptotic and cannot be tested.

***

## Statement

`T` is the shortcut map on the integers: `T(x) = x/2` for even x and
`(3x + 1)/2` for odd x. `a_q(n)` is the number of odd terms among the
first q terms of n, and `alpha = log2 3`.

**The count.** `N(H)` is the number of odd starts x of H bits whose
first `16 H` odd terms are all at least `2^(floor(H/2))`, as in
[[theory/spine_potential/L13532_block_energy_half_floor/_index|L13532 (tier 0), which proves `N(H) <= C H^c 2^(0.96927697 H)`]].

**The moments of a block.** For integers `b, k >= 1` and `z >= 0`,

    A_(k,b)(z) = sum over d of (sum over x of z^(a_b(x) + a_b(x + d)))^k,        F_(k,b)(z) = log2 A_(k,b)(z)/(2 k b),

over the residues modulo `2^b`. `A_(2,b)` is the energy `E_b` of
L13532, and `A_(1,b)(z) = (1 + z)^(2b)`.

**The rate of a density.** Fix a block length b, a finite menu Z of
tilts and a finite set K of integers `k >= 2`; the *orders* are these,
1 and infinity. For a density `0 <= p <= 1`:

    c(p) = max(1, alpha p),        omega(p) = min(1, 2 alpha p),
    S_1 = H_2,   S_infinity = H_2/2,   S_k(p) = min({(k + 1) H_2(p)/(2k)} union {F_(k,b)(z) - p log2 z : z in Z}),
    V_k(p) = (1 - omega(p)) H_2(p) + omega(p) S_k(p),        W_k(p) = c(p) omega(p) (1 - 1/k).

`V_k` is a cost per letter and `W_k` a width per letter. A *profile* is
a finite list of pairs `(m_i, p_i)`: a share `m_i` of the letters at
the density `p_i`. Its *value* `V_g` at a budget g is the least total
cost `sum m_i lambda_ik V_k(p_i)` over the ways `lambda` of dividing
each share among the orders with total width
`sum m_i lambda_ik W_k(p_i) <= g`. For a horizon `L > 1` put
`g_L = 2 (1 - 1/L)`, and

    R_L(p_0) = sup of V_(g_L) over the profiles of mean at least p_0,
    R_L^z    = sup over the profiles of V_(g_L) + mean * log2 z.

**Claim.**

- **(a) Separation of several pieces.** Let `d >= 1` and
  `C, c > 0`. For every large X: let
  `0 <= s_1 < ... < s_d < s_(d+1) = q` and
  `0 = e_0 <= e_1 <= ... <= e_d` be integers with
  `2^q 3^(e_d) <= X^C`, let `M >= 1`, and let `Y_j >= 1` be reals with
  `prod Y_j <= X^(-c) M` and
  `Y_j <= X^(-c) min(2^(s_(j+1) - s_j), 3^(e_j - e_(j-1)))`. If
  integers `|w_j| <= Y_j` have
  `|| sum D_j' w_j / 2^(q - s_j) || <= 2/M`, with `D_j'` an inverse of
  `3^(e_j)` modulo `2^(q - s_j)`, then every `w_j` is 0.
- **(b) The moments of a block.** With weights
  `z_0, ..., z_(t-1) >= 0` on the first t positions and one weight
  `z >= 0` on each of the next b, the weighted moment of order k modulo
  `2^(t+b)` is at most `A_(k,b)(z)` times the weighted moment modulo
  `2^t`. In particular `A_(k,b+c)(z) <= A_(k,b)(z) A_(k,c)(z)`.
- **(c) The local estimate.** For every b, Z, K, `L > 1` and `e > 0`,
  every large h, `q = floor(L h)` and every set I of `2^h` consecutive
  integers: at most `2^(q (R_L(p_0) + e))` integers n of I have
  `a_q(n) >= p_0 q`, for every `p_0`; and
  `sum over n in I of z^(a_q(n)) <= 2^(q (R_L^z + e))` for every
  `z > 0`.
- **(d)** `N(H) <= C H^c 2^((9654/10^4) H)` for every `H >= 1`, with
  absolute constants C and c.
- **(e)** For `(L, eps) = (133/100, 9701/10^6)` and
  `(181/100, 69494/10^6)` there is a constant C such that, for every
  `h >= 1`, `q = floor(L h)` and every set I of `2^h` consecutive
  integers,
  `sum over n in I of (8/5)^(a_q(n)) <= C 2^(eps h) 2^h (13/10)^q`.

The thresholds of (a) and (c) and the constants C of (d) and (e) are
not effective.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim.

**Where the bound is not effective.** Clause (a) holds from a size that
comes from the Subspace theorem and cannot be computed from it; clauses
(c), (d) and (e) hold from sizes that depend on it. Apart from the
theorem, the argument cuts a word into a bounded but very large number
of blocks, so it says nothing at any size that could be computed with.
Clause (b) is exact and uses no theorem.

**What is new against L13532.** L13532 pays for the interval of
residues with the fourth moments of four chunks, one chunk at a time.

- **Several pieces separated at once.** Clause (a) is the separation
  lemma of L13531 for d pieces: differences of offsets that are small
  against the gaps between the pieces, and small together against the
  number of bins, cannot cancel in the phase unless each is 0.
- **Projections.** The pieces are put in two groups, and the
  Cauchy-Schwarz inequality between the groups leaves the pairs of
  choices of one group that fall in one bin. By (a) such a pair is
  known from its differences on any set of pieces whose complement is
  narrow enough. Averaging over a random choice of that set, a piece
  kept with frequency `1/k` is charged the norm of exponent k of its
  number of pairs with a given difference: the order 1 charges every
  word and uses no width, and the order infinity charges the square
  root of the number of words and uses the full width of the piece.
- **Moments of every order, on blocks.** The norm of exponent k is
  bounded by the moment `A_(k,b)`, which clause (b) computes block by
  block. For `k = 2` this is the energy of L13532.
- **Every word, and every interval.** A word is cut at a scale at which
  all but a small share of its blocks have a nearly constant density;
  the scale is found by the mean square of the densities, which can
  only increase a bounded number of times. No condition is put on the
  head, and the estimate holds on every set of `2^h` consecutive
  integers.
- **A budget, and its dual.** The total width of the pieces that are
  left out must stay below the number of bins: this is the budget
  `g_L`. The best division among the orders is a linear programme
  whose dual is one maximum over a price, and a finite program bounds
  it.

**The certificate.** Clauses (d) and (e) take `b = 8`, the orders
`1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 24, infinity`, and a menu of 329
tilts: `t/128` for `64 <= t <= 384`, and `1/8, 1/4, 3/8, 4, 6, 8, 12,
16`. The program works on 2000 cells of density and prices in steps of
`1/4000`, in integers after one rounding of each real input.

- **For (d)**, at the horizon `5/3`: a head of `v H` bits is tested on
  its first `5/3` of its length in letters, at a threshold that
  depends on v, from `0.6305` at `v = 1/2` to `0.5865` at `v = 1`. The
  heads that fail number at most `2^(h - 0.0346 H)`, and a head that
  passes is followed by a smaller one. A start has at most 18 heads
  before one fails, all among its first `11.2394 H` odd terms.
- **For (e)**: the losses come out below `0.009440` and `0.069283`.

**Dependency roles.**

- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118, clause (A), supplies the bijection between residues modulo `2^r` and words of r parities]].
  It is used by its statement, through Lemma 1.2 of the proof of
  L13531, which repeats its proof. L118 is at tier 0.
- [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528, clause (a), counts the starts behind a least odd term]].
  It is used by its statement, once, at the first failing head.
  L13528 is at tier 0.
- [[theory/spine_potential/L13531_two_parity_windows_half_floor/_index|L13531 supplies the words, their offsets and their pieces]].
  It is used through its proof: Lemmas 1.1 to 1.3. Its separation
  lemma is not used: clause (a) proves the general form. None of its
  clauses is used. L13531 is at tier 0.
- [[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|The finite-place rational Subspace theorem]]
  is used in clause (a), with `d + 1` variables and the places
  infinity, 2 and 3. The library holds its statement, for any number of
  variables, at read status *claims checked*; its proof is not
  verified in the corpus.

**Derived again for this card.** Every step of the five clauses.

- Clause (a): the vector and the three lists of forms, the product
  over the places, the four cases of a fixed relation, and the
  induction on the number of pieces.
- Clause (b): the lift of a difference and of k residues by a block,
  Hölder's inequality over the k factors, the bound of a cross moment
  by two moments, and the invariance under an affine change by a
  unit.
- Clause (c): the bins and the two groups; the injectivity of a
  projection and the inequality with mixed exponents; the pairs of a
  piece and their moments; the scale with few irregular blocks; the
  offsets of a piece and the two margins of the separation; the
  batches and the budget; the cost of every kind of letter; and the
  duality.
- Clauses (d) and (e): the bound that the program computes for the
  rates, the clock by cells with its rounding constants, the count of
  starts, and the passage from the weighted rate to the two bounds.
- By program, written from the description of the method and not from
  the programs of the source or of its reading: the ten moment
  polynomials; the table of rates; the clock; and the two losses. The
  clock gives `11.239394... H`, against the `11.239395 H` of the
  reading named below; the two losses are below the two that the
  source states.

**Read once and not derived again.** Nothing in the claim.

**On record.** The bounds of clauses (d) and (e), the method of
clauses (a) to (c) and a first proof come from work by an outside
model on the open step of
[[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523]].
One full adversarial reading of that text was made on 2026-12-01, in a
fresh session. It is by the same outside model, `gpt-6.2-astra`, so it
is not an independent reading in the sense of the corpus. It is not a
filed review and gives no tier. The derivation on the proof page is by
a model of another family, Claude Fable 5.2, which wrote none of that
text.

- **Its verdict** was that the bound stands.
- **What it supplied.** The numerical exhibits of the text were
  missing from what it was given, and it built a certificate of its
  own, with which the heads fall below the floor within `11.239395 H`
  odd terms. The parameters of the certificate here are those of that
  one.
- **What it left open.** A bound for the sum on `[0, 2^h)` at the
  horizon 3, where no bound holds on every interval; it put the
  question for the starts whose endpoint is high. This is the question
  of the mixed-mass page.

**The ceiling of L13532 is passed.** The card of L13532 shows in
outline that separate fourth moments of disjoint chunks cannot give an
exponent below `(1 + 2E)/3 = 0.966637...`. The exponent `0.9654` is
below it. It is reached because the pieces are charged together, with
orders other than 2, and the width that one piece leaves unused is
spent on another.

**What it says.** Take `2^h` consecutive integers and read `L h`
parities of each, with `L > 1`. The words are `2^h` among `2^(L h)`,
and the claim bounds how many of them can be rich in odd letters. At
`L = 5/3` and the density `1/log2 3 = 0.6309...` at which a start
neither gains nor loses size, the bound is about `2^(0.558 q)` against
the `2^(0.6 q)` words of the interval. That saving, taken at each head
of a start that stays above half its bit length, gives clause (d).
The exponent moves from `0.96928` to `0.9654`.

**Relation to the corpus.**

- [[theory/spine_potential/L13530_no_long_core_above_half_floor/_index|L13530]]
  is the open statement that no start has a long core above the half
  floor; its ladder of exponents has this bound in its proved row.
- [[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537 (tier 0) lowers the exponent of clause (d) to `0.96446`]],
  with clauses (b) and (c) here at the horizon `171/100`, the moments
  of blocks of 8, 14 and 16 letters, and a finer clock.
- [[theory/spine_potential/L13529_core_above_floor_slope/_index|L13529 (tier 0)]]
  needs an exponent below `21/64 = 0.328125`, and
  [[theory/spine_potential/L15000_depth_count_threshold_one_half/_index|L15000 (tier 0) needs only one below `1/2`]].
  This claim is far from both.
- [[research/g1_tower/mixed_mass_past_bit_length/_index|The page on the mixed mass past the bit length]]
  holds clause (e) beside the exact tables, and the two horizons,
  `3.995...` at the tilt `8/5` and `6.528...` at every tilt, past which
  no bound on every interval has a loss below the critical saving.
  Clause (c) is such a bound, so it cannot reach them.
- [[research/g1_tower/starts_above_floor_l13528/_index|The research page on starts above a floor]]
  holds the table of exponents.

**What must not be concluded.**

- **No start is excluded.** Clause (d) bounds a number of starts.
- **Nothing at any explicit size.**
- **Nothing about L527.** The count of L13523 that would give L527 is
  a different count, and the threshold for the count of L13529 is
  `1/2`, by L15000.
- **Not the estimate at three bit lengths.** Clause (e) is at the
  horizons `1.33` and `1.81`. The estimate `M(8/5, 3, 1/100)` of the
  mixed-mass page is at the horizon 3 and on `[0, 2^h)` only, and no
  argument that holds on every interval can prove it.
- **No best exponent.** The parameters of the certificate are one
  choice; no limit of the method is derived.

**How to verify.** Read the [proof page](_proof.md), with the proof
page of L13531 for its Lemmas 1.1 to 1.3. Then run the evidence:

```sh
uv run --no-sync python wiki/theory/spine_potential/L13533_joint_projection_half_floor/evidence/main.py
```

## Roadmap

To raise the standing: an independent review of the proof page under
the corpus's rules, with the statement of the Subspace theorem in
`d + 1` variables. To lower the exponent by this method: longer blocks,
more orders, a finer mesh, and a horizon other than `5/3`; what the
method can reach is not known. To go further at a fixed tilt, a bound
must use that the interval is `[0, 2^h)`.
