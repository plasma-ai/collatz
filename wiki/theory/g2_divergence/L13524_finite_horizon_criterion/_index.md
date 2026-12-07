---
name: theory/g2_divergence/L13524_finite_horizon_criterion
desc: |
  Count the n <= X that reach, within 10.46 log n steps, a value y >= 3
  that stays at or above y for kappa log n further steps. If this count
  is o(X) along one sequence, every orbit reaches 1; with strict
  inequality, no orbit is unbounded. Conditional on Theorem 1.3 of
  Lau's preprint, whose formal statement a local Lean build checked.
  With no hypothesis: the part of the count with witness time below
  alpha log n saves a power for every alpha < 3/log(4/3), the time at
  which a typical orbit has come down; and the starts whose orbit stays
  above a power of log n up to a witness number O(X (log X)^(-A)). The
  converses are the separate claims L13525 and L13526.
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
  0 <= alpha < 3/log(4/3), the number of n <= X counted by
  N'_kappa(X) with a witness time s <= alpha log n is O(X^(1 - delta))
  for some delta > 0 depending on alpha and kappa. (d) Put
  eta = 1 - H_2(1/log2 3) = 0.0500444..., with H_2 the binary entropy.
  For every kappa > 0 and A > 0, with c_A = (A + 2)/eta + 1, the number
  of n <= X counted by N'_kappa(X) with a witness (s, y) such that
  C^i(n) >= (log2 n)^(c_A) for every integer 0 <= i <= s is
  O(X (log X)^(-A)). Clauses (a) and (b) are conditional on Theorem 1.3
  of Lau's preprint hexagon:2610.00249v2; clauses (c) and (d) are
  unconditional. [map: C]
status: proved
tier: 0
depends_on: [L118, L13523, L13528]
created: 2026-12-01T07:38:08Z
updated: 2026-12-07T09:15:13Z
---

# theory/g2_divergence/L13524_finite_horizon_criterion

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13524_finite_horizon_criterion/evidence/_index|evidence/]]: Exact checks for the finite-horizon criterion: the constants, the
residues modulo 3 along orbits, the bijection of parity words on the
shells up to 15 bits, the windows of clause (c) on one shell, two
steps of clause (d) on small cases, and a control on the map with
3n - 1, whose cycles hold the weak count above half of the starts.
The clauses themselves cannot be tested.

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
  `0 <= alpha < d = 3/log(4/3) = 10.42817...`, the number of `n <= X`
  counted by `N'_kappa(X)` with a witness time `s <= alpha log n` is
  `O(X^(1 - delta))`, for some `delta > 0` depending on alpha and kappa.
- **(d)** Put `eta = 1 - H_2(1/log2 3) = 0.0500444...`, with `H_2` the
  binary entropy. For every `kappa > 0` and `A > 0`, with
  `c_A = (A + 2)/eta + 1`, the number of `n <= X` that have a witness
  `(s, y)` with `C^i(n) >= (log2 n)^(c_A)` for every integer
  `0 <= i <= s` is `O(X (log X)^(-A))`.

Clauses (a) and (b) are conditional on
[[../library/lau_2026_explicit_positive_lower_density/theorem_1_3|Theorem 1.3 of Lau's preprint]].
Clauses (c) and (d) are unconditional.

Together (c) and (d) say where a start with a witness can be, outside
`O(X (log X)^(-A))` starts: its witness times are all above
`(d - eps) log n`, and before each of them its orbit has gone below
`(log2 n)^(c_A)`.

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

**Clause (c).** Write `beta = log2 3`, `nu = 2 - beta = log2(4/3)` and
`kappa_0 = 1/nu`, so that `d = 3 kappa_0 / log 2` and
`nu log 2 = 3/d`. For an odd m let `y_0 = m, y_1, ...` be the odd terms
of its orbit and `e_i` the exponent of 2 in `3 y_i + 1`. The ordinary
time of `y_l` is `sigma_l = l + e_0 + ... + e_(l-1)`: one step to
`3 y_i + 1`, then `e_i` halvings.

- *The typical path.* Fix `0 < eps <= 1/50`. There are
  `delta_eps > 0` and an absolute K such that, for every large B,
  all odd m of B bits outside a set of `O(2^((1 - delta_eps) B))` have
  an index `p_0 >= kappa_0 B - K eps B` with, for every `0 <= l <= p_0`,

      | e_0 + ... + e_(l-1) - 2 l | <= K eps B,      | log2 y_l - (B - nu l) | <= K eps B + 1.

  This is section 1 of
  [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_proof|the proof of L13523]],
  used through its proof, which uses no preprint. Its display (2)
  states the exceptional set and the cut `p_0`. Its proof cuts the
  path into blocks, on each of which display (3) bounds the sum of the
  `e_i` at every l by `eps` times the bit length at the start of the
  block, and these bit lengths sum to `O(B)`: that is the first
  inequality. The exact formula (4), with every `y_i` up to `p_0` at
  least `2^(eps B/2)`, gives the second.

- *The ordinary clock.* For such an m and `l <= p_0`:
  `sigma_l = 3 l + O(eps B)`, so
  `log y_l = log m - nu l log 2 + O(eps B + 1) = log m - sigma_l/d + O(eps B + 1)`.
  Between `sigma_l` and `sigma_(l+1)` the values lie between
  `y_(l+1)` and `3 y_l + 1`, and
  `sigma_(l+1) - sigma_l = 1 + e_l = O(eps B + 1)`. Since
  `3 p_0 >= d log m - O(eps log m + 1)`, there is an absolute `K_1` with

      | log C^s(m) - (log m - s/d) | <= K_1 (eps log m + 1)    for every integer 0 <= s <= (d - K_1 eps) log m - K_1.

- *Even starts.* Let `n = 2^a m` with m odd, of H bits. At most
  `2^((1 - eps) H)` of the n of H bits have `a > eps H`. Otherwise m has
  at least `(1 - eps) H` bits, `C^s(n) = n/2^s` for `s <= a`, and the
  orbit of m follows. So the display holds for n, with a larger
  absolute constant `K_2`, unless m is one of the exceptions; and the n
  of H bits whose odd part is an exception number
  `O(2^((1 - delta_eps) H))`, summing over a.
- *No witness.* Fix `kappa` and `alpha < d`. Take
  `0 < theta < min(kappa, (d - alpha)/2)` and `eps` with
  `K_2 eps < theta` and `2 K_2 eps < theta/d`. Let n be large and not
  an exception, `0 <= s <= alpha log n`, and `r = floor(theta log n)`.
  Then `1 <= r <= kappa log n`, the time `s + r` is in the range of the
  display, and

      log C^(s+r)(n) - log C^s(n) <= -r/d + 2 K_2 (eps log n + 1) < 0.

  So `C^r(y) < y` for `y = C^s(n)`, and y is not a witness.

The n of H bits with a witness time `s <= alpha log n` are therefore
exceptions, of which there are `O(2^((1 - delta) H))` with
`delta = min(eps, delta_eps)`, or are below a bound that depends on
alpha and kappa. Summing over the shells up to X gives clause (c). ∎

**Clause (c) below `3/(2 log 2)`, from the bijection alone.** For
`alpha < 3/(2 log 2) = 2.16404...` the clause needs neither the
descent of a typical path nor L13523: the windows lie inside the
parity word of the start. Let `T(n) = n/2` for even n and
`(3n + 1)/2` for odd n. Fix `kappa` and `alpha`, and take n in a shell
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
shells up to X gives clause (c) for these alpha. The finitely many n
with `kappa log n < 1` do not matter. ∎

**Where clause (c) stops.** The parity word of a start of m + 1 bits
has m letters and ends at the ordinary time `m + o_m`, which is near
`3m/2 = (3/(2 log 2)) log n`; beyond that time the shell gives no
further letters, and the proof from the bijection stops. The descent
of a typical path carries the count to the time `d log n`, at which
such a path has come down to bounded size and has no further
description. Nothing is proved at `alpha = d` or above, and the count
runs to `10.46 log n`.

**Clause (d).** Fix `kappa` and A, and write `theta = 1/log2 3`, so
that `eta = 1 - H_2(theta)`. Let n have H bits and a witness `(s, y)`,
and let `m` be the least of the values `C^i(n)`, `0 <= i <= s`, first
taken at the time `i_0`. Suppose `m >= (log2 n)^(c_A)`, and let m have
h bits. Take n so large that `kappa log n >= 1`.

- *The least value is a witness.* Let `1 <= k <= kappa log n`. If
  `k <= s - i_0`, then `C^k(m) = C^(i_0 + k)(n) >= m`. Otherwise
  `C^k(m) = C^(k - (s - i_0))(y) >= y >= m`. So `C^k(m) >= m` on the
  whole range. Hence m is odd, since an even m has `C(m) < m`.
- *Many odd letters.* With T the shortcut map, j steps of T are at
  most 2j steps of C, so `T^j(m) >= m` for
  `0 <= j <= q`, `q = min(h - 1, floor((kappa/2) log n))`. An odd step
  of T multiplies a value `x >= m` by `(3 + 1/x)/2 <= (3 + 1/m)/2` and
  an even one by `1/2`. With a odd letters among the first q,
  `m <= T^q(m) <= m (3 + 1/m)^a / 2^q`, so
  `a >= q / log2(3 + 1/m) >= theta (q - 1)`.
- *Few such values.* By clause (A) of
  [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]
  the integers of h bits fall into `2^(h-1-q)` runs of `2^q`
  consecutive integers, and in each run the first q parities take
  every word once. The words of q letters with at least
  `theta (q - 1)` ones number at most `z^theta 2^(H_2(theta) q)`, with
  `z = theta/(1 - theta)`, by the exponential Markov inequality; and
  `z^theta < 2`. So at most `2^(h - eta q)` values m of h bits qualify.
- *Starts behind a value.* Write `n = 2^a n'` with `n'` odd, of
  `H - a` bits. Every odd term of `n'` before m is at least m, and m is
  its p-th odd term with `p <= s/2 + 1 <= 3.63 H + 1`, since an odd
  step of C is followed by a halving. By clause (a) of
  [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528 (tier 0)]],
  with the floor and the target both equal to m and `p <= m`, at most
  `2 + 2^(H-a-1) p/m` odd starts of `H - a` bits reach m at the clock
  p.
- *The sum.* For one h, summing over a, p and the values m: at most
  `30 H^2 2^(H - eta q)` starts for large H. If
  `h - 1 <= (kappa/2) log n`, then `q = h - 1`, and the sum over
  `h >= c_A log2 H - 1` is `O(H^(2 - eta (c_A - 1)) 2^H) = O(H^(-A) 2^H)`.
  If `h - 1 > (kappa/2) log n`, then q is at least a fixed multiple of
  H, and the H values of h give a power saving.

Summing over `H <= log2 X + 1` gives clause (d). ∎

**Why clause (d) asks for the whole path.** The proof replaces a
witness by the least value before it. That value is a witness too, but
it can be small while the witness is large: the orbit dips to a small
value and climbs back. For such a start the argument gives nothing,
and no argument of this kind can: a value that stays at or above
itself for `kappa log n` steps after a dip to a small value is what
the conjecture itself excludes, and the number of starts through a
given small value is not bounded by anything like `X/y`. So the clause
counts the starts with a witness whose whole earlier path is high, and
says nothing of a high witness after a low point.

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
- **Clauses (c) and (d) use no preprint.** Clause (c) rests on
  [[theory/spine_potential/L13523_power_saving_run_slope_reduction/_index|L13523 (tier 0)]],
  through section 1 of its proof: the descent of a typical path, which
  is proved there from the bijection of parity words and is
  unconditional, although other clauses of L13523 are conditional. The
  proof above names the lines of that section that it uses; two of
  them are in the section's proof and not in its display (2). Clause
  (d) rests on clause (A) of L118 and on clause (a) of
  [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528 (tier 0)]],
  by their statements.
- **Derived again for this card.** Every proof above. The proof of
  clause (c) below `3/(2 log 2)` is written out from the bijection;
  its two binomial estimates are standard and are not expanded.
- **On record.** One adversarial reading by an outside model, on
  2026-12-01, of clauses (a) and (b), of the converses and of the
  precedent. Its verdict: both clauses stand as stated. It also wrote
  the argument of clause (c) below `3/(2 log 2)`, and ran exact checks
  that the
  [[theory/g2_divergence/L13524_finite_horizon_criterion/evidence/_index|evidence]]
  reproduces. It is not a filed review, so it gives no tier.
- **Clause (c) up to `3/log(4/3)`** was first stated and proved in
  work by the same outside model, `gpt-6.2-astra`, on the open step of
  L13523, with one adversarial reading by that model on 2026-12-01,
  whose verdict was that it stands; that reading is not independent in
  the sense of the corpus and is not a filed review. The proof above
  was derived again from section 1 of L13523's proof by a model of
  another family, Claude Fable 5.2.
  [[theory/g2_divergence/L13525_finite_horizon_converse/_index|L13525]]
  had the same conclusion from a preprint theorem of Inselmann, which
  gives it at once.
- **Clause (d)** was proposed, with the four steps of its proof, in a
  study by the model Claude Fable 5.2 on 2026-12-01, and two readings
  by that model confirmed the steps. The statement proposed there
  counted every start with a witness above the height. The steps do
  not prove that, for the reason given under "Why clause (d) asks for
  the whole path"; the clause is stated here in the form that they
  prove, and the proof was derived again for this card.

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
  `kappa > 0`. It is conditional on one further preprint statement,
  Allikvere's timed estimate at a fixed target; clause (c) here covers
  the early witness times. With clause (b) it makes the smallness of
  the weak count, for any one `kappa`, equivalent to the conjecture on
  the two preprint statements.
- [[theory/g2_divergence/L13526_strict_finite_horizon_converse/_index|L13526 is the converse of clause (a), and it is open]]:
  on the same statements the strict count is `o(X)` under boundedness
  exactly when no number below a cycle other than that of 1 falls into
  that cycle, and boundedness alone gives no such comparison.
- **The same criterion with another count.**
  [[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538 (tier 0) counts the starts below `2^h` with many odd terms among their first `L h` steps, at a horizon `L > 2 kappa`]],
  in place of the witnesses that stay above a value, and deduces the
  same conclusion from the same count of predecessors; a bound for a
  weighted sum of the odd counts then suffices.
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

- **Nothing is proved about the whole counts.** No bound `o(X)` is
  known for `N_kappa` or `N'_kappa`. Clause (c) covers the witness
  times below `alpha log n` for each `alpha < 10.428...`; the count
  runs to `10.46 log n`, and nothing is proved for the times between.
- **Clause (d) is not a bound for the starts with a high witness.** It
  counts the starts with a witness whose whole earlier path is high. A
  start whose orbit dips low and then has a high witness is not
  counted by it.
- **The claim is not an equivalence.** The converse of clause (b) is
  L13525, which rests on one further preprint statement; the converse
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
`kappa`, which by clause (b) is the conjecture. By clauses (c) and (d)
the question lies in a narrow place: the witness times from
`3/log(4/3) = 10.428...` to `10.46` times `log n`, at starts whose
orbit has by then come down below a power of `log n`. That is the time
at which a typical orbit reaches bounded size, so what is left of the
count is the conjecture itself for small values, seen from typical
starts; the count measures nothing short of it. By the floor above, no
bound better than `X^(1 - (kappa log 2)/2)` is possible. The converse
of clause (a) is open, as L13526. See
[[research/g1_tower/power_saving_count_l13523/terras_horizon_phase_transition|the Terras-horizon phase-transition diagnosis]]
for the exact `3x - 1` control showing that `d = 3 / ln(4/3)` is an
exact phase transition separating unconditional Terras statistics from
the conjecture itself.
