---
name: theory/g2_divergence/L13525_finite_horizon_converse
desc: |
  The converse of clause (b) of L13524: if every orbit reaches 1, the
  count N'_kappa(X) of L13524 is o(X) for every kappa > 0. Conditional
  on two preprint statements, Theorem 3.7 of Inselmann and Theorem 1.3
  of Allikvere. With L13524 the smallness of that count, for any one
  kappa, is then equivalent to the conjecture, on three preprints. The
  count itself is not estimated.
tags: []
sources:
  - Manuel Inselmann, An approximation of the Collatz map and a lower
    bound for the average total stopping time, arXiv:2402.03276,
    version 3, Theorem 3.7 and Definition 2.6.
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
  kappa > 0. Conditional on Theorem 3.7 of Inselmann's paper
  arXiv:2402.03276v3 and on Theorem 1.3 of Allikvere's preprint
  doi:10.5281/zenodo.21499244. With clause (b) of L13524, which is
  conditional on Theorem 1.3 of Lau's preprint hexagon:2610.00249v2:
  for each kappa > 0, N'_kappa(X) = o(X) if and only if every orbit of
  C reaches 1. [map: C]
status: proved
tier: 0
depends_on: [L13524]
created: 2026-12-01T09:39:11Z
updated: 2026-12-01T09:39:11Z
---

# theory/g2_divergence/L13525_finite_horizon_converse

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13525_finite_horizon_converse/evidence/_index|evidence/]]: Exact checks of the steps of the converse that can be checked: the
constants of the clock of a hit, the ordinary time of the first small
odd term and its bound on 16,384 cases, and the finite set of values
on the orbits of 1 to 64. The two preprint statements and the claim
cannot be tested.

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

The claim is conditional on two preprint statements, given below.
With clause (b) of L13524 it gives, for each `kappa > 0`:

    N'_kappa(X) = o(X)    if and only if    every orbit of C reaches 1,

conditional on those two statements and on Theorem 1.3 of Lau's
preprint.

## The two statements used

Write `d = 3 / log(4/3) = 10.4281...`.

- **(I) Inselmann, Theorem 3.7 with Definition 2.6.** For every
  `eps > 0` there are `delta > 0` and `C_eps` such that, for all but
  `C_eps X^(1 - delta)` of the integers `1 <= n <= X`, the bounds
  `n^(1 - eps) e^(-j/d) <= C^j(n) <= n^(1 + eps) e^(-j/d)` hold
  for every integer `0 <= j <= d log n`. The paper prints the factor as
  the cube root of `3/4` to the power j, and the range as
  `3 log2 n / (2 - log2 3)`; these are `e^(-j/d)` and `d log n`.
- **(A) Allikvere, version 2, Theorem 1.3.** `Syr` is the accelerated
  map on odd numbers. There are absolute constants `C_K`, `C_0` such
  that, with `K(N) = ln N / ln(4/3) + C_K (ln(N + 2))^(4/5)`, for all
  real `x >= 2` and all integers `B >= 2`, at most
  `C_0 ((log B)^(-1/29) + x^(-1/2000)) x` odd `N <= x` have no
  `k <= K(N)` with `Syr^k(N) <= B`.

## Proof

Suppose every orbit reaches 1. Fix `kappa > 0` and
`0 < eta < min(kappa/3, 10.46 - d)`.

**Early times.** Take `eps` with `2 eps < eta/d` and put
`r = floor(eta log n)`. Let n satisfy the bounds of (I), and let
`s <= (d - eta) log n`. Then `s + r <= d log n`, and

    C^(s+r)(n) / C^s(n) <= n^(2 eps) e^(-r/d) <= e^(1/d) n^(2 eps - eta/d) < 1

for large n. Since `1 <= r <= kappa log n` for large n, the value
`y = C^s(n)` is not a witness. So a start with a witness time
`s <= (d - eta) log n` is small or is one of the `C_eps X^(1 - delta)`
exceptions of (I).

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
a witness are exceptions of (I), exceptions of (A), or below a bound
that depends on B only. So

    limsup N'_kappa(X) / X <= 2 C_0 (log B)^(-1/29),

and B is arbitrary. ∎

Only the fact that the bound of (A) tends to 0 as B grows is used, not
its exponent.

## Standing

Proved, tier 0: author-recorded, and conditional on two preprint
statements. No independent review is filed, and no Lean declaration
covers the claim.

- **Derived again for this card.** The proof above, from the two
  statements as given. The argument was first written by an
  adversarial reading of L13524's converses, on 2026-12-01, with the
  same two inputs; the card's proof follows it.
- **(I): read once, independently.** On 2026-12-01 a reading by the
  model Claude Fable 5.2, which had not seen this argument, compared
  the form (I) with the print and read the proof. Its findings: the
  theorem as printed gives (I) exactly, for the ordinary map, with the
  bounds simultaneous in j and a power saving that is not explicit;
  Theorem 1.9 of the same paper gives only density one, so the
  citation must be to Theorem 3.7; and it found no gap and no wrong
  step in the proof of Theorem 3.7, which it followed back to
  Hoeffding's inequality and to the bijection of parity words. Its
  repairs are minor: ranges of parameters, and one bound stated
  without proof, which it proved. The library holds no card for the
  paper.
- **(A): read once, independently.** The same day another reading by
  the same model compared (A) with the print: the statement is (A)
  word for word. It found no defect in the paper's own argument. That
  argument is not self-contained: it rests on results of
  [[../library/tao_2019_almost_all_orbits/_index|Tao's paper]] and on a
  measure of the irrationality of `log2 3` due to Rhin, which the
  reading did not open. The record is on the
  [[../library/allikvere_2026_almost_bounded_natural_density/_index|library card]].
- **Neither reading is a filed review.** The proofs behind (I) and (A)
  are not verified here.
- **The other direction** is clause (b) of
  [[theory/g2_divergence/L13524_finite_horizon_criterion/_index|L13524]],
  conditional on Theorem 1.3 of Lau's preprint, whose formal statement
  a local Lean build checked.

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
  constants, and the saving of (I) is not explicit. The reading of (A)
  finds that it says nothing until `log B` is astronomically large.
- **Not the strict count.** For `N_kappa`, with strict inequality, the
  converse of clause (a) of L13524 is open:
  [[theory/g2_divergence/L13526_strict_finite_horizon_converse/_index|L13526]].
- **Three preprints.** The equivalence rests on Lau's, Inselmann's and
  Allikvere's statements. None is published in a journal.

**How to verify.** Read the proof above with the two statements. Then
rerun the evidence from the repository root:

    uv run --no-sync python \
      wiki/theory/g2_divergence/L13525_finite_horizon_converse/evidence/main.py

## Roadmap

To raise the standing: an independent check of (I) and (A), by a formal
proof or by a review under the corpus's rules; for (A) this includes
the results of Tao's paper that it uses. A library card for Inselmann's
paper is wanted.
