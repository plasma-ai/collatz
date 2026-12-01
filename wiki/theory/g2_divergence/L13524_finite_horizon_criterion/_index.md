---
name: theory/g2_divergence/L13524_finite_horizon_criterion
desc: |
  Count the n <= X that reach, within 10.46 log n steps, a value y >= 3
  that stays at or above y for kappa log n further steps. If this count
  is o(X) along one sequence, every orbit reaches 1; with strict
  inequality, no orbit is unbounded. Conditional on Theorem 1.3 of
  Lau's preprint, whose formal statement a local Lean build checked.
  The part of the count with witness time below (3/(2 log 2)) log n
  saves a power unconditionally. The converses are the separate claims
  L13525 and L13526.
tags: []
sources:
  - Kenny Lau, Explicit positive lower density for the Collatz Conjecture,
    Hexagon preprint hexagon:2610.00249, version 2, Theorem 1.3.
  - Riho Terras, A stopping time problem on the positive integers, Acta
    Arithmetica 30 (1976), Theorem 1.2.
id: L13524
statement: |
  C is the ordinary map on the positive integers: C(n) = n/2 for even n
  and 3n + 1 for odd n; log is the natural logarithm. For real
  kappa > 0 and X >= 1, N_kappa(X) is the number of integers
  1 <= n <= X for which there are an integer 0 <= s <= 10.46 log n and
  y = C^s(n) >= 3 with C^k(y) > y for every integer
  1 <= k <= kappa log n; N'_kappa(X) is the same count with
  C^k(y) >= y. (a) If, for one kappa > 0, N_kappa(X_j)/X_j tends to 0
  along one sequence X_j tending to infinity, then no orbit of C is
  unbounded. (b) If, for one kappa > 0, N'_kappa(X_j)/X_j tends to 0
  along one sequence X_j tending to infinity, then every orbit of C
  reaches 1. (c) For every kappa > 0 and every real
  0 <= alpha < 3/(2 log 2), the number of n <= X counted by
  N'_kappa(X) with a witness time s <= alpha log n is O(X^(1 - delta))
  for some delta > 0 depending on alpha and kappa. Clauses (a) and (b)
  are conditional on Theorem 1.3 of Lau's preprint
  hexagon:2610.00249v2; clause (c) is unconditional. [map: C]
status: proved
tier: 0
depends_on: []
created: 2026-12-01T07:38:08Z
updated: 2026-12-01T09:38:07Z
---

# theory/g2_divergence/L13524_finite_horizon_criterion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13524_finite_horizon_criterion/evidence/_index|evidence/]]: Exact checks for the finite-horizon criterion: the constants, the
residues modulo 3 along orbits, the bijection of parity words on the
shells up to 15 bits, the windows of clause (c) on one shell, and a
control on the map with 3n - 1, whose cycles hold the weak count
above half of the starts. The clauses themselves cannot be tested.

***

## Statement

`C(n) = n/2` for even n and `C(n) = 3n + 1` for odd n, on the positive
integers; log is the natural logarithm.

**The counts.** For real `kappa > 0` and `X >= 1`, `N'_kappa(X)` is the
number of integers `1 <= n <= X` that have a **witness**: an integer
time `0 <= s <= 10.46 log n` and the value `y = C^s(n)` with

    y >= 3    and    C^k(y) >= y  for every integer 1 <= k <= kappa log n.

`N_kappa(X)` is the same count with `C^k(y) > y`. So
`N_kappa(X) <= N'_kappa(X)`. Both counts look at a start for at most
`(10.46 + kappa) log n` steps.

**Claim.**

- **(a)** If, for one `kappa > 0`, `N_kappa(X_j) / X_j -> 0` along one
  sequence `X_j -> infinity`, then no orbit of C is unbounded.
- **(b)** If, for one `kappa > 0`, `N'_kappa(X_j) / X_j -> 0` along one
  sequence `X_j -> infinity`, then every orbit of C reaches 1.
- **(c)** For every `kappa > 0` and every real
  `0 <= alpha < 3/(2 log 2) = 2.16404...`, the number of `n <= X`
  counted by `N'_kappa(X)` with a witness time `s <= alpha log n` is
  `O(X^(1 - delta))`, for some `delta > 0` depending on alpha and kappa.

Clauses (a) and (b) are conditional on
[[../library/lau_2026_explicit_positive_lower_density/theorem_1_3|Theorem 1.3 of Lau's preprint]].
Clause (c) is unconditional.

## Proof

**The theorem used.** Put `D = 2^(2^(2^163))` and
`c(t) = t^(-25/11) / D`. Theorem 1.3: for every positive integer t not
divisible by 3 and every `N > 0`, at least `floor(c(t) N)` odd `n < N`
reach t under C within `floor(10.46 log(n/t))` steps.

**Two facts on orbits.**

- *Residues.* If x is odd then `3x + 1 = 1 mod 3`, and if 3 does not
  divide an even z it does not divide `z/2`. So after the first odd
  term of an orbit, no term is divisible by 3.
- *Repeats.* An orbit that takes a value twice is periodic from there,
  so it is bounded.

**Clause (a).** Suppose an orbit is unbounded. It has no repeat, so it
takes each value at most once and tends to infinity. Every tail of it
has a least term, and every later term is strictly larger; taking the
tail after each such term gives infinitely many terms t with
`C^k(t) > t` for every `k >= 1`. The orbit has odd terms, since
halving alone decreases. So one of these terms t has `t >= 3` and is
not divisible by 3. Apply the theorem to t with `N = floor(X) + 1`.
Each n it supplies is at most X and reaches `y = t` at a time
`s <= 10.46 log(n/t) <= 10.46 log n`, and t is a witness for every
`kappa`. Hence, for every `kappa > 0`,

    N_kappa(X) >= floor(c(t) (floor(X) + 1)),    liminf N_kappa(X)/X >= c(t) > 0.

This contradicts the hypothesis.

**Clause (b).** Since `N_kappa <= N'_kappa`, the hypothesis and clause
(a) exclude unbounded orbits. A bounded orbit is eventually periodic.
Take a cycle that does not contain 1, and let t be its least term. The
cycle does not contain 2, which maps to 1, so `t >= 3`. A cycle has an
odd term, so by the fact on residues, followed once around the cycle,
no term of it is divisible by 3. And `C^k(t) >= t` for every
`k >= 1`, with equality at each return. The theorem gives, as in
clause (a), `liminf N'_kappa(X)/X >= c(t) > 0`, against the
hypothesis. So every cycle contains 1, and every orbit reaches 1.

**Clause (c).** Let `T(n) = n/2` for even n and `(3n + 1)/2` for odd n.
Fix `kappa` and `alpha`, and take n in a shell
`2^m <= n < 2^(m+1)`.

- *The bijection.* By
  [[../library/terras_1976_stopping_time_problem/theorem_1_2|Theorem 1.2 of Terras]],
  the parities of `n, T(n), ..., T^(m-1)(n)` take every word of m
  letters exactly once as n runs over the shell.
  [[theory/g0_cycles/L118_joint_local_blindness/_index|L118, clause (A)]]
  has the same statement.
- *Witnesses are shortcut states.* If `o_i` of the first i inputs are
  odd, the shortcut time i is the ordinary time `b_i = i + o_i`. The
  ordinary states that T skips are the `3x + 1` with x odd; each is
  even and its next state is smaller. So, once `kappa log n >= 1`, a
  witness is a state `y = T^i(n)`, at the ordinary time `s = b_i`.
- *A window.* Let `l >= 1` with `2l <= kappa log n`. The next l
  shortcut steps from a witness y use at most 2l ordinary steps, so
  their states are at least `y >= 3`. An odd input x multiplies the
  value by `(3 + 1/x)/2 <= (10/3)/2`, an even one by `1/2`. With b odd
  inputs the last state is at most `2^(-l) (10/3)^b y`. So
  `b >= p l` with `p = log 2 / log(10/3) = 0.5757... > 1/2`.
- *The count at one position.* If `i <= m - l`, the l parities from
  position i lie in the word of n. By the bijection, the starts of the
  shell whose window at position i has at least `p l` odd letters
  number `2^(m-l)` times the number of words of l letters with at
  least `p l` ones, which is at most `2^(m - (1 - H(p)) l)`, H the
  binary entropy. Over the positions this is at most
  `(m + 1) 2^(m - (1 - H(p)) l)`.
- *The positions reached.* Choose `gamma > 0` with
  `2 gamma < kappa log 2` and `(3/2)(1 - gamma) > alpha log 2`, which
  is possible because `alpha log 2 < 3/2`, and put
  `l = floor(gamma m)`. By the bijection, `o_(m-l)` is distributed
  over the shell as the number of ones of a random word of `m - l`
  letters. So outside `O(2^((1 - delta') m))` starts of the shell,
  `b_(m-l) >= alpha log n`. For the other starts, a witness time
  `s = b_i <= alpha log n` has `i <= m - l`, since `b_i` increases
  with i.

Adding the two bounds, the starts of the shell counted with
`s <= alpha log n` number `O(2^((1 - delta) m))`. Summing over the
shells up to X gives clause (c). The finitely many n with
`kappa log n < 1` do not matter. ∎

**Where clause (c) stops.** The parity word of a start of m + 1 bits
has m letters and ends at the ordinary time `m + o_m`, which is near
`3m/2 = (3/(2 log 2)) log n`. Beyond that time the shell gives no
further letters. Carrying the equidistribution to later times is a
separate input, and the count runs to `10.46 log n`.

**A floor for the counts.** Put `M = ceil((kappa/2) log X)` and take
`n = 2^M m - 1` with `m >= 1`. For `0 <= i < M`,

    C^(2i)(n) = 3^i 2^(M-i) m - 1,    C^(2i+1)(n) = 3^(i+1) 2^(M-i) m - 2,

and `C^(2M)(n) = 3^M m - 1`. So `C^k(n) > n` for every
`1 <= k <= 2M`, and `2M >= kappa log X >= kappa log n` when `n <= X`.
Each such `n >= 3` is therefore counted, with the witness `y = n` at
the time `s = 0`. There are `floor((X + 1) / 2^M)` of them up to X, of
which at most one is below 3. Hence

    N'_kappa(X) >= N_kappa(X) >= floor((X + 1) / 2^M) - 1 >= X^(1 - (kappa log 2)/2) / 2 - 2.

So neither count is `O(X^(1 - delta))` for a `delta` above
`(kappa log 2)/2`, and the saving of clause (c) can never exceed that
value. For `kappa >= 2/log 2 = 2.885...` the floor says nothing.

## Standing

Proved, tier 0: author-recorded. No independent review is filed, and no
Lean declaration covers the claim.

- **Clauses (a) and (b) rest on Theorem 1.3 as stated**, in its form
  for the ordinary map, and on nothing else. The library holds the
  theorem with its statement checked against the print. Its formal
  statement, in the public development that the preprint names, was
  checked by a local Lean build on 2026-12-01, on the three standard
  axioms; the record is on the
  [[theory/g2_divergence/L13522_counted_predecessor_paths_arc_bound/evidence/_index|evidence page of L13522]],
  which prints that statement. The build is outside the corpus's Lean
  tree, so it gives no tier here. The formal statement counts the odd
  `n < N` that reach t within `floor(10.46 log(n/t))` steps, the floor
  taken as 0 when its argument is negative; that is the form used
  above.
- **Derived again for this card.** The three proofs above. Clause (c)
  is written out here from the bijection; its two binomial estimates
  are standard and are not expanded.
- **On record.** One adversarial reading by an outside model, on
  2026-12-01, of clauses (a) and (b), of the converses and of the
  precedent. Its verdict: both clauses stand as stated. It also wrote
  the argument of clause (c), and ran exact checks that the
  [[theory/g2_divergence/L13524_finite_horizon_criterion/evidence/_index|evidence]]
  reproduces. It is not a filed review, so it gives no tier.

**What it says.** The conjecture is usually stated about every orbit
for all time. The claim replaces it, in one direction, by a count over
the starts below X that looks at each start for `O(log n)` steps: the
starts that pass through a value which then fails to drop for a short
time. A cycle other than that of 1, or an unbounded orbit, has a least
value that never drops, and the theorem on predecessors sends a
positive proportion of all starts through it within the clock. So a
single orbit that fails would be seen in the count as a positive
density.

**The converses are separate claims.**

- [[theory/g2_divergence/L13525_finite_horizon_converse/_index|L13525 is the converse of clause (b)]]:
  if every orbit reaches 1, then `N'_kappa(X) = o(X)` for every
  `kappa > 0`. It is conditional on two further preprint statements, a
  theorem of Inselmann on every iterate of almost every start and
  Allikvere's timed estimate at a fixed target. With clause (b) it
  makes the smallness of the weak count, for any one `kappa`,
  equivalent to the conjecture on those statements.
- [[theory/g2_divergence/L13526_strict_finite_horizon_converse/_index|L13526 is the converse of clause (a), and it is open]]:
  on the same statements the strict count is `o(X)` under boundedness
  exactly when no number below a cycle other than that of 1 falls into
  that cycle, and boundedness alone gives no such comparison.
- **A height bound is not enough.**
  [[../library/shaik_2026_polylogarithmic_descent_natural_density/corollary_1_2|Shaik's Corollary 1.2]]
  bounds the height of almost every orbit through the whole clock. A
  ceiling alone gives no bound for the time to fall below an
  intermediate value.

**Relation to the literature and the corpus.** The dichotomy without a
clock is in print:
[[../library/lau_2026_explicit_positive_lower_density/corollary_1_6|Corollary 1.6 of Lau's preprint]]
(if almost every start reaches 1, every start does) and
[[../library/mazur_2026_positive_lower_density_predecessors/corollary_1_2|Corollary 1.2 of Mazur's manuscript]]
(every start reaches 1, or the failures have positive lower density).
The reading searched both and the ledger on 2026-12-01 and found the
form with a finite horizon in none of them. The nearest claims of the
corpus count other things:

- [[theory/models_computation/moving_scale_hubs/L5440_polynomial_climber_consumer/_index|L5440 counts the starts that climb to a polynomial height at any time]],
  and concludes that every orbit is bounded.
- [[theory/models_computation/pair_trace/L7764_survivor_scale_density/_index|L7764 counts survivors of a multiplier condition along one orbit]].
- [[theory/g2_divergence/L984_no_odd_density_one_orbit/_index|L984 records the dichotomy for orbits of upper odd density one]],
  conditional on Mazur's manuscript.

**What must not be concluded.**

- **Nothing is proved about the counts.** No bound `o(X)` is known for
  `N_kappa` or `N'_kappa`. Clause (c) covers witness times up to
  `2.164 log n`; the count runs to `10.46 log n`.
- **The claim is not an equivalence.** The converse of clause (b) is
  L13525, which rests on two further preprint statements; the converse
  of clause (a) is open, as L13526.
- **The threshold is not reachable by computation.** The density that
  a failing orbit forces is `t^(-25/11) / D`, with D a tower of three
  exponents. A census shows nothing either way.
- **The constant 10.46 is the theorem's clock.** It is slightly above
  `3/log(4/3) = 10.428...`, the time at which a typical orbit reaches
  bounded size.

**How to verify.** Read the proofs above, with the statement of
Theorem 1.3 on its library page. Then rerun the evidence from the
repository root:

    uv run --no-sync python \
      wiki/theory/g2_divergence/L13524_finite_horizon_criterion/evidence/main.py

## Roadmap

Open: a bound `N'_kappa(X) = o(X)` along one sequence, for one
`kappa`, which by clause (b) is the conjecture. The part of the count
beyond clause (c), witness times between `2.164 log n` and
`10.46 log n`, is where the question lies. By the floor above, no
bound better than `X^(1 - (kappa log 2)/2)` is possible. The converse
of clause (a) is open, as L13526.
