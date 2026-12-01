---
name: theory/g2_divergence/L13525_finite_horizon_converse
desc: |
  The converse of clause (b) of L13524: if every orbit reaches 1, the
  count N'_kappa(X) of L13524 is o(X) for every kappa > 0. Conditional
  on one preprint statement, Theorem 1.3 of Allikvere; the early
  witness times are clause (c) of L13524, which has no hypothesis.
  With L13524 the smallness of that count, for any one kappa, is then
  equivalent to the conjecture, on two preprints. The count itself is
  not estimated.
tags: []
sources:
  - Jaan Allikvere, Almost all Collatz orbits attain almost bounded
    values in natural density, Zenodo preprint, version 2,
    doi:10.5281/zenodo.21499244, Theorem 1.3.
id: L13525
statement: |
  C is the ordinary map on the positive integers: C(n) = n/2 for even n
  and 3n + 1 for odd n; log is the natural logarithm. For real
  kappa > 0 and X >= 1, N'_kappa(X) is the number of integers
  1 <= n <= X for which there are an integer 0 <= s <= 10.46 log n and
  y = C^s(n) >= 3 with C^k(y) >= y for every integer
  1 <= k <= kappa log n, as in L13524. If every orbit of C reaches 1,
  then N'_kappa(X)/X tends to 0 as X tends to infinity, for every
  kappa > 0. Conditional on Theorem 1.3 of Allikvere's preprint
  doi:10.5281/zenodo.21499244. With clause (b) of L13524, which is
  conditional on Theorem 1.3 of Lau's preprint hexagon:2610.00249v2:
  for each kappa > 0, N'_kappa(X) = o(X) if and only if every orbit of
  C reaches 1. [map: C]
status: proved
tier: 0
depends_on: [L13524]
created: 2026-12-01T09:39:11Z
updated: 2026-12-01T20:03:03Z
---

# theory/g2_divergence/L13525_finite_horizon_converse

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13525_finite_horizon_converse/evidence/_index|evidence/]]: Exact checks of the steps of the converse that can be checked: the
constants of the clock of a hit, the ordinary time of the first small
odd term and its bound on 16,384 cases, and the finite set of values
on the orbits of 1 to 64. The preprint statement, the clause of
L13524 for the early times and the claim cannot be tested.

***

## Statement

`C(n) = n/2` for even n and `C(n) = 3n + 1` for odd n; log is natural.
`N'_kappa(X)` is the count of
[[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524]]:
the number of `n <= X` with a witness, a time `0 <= s <= 10.46 log n`
and the value `y = C^s(n) >= 3` such that `C^k(y) >= y` for every
`1 <= k <= kappa log n`.

**Claim.** If every orbit of C reaches 1, then for every `kappa > 0`

    N'_kappa(X) / X -> 0    as X -> infinity.

The claim is conditional on one preprint statement, given below. With
clause (b) of L13524 it gives, for each `kappa > 0`:

    N'_kappa(X) = o(X)    if and only if    every orbit of C reaches 1,

conditional on that statement and on Theorem 1.3 of Lau's preprint.

**What each direction rests on.**

- **If the count is small, every orbit reaches 1:** clause (b) of
  L13524, on Lau's theorem on predecessors. Its formal statement, in
  the public development that the preprint names, was checked by a
  local Lean build; the record is on the evidence page of L13522.
- **If every orbit reaches 1, the count is small:** this claim, on
  Allikvere's Theorem 1.3. That theorem rests in turn on results of
  Tao's paper and on a measure of the irrationality of `log2 3` due to
  Rhin. One reading of Allikvere's own argument is on record; it did
  not open those two sources, and no reading on record has.

## The statement used

Write `d = 3 / log(4/3) = 10.4281...`.

- **(A) Allikvere, version 2, Theorem 1.3.** `Syr` is the accelerated
  map on odd numbers. There are absolute constants `C_K`, `C_0` such
  that, with `K(N) = ln N / ln(4/3) + C_K (ln(N + 2))^(4/5)`, for all
  real `x >= 2` and all integers `B >= 2`, at most
  `C_0 ((log B)^(-1/29) + x^(-1/2000)) x` odd `N <= x` have no
  `k <= K(N)` with `Syr^k(N) <= B`.

## Proof

Suppose every orbit reaches 1. Fix `kappa > 0` and
`0 < eta < min(kappa/3, 10.46 - d)`.

**Early times.** By clause (c) of
[[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524]]
with `alpha = d - eta`, the starts `n <= X` with a witness time
`s <= (d - eta) log n` number `O(X^(1 - delta))` for some
`delta > 0`. That clause has no hypothesis.

**The clock of a hit, in ordinary steps.** Write `n = 2^a m` with m
odd, and let `u_0 = m, u_1, ...` be the odd terms of its orbit, with
`v_i` the exponent of 2 in `3 u_i + 1`. Let `u_j` be the first of them
that is at most B. Then `2^(v_i) u_(i+1) = (3 + 1/u_i) u_i` and
`u_i > B` for `i < j`, so

    2^(v_0 + ... + v_(j-1)) u_j <= (3 + 1/B)^j m,

and the ordinary time of `u_j` is

    h = a + j + v_0 + ... + v_(j-1) <= log2 n + (1 + log2(3 + 1/B)) j.

If m is not an exception of (A) at `x = X / 2^a`, then `j <= K(m)`,
and the coefficient of `log n` in the bound for h is at most

    1/log 2 + (1 + log2(3 + 1/B)) / log(4/3),

which decreases to `d` as B grows, because
`log2(4/3) + 1 + log2 3 = 3`. The second term of `K(m)` is `o(log n)`.
So for B large enough, depending on `eta`, and n large:
`h <= (d + eta) log n`.

**The exceptions of (A).** Summing the bound of (A) over a, at
`x = X / 2^a`, the starts `n <= X` whose odd part is an exception
number at most `2 C_0 (log B)^(-1/29) X + O(X^(1 - 1/2000)) + O(log X)`.

**Late times.** Let n be large, not an exception, and let
`s > (d - eta) log n` be a witness time with value y.

- If `s < h` and `y > B`: the value at time h is at most B, so below
  y, and `1 <= h - s <= 2 eta log n < kappa log n`. So y is not a
  witness.
- Otherwise y is at most B, or comes at or after the hit. In both
  cases y lies on the orbit of one of `1, ..., B`. These orbits reach
  1, so their union F is a finite set, and each `y >= 3` in F reaches
  a value below itself after some number `w(y)` of steps: its orbit
  reaches 1. Once `kappa log n` exceeds the largest `w(y)`, no such y
  is a witness.

**Conclusion.** For fixed B and all large X, the starts `n <= X` with
a witness are among those of the early times, are exceptions of (A),
or are below a bound that depends on B only. So

    limsup N'_kappa(X) / X <= 2 C_0 (log B)^(-1/29),

and B is arbitrary. ∎

Only the fact that the bound of (A) tends to 0 as B grows is used, not
its exponent.

## Standing

Proved, tier 0: author-recorded, and conditional on one preprint
statement. No independent review is filed, and no Lean declaration
covers the claim.

- **Derived again for this card.** The proof above, from (A) as given
  and from clause (c) of L13524 by its statement. The argument was
  first written by an adversarial reading of L13524's converses, on
  2026-12-01, with (A) and a preprint theorem for the early times; the
  card's proof follows it for the late times.
- **(A): read once, independently.** On 2026-12-01 a reading by the
  model Claude Fable 5.2, which had not seen this argument, compared
  (A) with the print: the statement is (A) word for word. It found no
  defect in the paper's own argument. That argument is not
  self-contained: it rests on results of
  [[../library/tao_2019_almost_all_orbits/_index|Tao's paper]] and on a
  measure of the irrationality of `log2 3` due to Rhin, which the
  reading did not open. The record is on the
  [[../library/allikvere_2026_almost_bounded_natural_density/_index|library card]].
  The reading is not a filed review, and the proof behind (A) is not
  verified here.
- **The other direction** is clause (b) of
  [[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524]],
  conditional on Theorem 1.3 of Lau's preprint, whose formal statement
  a local Lean build checked.

**The early times through Inselmann's theorem.** The early times also
follow from a preprint theorem.
[[../library/inselmann_2024_approximation_collatz_map/theorem_3_7|Theorem 3.7 of Inselmann's paper]],
with its Definition 2.6, says: for every `eps > 0` there are
`delta > 0` and `C_eps` such that, for all but `C_eps X^(1 - delta)` of
the integers `1 <= n <= X`, the bounds
`n^(1 - eps) e^(-j/d) <= C^j(n) <= n^(1 + eps) e^(-j/d)` hold for
every integer `0 <= j <= d log n`. Take `eps` with `2 eps < eta/d` and
`r = floor(eta log n)`. For such an n and `s <= (d - eta) log n`,

    C^(s+r)(n) / C^s(n) <= n^(2 eps) e^(-r/d) <= e^(1/d) n^(2 eps - eta/d) < 1

for large n, and `1 <= r <= kappa log n`, so `C^s(n)` is not a
witness. The claim does not rest on this theorem. One reading of its
proof, by the model Claude Fable 5.2 on 2026-12-01, found no gap; the
record is on the
[[../library/inselmann_2024_approximation_collatz_map/_index|library card]].
Clause (c) of L13524 reaches the same conclusion from the descent of a
typical path, proved in the corpus.

**A third route, for one large horizon.** For `kappa > 436` the claim
follows from
[[../library/mazur_2026_natural_density_log_time/theorem_1_1|part (ii) of Mazur's natural-density theorem in logarithmic time]]
alone: almost every start meets a slowly growing bound within
`436 log n` steps, and the values below that bound reach 1 quickly.
That theorem has a published formal development, which the corpus has
not built. The proof above does not use it.

**What it says.** Under the conjecture, almost every start has no
witness. Before the time `d log n` the orbit of almost every start
falls at the typical rate, so every value on it drops within a short
time. After that time almost every orbit has met a bounded value, and
bounded values reach 1. The count `N'_kappa` therefore measures only
failures of the conjecture, up to a set of density zero.

**What must not be concluded.**

- **Nothing is proved about the count.** The claim assumes the
  conjecture. It gives no bound for `N'_kappa(X)` without it.
- **No rate.** The bound of (A) is `(log B)^(-1/29)` with unknown
  constants, and the saving of clause (c) of L13524 is not explicit.
  The reading of (A) finds that it says nothing until `log B` is
  astronomically large.
- **Not the strict count.** For `N_kappa`, with strict inequality, the
  converse of clause (a) of L13524 is open:
  [[theory/g2_divergence/L13526_strict_finite_horizon_converse/_index|L13526]].
- **Two preprints.** The equivalence rests on Lau's and Allikvere's
  statements. Neither is published in a journal.

**How to verify.** Read the proof above with the statement (A) and
clause (c) of L13524. Then rerun the evidence from the repository
root:

    uv run --no-sync python \
      wiki/theory/g2_divergence/L13525_finite_horizon_converse/evidence/main.py

## Roadmap

To raise the standing: an independent check of (A), by a formal proof
or by a review under the corpus's rules, including the results of
Tao's paper and the measure of Rhin that it uses, which no reading on
record has opened; and a review of clause (c) of L13524 with section 1
of the proof of L13523.
