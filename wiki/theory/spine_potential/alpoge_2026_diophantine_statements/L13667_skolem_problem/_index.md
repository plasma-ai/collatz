---
name: theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem
desc: |
  L13667 (provisional statements-only import of Alpöge SkolemProblem.lean):
  decidability of the Skolem problem, computable zero-set decomposition,
  explicit height-polynomial Skolem and SML-periodicity bound skolemExplicit,
  and explicit simple positivity threshold tower(7, k! + H + 490). Treated as
  proved at tier 0 for conditional research; proofs unreleased.
tags: []
sources:
  - "Levent Alpöge, statements_only.tar.gz (SkolemProblem.lean), https://alpo.ge/statements_only.tar.gz"
id: L13667
statement: |
  PROVISIONAL STATEMENTS-ONLY IMPORT (Alpöge SkolemProblem.lean; proof
  unreleased, treated as proved for conditional research). Let tower(0, x) = x,
  tower(h+1, x) = 2^(tower(h, x)), F = N!, and P(N) = ((2 * F)^(F + 1))!.
  Define skolemExplicit(N, M) = (N + 1) * (P(N) * (T + 1)) + N + P(N) with
  R = N^2 * (M + 1)^P(N) * (2 * P(N))^N * (F * (N^N * (M + 1)^N)^N) and
  T = (N + 1) * ((F + 1) * tower(6, 2*N + F + 440)) * (1 + P(N)*(M + 1) + N*R
  + (N + 1)*(F + 1)*(2 * F^3)*(M + 2)) + R + 1, and signsExplicit(k, H) =
  tower(7, k! + H + 490). For reversed-indexed recurrences u(m + N) =
  sum_(i=0)^(N-1) c_i u(m + N - 1 - i) (recSeq / recSeqList) and
  forward-indexed simple recurrences u(m + k) = sum_(i=0)^(k-1) a_i u(m + i)
  with separable chi_a and chi_a(0) != 0 (IsSimpleRecurrence / listRecurrence),
  all seven conjuncts hold: (1) existence of a zero of recSeqList(c, u0) is
  Turing-decidable; (2) there is a computable Z(c, u0) = (fin, progs)
  enumerating the exact zero set of recSeqList(c, u0) as fin union arithmetic
  progressions in progs; (3) whenever |c_i|, |u0(i)| <= M and recSeq has a
  zero, it has a zero k <= skolemExplicit(N, M); (4) skolemExplicit is
  computable; (5) positivity for all IsSimpleList is decidable by a computable
  total Bool function; (6) for |c_i|, |u0(i)| <= M, P(N) > 0 and zeros of
  recSeq above skolemExplicit(N, M) are periodic modulo P(N); and (7) for every
  IsSimpleRecurrence(k, H, a, u), ultimate nonnegativity implies u(m) >= 0 for
  all m >= signsExplicit(k, H), and u(m) >= 0 for all m <= signsExplicit(k, H)
  implies u(m) >= 0 for all m in N.
status: proved
tier: 0
depends_on: []
created: 2026-12-08T04:17:39Z
updated: 2026-12-08T04:17:39Z
---

# theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem

[[theory/spine_potential/alpoge_2026_diophantine_statements/_index|..]]

[[theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/evidence/_index|evidence/]]: Structural and small-instance checks for L13667 (SkolemProblem.lean):
dual reversed-vs-forward coefficient indexing verification, SML periodic zero
set example, recSeqList padding/truncation check, and exact R(1, M)
polynomial-in-(M+1) instantiation.

***

## Statement and specification

This card imports `SkolemProblem.Statement` from `SkolemProblem.lean` (183
lines) in Levent Alpöge's statements-only archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`). See
[[../library/alpoge_2026_diophantine_statements/skolem_problem|the library result page]]
for the full mathematical statement, all seven conjuncts, explicit constants,
and declaration headers.

It resolves the Skolem Problem and Effective Skolem–Mahler–Lech Theorem for
all orders $N$ (with height-polynomial, tower-6-in-$N!$ bound
`skolemExplicit`) and gives the explicit threshold
`signsExplicit(k, H) = tower(7, k! + H + 490)` for Simple Positivity of all
orders $k$.

## Fidelity audit and edge-case notes

- **Audit verdict:** `MINOR QUIRK` (mathematically sound; watch out for dual
  coefficient indexing).
- **Quirks recorded verbatim from audit:**
  1. **Dual coefficient ordering in the same file:** `recSeq` / `recSeqList`
     use **reversed** coefficients ($u_{m+N} = \sum c_i u_{m+N-1-i}$ via
     `Fin.rev`), whereas `IsLinearRecurrence` / `listRecurrence` use
     **forward** coefficients ($u_{m+k} = \sum a_i u_{m+i}$). Every conjunct is
     internally consistent with its own definition, but any downstream lemma
     combining Skolem and Positivity on the same list `c` MUST reverse the list.
  2. **`progression.2 = 0` in `SkolemZeroSet`:** Lean defines `k % 0 = k`, so
     `(a, 0) ∈ (Z p).2` encodes the singleton `{a}` rather than an infinite
     progression (harmless, since `(Z p).2` is finite).
  3. **`recSeqList` length handling:** Silently truncates or zero-pads `u0` to
     `c.length`, whereas `IsSimpleList` enforces `init.length = a.length`.
- **Edge cases verified:** Order $N = 0$ and $k = 0$ are consistent; there is
  no `Nat` subtraction anywhere in `skolemExplicit` or `signsExplicit`.

## How to verify

From the repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/evidence/main.py
```

The script verifies the reversed-vs-forward coefficient equivalence under list
reversal, a periodic Skolem–Mahler–Lech zero set, and exact small-argument
polynomial terms of `skolemExplicit`; it does not prove the Skolem Problem.

## Current standing

**Provisional statements-only import (tier 0).** In `statements_only.tar.gz`
(SHA-256 `8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`),
`SkolemProblem.lean` declares `theorem statement : Statement := sorry`; the
proofs are unreleased and have not been locally rebuilt or kernel-verified.
This row is treated as proved solely for conditional Collatz research: any
downstream theorem consuming `L13667` is conditional on it.

## Roadmap

- [x] Stage-1 statement-fidelity audit completed (`MINOR QUIRK`, mathematically sound).
- [x] Library result page, theory import card, and runnable structural checks drafted.
- [ ] If proofs are released, replace the provisional statements-only standing with a kernel-verified import check.
