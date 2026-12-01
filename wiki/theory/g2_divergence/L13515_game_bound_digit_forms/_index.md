---
name: theory/g2_divergence/L13515_game_bound_digit_forms
desc: |
  Equivalent forms of the two open bounds for the paid-move game of
  L13506. The exponential bound M_k <= A^(k+1) holds exactly when one
  explicit integer recursion grows at least like log n, and exactly
  when 2-adic valuations of sparse sums at 8/27 are linear in a cost.
  The polynomial bound ln M_k <= C (k+1)^d holds exactly when the
  number of non-zero digits of one division by 27/8 is at least a power
  of log m, and exactly when valuations of polynomials with few terms
  and small coefficients are polynomial in the number of terms. A
  bound for polynomials with increasing partial valuations would
  suffice. None of the bounds is proved.
tags: []
sources: []
id: L13515
statement: |
  M_k, R_k are those of the game of L13506: a state is a positive
  integer, a free move takes x to 27x/8 when 8 divides x, a paid move
  takes x to a positive integer y with |8y - 3^b x| <= 44 for some b in
  {2, 3, 4}, R_k is the set of states reached from 1 with at most k paid
  moves, M_k = max R_k, and K(u) = min{k : u in R_k}. The exponential
  bound is: there is A > 1 with M_k <= A^(k+1) for every k >= 0. The
  polynomial bound is: there are C, d > 0 with ln M_k <= C (k+1)^d for
  every k >= 0. Put rho = 8/27, S_b(z) = floor((8z + (3^b - 1)/2)/3^b)
  and S = S_3.
  (a) Let B(n) = 0 for 0 <= n <= 100 and, for n > 100,
  B(n) = min{1 + B(S_2(n)), [27 does not divide n] + B(S_3(n)),
  1 + B(S_4(n))}. For every integer u >= 1, B(u) <= 7 K(u) and
  K(u) <= B(u) + 2, and |B(n+1) - B(n)| <= 1 for every n >= 0. So the
  exponential bound holds if and only if there are c > 0 and C >= 0
  with B(n) >= c ln n - C for every n >= 1.
  (b) A representation is a sum P = sum_(j=1..m) a_j 3^(h_j) rho^(e_j)
  with m >= 1, integers 0 = e_1 < ... < e_m, h_j >= 0,
  1 <= |a_j| <= 44 and |h_(j+1) - h_j| <= e_(j+1) - e_j, in which every
  non-empty initial sum is non-zero; its cost is
  J = m + sum_(j<m) |h_(j+1) - h_j|. The exponential bound holds if and
  only if there is H > 0 with v_2(P) <= H J for every representation,
  and if and only if the same holds for the representations in which no
  non-empty subcollection of the terms sums to zero.
  (c) For m >= 1 let q_0 = m, q_(j+1) = S(q_j) until the first zero, at
  index L(m), and let D(m) be the number of j < L(m) with
  8 q_j - 27 q_(j+1) not 0. Then m lies in R_(D(m)), and
  D(3^k u) <= 8 (k+1)^2 for every k >= 0 and u in R_k. So the
  polynomial bound holds if and only if there are C', s > 0 with
  ln(1 + m) <= C' (1 + D(m))^s for every m >= 1, and if and only if
  there are C, s > 0 with min(v_2(m), v_3(m)) <= C (1 + D(m))^s for
  every m >= 1.
  (d) For an integer polynomial P let k(P) be the number of its
  non-zero coefficients. The polynomial bound holds if and only if
  there are C, s > 0 with v_2(P(rho)) <= C (1 + k(P))^s for every P
  with non-zero constant term and coefficients of absolute value at
  most 13; the same with 26 in place of 13; and it fails with 27, since
  8 - 27 X + X^N has valuation 3N at rho. For every k >= 1 the largest
  valuation over k(P) <= k at radius 13 equals the maximum of
  3 L(m) + v_2(m) over m >= 1 with D(m) <= k. For integer polynomials
  with non-zero constant term all of whose non-empty prefixes are
  non-zero at rho, with W = sum over non-zero a_i of
  (1 + ceil(log2(1 + |a_i|))) and U = W + sum over non-zero a_i of
  ceil(log2(1 + i)), the polynomial bound holds if and only if there
  are C, s > 0 with v_2(P(rho)) <= C (1 + U)^s for all of them, and it
  implies such a bound with W in place of U.
  (e) Suppose there are C, d > 0 such that every
  Q = sum_(j=1..t) b_j X^(e_j) with integers b_j not 0,
  0 = e_1 < ... < e_t, and finite, strictly increasing 2-adic
  valuations of its successive non-empty initial sums at rho has
  v_2(Q(rho)) <= C ((1 + t)^d + sum_j log2(1 + |b_j|)). Then the
  polynomial bound holds.
status: proved
tier: 0
depends_on: [L13506]
created: 2026-11-30T22:42:00Z
updated: 2026-11-30T22:54:33Z
---

# theory/g2_divergence/L13515_game_bound_digit_forms

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13515_game_bound_digit_forms/_proof|_proof]]: Proofs that the exponential bound for the paid-move game of L13506 is
equivalent to a logarithmic floor for one explicit integer recursion
and to a linear bound for 2-adic valuations of sparse sums at 8/27;
that the polynomial bound is equivalent to a bound for the digits of
one division by 27/8 and to a bound for valuations of polynomials
with few terms; and that a bound for polynomials with strictly
increasing partial valuations would suffice. The setting, the six
proofs, and what they do not give.

[[theory/g2_divergence/L13515_game_bound_digit_forms/evidence/_index|evidence/]]: Exact checks for the forms of the game bounds: the two inequalities
between the recursion B and the game on every state with at most four
paid moves, both constructions between walks and sparse sums, the
division and its bound, the telescoping identity and the first eight
maxima for polynomials, and one numerical example. The bounds
themselves are open and are not tested.

***

## Statement

**The game**, as in
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506]].
A state is a positive integer. A free move takes x to `27x/8`, when 8
divides x. A paid move takes x to a positive integer y with
`|8y - 3^b x| <= 44` for some b in `{2, 3, 4}`. `R_k` is the set of
states reached from 1 with at most k paid moves, `M_k = max R_k`, and
`K(u) = min{k : u in R_k}`.

**The two bounds.** Both are open.

- The **exponential bound:** there is `A > 1` with `M_k <= A^(k+1)` for
  every `k >= 0`. It is assertion (iii) of L13506 (d).
- The **polynomial bound:** there are `C, d > 0` with
  `ln M_k <= C (k+1)^d` for every `k >= 0`.

Put `rho = 8/27`, `S_b(z) = floor((8z + (3^b - 1)/2)/3^b)`, the integer
nearest to `8z/3^b`, and `S = S_3`.

**Claim.**

- **(a), one recursion.** Let `B(n) = 0` for `0 <= n <= 100` and, for
  `n > 100`, let `B(n)` be the least of `1 + B(S_2(n))`,
  `[27 does not divide n] + B(S_3(n))` and `1 + B(S_4(n))`. For every
  integer `u >= 1`, `B(u) <= 7 K(u)` and `K(u) <= B(u) + 2`, and
  `|B(n+1) - B(n)| <= 1` for every `n >= 0`. So the exponential bound
  holds if and only if there are `c > 0` and `C >= 0` with
  `B(n) >= c ln n - C` for every `n >= 1`.
- **(b), sparse sums.** A **representation** is a sum
  `P = sum_(j=1..m) a_j 3^(h_j) rho^(e_j)` with `m >= 1`, integers
  `0 = e_1 < ... < e_m`, `h_j >= 0`, `1 <= |a_j| <= 44` and
  `|h_(j+1) - h_j| <= e_(j+1) - e_j`, in which every non-empty initial
  sum is non-zero. Its cost is `J = m + sum_(j<m) |h_(j+1) - h_j|`. The
  exponential bound holds if and only if there is `H > 0` with
  `v_2(P) <= H J` for every representation; and if and only if the same
  holds for the representations in which no non-empty subcollection of
  the terms sums to zero.
- **(c), one division.** For `m >= 1` let `q_0 = m` and
  `q_(j+1) = S(q_j)` until the first zero, at index `L(m)`, and let
  `D(m)` be the number of `j < L(m)` with `8 q_j - 27 q_(j+1)` not 0.
  Then m lies in `R_(D(m))`, and `D(3^k u) <= 8 (k+1)^2` for every
  `k >= 0` and u in `R_k`. So the polynomial bound holds if and only if
  there are `C', s > 0` with `ln(1 + m) <= C' (1 + D(m))^s` for every
  `m >= 1`; and if and only if there are `C, s > 0` with
  `min(v_2(m), v_3(m)) <= C (1 + D(m))^s` for every `m >= 1`.
- **(d), polynomials with few terms.** For an integer polynomial P let
  `k(P)` be the number of its non-zero coefficients. The polynomial
  bound holds if and only if there are `C, s > 0` with
  `v_2(P(rho)) <= C (1 + k(P))^s` for every P with non-zero constant
  term and coefficients of absolute value at most 13. The same holds
  with 26 in place of 13, and fails with 27: `8 - 27 X + X^N` has
  valuation `3N` at `rho`. For every `k >= 1` the largest valuation
  over `k(P) <= k` at radius 13 equals the maximum of
  `3 L(m) + v_2(m)` over `m >= 1` with `D(m) <= k`. For integer
  polynomials with non-zero constant term all of whose non-empty
  prefixes are non-zero at `rho`, put
  `W = sum (1 + ceil(log2(1 + |a_i|)))` and
  `U = W + sum ceil(log2(1 + i))`, both sums over the non-zero `a_i`:
  the polynomial bound holds if and only if there are `C, s > 0` with
  `v_2(P(rho)) <= C (1 + U)^s` for all of them, and it implies such a
  bound with W in place of U.
- **(e), a sufficient estimate.** Suppose there are `C, d > 0` such
  that every `Q = sum_(j=1..t) b_j X^(e_j)` with integers `b_j` not 0,
  `0 = e_1 < ... < e_t`, and finite, strictly increasing 2-adic
  valuations of its successive non-empty initial sums at `rho` has
  `v_2(Q(rho)) <= C ((1 + t)^d + sum_j log2(1 + |b_j|))`. Then the
  polynomial bound holds.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. Every clause is an equivalence
between open statements, or, in clause (e), a sufficient condition for
one. None of the bounds is proved. What stands behind each part:

- **Checked by program** (the [evidence](evidence/_index.md)): the two
  inequalities of clause (a) on every state reached with at most four
  paid moves, and the Lipschitz property to 300000; both constructions
  of clause (b) on sampled paths; the inclusion and the bound
  `8 (k+1)^2` of clause (c); the telescoping identity, the maxima
  `V(1), ..., V(8)` and the example at radius 27 of clause (d); and the
  numerical example of section 8 of the proof page.
- **Read once and not derived again:** the proofs of sections 2 to 7 of
  the [proof page](_proof.md).
- **On record:** one adversarial reading of the whole argument, made on
  2026-11-30, accepted the five clauses, with one clarification that
  the proof page carries: the relative error in section 2 is relative
  to the prefix. The reader wrote its own checker. That reading is not
  a filed review, so it gives no tier.

A reader who needs the claim as a premise should treat the second item
as unverified and commission a review of the proof page.

**Dependency roles.**
[[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 supplies the game, the finiteness of each R_k and the fact that R_k contains the integers from 1 to 10^k, in its clause (a)]].
Its clauses (b) and (c) are what turns a bound for `M_k` into a floor
on even steps; they are not used in the proofs here.

**What it says.** The game of L13506 has choices at every move: which
of three exponents, and which integer of an interval. Clause (a)
removes the second choice: rounding to the nearest integer loses at
most a factor 7 and an additive 2 in the number of paid moves. So the
exponential bound is a statement about one recursively defined integer
sequence, which moves by at most 1 between neighbours.

For the polynomial bound, clause (c) removes the first choice as well:
it is a statement about the digits of the single division
`m -> nearest integer to 8m/27`, repeated to zero. The polynomial bound
says that an integer with few non-zero digits in this division is
small. Clause (d) puts the same statement on the 2-adic side: a
polynomial with few terms and small coefficients cannot be highly
divisible by 2 at `8/27`. No degree bound enters, and the coefficient
bound 26 is sharp.

Clause (e) says where a proof might start: it is enough to treat
polynomials whose partial sums have strictly increasing valuations,
provided the bound is linear in the total number of coefficient bits.

**Relation to the corpus.**

- [[theory/g2_divergence/L13506_paid_move_game_even_step_floor/_index|L13506 (c)]]
  turns the exponential bound into a linear floor on even steps,
  uniform in the seed, and the polynomial bound with exponent d into a
  floor `t^delta` for every `delta < 1/d`. With clause (c) here, a
  digit bound with exponent s gives `t^delta` for every
  `delta < 1/(2s)`.
- [[theory/g2_divergence/L13512_uniform_seed_even_step_floor/_index|L13512 (a) proves ln ln M_k = o(k)]],
  which is weaker than the polynomial bound. In the terms of clause (c)
  it says that `D(m)` exceeds every multiple of `ln ln m`.
- [[theory/g1_tower/L1457_positive_sunit_uniformity_obstruction/_index|L1457]]
  shows that sums of few terms `2^a 3^b` with no order and no bound on
  the coefficients can be highly divisible by 2. The sums of clauses
  (b) and (d) have an order and bounded coefficients.
- [[theory/g2_divergence/L13516_one_ratio_digit_hypothesis/_index|L13516 treats the same question for the single ratio 2/3]],
  where the digit bound is a statement about the distance of
  `m (2/3)^j` from the integers.

**What must not be concluded.**

- **Neither bound,** and no new floor on even steps.
- **No converse to clause (e).**
- **Nothing at coefficient radius 27 or beyond** in clause (d) without
  the condition on prefixes.

**How to verify.** Read the [proof page](_proof.md). Then rerun the
evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13515_game_bound_digit_forms/evidence/main.py

The [evidence page](evidence/_index.md) says what the checks can and
cannot show.

## Roadmap

No gap is known. The claim stands at tier 0 until an independent review
of the proof page is filed. What stays open is each of the equivalent
bounds, and the estimate of clause (e), which would give the
polynomial one.
