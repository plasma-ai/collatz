---
name: theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions
desc: |
  100% zero-import unconditional finite-window cycle exclusions and exact strip
  entropies: exact all-alphabet strip ceiling S_crit^all = 3.836306920030330...
  and 28-digit binary crossing 6.3873322829228203795060653220...; certified
  9,797,952-digit CF cylinder of log_2 3 through 2^16777216 with sharpened
  uniform constant C = 21 (z < 2^21 u^2) and terminal super-exponential spread
  S > 2^248764; full doubled-window all-alphabet S > 3.83525 (57,079 cases,
  zero survivors) and ceiling-breaking final dyadic interval S > 3.836307;
  all-alphabet z > 2^72 at S_* = 268435456/63701235; binary eightfold X > 8 z
  through 2^83; and binary upper-range S > 6.38722 (log_2 K >= 7,873,878) and
  S > 6.38727 (log_2 K >= 14,746,735) through 2^16777216.
tags: []
sources: []
id: L13714
statement: |
  Set theta := log_2 3, p := theta - 1, a / u := n / K in lowest terms,
  z := min x_i, X := max x_i, and S := X / z. All clauses below are 100%
  zero-import unconditional.
  (a) EXACT ALL-ALPHABET AND BINARY STRIP LYAPUNOV EXPONENTS:
  (a1) Putting W := log_2 S = 1 + h, for every L >= 1 and 0 <= h <= 1 the exact
  L-step averaged all-alphabet strip entropy is c_L = h - (1 - 1/L)(1 - p)(h - p)_+;
  hence on p <= h <= 1, Lambda_all(S) = p (1 + h - p) identically, with exact
  strip ceiling S_crit^all = 2^(p + theta / (2 p)) = 3.836306920030330... .
  (a2) On binary ({1, 2}) words, the unique crossing Lambda_bin(S) = theta / 2
  lies strictly inside (m / 10^28, (m + 1) / 10^28) with
  m = 63873322829228203795060653220 (6.3873322829228203795060653220...).
  (a3) For each fixed strip phase and entrance level, backward mod-3^k endpoint
  projection has multiplicity O_W(k) (injective for W < 2) and cannot lower Lambda.
  (b) DOUBLED 2^16777216 CF CYLINDER (C = 21) AND TERMINAL SPREAD S > 2^248764:
  (b1) All 9,797,952 partial quotients of theta up to denominator bit length
  16,777,276 have maximum even-index partial quotient 4,321,286 (overall max
  11,043,979), forcing z < 2^21 u^2 across the entire window 2 <= u <= 2^16777216.
  (b2) Setting N := 2^16777216, every primitive positive rational cycle
  (arbitrary valuation alphabet, arbitrary gcd(n, K)) with
  N - 2^262144 <= u <= N and q <= K^(1 / 65536) satisfies S > 2^248764.
  (c) FULL-WINDOW ALL-ALPHABET SPREAD S > 3.83525 AND CEILING-BREAKING FINAL
  INTERVAL S > 3.836307:
  (c1) Every primitive positive rational cycle (arbitrary valuation alphabet,
  arbitrary runs, arbitrary gcd(n, K)) with 2 <= u <= 2^16777216 and
  S <= 3.83525 satisfies q > K^(1 / 65536); in particular, every nontrivial
  positive integer cycle with 2 <= K <= 2^16777216 satisfies S > 3.83525
  (zero survivors across all 57,079 cases).
  (c2) Under q <= K^(1 / 65536), all alphabets satisfy S > 4 (2 <= u <= 2^100),
  S > 3.90 (2 <= u <= 2^240), S > 3.85 (2 <= u <= 2^350), and
  S > 491 / 128 = 3.8359375 (2 <= u <= 2^1000).
  (c3) Every nontrivial positive integer cycle (arbitrary alphabet) with
  2^16777215 <= K <= 2^16777216 satisfies S > 3.836307 (strictly exceeding
  S_crit^all = 3.836306920030330...).
  (d) ALL-ALPHABET z > 2^72, BINARY EIGHTFOLD THROUGH 2^83, AND UPPER-RANGE
  BINARY SPREAD THROUGH 2^16777216:
  (d1) Every nontrivial positive integer cycle (arbitrary alphabet) with
  S <= S_* := 268435456 / 63701235 (4.213975...) satisfies z > 2^72; hence
  every primitive positive rational cycle with 2 <= u < 137,528,045,312 and
  q <= K^(1 / 65536) satisfies S > S_*.
  (d2) Every nontrivial positive integer binary ({1, 2}) cycle with S <= 8
  satisfies z > 2^68 and K > 2^83 (i.e., X > 8 z for all 2 <= K <= 2^83).
  (d3) Every nontrivial positive integer binary cycle satisfies S > 6.38722
  (hence X > 6 z) on 7,873,878 <= log_2 K <= 16,777,216 and S > 6.38727 on
  14,746,735 <= log_2 K <= 16,777,216.
  [map: shortcut T and Syracuse S]
status: proved
tier: 0
depends_on: []
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_proof|_proof]]: Proof of L13714: exact strip Lyapunov exponents and residue-multiplicity
barrier, 9,797,952-digit CF cylinder (C = 21) and terminal spread S > 2^248764,
integral rank-average 0.71 K^2 height bound, deterministic backward
signed-difference sieve for full-window S > 3.83525 and ceiling-breaking
final interval S > 3.836307, all-alphabet z > 2^72 CRT join, binary
eightfold through 2^83, and upper-range binary spread through 2^16777216.

[[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/evidence/_index|evidence/]]: Exact integer, Fraction, 150-dps mpmath.iv, and Arb verification suite for
L13714: exact strip entropy Lambda_all(S) and ceiling 3.836306920030330...,
28-digit binary crossing check, C = 21 and terminal 2^248764 inequalities,
rank-average 0.71 K^2 check, two-trajectory backward signed-difference sieve
test with nonzero nonwrap digits, live 2,832,622-candidate final-interval
S > 3.836307 certification, exact Farey bracket for u < 137,528,045,312,
upper-range binary spread inequalities, and small-z direct sweep.

***

**This 100% zero-import card certifies all `9,797,952` partial quotients of
`log_2 3` through `2^16777216` (`C = 21`), eliminates all nontrivial integer
cycles of arbitrary valuation alphabet with `S <= 3.83525` across
`2 <= K <= 2^16777216` (`57,079` cases, zero survivors), breaks past the exact
strip ceiling `3.836306920030330...` on the entire final dyadic interval
(`S > 3.836307`), proves all-alphabet `z > 2^72` at `S_* = 268435456/63701235`,
and certifies binary eightfold (`X > 8 z` for `2 <= K <= 2^83`) and binary
upper-range spread (`S > 6.38722` on `7,873,878 <= log_2 K <= 16,777,216`,
`S > 6.38727` on `14,746,735 <= log_2 K <= 16,777,216`).**

## Statement

With $\theta = \log_2 3$, $p = \theta - 1$, $a/u = n/K$ in lowest terms,
$z = \min x_i$, $X = \max x_i$, and $S = X / z$ (100% zero-import):

- **(a) Exact strip Lyapunov exponents.** On $p \le h \le 1$ ($W = \log_2 S = 1 + h$),
  $\Lambda_{\mathrm{all}}(S) = p(1 + h - p)$ identically, with exact strip
  ceiling $S_{\mathrm{crit}}^{\mathrm{all}} = 2^{p + \theta/(2 p)} = 3.836306920030330\dots$.
  On binary words ($\{1, 2\}$), $\Lambda_{\mathrm{bin}}(S) = \theta/2$ crosses
  at `6.3873322829228203795060653220...`. For each fixed strip phase and
  entrance level, backward mod-$3^k$ endpoint compression has multiplicity
  $O_W(k)$ (injective for $W < 2$) and cannot lower $\Lambda$.
- **(b) Doubled $2^{16,777,216}$ CF cylinder ($C = 21$) & terminal spread
  $S > 2^{248764}$.** All `9,797,952` partial quotients of $\theta$ up to
  denominator bit length `16,777,276` have max even-index digit `4,321,286`,
  yielding $z < 2^{21} u^2$ for all $2 \le u \le 2^{16,777,216}$. On
  $2^{16,777,216} - 2^{262144} \le u \le 2^{16,777,216}$ with $q \le K^{1/65536}$,
  all alphabets satisfy $S > 2^{248764}$.
- **(c) Full-window all-alphabet $S > 3.83525$ & ceiling-breaking final
  interval $S > 3.836307$.** Under $q \le K^{1/65536}$, all alphabets satisfy
  $S > 3.83525$ across $2 \le u \le 2^{16,777,216}$ (`57,079` cases, zero
  survivors), with progressive lower windows $S > 4$ ($2 \le u \le 2^{100}$),
  $S > 3.90$ ($2 \le u \le 2^{240}$), $S > 3.85$ ($2 \le u \le 2^{350}$), and
  $S > 491/128$ ($2 \le u \le 2^{1000}$). On the entire final dyadic interval
  $2^{16,777,215} \le K \le 2^{16,777,216}$, every nontrivial integer cycle
  obeys $S > 3.836307 > S_{\mathrm{crit}}^{\mathrm{all}}$.
- **(d) All-alphabet $z > 2^{72}$, binary eightfold through $2^{83}$, &
  upper-range binary spread.** Nontrivial all-alphabet integer cycles with
  $S \le S_* = 268435456/63701235$ satisfy $z > 2^{72}$ (exceeding the general
  verification limit $2^{71}$ of
  [[../library/barina_2025_improved_verification_limit/_index|Barina (2025)]]
  cited for literature cross-check only, not as a dependency), forcing
  $S > S_*$ for $2 \le u < 137,528,045,312$ ($q \le K^{1/65536}$). Nontrivial
  binary integer cycles with $S \le 8$ satisfy $z > 2^{68}$ and $K > 2^{83}$
  (hence $X > 8 z$ for $2 \le K \le 2^{83}$), and nontrivial binary integer
  cycles satisfy $S > 6.38722$ (hence $X > 6 z$) on
  $7,873,878 \le \log_2 K \le 16,777,216$ and $S > 6.38727$ on
  $14,746,735 \le \log_2 K \le 16,777,216$.

The complete proof is on [the proof page](_proof.md).

## What it does not give

- **Intermediate binary sixfold range $2^{83} < K < 2^{7,873,878}$ is not
  covered in this card.** Clause (d2) proves $X > 8 z$ (hence $X > 6 z$) on
  $2 \le K \le 2^{83}$, and Clause (d3) proves $S > 6.38722$ (hence $X > 6 z$)
  on $2^{7,873,878} \le K \le 2^{16,777,216}$; bridging the intermediate
  sixfold interval requires separate residue-spacing/shell certificates not
  included here.
- **Full-window all-alphabet $S > 3.85$ and full-window binary sevenfold or
  eightfold remain open.** Clause (a) proves why unconstrained averaged strip
  counting caps at `3.836306920030330...` (all alphabets) and
  `6.38733228...` (binary).

## Standing

Proved, tier 0: author-recorded by Plasma AI. 100% zero-import and
self-contained. No tier-granting review record is filed under the verification
contract, and no Lean declaration covers this claim.
