---
name: theory/g2_divergence/L13535_linear_even_floor_equivalent_forms
desc: |
  Five open statements about the shortcut map stand or fall together:
  a uniform linear floor for the even steps of every orbit,
  E_t(n) >= c t - B (1 + b(n)); a uniform saving in the height of a
  term; the staircase bound, a uniform bound for the 2-adic valuation
  of y plus a sum of terms 3^(j-1) (2/3)^(p_j); a bound, with a loss
  below the critical saving, for the mixed moment over [0, 2^h) at
  the horizon kappa/(1 - p) = 6.528...; and the statement that, for
  some D and every large h, no positive start below 2^h has at most
  h/100 even steps among its first D h, which is also a signed sum
  over the last ternary digits of an endpoint. The passage from the
  moment to the floor uses L13522; the others use no hypothesis. Any
  admissible slope of L13523 gives them all. None is proved; L984 is
  weaker.
tags: []
sources: []
id: L13535
statement: |
  T is the shortcut map on the nonnegative integers: T(x) = x/2 for
  even x and (3x + 1)/2 for odd x. a_t(n) is the number of odd terms
  among n, T(n), ..., T^(t-1)(n), E_t(n) = t - a_t(n), and b(n) is the
  bit length of n >= 1. alpha = log2 3, p = 1/alpha,
  kappa = 1/(2 - alpha), L* = kappa/(1 - p), q_h = floor(L* h) and
  D(z) = log2((1 + z)/2).
  (LF): there are c > 0 and B with E_t(n) >= c t - B (1 + b(n)) for
  every n >= 1 and t >= 0.
  (HS): there are c' > 0 and B' with
  log2(T^t(n) + 1) <= (alpha - 1 - c') t + B' (1 + b(n)) for every
  n >= 1 and t >= 0.
  For an integer y >= 1 and integers 0 <= p_1 < ... < p_N, N >= 0,
  V(y; p) is the 2-adic valuation of the rational number
  y + sum over 1 <= j <= N of 3^(j-1) (2/3)^(p_j).
  (SV): there is C with V(y; p) <= C (N + log2 y) for every such y
  and list.
  (CM): there are z > 1, a real eps with
  0 <= eps < L* (p log2 z - D(z)), and C such that for every h >= 1
  the sum of z^(a_(q_h)(n)) over 0 <= n < 2^h is at most
  C 2^((1 + eps) h) 2^(q_h D(z)).
  (EC): there is an integer D >= 2 such that for every large h no
  integer 1 <= n < 2^h has E_(D h)(n) <= floor(h/100).
  For integers D >= 2 and h >= 1 put s = floor(h/100), W the sum of
  binomial(h, l) over l <= s, r = ceil(3 log2 W) + 5 and
  tau = ceil(r/alpha). For a word w of h parities with i <= s even
  letters, n_w is the integer of [0, 2^h) with that word, a = h - i,
  y_w = T^h(n_w), and F_k(c) is the proportion of the integers v in
  [0, 3^a) with v = c (mod 3^k) that have E_((D-1)h)(v) <= s - i.
  S_h(D) is the sum over these words of the sum over
  a - tau <= k < a of F_(k+1)(y_w) - F_k(y_w).
  (SE): there is an integer D >= 2 with S_h(D) <= 1/2 for every large
  h.
  (a) For every n >= 1 and t >= 0:
  log2(n + 1) + (alpha - 1) t - alpha E_t(n) <= log2(T^t(n) + 1)
  <= log2(n + 1) + (alpha - 1) t - log2(9/4) E_t(n). So (LF) and (HS)
  are equivalent.
  (b) If a real A >= 0 is admissible in the sense of L13523, then (LF)
  holds with c = min(1/(1 + A), 1 - p).
  (c) (LF) implies (CM).
  (d) (CM) implies (LF).
  (e) There is h_1 such that for every integer D >= 2 and h >= h_1:
  tau <= a for every word of the sum, and S_h(D) = P_h(D) - theta with
  0 <= theta <= 1/(16 W), where P_h(D) is the number of integers
  1 <= n < 2^h with E_(D h)(n) <= floor(h/100). So S_h(D) <= 1/2 if
  and only if P_h(D) = 0, and (SE), (EC) and (LF) are equivalent.
  (f) V(y; p) is the least t >= 0 at which the parity of T^t(y - 1)
  differs from the letter at the position t of the word that is even
  exactly at the positions p_j. So (SV) and (LF) are equivalent; and
  (SV) is equivalent to its case in which the p_j are the positions of
  the first N even terms of the orbit of y - 1, where V(y; p) is the
  position of the next even term.
  (g) For every h >= 2^1000 no integer 1 <= n < 2^h has
  E_(6h)(n) <= (log2(6h))/100; and for every h >= 2^20 no integer
  1 <= n < 2^h has E_t(n) <= h/100 at t = 2^(ceil(3 sqrt(h))).
  Clause (d) uses L13522. [map: shortcut T]
status: proved
tier: 0
depends_on: [L118, L13522, L13523, L13534]
created: 2026-12-02T00:43:51Z
updated: 2026-12-04T03:27:45Z
---

# theory/g2_divergence/L13535_linear_even_floor_equivalent_forms

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/_proof|_proof]]: Proof of the claim: the height of a term against its even steps;
admissible slopes and cycles; typical starts and the passage from
the linear floor to the critical moment; counted predecessors and
the passage back; the count with a budget of even steps and its
signed form; the staircase valuation as a first mismatch; what the
squared-logarithm floor gives; the programs; and what the argument
uses.

[[theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/evidence/_index|evidence/]]: Exact checks for the equivalent forms of the linear floor: the
constants, the height inequality and the count of runs on real
orbits, cycles, the endpoint of a word, the signed sum against the
count by direct enumeration at small sizes, the arithmetic of the
coarse bound, the mirror interval, the staircase valuation against
the first mismatch, and counts at computable sizes.
The statements are open and the implications are asymptotic.

***

## Statement

`T` is the shortcut map: `T(x) = x/2` for even x and `(3x + 1)/2` for
odd x, with `T(0) = 0`. `a_t(n)` and `E_t(n) = t - a_t(n)` count the
odd and the even terms among the first t terms of n, and `b(n)` is the
bit length. Put `alpha = log2 3`, `p = 1/alpha`,
`kappa = 1/(2 - alpha) = 2.40942...`,

    L* = kappa/(1 - p) = 6.52835...,        q_h = floor(L* h),        D(z) = log2((1 + z)/2).

**Five open statements.**

- **(LF), the linear floor.** There are `c > 0` and B with

      E_t(n) >= c t - B (1 + b(n))        for every n >= 1 and t >= 0.

- **(HS), the height saving.** There are `c' > 0` and `B'` with
  `log2(T^t(n) + 1) <= (alpha - 1 - c') t + B' (1 + b(n))` for every
  `n >= 1` and `t >= 0`.
- **(SV), the staircase bound.** There is C such that, for every
  integer `y >= 1`, every `N >= 0` and all integers
  `0 <= p_1 < ... < p_N`,

      V(y; p) = v_2( y + sum over 1 <= j <= N of 3^(j-1) (2/3)^(p_j) )  <=  C (N + log2 y),

  with `v_2` the 2-adic valuation of a rational number. With
  `a_j = p_j - j + 1` and `D_N` the sum of `2^(p_j) 3^(a_N - a_j)`,
  `V(y; p) = v_2(3^(a_N) y + D_N)`.

- **(CM), the critical moment.** There are `z > 1`, a real
  `0 <= eps < L* (p log2 z - D(z))` and C with, for every `h >= 1`,

      sum over 0 <= n < 2^h of z^(a_(q_h)(n))  <=  C 2^((1 + eps) h) 2^(q_h D(z)).

- **(EC), the empty count.** There is an integer `D >= 2` such that,
  for every large h, no integer `1 <= n < 2^h` has
  `E_(D h)(n) <= floor(h/100)`.

A sixth, **(SE), the signed estimate**, says `S_h(D) <= 1/2` for some
`D >= 2` and every large h, where `S_h(D)` is the signed sum of the
frontmatter: over the words of h parities with at most `h/100` even
letters, the differences of the proportions `F_k` between the last
`tau` ternary digits of the endpoint.

**Claim.**

- **(a)** For every `n >= 1` and `t >= 0`,

      log2(n + 1) + (alpha - 1) t - alpha E_t(n)  <=  log2(T^t(n) + 1)  <=  log2(n + 1) + (alpha - 1) t - log2(9/4) E_t(n).

  So (LF) and (HS) are equivalent.

- **(b)** An admissible slope A of L13523 gives (LF), with
  `c = min(1/(1 + A), 1 - p)`.
- **(c)** (LF) implies (CM).
- **(d)** (CM) implies (LF). This clause uses L13522.
- **(e)** For large h and every `D >= 2`, `S_h(D) = P_h(D) - theta`
  with `0 <= theta <= 1/(16 W)`, where `P_h(D)` is the number of
  `1 <= n < 2^h` with `E_(D h)(n) <= floor(h/100)`. So
  `S_h(D) <= 1/2` exactly when that number is 0, and (SE), (EC) and
  (LF) are equivalent.
- **(f)** `V(y; p)` is the first position at which the parity of the
  orbit of `y - 1` differs from the word that is even exactly at the
  positions `p_j`. So (SV) and (LF) are equivalent. (SV) is also
  equivalent to its case in which the `p_j` are the positions of the
  first N even terms of the orbit of `y - 1`; there `V(y; p)` is the
  position of the next even term.
- **(g)** Two cases are proved. With a budget of `(log2(6h))/100` even
  steps in place of `h/100`, the count of (EC) is empty at `D = 6`,
  for `h >= 2^1000`. With the budget `h/100` and the clock
  `2^(ceil(3 sqrt(h)))` in place of `D h`, it is empty for
  `h >= 2^20`.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim. What is proved is the set of
implications. Each of the statements (LF), (HS), (SV), (CM), (EC) and
(SE) is open.

**What it says.** One open statement has several faces.

- **As a floor**, (LF): a fixed share of the steps of every orbit is
  even, after a credit of a multiple of the bit length of the start.
  The credit is needed: `2^t - 1` makes t odd steps first.
- **As a height**, (HS): no orbit grows at the rate `(3/2)^t`, by a
  fixed factor in the exponent.
- **As a valuation**, (SV): a positive integer plus N terms
  `3^(j-1) (2/3)^(p_j)` with increasing exponents is divisible by a
  power of 2 that is at most linear in N and in the bit length of the
  integer.
  [[research/g2_divergence/growth_ceiling_l984/_index|The research page on the growth ceiling names this inequality as one that would reopen its target]].
  What is missing there is uniformity in the number of terms.
- **As a moment**, (CM): at the horizon `L* = 6.528...` the mixed
  moment over the first interval beats the gain of the starts that do
  not descend.
  [[research/g1_tower/mixed_mass_past_bit_length/_index|On the page on the mixed mass this is the estimate `M(z, L*, eps)` at some tilt above 1, with a loss below the critical saving]].
  That estimate allows a factor `h^C`, which a slightly larger loss
  absorbs, since the condition on the loss is strict. The proof of
  clause (c) gives a tilt close to 1.
- **As a count**, (EC): among the positive starts below `2^h`, none
  reaches the time `D h` with at most `h/100` even steps.
- **As a signed sum**, (SE): the same count, written as a telescoping
  sum over the last ternary digits of the endpoint of each word, less
  an error below `1/(16 W)`.

**Why the horizon is `L*`.** A typical start of h bits comes down to a
small value in about `2 kappa h` steps, of which `kappa h` are odd.
What happens after that is the orbit of a small start, where (LF)
gives a share c of even steps. Up to the time `L h` the orbit then has
at most `(L - kappa - c (L - 2 kappa)) h` odd terms, against the
`p L h` of a start that does not descend; and `L - kappa = p L`
exactly at `L = L*`. In the other direction, if (LF) fails, some small
start has almost no even step for a long time, and L13522 supplies
`2^(h - o(h))` starts below `2^h` that reach it at the time
`2 kappa h`: they carry the moment up to the critical gain.

**Where L13522 enters.** Only in clause (d), to count the starts
below `2^h` that reach a given small odd value with a controlled
clock. Without it, (CM) is implied by the others and is not known to
imply them.

**The first interval.** (CM), (EC) and (SE) are statements on
`[0, 2^h)`, and none of them holds on every set of `2^h` consecutive
integers. On the mirror interval `[-2^h, -1]` each fails, by the start
`-1`, which has no even step. The page on the mixed mass also gives,
for every large h, `2^h` consecutive positive integers on which the
moment at the horizon `L*` is above the bound of (CM). Clause (e)
shows where the interval enters (SE). The endpoint of a word is the
least nonnegative member of its class modulo `3^a`. The bound for the
coarse end of the sum uses only that a class is a progression with an
odd difference, so it does not see the interval. The fine end is the
count, 0 or at least 1, and it does.

**Beside L984.**
[[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984 asks, for each start, that the upper density of odd steps be below 1]].
(LF) gives it, with one density for all starts. No implication from
L984 to (LF) is proved: L984 has a constant for each start, and (LF)
has one constant and a credit linear in the bit length.

**What is proved toward it.**
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 (tier 0) gives `E_t(n) >= (log2 t)^2/400` up to a term in the start]].
Clause (g) reads it in the terms of (EC): a logarithmic budget at the
clock `6h`, or the budget `h/100` at a clock of `2^(3 sqrt(h))`. The
gap to (EC) is between these and the budget `h/100` at a clock `D h`.
[[theory/g2_divergence/L13536_few_even_steps_counts_and_fibers/_index|L13536 (tier 0), clause (e), gives three bounds for the moment of (CM) at clocks beyond `L* h`]]:
at a tilt that grows with h, for the starts that end in one short
interval, or at a clock that is a power of h. They are below the
weight of the start `-1` and far above the bound of (CM), which they
do not give.

**A criterion for (EC).**
[[theory/g2_divergence/L13540_neighbouring_row_repair_criterion/_index|L13540 (tier 0) derives (EC) with `D = 10000`, and (LF) at the density `1/5000000`, from a bound on the quotients of one root descent of L772 on one pair of short rows that it supplies from the word]].
The bound is open, and L13540 proves no floor.

**Dependency roles.**

- [[theory/g0_cycles/L118_joint_local_blindness/_index|L118, clause (A), supplies the bijection between residues modulo `2^h` and words of h parities]].
  It is used by its statement, for the words of the signed sum in
  clause (e), and through section 1 of the proof of L13523. L118 is
  at tier 0.
- [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 supplies the notion of an admissible slope and, in its proof, the descent of a typical start and the clock of the counted predecessors]].
  Clause (b) uses its definition. Clause (c) uses section 1 of its
  proof, and clause (d) section 2. None of its clauses is used.
  L13523 is at tier 0.
- [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/_index|L13522 counts the starts below X that reach a given value with a bounded remaining clock]].
  It is used in clause (d) only, through section 2 of the proof of
  L13523. L13522 is at tier 0: it is checked by Lean against the
  public formal development behind Lau's preprint, outside the
  corpus's own Lean tree.
- [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534 supplies the two cases of clause (g)]],
  by its clauses (b) and (c). It is not used for the equivalences.
  L13534 is at tier 0.

**Derived again for this card.** Every clause.

- (a): the factor of an even step in the coordinate `x + 1`.
- (b): the count of runs against even steps up to the first repeat,
  and the share of even members of a cycle after it.
- (c): the typical starts of `[1, 2^h)`, with the time of the descent
  bounded on both sides; the count of odd terms up to `q_h`; the
  choice of the tilt and of the loss.
- (d): the starts with almost no even step when (LF) fails; the
  removal of the factors 2 and 3; the count and the clock of the
  starts that reach them; the lower bound for the moment.
- (e): the endpoint of a word; the fine end of the sum as the count;
  the coarse end by progressions of odd difference; the two passages
  between (EC) and (LF).
- (f): the formal branches in the coordinate `x + 1`, the passage
  down and up that makes the valuation the first mismatch, and the
  two directions between (SV) and (LF).
- (g): the two readings of L13534.

**Read once and not derived again.** Nothing in the claim. The first
text below also states a test on the middle ternary digits that would
give the estimate of the mixed-mass page at the horizon 3, with exact
data at small sizes. The second has a numerical remark on reduced rows
that its own reading could not confirm. Both were read once and are
not filed.

**On record.** The equivalences and first proofs come from two texts
by the outside model `gpt-6.2-astra` on the open step of L13523: one
for clauses (a) to (e) and (g), one for clause (f). None of the
readings below is a filed review, and they give no tier.

- **A full derivation** by a model of another family, Claude Fable
  5.2, which wrote none of those texts. It is the proof page here, so
  it is the work of this card's author and no review of the card.
- **An adversarial reading of the first text** by `gpt-6.2-astra`, in
  a fresh session, on 2026-12-02: the model that wrote the text, so
  not an independent reading in the sense of the corpus. It found each
  implication correct. It notes that the signed sum is exactly the
  count less a term at most `1/(16 W)`, which is clause (e).
- **An adversarial reading of the second text** by `gpt-6.2-astra`, in
  a fresh session, on 2026-12-02, not independent for the same reason.
  It found the argument for clause (f) correct, and could not confirm
  the numerical remark beside it, which is left out here. Its verdict
  on the text as a whole was negative: the text does not reach the
  bound it set out to prove. That part is not used here.

**Two further forms, on other cards.**
[[theory/g2_divergence/L13565_subset_sum_multiplicity_form_of_linear_floor/_index|L13565 (tier 0) has (LF) as a bound for the largest number of subsets of the values `T^i(n) + 1` with one sum, one direction resting on a theorem in print]],
and
[[theory/g2_divergence/L13567_least_violation_suffix_and_matched_orbits/_index|L13567 (tier 0) has it as the absence, for some K, of a pair with `t > K (1 + b(n) + E_t(n))`, and describes a least such pair]].

**One word has one invariant.** For a word of N parities, every
congruence that holds at all the integers that follow the word holds
because they are one class modulo `2^N`. A pair of integers `(a, b)`
with `0 < |a + b y| < 2^N` on a set of consecutive integers y exists
exactly when no member of the set follows the word; the pair has no
bound on its size. So a test on one word, by congruences or by such a
pair, says no more than (SV) says for that word, by clause (f).
[[research/g2_divergence/growth_ceiling_l984/equivalent_forms|The page of equivalent forms has the argument, as a report, with further statements that are (LF) in other words]].

**What must not be concluded.**

- **None of (LF), (HS), (SV), (CM), (EC), (SE) is proved.**
- **Not L984 from this claim, and not this claim's statements from
  L984.**
- **Nothing for the moment at the horizon 3 or 21.** (CM) is at one
  horizon and at a tilt close to 1.
- **Nothing on another interval.** The equivalences are for
  `[0, 2^h)`.

**How to verify.** Read the [proof page](_proof.md), with sections 1
and 2 of the proof page of L13523. Then run the evidence:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L13535_linear_even_floor_equivalent_forms/evidence/main.py
```

## Roadmap

To raise the standing: an independent review of the proof page under
the corpus's rules, with the two sections of the proof of L13523 that
it uses. To prove the statements: any one of them. The nearest proved
results are the squared-logarithm floor of L13534 and its two readings
in clause (g).
