---
name: theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions
desc: |
  Unconditional exclusions of linear-complexity, morphic, and Toeplitz
  tapes as positive odd-denominator rational followers: full linear
  complexity p_w(n) = O(n) and exponentially growing prolongable
  morphisms (zero-import positive height slope and Schlickewei slope
  1/2), elimination of all O(L log L) morphic tapes via Devyatov (2018)
  Thm 1.1, growing-hole Toeplitz density floor >= log_9 8 = 0.946394...,
  zero-import exclusion of 0^1 1^2 0^3 1^4..., block-Toeplitz
  Cauchy-Binet exclusion through J = 100 equal slopes and J = 50
  single-exceptional slopes, and 19 pairwise distinct slopes d(1..18, 39) via
  cyclotomic Phi_b(9, 8) divisors plus Theta(L^(1 + 1/j)) families.
tags: []
sources: []
id: L13723
statement: |
  Consider positive odd-denominator rational followers a/q (gcd(a, q) = 1,
  q >= 1 odd, P = a + q, H = max(a, q)) under the shortcut Collatz map
  T(x) = x/2 (even), (3x + 1)/2 (odd), and macro followers of the
  three-step binary language {110, 101}^infty (open target L9960).
  (a) LINEAR COMPLEXITY AND EXPONENTIALLY GROWING MORPHISMS: let w be
  any infinite word with either (i) linear factor complexity
  p_w(n) <= C n, or (ii) w = psi(sigma^infty(a)) for a prolongable
  morphism sigma and coding psi (possibly erasing) whose coded prefix
  length M_j = |psi(sigma^j(a))| grows exponentially (liminf M_j^(1/j) > 1),
  coded by bounded-offset true gaps d + r_i. In the joint limit
  d, e -> infinity:
    (1) wholly zero-import: liminf log_2 H(a/q) / N > 0 (uniformly for
        fixed C and offset bound), excluding all such words as fixed
        rational followers;
    (2) using published Schlickewei (1977, Arch. Math. 29, 267-270;
        journal-only): liminf log_2(P q) / N >= 1 and
        liminf log_2 H(a/q) / N >= 1/2.
  (b) MORPHIC COMPLEXITY DICHOTOMY AND GROWING-HOLE TOEPLITZ FLOOR:
    (1) Using Clause (a) and published Devyatov (2018, Moscow Math. J.
        18, no. 2, pp. 211-303, Thm 1.1; journal-only), every morphic
        positive odd-denominator rational follower of {110, 101}^infty
        has subword complexity Theta(L^(1 + 1/j)) for some fixed integer
        j >= 1; in particular, every O(L log L) morphic tape (including
        Theta(L log log L) and Theta(L log L)) is excluded.
    (2) Using published Schlickewei (1977; journal-only), if a positive
        rational follower is Toeplitz along periods P -> infinity whose
        holes per period are covered by a fixed number of intervals of
        total length W_P, then liminf_(P -> infinity) W_P / P >= log_9 8
        = 0.946394... .
    (3) Wholly zero-import: the polynomial-growth morphic tape
        0^1 1^2 0^3 1^4 ... is excluded as a positive rational follower.
  (c) BLOCK-TOEPLITZ CAUCHY-BINET EXCLUSION THROUGH J = 100 / J = 50:
  wholly zero-import, in the Theta(L^2) morphic marker family placing
  J markers per epoch t at Q(t) + u_i t + i (u_i = sum_(h < i) d_h,
  a = sum_(i < J) d_i, Q(t) = a binom(t, 2) + J t):
    (1) all equal-slope tapes (d, ..., d) (d >= 1) are excluded as
        positive rational followers of {110, 101}^infty for 1 <= J <= 100;
    (2) all single-exceptional-slope tapes (d, ..., d, e) (d, e >= 1)
        are excluded for 1 <= J <= 50.
  (d) 19 DISTINCT SLOPES VIA CYCLOTOMIC Phi_b(9, 8) AND Theta(L^(1+1/j))
  FAMILIES: wholly zero-import,
    (1) for every integer d >= 1, the Theta(L^2) morphic tape with 19
        pairwise distinct slopes d(1, 2, ..., 18, 39) is excluded as a
        positive rational follower of {110, 101}^infty;
    (2) for every integer j >= 2, the morphic substitution
        A -> A B P C_j R, B -> B^32, P -> P, R -> R, C_0 -> C_0,
        C_i -> C_i C_(i-1) (coded P, R -> 1; B, C_i -> 0; dropping A)
        has factor complexity Theta(L^(1 + 1/j)) and is excluded.
  General unrestricted polynomial-growth morphic tapes and open card
  L9960 remain open.
  [map: shortcut T]
status: proved
tier: 0
depends_on: [L9971]
created: 2026-12-08T14:50:00Z
updated: 2026-12-08T15:11:51Z
---

# theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions

[[theory/models_computation/burst_compression/_index|..]]

[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/_proof|_proof]]: Complete proof of L13723: Rauzy short-cycle power decomposition and
countable-weight Hilbert polynomial contradiction for linear-complexity
and exponentially growing morphic words, Schlickewei product-slope
upgrade, Devyatov (2018) morphic complexity dichotomy, growing-hole
Toeplitz floor >= log_9 8, Cauchy-Binet Hankel exclusion of
0^1 1^2 0^3 1^4..., phase-rank block-Toeplitz exclusion through
J = 100 / J = 50, and cyclotomic Phi_b(9, 8) exclusion of 19 distinct
slopes plus Theta(L^(1 + 1/j)) morphic families.

[[theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/evidence/_index|evidence/]]: Exact rational and 110-dps mpmath interval verification for L13723:
block-Toeplitz Cauchy-Binet inequalities through J = 100 equal slopes
and J = 50 single-exceptional slopes, cyclotomic Phi_b(9, 8) divisor
sum for 19 distinct slopes d(1..18, 39), growing-hole Toeplitz log_9 8,
and Hankel determinant checks for 0^1 1^2 0^3 1^4... .

***

**Excludes every linear-complexity (`p_w(n) = O(n)`) and exponentially
growing prolongable morphic tape (with zero-import positive height slope
and Schlickewei slope `1/2`), eliminates all `O(L log L)` morphic tapes
from `{110, 101}^infty` (`L9960`), proves the growing-hole Toeplitz
density floor `>= log_9 8 = 0.946394...`, and pushes zero-import
quadratic-complexity morphic exclusions through `J = 100` equal slopes,
`J = 50` single-exceptional slopes, and `19` pairwise distinct slopes
`d(1, ..., 18, 39)` via cyclotomic `Phi_b(9, 8)` divisors.**

## Statement

- **(a) Linear complexity and exponentially growing morphisms.** For
  any bounded-offset gap word with `p_w(n) <= C n` or any prolongable
  morphism with exponentially growing coded prefix length
  `liminf |psi(sigma^j(a))|^(1/j) > 1`, in the joint limit
  `d, e -> infinity`: wholly zero-import, `liminf log_2 H / N > 0`;
  using Schlickewei (1977), `liminf log_2(P q) / N >= 1` and
  `liminf log_2 H / N >= 1/2`.
- **(b) Morphic complexity dichotomy and growing-hole Toeplitz floor.**
  Using Clause (a) and Devyatov (2018, Theorem 1.1), every morphic
  positive odd-denominator rational follower of `{110, 101}^infty` has
  complexity `Theta(L^(1 + 1/j))` for some fixed integer `j >= 1`
  (excluding all `O(L log L)` morphic tapes). Using Schlickewei (1977),
  any Toeplitz positive rational follower whose holes per period `P`
  are covered by a fixed number of intervals of total width `W_P`
  obeys `liminf W_P / P >= log_9 8 = 0.946394...`. Wholly zero-import,
  `0^1 1^2 0^3 1^4 ...` is excluded.
- **(c) Block-Toeplitz Cauchy–Binet through `J = 100` / `J = 50`.**
  Wholly zero-import, in the `Theta(L^2)` morphic marker family, all
  equal-slope tapes `(d, ..., d)` (`1 <= J <= 100`) and all
  single-exceptional-slope tapes `(d, ..., d, e)` (`1 <= J <= 50`) are
  excluded as positive rational followers of `{110, 101}^infty`.
- **(d) `19` distinct slopes via cyclotomic `Phi_b(9, 8)` and
  `Theta(L^(1 + 1/j))` families.** Wholly zero-import, the `19`
  pairwise distinct slopes `d(1, 2, ..., 18, 39)` (`d >= 1`) and the
  explicit `Theta(L^(1 + 1/j))` morphic families (`j >= 2`) are
  excluded as positive rational followers of `{110, 101}^infty`.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) resolves the full linear-complexity class `p_w(n) = O(n)`
and all exponentially growing prolongable morphisms by compressing
Rauzy factor graphs into a bounded dictionary of powers `v^a` and
comparing global versus local Hilbert polynomial growth at places `2`
and `infinity` (squeezing a rational ratio to `1 / log_2 3`), then
upgrading to optimal slope `1/2` via Schlickewei (1977).

Clause (b) combines Clause (a) with Devyatov's classification of
morphic complexity to eliminate every `O(L log L)` morphic tape, pins
down the `log_9 8` hole-density floor for bounded-interval Toeplitz
tapes, and gives a clean zero-import Cauchy–Binet Hankel exclusion of
the polynomial-growth tape `0^1 1^2 0^3 1^4 ...`.

Clauses (c) and (d) push zero-import Hankel methods past the single-slot
`J = 18` wall on quadratic-complexity `Theta(L^2)` morphic tapes in two
orthogonal ways: phase-rank block-Toeplitz matrices (reaching `J = 100`
equal slopes and `J = 50` single-exceptional slopes) and cyclotomic
`Phi_b(9, 8)` divisors outside the `{2, 3}`-adic places (excluding `19`
distinct slopes `d(1, ..., 18, 39)`).

## What it does not give

- **No exclusion of arbitrary polynomial-growth morphic tapes.** For
  general unrestricted `Theta(L^2)` tapes with `J >= 19` arbitrary
  distinct slopes, the Hankel method remains open.
- **No exclusion of `o(P)` scattered-hole Toeplitz tapes.** Clause
  (b)(2) requires the holes per period to be covered by a bounded
  number of intervals.

## What was on file and what is new

[[theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion/_index|L9971]]
excluded repeated and complementary macro blocks (including Thue–Morse).
This card extends unconditional exclusions to all linear-complexity
words, all `O(L log L)` morphic words, bounded-interval Toeplitz words
below hole density `log_9 8`, `0^1 1^2 0^3 1^4 ...`, `Theta(L^2)`
morphic tapes through `J = 100` / `J = 50` / `19` distinct slopes, and
explicit `Theta(L^(1 + 1/j))` families.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No independent review is
filed under the verification contract, and no Lean declaration covers
the claim.

**Area frame.**
[[theory/models_computation/burst_compression/_index|The burst_compression chapter frames structural tape exclusions for three-step macro languages]].

**Dependency roles.**

- [[theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion/_index|L9971]]
  supplies the base macro-language and positive-source recurrence setup.
- **Explicit journal-only disclosures:**
  - **Devyatov (2018, *Moscow Math. J.* 18, no. 2, pp. 211–303, Theorem
    1.1)** (*On subword complexity of morphic sequences*) is cited
    directly from the peer-reviewed journal publication in Clause (b)(1)
    (no local `library/` card yet).
  - **Schlickewei (1977, *Arch. Math.* 29, 267–270)** (*The $p$-adic
    Thue–Siegel–Roth–Schmidt theorem*) is cited directly from the
    peer-reviewed journal publication in Clauses (a)(2) and (b)(2) (no
    local `library/` card yet; subsumed by claims-checked
    [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse-Schlickewei (2002)]]).
- Clauses (a)(1), (b)(3), (c), and (d) are wholly zero-import elementary.

**Comparison-only references.**
[[theory/models_computation/burst_compression/L9960_three_step_binary_macro_exclusion/_index|L9960]]
is cited as the open target language only.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/burst_compression/L13723_morphic_toeplitz_and_linear_complexity_macro_exclusions/evidence/main.py
```

Both default and `--quick` runs complete in under two seconds.

## Roadmap

- [ ] Independent fresh-context adversarial verification (tier 1)
- [ ] Extend cyclotomic `Phi_b(9, 8)` or block-Toeplitz methods to
      unrestricted `J >= 19` distinct-slope `Theta(L^2)` morphic tapes
