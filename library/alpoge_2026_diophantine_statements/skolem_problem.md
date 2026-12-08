---
name: alpoge_2026_diophantine_statements/skolem_problem
title: "skolem_problem: decidability of the Skolem problem, effective Skolem-Mahler-Lech periodicity, and explicit simple positivity, a provisional premise"
desc: |
  A provisional statements-only premise from Alpöge's statements_only.tar.gz
  (SkolemProblem.lean, 183 lines, theorem statement : Statement := sorry;
  proofs unreleased). States 7 results resolving the Skolem Problem and
  effective Skolem-Mahler-Lech theorem for all orders N (with explicit
  height-polynomial, tower-6-in-N! bound skolemExplicit) and the Simple
  Positivity Problem for all orders k (with explicit threshold
  signsExplicit(k, H) = tower(7, k! + H + 490)).
tags: []
sources: []
created: 2026-12-08T04:18:14Z
updated: 2026-12-08T04:18:14Z
---

# skolem_problem: decidability of the Skolem problem, effective Skolem-Mahler-Lech periodicity, and explicit simple positivity, a provisional premise

[[alpoge_2026_diophantine_statements/_index|Source digest]]

***

**Source.** `SkolemProblem.lean` (183 lines) in Levent Alpöge's archive
`https://alpo.ge/statements_only.tar.gz` (SHA-256
`8320c39d8c43ba74d4ba5d3b2e3bb87a6340764d1c2e5d923d3f99f848636796`), carded on
the [[alpoge_2026_diophantine_statements/_index|source card]].

**Read status.** Claims checked: all helper definitions, explicit constants
(`skolemExplicit`, `signsExplicit`), and all 7 conjuncts were read against
Mathlib 4 (`ComputablePred`, `Computable₂`, `Polynomial.Separable`); no proof
was read (`theorem statement : Statement := sorry` in the archive) and nothing
was built locally.

## Statement

### Two recurrence conventions in this file

- **Group I (Skolem conjuncts 1, 2, 3, 4, 6 — reversed coefficient indexing):**
  For $N \in \mathbb{N}$ and $c, u_0 : \operatorname{Fin} N \to \mathbb{Z}$,
  `recSeq N c u0 k` is $0$ if $N = 0$, and otherwise the unique sequence with
  $u(i) = u_0(i)$ for $i < N$ satisfying
  $$u(m + N) = \sum_{i = 0}^{N - 1} c_i\, u(m + N - 1 - i) = c_0 u(m + N - 1) + c_1 u(m + N - 2) + \dots + c_{N-1} u(m).$$
  For lists $c, u_0 : \mathrm{List}\;\mathbb{Z}$, `recSeqList c u0 k` applies
  `recSeq` with $N = |c|$ and $u_0$ truncated or zero-padded to length $|c|$
  (allowing zero and repeated characteristic roots).
- **Group II (Positivity conjuncts 5, 7 — forward coefficient indexing):**
  Identical to [[alpoge_2026_diophantine_statements/skolem_positivity|skolem_positivity]]:
  `IsLinearRecurrence a u` means $u(m + k) = \sum_{i=0}^{k-1} a_i u(m + i)$ with
  $\chi_a(X) = X^k - \sum_{i=0}^{k-1} a_i X^i$. `IsSimpleRecurrence k H a u`
  requires `IsLinearRecurrence a u`, $\chi_a$ separable, $\chi_a(0) \ne 0$,
  $|a_i| \le H$, and $|u(i)| \le H$ ($i < k$).

### Explicit constants

Let $\operatorname{tower}(0, x) = x$, $\operatorname{tower}(h + 1, x) = 2^{\operatorname{tower}(h, x)}$,
$F = N!$, and $P(N) = \mathrm{skolemPeriod}(N) = ((2 F)^{F + 1})!$. Define
$$R := N^2 (M + 1)^{P(N)} (2 P(N))^N \cdot \big(F (N^N (M + 1)^N)^N\big),$$
$$T := (N + 1)\big((F + 1)\,2^{2^{\operatorname{tower}(4,\, 2N + F + 440)}}\big)\big(1 + P(N)(M + 1) + N R + (N + 1)(F + 1)(2 F^3)(M + 2)\big) + R + 1,$$
$$B_{\mathrm{Sk}}(N, M) := \mathrm{skolemExplicit}(N, M) := (N + 1)\big(P(N)(T + 1)\big) + N + P(N),$$
$$N_{\mathrm{sgn}}(k, H) := \mathrm{signsExplicit}(k, H) := \operatorname{tower}(7, k! + H + 490).$$
Note that $B_{\mathrm{Sk}}(N, M)$ is polynomial in $M + 1$ (degree $P(N) + N^2$)
and tower-6 in $N!$.

### Seven conjuncts of `Statement`

1. **`SkolemDecidable`:** The predicate
   $\exists k \in \mathbb{N},\; \mathrm{recSeqList}(c, u_0, k) = 0$ on
   $\mathrm{List}\;\mathbb{Z} \times \mathrm{List}\;\mathbb{Z}$ is
   Turing-computable (`ComputablePred`).
2. **`SkolemZeroSet`:** There exists a computable function
   $Z : \mathrm{List}\;\mathbb{Z} \times \mathrm{List}\;\mathbb{Z} \to \mathrm{List}\;\mathbb{N} \times \mathrm{List}(\mathbb{N} \times \mathbb{N})$
   such that for every $p = (c, u_0)$ and every $k \in \mathbb{N}$,
   $$\mathrm{recSeqList}(c, u_0, k) = 0 \iff k \in Z(p)_1 \;\lor\; \exists (a, d) \in Z(p)_2,\; a \le k \wedge k \bmod d = a \bmod d.$$
3. **`skolemBound_explicit`:** For all $N, M \in \mathbb{N}$ and
   $c, u_0 : \operatorname{Fin} N \to \mathbb{Z}$ with $|c_i|, |u_0(i)| \le M$,
   if $\mathrm{recSeq}(N, c, u_0, k) = 0$ for some $k \in \mathbb{N}$, then
   there exists $k \le B_{\mathrm{Sk}}(N, M)$ with $\mathrm{recSeq}(N, c, u_0, k) = 0$.
4. **`computable_skolemExplicit`:** `skolemExplicit` is a computable
   two-argument function (`Computable₂`).
5. **`positivityDecision`:** There exists a computable total
   $f : \mathrm{List}\;\mathbb{Z} \times \mathrm{List}\;\mathbb{Z} \to \mathrm{Bool}$
   deciding $\forall m \in \mathbb{N},\; \mathrm{listRecurrence}(a, \mathrm{init}, m) \ge 0$
   on all `IsSimpleList a init`.
6. **`skolemZerosPeriodic_explicit`:** For all $N, M, c, u_0$ with
   $|c_i|, |u_0(i)| \le M$, $P(N) > 0$ and for all $k, k' > B_{\mathrm{Sk}}(N, M)$
   with $k \equiv k' \pmod{P(N)}$,
   $$\mathrm{recSeq}(N, c, u_0, k) = 0 \iff \mathrm{recSeq}(N, c, u_0, k') = 0.$$
7. **`positivity_explicit`:** For all $k, H \in \mathbb{N}$ and
   `IsSimpleRecurrence k H a u`:
   - (`PositivityThresholdWith`) if $\forall^\infty m,\; u(m) \ge 0$, then
     $\forall m \ge N_{\mathrm{sgn}}(k, H),\; u(m) \ge 0$;
   - (`PositivityFiniteWith`) if $\forall m \le N_{\mathrm{sgn}}(k, H),\; u(m) \ge 0$,
     then $\forall m \in \mathbb{N},\; u(m) \ge 0$.

The declaration headers in `SkolemProblem.lean` read as follows; the prose
above states the definition bodies in mathematical form.

```lean
namespace SkolemProblem
namespace AbcStatement
def tower : ℕ → ℕ → ℕ
end AbcStatement

namespace Arithmetic.Roth.Subspace
def recStep (N : ℕ) (c : Fin N → ℤ) (s : Fin N → ℤ) : Fin N → ℤ
def recSeq (N : ℕ) (c u0 : Fin N → ℤ) (k : ℕ) : ℤ
def SkolemBound (B : ℕ → ℕ → ℕ) : Prop
def recSeqList (c u0 : List ℤ) (k : ℕ) : ℤ
def SkolemDecidable : Prop
def SkolemZeroSet : Prop
def IsLinearRecurrence {k : ℕ} (a : Fin k → ℤ) (u : ℕ → ℤ) : Prop
def recurrenceCharPoly {k : ℕ} (a : Fin k → ℤ) : Polynomial ℚ
def IsSimpleRecurrence (k H : ℕ) (a : Fin k → ℤ) (u : ℕ → ℤ) : Prop
def torsionBound (d : ℕ) : ℕ
def ZerosPeriodicFrom (f : ℕ → ℤ) (L B : ℕ) : Prop
def skolemPeriod (N : ℕ) : ℕ
def SkolemZerosPeriodic (P : ℕ → ℕ) (B : ℕ → ℕ → ℕ) : Prop
def skolemExplicit (N M : ℕ) : ℕ
def skolemBound_explicit : Prop
def computable_skolemExplicit : Prop
def skolemZerosPeriodic_explicit : Prop
def PositivityThresholdWith (N : ℕ → ℕ → ℕ) : Prop
def PositivityFiniteWith (N : ℕ → ℕ → ℕ) : Prop
def recurrenceStep (a w : List ℤ) : List ℤ
def listRecurrence (a init : List ℤ) (m : ℕ) : ℤ
def IsSimpleList (a init : List ℤ) : Prop
def positivityDecision : Prop
def signsExplicit (k H : ℕ) : ℕ
def positivity_explicit : Prop
end Arithmetic.Roth.Subspace

def Statement : Prop
theorem statement : Statement
end SkolemProblem
```

## Comparison to the classical statement

Completely resolves the Skolem Problem (1934) and the Effective
Skolem–Mahler–Lech Theorem for integer linear recurrences of all orders $N$
(including repeated and degenerate roots), previously open for all $N \ge 5$,
with an explicit polynomial-in-height bound $B_{\mathrm{Sk}}(N, M)$. Also gives
an explicit threshold $\operatorname{tower}(7, k! + H + 490)$ for the Simple
Positivity Problem of arbitrary order $k$, strengthening `positivitySimple` of
[[alpoge_2026_diophantine_statements/skolem_positivity|skolem_positivity]].

## Standing

**Provisional statements-only premise.** In `statements_only.tar.gz`,
`SkolemProblem.lean` ends in `theorem statement : Statement := sorry`; the
proofs are unreleased and nothing has been locally built or kernel-verified.
Read status: claims checked. For conditional Collatz research in this corpus,
the statement is treated as proved at tier 0, and any downstream result
consuming it is conditional on this premise.

**Fidelity audit verdict: `MINOR QUIRK` (completely sound mathematically;
important indexing-convention hazard).** Order $N = 0$ and $k = 0$ cases and
absence of `Nat` subtraction in `skolemExplicit`/`signsExplicit` were verified.
Three quirks were recorded:

1. **Dual coefficient ordering in the same file:** `recSeq` / `recSeqList` use
   **reversed** coefficients ($u_{m+N} = \sum c_i u_{m+N-1-i}$ via `Fin.rev`),
   whereas `IsLinearRecurrence` / `listRecurrence` use **forward** coefficients
   ($u_{m+k} = \sum a_i u_{m+i}$). Every conjunct is internally consistent with
   its own definition, but any downstream lemma combining Skolem and Positivity
   on the same coefficient list MUST reverse the list.
2. **`progression.2 = 0` in `SkolemZeroSet`:** Lean defines `k % 0 = k`, so
   `(a, 0) ∈ (Z p).2` encodes the singleton `{a}` rather than an infinite
   progression (harmless, since `(Z p).2` is finite).
3. **`recSeqList` length handling:** Silently truncates or zero-pads `u0` to
   `c.length`, whereas `IsSimpleList` enforces `init.length = a.length`.

## Bears on

- [[../wiki/theory/spine_potential/alpoge_2026_diophantine_statements/L13667_skolem_problem/_index|L13667]]
