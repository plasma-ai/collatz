---
name: theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz
desc: |
  Uniform complementary-pair height floor for every binary orientation
  b in {0, 1}^N: on paired all-even-gap anchor tapes with depths d_i = 20 + i
  and reversed gap pairs (a + b_j, a + 1 - b_j), the 2-adic bank sum
  Phi = -xi_b - xi_(bar b) collapses to a b-independent four-point Tschakaloff
  combination at Q = 81/64, and Vaananen-Wallisser (1989) Satz (exponent < 16)
  forces max(log_2 M, log_2 M_tilde) >= (3 n^2 + 61 n)/16 - C_* uniformly in b.
tags: []
sources:
  - K. Vaananen and R. Wallisser, Zu einem Satz von Skolem uber lineare Unabhangigkeit von Werten gewisser Thetareihen, Manuscripta Math. 65 (1989), no. 2, 199-212, doi:10.1007/BF01168299, Satz (pp. 200-201).
id: L13747
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) and the ordinary
  all-even-gap anchor-bank hop identity 2^(g + d' + 1) m' = 3^d m + (2^g - 1)
  (equivalently L577(D) written for odd banks m = (x + 1) / 2^d with shift
  exponent g + d', where d' is the next anchor depth). Fix any infinite binary
  sequence b = (b_j)_(j >= 0) in {0, 1}^(N_0) and its bitwise complement
  bar(b) = (1 - b_j)_(j >= 0). Define two all-even-gap anchor-hop tapes with
  depths d_i := 20 + i (i >= 0): at pair j >= 0, put d := 20 + 2 j and
  a := d / 2 = 10 + j; tape b uses consecutive gap lengths (a + b_j, a + 1 - b_j)
  and tape bar(b) reverses them to (a + 1 - b_j, a + b_j). Set
  K_j := 3 j^2 + 61 j, P_j := 2 j^2 + 39 j, Q := 81/64,
  T_Q(z) := sum_(j >= 0) Q^(-binom(j, 2)) z^j, and
  f(x) := sum_(j >= 0) Q^(-binom(j + 1, 2)) x^j = T_Q(x / Q).
  (a) 2-ADIC BANK IDENTITY AND b-INDEPENDENT FOUR-POINT SUM (unconditional):
  Each tape b determines a unique compatible 2-adic initial bank
  xi_b := -sum_(j >= 0) 2^(K_j) F_(b_j) / 3^(P_(j + 1)) in Z_2^x, where
  F_eps := 3^(d + 1)(2^(a + eps) - 1) + 2^(a + eps + d + 1)(2^(a + 1 - eps) - 1)
  is odd for eps in {0, 1}. Every positive odd integer initial bank M following
  the first 2 n ordinary hops of tape b (with odd terminal bank) satisfies
  v_2(M - xi_b) >= K_n + 1 = 3 n^2 + 61 n + 1. The complementary sum
  Phi := -xi_b - xi_(bar b) is independent of b and equals
  sum_(l = 1)^4 c_l T_Q(z_l) = sum_(l = 1)^4 c_l f(alpha_l) (alpha_l := Q z_l)
  with (c_1, z_1) = (3 * 2^10 / 3^20, 2^65 / 3^43),
  (c_2, z_2) = (-2 / 3^20, 2^64 / 3^43),
  (c_3, z_3) = (2^43 / 3^41, 2^68 / 3^45), and
  (c_4, z_4) = (-3 * 2^31 / 3^41, 2^67 / 3^45). The signed difference satisfies
  -2 xi_b = Phi + (2^10 / 3^20) T_(Q, b)(z_1) - (2^31 / 3^41) T_(Q, b)(z_4),
  where T_(Q, b)(z) := sum_(j >= 0) (2 b_j - 1) Q^(-binom(j, 2)) z^j.
  (b) UNIFORM COMPLEMENTARY-PAIR HEIGHT FLOOR (conditional on Vaananen-Wallisser
  1989, Satz, pp. 200-201): The parameters p = 2, l = 4, sigma = 0, eps = 1/4,
  q = 81/64 (h = 81, |s|_2 = 2^(-6), delta(2) = 1), and alpha_1, ..., alpha_4
  satisfy alpha_u / alpha_v not in q^Z for all u != v,
  gamma = 1 - 6 / (4 log_2 3) < 1/18 < Gamma(4, 0) = (9 - sqrt(65)) / 8, and
  measure exponent 1 + theta(4, 0, gamma) + 1/4 < 16. Consequently, there
  exists a single effective absolute constant C_* > 0 (independent of b, n, M,
  and M_tilde) such that whenever positive odd integer initial banks M and
  M_tilde follow the first 2 n ordinary hops of tapes b and bar(b) respectively
  (with odd terminal banks),
    max(log_2 M, log_2 M_tilde) >= (3 n^2 + 61 n) / 16 - C_*.
  In particular, Phi is irrational in Q_2, and for every b in {0, 1}^(N_0) at
  most one member of the complementary pair (b, bar(b)) admits a rational
  compatible infinite initial bank in Z_2. [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L577
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_proof|_proof]]: Complete proof of L13747: two-hop pair composition and exact 2-adic convergence to xi_b, exact cancellation of b in Phi = -xi_b - xi_(bar b) into four Tschakaloff series at Q = 81/64, verification of every Vaananen-Wallisser (1989) Satz parameter including non-commensurability and exponent < 16, and derivation of the uniform quadratic height floor.

[[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/evidence/_index|evidence/]]: Zero-assert exact Fraction and 256-bit flint.arb verification suite for L13747 checking all four Satz points and non-commensurability, window gamma < Gamma(4, 0) and measure exponent < 16, and exact back-substitution plus forward hop replay across all 126 oriented prefixes of lengths 1 <= n <= 6.

***

**Pairs every binary orientation $b \in \{0, 1\}^{\mathbb{N}_0}$ on the affine-depth all-even-gap anchor schedule $d_i = 20 + i$ with its bitwise complement $\bar{b}$ so that the orientation dependence cancels identically from $\Phi = -\xi_b - \xi_{\bar{b}}$ into a fixed four-point Tschakaloff linear combination at $Q = 81/64$; applying Väänänen–Wallisser (1989), Satz with certified measure exponent strictly below $16$ then yields the uniform quadratic height floor $\max(\log_2 M, \log_2 \widetilde{M}) \ge (3 n^2 + 61 n)/16 - C_*$ across all $b \in \{0, 1\}^{\mathbb{N}_0}$ with one absolute effective constant $C_*$.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) and the
all-even-gap anchor-bank hop identity $2^{g + d'} m' = 3^d m + (2^g - 1)$
(from [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (D)]],
where $d$ is the current anchor depth, $g \ge 1$ is the even gap length, and
$d'$ is the next anchor depth). Fix any infinite binary sequence
$b = (b_j)_{j \ge 0} \in \{0, 1\}^{\mathbb{N}_0}$ and its complement
$\bar{b} = (1 - b_j)_{j \ge 0}$. Give both tapes odd-run depths $d_i := 20 + i$
($i \ge 0$): at pair $j \ge 0$, write $d := 20 + 2 j$ and $a := d/2 = 10 + j$;
tape $b$ uses the two successive gap lengths $(a + b_j, a + 1 - b_j)$, and
tape $\bar{b}$ reverses them to $(a + 1 - b_j, a + b_j)$. Set
$K_j := 3 j^2 + 61 j$, $P_j := 2 j^2 + 39 j$, $Q := 81/64$,
$T_Q(z) := \sum_{j \ge 0} Q^{-\binom{j}{2}} z^j$, and
$f(x) := \sum_{j \ge 0} Q^{-\binom{j + 1}{2}} x^j = T_Q(x / Q)$.

- **(a) Exact $2$-adic compatible bank and $b$-independent four-point Tschakaloff sum (unconditional).**
  Each tape $b$ has a unique compatible $2$-adic initial bank
  $\xi_b := -\sum_{j \ge 0} 2^{K_j} F_{b_j} / 3^{P_{j + 1}} \in \mathbb{Z}_2^\times$,
  where
  $F_\varepsilon := 3^{d + 1}(2^{a + \varepsilon} - 1) + 2^{a + \varepsilon + d + 1}(2^{a + 1 - \varepsilon} - 1)$
  is odd for $\varepsilon \in \{0, 1\}$. Every positive odd integer initial bank
  $M$ following the first $2 n$ ordinary hops of tape $b$ (ending in an odd
  terminal bank) satisfies $v_2(M - \xi_b) \ge K_n + 1 = 3 n^2 + 61 n + 1$.
  The complementary sum $\Phi := -\xi_b - \xi_{\bar{b}}$ is independent of $b$
  and equals $\sum_{\ell = 1}^4 c_\ell T_Q(z_\ell) = \sum_{\ell = 1}^4 c_\ell f(\alpha_\ell)$
  ($\alpha_\ell := Q z_\ell$) with exact parameters in the table below, while
  the signed difference obeys
  $-2 \xi_b = \Phi + \frac{2^{10}}{3^{20}} T_{Q, b}(z_1) - \frac{2^{31}}{3^{41}} T_{Q, b}(z_4)$,
  where $T_{Q, b}(z) := \sum_{j \ge 0} (2 b_j - 1) Q^{-\binom{j}{2}} z^j$.
- **(b) Uniform complementary-pair height floor and mutual rational exclusion (conditional on Väänänen–Wallisser 1989, Satz).**
  Applying
  [[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989), Satz (pp. 200–201)]]
  at $(p, \ell, \sigma, \varepsilon) = (2, 4, 0, 1/4)$ with $q = r/s = 81/64$
  ($h = 81$, $|s|_2 = 2^{-6}$, $\delta(2) = 1$) and $\alpha_1, \dots, \alpha_4$:
  all four points are nonzero rationals with $\alpha_u / \alpha_v \notin q^{\mathbb{Z}}$
  for every $u \ne v$, the window condition
  $\gamma = 1 - 6 / (4 \log_2 3) < 1/18 < \Gamma(4, 0) = (9 - \sqrt{65})/8$
  holds strictly, and the measure exponent satisfies
  $1 + \theta(4, 0, \gamma) + 1/4 < 16$. Therefore there exists a single
  effective absolute constant $C_* > 0$ — independent of $b$, $n$, $M$, and
  $\widetilde{M}$ — such that whenever positive odd integer banks
  $M, \widetilde{M}$ follow the first $2 n$ ordinary hops of $b$ and $\bar{b}$
  respectively (with odd terminal banks),
  $\max(\log_2 M, \log_2 \widetilde{M}) \ge (3 n^2 + 61 n)/16 - C_*$.
  In particular, $\Phi \notin \mathbb{Q}$, so for every
  $b \in \{0, 1\}^{\mathbb{N}_0}$, at most one of $b$ and $\bar{b}$ admits a
  rational compatible infinite initial bank in $\mathbb{Z}_2$.

| $\ell$ | $c_\ell$ | $z_\ell$ | $\alpha_\ell = Q z_\ell$ |
|---:|---|---|---|
| 1 | $3 \cdot 2^{10} / 3^{20}$ | $2^{65} / 3^{43}$ | $2^{59} / 3^{39}$ |
| 2 | $-2 / 3^{20}$ | $2^{64} / 3^{43}$ | $2^{58} / 3^{39}$ |
| 3 | $2^{43} / 3^{41}$ | $2^{68} / 3^{45}$ | $2^{62} / 3^{41}$ |
| 4 | $-3 \cdot 2^{31} / 3^{41}$ | $2^{67} / 3^{45}$ | $2^{61} / 3^{41}$ |

The complete proof is on [the proof page](_proof.md).

## What it says

Individual binary perturbations $b \in \{0, 1\}^{\mathbb{N}_0}$ of an affine-depth
all-even-gap schedule (such as the Thue–Morse choice $b_j = s_2(j) \bmod 2$)
destroy the single-series $q$-difference structure of $\xi_b$ by introducing
the arbitrarily signed series $\Psi_b$. Pairing $b$ with its complement
$\bar{b}$ uses the exact symmetry $2^{a + b_j} + 2^{a + 1 - b_j} = 3 \cdot 2^a$
to eliminate $b_j$ at every pair simultaneously, leaving a fixed four-point
Tschakaloff sum $\Phi$ at $Q = 81/64$. Because $Q$ has $2$-adic parameter
$\gamma = 1 - 6/(4 \log_2 3) < 1/18 < \Gamma(4, 0)$, Väänänen–Wallisser's
four-point $2$-adic linear independence measure applies with a single
orientation-independent constant $\Lambda$ and exponent strictly below $16$,
yielding a uniform quadratic height floor on $\max(\log_2 M, \log_2 \widetilde{M})$
over the entire uncountable Cantor space $\{0, 1\}^{\mathbb{N}_0}$.

## What it does not give

- **No single-orientation lower bound.** The bound applies to
  $\max(\log_2 M, \log_2 \widetilde{M})$, not to a single designated tape $b$
  alone: deciding whether a specific orientation (e.g., Thue–Morse
  $b_j = s_2(j) \bmod 2$) satisfies $2 M + \Phi + \Psi_b \ne 0$ or a linear
  height floor remains open.
- **No numerical value for $C_*$.** Effectiveness of $C_*$ is inherited from
  Väänänen–Wallisser's Satz without explicitly computing $\Lambda$.
- **Conditional on an unverified external proof.** Clause `(b)` consumes
  [[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989), Satz (pp. 200–201)]],
  whose library read status is *claims checked; proof not read* (the
  hypotheses and conclusion were verified clause by clause against the page
  images of pages 200–201, while the proof on pages 201–212 has not been
  independently checked here). Clause `(a)` is unconditional.

## What was on file and what is new

- **On file:**
  [[theory/g1_tower/L3432_affine_depth_bank_irrationality/_index|L3432]] and
  [[theory/g1_tower/L602_quasi_affine_reach_package/_index|L602]] applied
  Väänänen–Wallisser (1989) to fixed constant-gap or periodic quasi-affine
  schedules.
- **New here:** the complementary-pair symmetrization across arbitrary
  aperiodic binary sequences $b \in \{0, 1\}^{\mathbb{N}_0}$, the exact
  four-point decomposition $\Phi = \sum_{\ell = 1}^4 c_\ell T_Q(z_\ell)$ and
  signed remainder $\Psi_b$, the explicit rational/ball verification of all
  four-point Satz parameters with exponent $< 16$, and the resulting
  $b$-uniform quadratic height floor and mutual rational exclusion.

## Standing

Proved, tier 0: author-recorded by Plasma AI, with Clause `(b)` conditional on
Väänänen–Wallisser (1989), Satz (pp. 200–201; library read status *claims
checked; proof not read*). No independent review record is filed, and no Lean
declaration covers this claim.

**Dependency roles.**

- [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (tier 0)]]
  supplies the ordinary all-even-gap anchor-bank hop identity (`L577(D)`),
  re-verified directly in [the proof page](_proof.md).
- [[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989), Satz (pp. 200–201; read status: claims checked, proof not read)]]
  supplies the $2$-adic linear independence measure
  $|L|_2 > \Lambda H^{-\delta(2) - \theta - \varepsilon}$ at
  $(p, \ell, \sigma, \varepsilon) = (2, 4, 0, 1/4)$ consumed in Clause `(b)`.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
    wiki/theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/evidence/main.py
```

Both default (full, $126$ oriented prefixes for $1 \le n \le 6$) and `--quick`
($30$ oriented prefixes for $1 \le n \le 4$) modes finish in under two seconds
using exact Python `int`/`Fraction` arithmetic and 256-bit `flint.arb`.

## Roadmap

- [ ] File an independent fresh-context adversarial review under
  `docs/verification.md` to promote to tier 1 (and verify the proof of
  Väänänen–Wallisser 1989 Satz to clear the external read-status debt).
- [ ] Control the signed remainder $\Psi_b$ for individual orientations $b$
  (such as Thue–Morse $b_j = s_2(j) \bmod 2$) and extend beyond affine-depth
  all-even-gap schedules toward
  [[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
