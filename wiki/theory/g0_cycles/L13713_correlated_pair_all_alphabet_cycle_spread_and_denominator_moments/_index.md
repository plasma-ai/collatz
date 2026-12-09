---
name: theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments
desc: |
  Unconditional all-alphabet cycle spread and exponential-sum moment bounds
  (arbitrary valuation alphabets, arbitrary runs, arbitrary gcd(n, K)):
  correlated integer-projection large-period spread S > 1779/625 = 2.8464
  (published CLPY 2026 + Corvaja-Zannier 2005 + Wu-Wang 2014) and S > 2.8419
  (with L13505(b)); zero-import arbitrary-kernel obstruction c_(h, r) >
  806516/10^6 > 25/31 for all even h >= 12 and real r >= 1; zero-import
  explicit fourth-moment radius d_2^fin >= 311/194 (H >= 2^23); asymptotic
  individual-denominator moments d_2 >= 3503/2159 and d_3 >= 237804/118745
  (Robert-Sargos 2003, Bourgain 2017, Huxley 1996 / Vandehey 2014); and
  all-period K >= 2 all-alphabet spread S > 2.68179 (zero decoupling, via
  9,797,952-digit CF cylinder through 2^16777216 and L13505(b)).
tags: []
sources: []
id: L13713
statement: |
  Set theta := log_2 3, p := theta - 1, and P(t) := u^(-1) sum_(j = 0)^(u - 1) e(t 2^(j / u)).
  For a primitive positive rational Collatz cycle of odd period K, odd reduced
  denominator q, minimum z, and odd spread S := max x_i / z (arbitrary
  valuation alphabet, arbitrary runs, arbitrary gcd(n, K)):
  (a) CORRELATED INTEGER-PROJECTION LARGE-PERIOD ALL-ALPHABET SPREAD: For
  every sufficiently large primitive odd period K (ineffective threshold):
  (a1) Zero corpus tier-0 (published Carbery-Li-Pang-Yung 2026, Corvaja-Zannier
  2005, and Wu-Wang 2014 Thm 1): S <= 1779 / 625 = 2.8464 implies
  q > K^(1 / 100000); in particular, every sufficiently large positive integer
  cycle satisfies S > 2.8464.
  (a2) Segregated L13505(b) companion (CLPY 2026 + Corvaja-Zannier 2005 +
  L13505(b)): S <= 28419 / 10000 = 2.8419 implies q > K^(1 / 100000); in
  particular, every sufficiently large positive integer cycle satisfies
  S > 2.8419.
  (b) ZERO-IMPORT ARBITRARY-KERNEL OBSTRUCTION AT h >= 12 (100% zero-import):
  For S_0 = 2.83, every even h >= 12, every real Subspace order r >= 1, and
  every (arbitrarily correlated across all m free positions) kernel W on
  uncompressed digit vectors whose mass lower bound holds for every row law,
  the short-interval transfer coefficient satisfies
    c_(h, r) > 806516 / 10^6 > 25 / 31.
  (c) EXPLICIT AND ASYMPTOTIC INDIVIDUAL-DENOMINATOR MOMENTS:
  (c1) Explicit fourth-moment radius (100% zero-import): for H = log_2 u >= 2^23,
    3 * integral_(-u^(311/194))^(u^(311/194)) |P(t)|^4 dt <= 2^1000 (1 + H)^15,
  with 311/194 = 109/68 + 1/6596, propagating to d_3^fin >= 19735/10088,
  d_4^fin >= 248231/110968, d_5^fin >= 3010855/1220648, and
  d_6^fin >= 25958577/9765184.
  (c2) Asymptotic individual-denominator moments (zero corpus tier-0, via
  published Robert-Sargos 2003, Bourgain 2017, Huxley 1996 / Vandehey 2014):
    d_2 >= 3503 / 2159 = 274/169 + 441/364871,
    d_3 >= 237804 / 118745 = 18606/9295 + 18522/20067905.
  (d) ALL-PERIOD K >= 2 ALL-ALPHABET SPREAD S > 2.68179 (zero decoupling):
  (d1) Zero-import CF cylinder: all 9,797,952 partial quotients of log_2 3 up
  to denominator bit length 16,777,276 have maximum partial quotient
  11,043,979, forcing z < 2^23 u^2 for all 2 <= u <= 2^16777216.
  (d2) Relative to L13505(b) and L13714(c1) (zero decoupling, zero external
  literature): every primitive positive rational Collatz cycle at EVERY odd
  period K >= 2 with S <= 268179 / 100000 = 2.68179 satisfies q > K^(1 / 65536);
  in particular, every nontrivial positive integer cycle at all K >= 2 satisfies
  S > 2.68179 (and S > 2.68170 already at the H_0 = 2^23 window with seed
  109/68).
  (d3) Conditional S = 2.70 benchmark (relative to L13505(b) and L13714(c1);
  scalar barrier zero-import): at S_0 = 2.70, an explicit twelfth-moment seed
  d_6^fin >= 29381/10000 = 2.9381 (at H_0 = 2^24, allowance 2^1000 (1+H)^15)
  suffices for all-period S > 2.70 (and 29389/10000 at H_0 = 2^23), whereas a
  zero-import explicit 8-unit trial law rules out closing S = 2.70 from scalar
  marks alone on the 109/68 recurrence.
  [map: shortcut T and Syracuse S]
status: proved
tier: 0
depends_on:
  - L13505
  - L13714
created: 2026-12-08T14:54:12Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/_proof|_proof]]: Proof of L13713: elementary block Holder inequality for signed
autocorrelations, arbitrary-gcd first-count lower bound y_0, scalar
restriction from Carbery-Li-Pang-Yung (2026) Thm 6.1, correlated {0, 3, 4, 7}
integer-projection spread bounds (2.8464 / 2.8419), Gaussian PSD
arbitrary-kernel obstruction (> 0.806516), explicit 311/194 fourth-moment
saddle-Weyl bound, Robert-Sargos + Huxley-Vandehey + Bourgain asymptotic
d_2/d_3 bounds, and all-period 2.68179 bootstrap.

[[theory/g0_cycles/L13713_correlated_pair_all_alphabet_cycle_spread_and_denominator_moments/evidence/_index|evidence/]]: Exact integer, Fraction, 150-dps mpmath.iv, and Arb verification suite for
L13713: Lemma 1 signed-autocorrelation block Holder test on {0, 3, 4, 7} at
h = 6, independent y_0 Wu-Wang / L13505(b) spread gates, 4-witness Gaussian
PSD obstruction > 806516/10^6, exact d_2..d_6 rational recurrences and
8-vertex Robert-Sargos box, live Fourier/polynomial supporting-plane gains,
lag separations, all-period 2.68179/2.68170/2.70 bootstraps, and 8-unit
scalar barrier; plus --all-heavy replay of B=2048 transfer and 2^24 CF cylinder.

***

**This card advances all-alphabet cycle spread (arbitrary valuation alphabets,
arbitrary runs, arbitrary `gcd(n, K)`) to `S > 2.8464` (published literature
only) and `S > 2.8419` (via `L13505(b)`), raises all-period `K >= 2`
all-alphabet spread to `S > 2.68179` without decoupling, proves a zero-import
arbitrary-kernel obstruction `> 0.806516 > 25/31` at `h >= 12`, and sharpens
both explicit (`d_2^fin >= 311/194`) and asymptotic (`d_2 >= 3503/2159`,
`d_3 >= 237804/118745`) individual-denominator moments.**

## Statement

With $\theta = \log_2 3$, $p = \theta - 1$, and
$P(t) = u^{-1}\sum_{j = 0}^{u - 1} e(t 2^{j/u})$:

- **(a) Correlated integer-projection large-period all-alphabet spread.** For
  sufficiently large primitive odd period $K$ (ineffective threshold):
  1. Zero corpus tier-0 (published CLPY 2026 + Corvaja–Zannier 2005 + Wu–Wang
     2014): $S \le 1779/625 = 2.8464 \implies q > K^{1/100000}$ (hence
     $S > 2.8464$ for large integer cycles).
  2. Segregated `L13505(b)` companion: $S \le 28419/10000 = 2.8419 \implies q > K^{1/100000}$
     (hence $S > 2.8419$ for large integer cycles).
- **(b) Zero-import arbitrary-kernel obstruction at $h \ge 12$.** For
  $S_0 = 2.83$, every even $h \ge 12$, every real Subspace order $r \ge 1$,
  and every arbitrarily correlated kernel on uncompressed digit vectors with a
  universal row-law mass guarantee, $c_{h, r} > 806516/10^6 > 25/31$ (and
  above the Wu–Wang gate `0.8045...`), ruling out closing $S = 2.83$ via
  uncompressed universal digit-vector kernels at even $h \ge 12$.
- **(c) Explicit and asymptotic individual-denominator moments.**
  1. Zero-import explicit fourth-moment radius: for $H = \log_2 u \ge 2^{23}$,
     $3\int_{-u^{311/194}}^{u^{311/194}} |P(t)|^4\, dt \le 2^{1000}(1 + H)^{15}$
     ($311/194 = 109/68 + 1/6596$), propagating to $d_3^{\mathrm{fin}} \ge 19735/10088$,
     $d_4^{\mathrm{fin}} \ge 248231/110968$, $d_5^{\mathrm{fin}} \ge 3010855/1220648$,
     and $d_6^{\mathrm{fin}} \ge 25958577/9765184$.
  2. Asymptotic individual-denominator moments (zero corpus tier-0):
     $d_2 \ge 3503/2159$ and $d_3 \ge 237804/118745$.
- **(d) All-period $K \ge 2$ all-alphabet spread $S > 2.68179$.**
  1. Zero-import CF cylinder: all `9,797,952` partial quotients of $\log_2 3$
     up to denominator bit length `16,777,276` have max partial quotient
     `11,043,979`, forcing $z < 2^{23} u^2$ for $2 \le u \le 2^{16,777,216}$.
  2. Relative to `L13505(b)` and `L13714(c1)` (zero decoupling, zero external
     literature): every primitive rational cycle at **every** $K \ge 2$ with
     $S \le 2.68179$ satisfies $q > K^{1/65536}$ (hence $S > 2.68179$ for all
     nontrivial integer cycles; `2.68170` at $H_0 = 2^{23}$ with seed `109/68`).
  3. Conditional $S = 2.70$ benchmark (relative to `L13505(b)` and `L13714(c1)`,
     with zero-import scalar barrier): $d_6^{\mathrm{fin}} \ge 29381/10000$ at
     $H_0 = 2^{24}$ (`29389/10000` at $H_0 = 2^{23}$) suffices for all-period
     $S > 2.70$, while a zero-import explicit 8-unit trial law blocks closing
     $S = 2.70$ from scalar marks alone on the `109/68` recurrence.

The complete proof is on [the proof page](_proof.md).

## Dependency roles and literature disclosure

- **Carded published peer-reviewed literature (`library/`, *claims checked*):**
  - [[../library/corvaja_zannier_2005_continued_fractions_power_sums/_index|Corvaja–Zannier (2005)]]
    (p. 741, ineffective Subspace Theorem): Clause (a).
  - [[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014) Theorem 1]]:
    Clause (a1).
- **Published peer-reviewed journal-only citations (no local `library/` card
  yet; verified directly from published journal articles):**
  - Carbery–Li–Pang–Yung (2026, *J. Geom. Anal.* 36, art. 48, Thm 6.1,
    eq. (33); well-curved $\ell^2$ decoupling restricted to $\Gamma(x) = (x, \dots, x^{k-1}, 2^x)$,
    yielding admissible radii $d_6 \ge 3, d_{10} \ge 4$): Clause (a).
  - Robert–Sargos (2003, *Acta Arith.* 106.1, 27–39, Thm 1 & Lemma 4,
    eqs. (1.9), (2.5), (2.7), (2.11), (2.12)): Clause (c2).
  - Bourgain (2017, *JAMS* 30, 205–224, Thms 4 & 6, eq. (3.19)): Clause (c2).
  - Huxley (1996, Lemma 5.5.3) / Vandehey (2014, *Q. J. Math.* 65, 1461–1502,
    Thm 1.1; published stationary-phase bound, distinct from Vandehey 2012):
    Clause (c2).
- [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505]]: used
  strictly in Clauses (a2) (`2.8419`), (d2) (`2.68179`), and the conditional
  `2.70` seed sufficiency in (d3).
- [[theory/g0_cycles/L13714_full_window_all_alphabet_spread_and_binary_sixfold_eightfold_exclusions/_index|L13714]]:
  zero-import Clause (c1) closes the finite-period spread window
  $2 \le u \le 2^{16,777,216}$ for (d2) and (d3).

## What it does not give

- **Large-period $S = 3.0$ and all-period $S = 2.70$ remain open.** Clause
  (d3) quantifies the exact remaining twelfth-moment seed (`2.9381`) needed
  for all-period $S > 2.70$.

## Standing

Proved, tier 0: author-recorded by Plasma AI. Clauses (b), (c1), (d1), and the
8-unit scalar barrier in (d3) are 100% zero-import; Clauses (a1) and (c2) use
published peer-reviewed literature only (journal-only citations disclosed above);
Clause (a2) is relative to `L13505(b)`, and Clauses (d2) and the conditional
`2.70` benchmark in (d3) are relative to `L13505(b)` and `L13714(c1)`. No
tier-granting review record is filed under the verification contract, and no
Lean declaration covers this claim.
