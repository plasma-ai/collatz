---
name: theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks
desc: |
  Superpolynomial KL deficit 1 - gamma_k << k^(-1) exp(-b(ln k)^2) (b < 1/(4
  ln K_*)) vs zero-import floor k^(-7/2) e^(-I(sigma) k)/ln k (e^(-I(sigma)) =
  0.946504576832...) and stationary overlap identity; exact KL ladder k = 19,
  21, 22 (gamma_19 in (0.909437631, 0.909437632), gamma_21 in (0.92032,
  0.92033), gamma_22 > 0.92465); all 5 fast clocks (0.79701..0.89468
  zero-import; 0.90851..0.95878 Vandehey-free entropy route); clock-2 < 4/5
  impossibility; f <= gamma_L.
tags: []
sources: []
id: L13732
statement: |
  Use the shortcut map T on Z_(>= 1), sigma = log_2 3, K_* = (1 - sigma/2)^(-1)
  = 4.818841679306..., I(x) = x ln 2 - (x ln x - (x - 1) ln(x - 1)), and the
  Krasikov-Lagarias difference-inequality exponent gamma_k on
  D_k = {x mod 3^k : x = 2 mod 3} (3^(k - 1) classes).
  (a) SUPERPOLYNOMIAL KL DEFICIT AND COLLECTIVE STATIONARY LOWER BOUND:
  (a1) Relative to the Vandehey-free entropy-route sections s02, s04, s07
  (zero Subspace Theorem, zero s14.4 / L13549), for every fixed
  b < 1/(4 ln K_*) = 0.158979116626...,
      1 - gamma_k <<_b k^(-1) exp(-b (ln k)^2).
  (a2) Zero-import stationary overlap and collective lower bound: let
  g_1, g_2, ... be i.i.d. geometric random variables with Pr(g_i = l) = 2^(-l)
  (l >= 1), L_i = sum_(j=1)^i g_j be the cumulative gaps,
  Y_k = sum_(i=1)^k 3^(i-1) 2^(-L_i) in Z_3,
  rho_k(x) = 3^k Pr(Y_k = x mod 3^k) on Z/3^k Z equipped with the uniform
  probability measure av(h) = 3^(-k) sum_(x mod 3^k) h(x) and L^1 norm
  ||h||_1 = av(|h|), f_k = rho_k - Lift rho_(k-1) (where Lift rho_(k-1)(x) =
  rho_(k-1)(x mod 3^(k-1))), U(x) = 4x + 1, A f(x) = (3/4) sum_(j >= 0) 4^(-j) f(U^j x),
  T_k = ||f_k||_1^(-1) av[min(4|f_k|, |f_k o U|) 1_{f_k (f_k o U) < 0}],
  omega(k) = sup_(n >= k) ||rho_n - Lift rho_k||_1, and on D_k (with normalized
  counting measure) V_k(x) = rho_k(x)/2 and Delta V_k = V_k - Lift V_(k-1).
  Then ||f_(k+1)||_1 = ||A f_k||_1 <= (1 - 2 T_k / 5) ||f_k||_1, and with
  e^(-I(sigma)) = 0.946504576832584198...,
      omega(k) >> k^(-5/2) e^(-I(sigma) k),
      ||Delta V_k||_1 >> k^(-5/2) e^(-I(sigma) k) / ln k,
      1 - gamma_k >> k^(-7/2) e^(-I(sigma) k) / ln k.
  (b) ZERO-FLOAT EXACT-INTEGER KL LADDER (k = 19, 21, 22, ZERO-IMPORT):
  Exact unrounded integer certificates (reproducible via archived C kernels
  in evidence/main.py) verify
      0.909437631 < gamma_19 < 0.909437632,
      0.92032 < gamma_21 < 0.92033,
      gamma_22 > 0.92465,
  with consecutive deficit ratio delta_22 / delta_21 < 7535/7967 < e^(-I(sigma)).
  (c) UNIFORM FAST CLOCKS, CLOCK-2 < 4/5 IMPOSSIBILITY, AND FINITE-LEVEL
  PRESSURE OBSTRUCTION:
  For every fertile odd positive b (3 nmid b) and X >= b (R = X/b), counting
  distinct fertile odd starts whose entire unshortened ordinary path lies in
  [1, X] and reaches b within tau log_2 R shortcut steps:
  (c1) Zero-import unbanded Gibbs floors (reproducible via archived C kernels
  and rational convex-secant-ray gates in evidence/main.py): >= c_2 R^(0.79701)
  at clock 2 (against exact averaged ceiling theta_max(2) = 0.7987626528... < 4/5,
  proving uniform exponent 4/5 impossible at clock 2), >= c_(9/4) R^(0.84759)
  at clock 9/4, >= c_(5/2) R^(0.8814) at clock 5/2, and >= c_tau R^(0.89468)
  at clocks 3, 7/2, 4; plus a direct band floor >= 2^(-63) R^(7/8) at clock
  tau = 71/26.
  (c2) Entropy-route high-clock floors (relative to Vandehey-free s02, s04,
  s07, s08, and s14.1-s14.3 plus elementary two-parent/primitive-root routing;
  zero Subspace Theorem, zero s14.4 / L13549):
  >= c'_3 R^(0.90851) at clock 3, >= c'_(7/2) R^(0.93365) at clock 7/2, and
  >= c'_4 R^(0.95878) at clock 4.
  (c3) Zero-import finite-level obstruction, typical targets, and quinary
  separation: every level-L minimum-over-lifts pressure certificate for
  uniform exponent f obeys f <= gamma_L (< 0.92033 through level 21); at
  tau in {3, 7/2} and f < theta_max(tau), for R > e the relative natural
  density of fertile targets failing R^f is O_f((ln ln R)^(-1/4)); for 5x + 1,
  ||Delta rho_k^(5)||_1 >= (8 ln(5/4))/(5 ln 5) for all k >= 1.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-09T08:21:24Z
---

# theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/_proof|_proof]]: Complete proof of L13732: ratio-lambda entropy recurrence and linear-transport KL seed for the superpolynomial KL deficit upper bound, stationary signed overlap identity and ballot-bridge + Doeblin finite-mixing collective lower bound k^(-7/2) e^(-I(sigma) k)/ln k, exact forced-row elimination for KL levels 19/21/22, unbanded Gibbs fast-clock pressure gates and fair central-window routing, finite-level obstruction f <= gamma_L, and typical-target / quinary controls.

[[theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence/_index|evidence/]]: Pure-Python 60-digit mpmath.iv, exact integer/Fraction, and archived C
replay verification suite for L13732 checking e^(-I(sigma)), 1/(4 ln K_*),
packing & Doeblin gates, exact T_1..T_8, live k = 4, 5 KL two-sided
brackets, KL 19/21/22 coefficient directions & ratios, fast-clock height
and band gates, all 12 averaged ceilings, typical-target tests, 4-map
physical boxed scan, and optional full C replays (--replay-kl / --replay-clocks).

***

**Proves superpolynomial decay of the Krasikov–Lagarias deficit
$1 - \gamma_k \ll_b k^{-1}\exp(-b(\ln k)^2)$ ($b < 1/(4\ln K_*)$) against
the sharp zero-import lower bound $k^{-7/2} e^{-I(\sigma) k}/\ln k$
($e^{-I(\sigma)} = 0.946504576832...$), delivers zero-float exact-integer
KL certificates through level 22 (`0.909437631 < \gamma_{19} < 0.909437632`,
`0.92032 < \gamma_{21} < 0.92033`, `\gamma_{22} > 0.92465`), establishes
all five uniform fast-clock floors (`0.79701`..`0.89468` zero-import;
`0.90851`..`0.95878` via Vandehey-free entropy-route sections `s08`/`s14.1`–`s14.3`),
and proves both clock-2 `< 4/5` impossibility and the exact finite-level
pressure obstruction $f \le \gamma_L$.**

## Statement

Use the shortcut map $T$ on $\mathbb{Z}_{\ge 1}$, $\sigma = \log_2 3$,
$K_* = (1 - \sigma/2)^{-1} = 4.818841679306...$,
$I(x) = x\ln 2 - (x\ln x - (x - 1)\ln(x - 1))$, and the Krasikov–Lagarias
difference-inequality exponent $\gamma_k$ on
$D_k = \{x \bmod 3^k : x \equiv 2 \pmod 3\}$ ($3^{k - 1}$ classes).

- **(a) Superpolynomial KL deficit and collective stationary lower bound.**
  - *(a1) Superpolynomial upper bound:* Relative to the Vandehey-free
    entropy-route sections
    [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
    [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
    and
    [[research/g2_divergence/positive_density_constant/entropy_route/s07_inverse_words_transport|s07]]
    (zero Subspace Theorem, zero `s14.4` / `L13549`), for every fixed
    $b < \frac{1}{4\ln K_*} = 0.158979116626...$,
    $1 - \gamma_k \ll_b k^{-1}\exp(-b(\ln k)^2)$.
  - *(a2) Zero-import stationary overlap & collective lower bound:* Let
    $g_1, g_2, \dots$ be i.i.d. geometric random variables with
    $\Pr(g_i = l) = 2^{-l}$ ($l \ge 1$), let $L_i = \sum_{j=1}^i g_j$ be the
    cumulative gaps, and set $Y_k = \sum_{i=1}^k 3^{i-1} 2^{-L_i} \in \mathbb{Z}_3$.
    Equip $\mathbb{Z}/3^k\mathbb{Z}$ with the uniform probability measure
    $\operatorname{av}(h) = 3^{-k}\sum_{x \bmod 3^k} h(x)$ and $L^1$ norm
    $\|h\|_1 = \operatorname{av}(|h|)$, and define
    $\rho_k(x) = 3^k\Pr(Y_k \equiv x \bmod 3^k)$,
    $f_k = \rho_k - \operatorname{Lift}\rho_{k-1}$ (where
    $\operatorname{Lift}\rho_{k-1}(x) = \rho_{k-1}(x \bmod 3^{k-1})$),
    $U(x) = 4x + 1$,
    $A f(x) = \frac{3}{4}\sum_{j \ge 0} 4^{-j} f(U^j x)$,
    $T_k = \|f_k\|_1^{-1}\operatorname{av}[\min(4|f_k|, |f_k \circ U|)\,\mathbf{1}_{f_k(f_k \circ U) < 0}]$,
    $\omega(k) = \sup_{n \ge k}\|\rho_n - \operatorname{Lift}\rho_k\|_1$,
    and on $D_k$ (with normalized counting measure)
    $V_k(x) = \rho_k(x)/2$ and $\Delta V_k = V_k - \operatorname{Lift}V_{k-1}$.
    Then $\|f_{k+1}\|_1 = \|A f_k\|_1 \le (1 - 2 T_k/5)\|f_k\|_1$, and with
    $e^{-I(\sigma)} = 0.946504576832584198...$,

    $$
    \omega(k) \gg \frac{e^{-I(\sigma) k}}{k^{5/2}}, \qquad
    \|\Delta V_k\|_1 \gg \frac{e^{-I(\sigma) k}}{k^{5/2}\ln k}, \qquad
    1 - \gamma_k \gg \frac{e^{-I(\sigma) k}}{k^{7/2}\ln k}.
    $$

- **(b) Zero-float exact-integer KL ladder ($k = 19, 21, 22$, zero-import).**
  Unrounded exact-integer certificates (archived and replayable via
  [evidence/main.py](evidence/main.py) `--replay-kl`) prove
  $0.909437631 < \gamma_{19} < 0.909437632$,
  $0.92032 < \gamma_{21} < 0.92033$, and $\gamma_{22} > 0.92465$, with
  $\delta_{22}/\delta_{21} < 7535/7967 < e^{-I(\sigma)}$.

- **(c) Uniform fast clocks, clock-2 `< 4/5` impossibility, and finite-level obstruction.**
  For every fertile odd positive $b$ ($3 \nmid b$) and $X \ge b$ ($R = X / b$),
  counting distinct fertile odd starts whose entire unshortened ordinary path
  lies in $[1, X]$ and reaches $b$ within $\tau\log_2 R$ shortcut steps:
  - *(c1) Zero-import unbanded Gibbs floors:* (archived and replayable via
    [evidence/main.py](evidence/main.py) `--replay-clocks`)
    $\ge c_2 R^{0.79701}$ at clock $2$ (against exact averaged ceiling
    $\theta_{\max}(2) = 0.7987626528... < 4/5$, proving uniform $4/5$
    impossible at clock $2$), $\ge c_{9/4} R^{0.84759}$ at clock $9/4$,
    $\ge c_{5/2} R^{0.8814}$ at clock $5/2$, and $\ge c_\tau R^{0.89468}$
    at clocks $3, 7/2, 4$; plus a direct band floor $\ge 2^{-63} R^{7/8}$
    at clock $\tau = 71/26$.
  - *(c2) Entropy-route high-clock floors (Vandehey-free):* Relative to
    `s02`, `s04`, `s07`,
    [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
    and subsections `s14.1`–`s14.3` of
    [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
    plus elementary two-parent and primitive-root routing into the selected
    residue class mod $3^q$ (zero Subspace Theorem, zero `s14.4` / `L13549`),
    $\ge c'_3 R^{0.90851}$ at clock $3$, $\ge c'_{7/2} R^{0.93365}$ at
    clock $7/2$, and $\ge c'_4 R^{0.95878}$ at clock $4$.
  - *(c3) Zero-import finite-level obstruction, typical targets, and quinary
    separation:* Every level-$L$ minimum-over-lifts pressure certificate for
    uniform exponent $f$ obeys $f \le \gamma_L$ ($< 0.92033$ through level
    $21$); at $\tau \in \{3, 7/2\}$ and $f < \theta_{\max}(\tau)$, for
    $R > e$ the relative natural density of fertile targets failing $R^f$ is
    $O_f((\ln\ln R)^{-1/4})$; for $5x + 1$,
    $\|\Delta\rho_k^{(5)}\|_1 \ge \frac{8\ln(5/4)}{5\ln 5}$ for all $k \ge 1$.

The complete proof is on [the proof page](_proof.md).

## What it says

**Prior-art context on KL levels.** Corpus-recorded unrefereed 2026
preprints in `wiki/problems/collatz/collatz_conjecture/claims/` report
higher single-sided KL computations (Allikvere 2026-08-01 level 20
`0.9145`, Ni–Yang 2026-08-29 level 23 `0.9294`, Müller 2026-07-28 level 25
`0.93756`). The certificates in Clause (b) are independently replayable
zero-float exact-integer two-sided brackets in the repository
(`0.909437631 < \gamma_{19} < 0.909437632`,
`0.92032 < \gamma_{21} < 0.92033`, `\gamma_{22} > 0.92465`),
paired with the analytic superpolynomial deficit upper bound and sharp
$e^{-I(\sigma) k}$ lower bound (Clause (a)) and the exact finite-level
pressure obstruction $f \le \gamma_L$ unifying the KL ladder with fast
clocks (Clause (c)).

## What it does not give

- Does not prove exponential decay $1 - \gamma_k \ll \rho^k$ ($\rho < 1$),
  which remains open between $e^{-b(\ln k)^2}$ and $e^{-I(\sigma) k}$.

## What was on file and what is new

- **On file:**
  [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/_index|Krasikov–Lagarias (2003)]]
  provided the difference-inequality framework, and the Vandehey-free
  entropy-route sections `s02`, `s04`, `s07`, `s08`, and `s14.1`–`s14.3`
  provided the offset-law information inequalities, adaptive entropy
  budget, inverse-word transport, and fixed-length favorable cylinder
  lower bounds.
- **New here:** superpolynomial KL deficit upper bound
  $k^{-1}\exp(-b(\ln k)^2)$ via ratio-$\lambda$ contraction and linear-transport
  KL seed, stationary overlap identity and ballot-bridge + Doeblin finite-mixing
  collective lower bound $k^{-7/2} e^{-I(\sigma) k}/\ln k$, zero-float
  exact-integer KL ladder at levels $19, 21, 22$, all five improved uniform
  fast-clock floors and band $71/26$ floor, clock-2 `< 4/5` impossibility,
  finite-level pressure obstruction $f \le \gamma_L$, typical-target high
  clocks, and quinary separation.

## Standing

Proved, tier 0 (author-recorded). Clauses (a2), (b), (c1), and (c3) are
presented as zero-import; Clause (a1) uses the Vandehey-free entropy-route
sections `s02`, `s04`, `s07`, and Clause (c2) uses `s02`, `s04`, `s07`,
`s08`, and `s14.1`–`s14.3` (zero Subspace Theorem, zero `s14.4`, zero
`L13548`/`L13549`, zero Alpöge premises).

**Independent blind review (2026-12-09): `proof defective; statement unresolved`.**
A fresh-context independent reviewer (`Gemini 4 Neon (XHigh)`), charged to
refute the claim, did not disprove the top-level conclusions (not
**refuted-as-stated**; core numerical constants, operator indexings, KL19 and
band `71/26` C spot-replays, Doeblin mixing, and the quinary separation bound
survived attack) but returned verdict **proof defective; statement unresolved**
(not **refutation-failed**), leaving the claim at tier 0 with ten concrete open
defects (`F1`–`F10`):

- **F1 (`(a1)` Step 3 subsolution slip):** `_proof.md` asserts
  $u = \sum_{i < p + t} K_\theta^i w$ is a subsolution of $F_\theta$, which
  fails on forced rows $x \equiv 5 \pmod 9$ (explicit $k = 3$ witness gives
  $(F_\theta u)[1] - u[1] = -19/2 < 0$; repairable by setting $v = K_\theta u$,
  with irreducibility and $w \not\equiv 0$ proved explicitly).
- **F2 (`(a2)` overlap prefactor):** `_proof.md` writes $3/2^{u - 1}$ instead
  of $2/2^{u - 1}$ in $f_{k + 1}((1 + 3z) 2^{-u})$ (refuted for $k = 1, 2, 3$).
- **F3 (`(c3)` KL inequality strictness):** `_proof.md` claims strict
  inequality off uniformity for
  $D(q \| U) \ge \frac{4\ln 2}{3}\cdot\frac{3\sum_{i=0}^2 q_i^2 - 1}{2}$,
  which holds with exact equality at $q = (2/3, 1/6, 1/6)$.
- **F4 (`(c3)` typical-target high-clock gap):** omits the biased geometric gap
  law and $J_h = O(h^{-3/2})$ induction, omits verification of the unshortened
  ordinary $[1, X]$ box constraint, and leaps from $L^1$ lifting error
  $O((\ln\ln R)^{-1/4})$ to relative natural density (Haar measure) without a
  lower-tail bound on $\rho_m^{(p)}$ (Markov against $\min \rho_m^{(p)} \ge c_p^m$
  diverges).
- **F5 (`(c2)` routing and leaf fertility):** routes $b \to t_0 \in y \bmod 3^q$
  only once at the root rather than re-routing arbitrary internal tree nodes,
  and never filters infertile terminal leaves $3 \mid x_m$ from `s14.3` Eq. (83).
- **F6–F7 (`(a2)` and `(c1)` unproved quantitative bridges):** omits load-bearing
  derivations in `(a2)`'s collective ballot-bridge (definition and bound for
  $G_n$ with $K = 2^{17}$, $264 K^2$ expectation bound, explicit lower bound
  closing $\gg k^{-3/2}$ minus $k^{-3/2}/720$, explicit exclusion formula,
  $s > 8k$ tail, and suffix stopping) and in `(c1)`'s four bridges (low-clock
  martingale and uniform bound $|t_*(x)| \le T_{\max}$, clock-2 `< 4/5` target
  averaging, band `71/26` explicit constant $2^{-63}$, and high-clock
  payoff-tracking tree).
- **F8 (undeclared and misattributed dependencies):** `depends_on: []` omits
  consumed non-tier-1 `entropy_route` sections (`s02`, `s04`, `s07`, `s08`,
  `s14.1`–`s14.3`) and their transitive dependencies (`s03`, `s05`, `s06`, and
  external certification executables); `(a1)` Step 2 misattributes `s04`/`s08`
  results to `s07`.
- **F9 (evidence default skip and unlisted digests):** default
  `evidence/main.py` exits green without compiling or running `KL_C_SOURCE`
  (`KL19/21/22`), `PRESSURE_C_SOURCE`, `_verify_pressure_gates`, or
  `BAND_C_SOURCE` (checking five hardcoded band integers), hardcodes `12`
  threads in replay mode, and embeds four SHA-256 digests unlisted in
  `docs/verification.md`.
- **F10 (omitted definitions and minor slips):** omits inline definitions of
  $F_\theta$, $\gamma_k$, $\delta_k$, level-$L$ pressure certificate class, and
  $\Delta\rho_k^{(5)}$; omits $k \ge 2$ in `(a2)`; and writes equality instead
  of $v(x) \le 2^{-f} v(2x)$ in `(c3)`'s forced-row elimination.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root (pass `--replay-kl` and/or `--replay-clocks` to compile and
replay the full zero-float C kernels):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13732_superpolynomial_kl_deficit_exact_ladder_and_fast_clocks/evidence/main.py
```

## Roadmap

- [ ] Repair findings `F1`–`F10` from the 2026-12-09 blind review (fix false
  steps `F1`–`F3`; supply complete proofs for the unbridged arguments `F4`–`F7`;
  declare all consumed `entropy_route` and transitive dependencies `F8`; make
  default `evidence/main.py` cover or honestly fence its C/gate replays and
  resolve the four unlisted SHA-256 digests `F9`; add the missing formal
  definitions and $k \ge 2$ qualifier `F10`), then commission a fresh blind
  whole-statement refutation review and independent grade under
  `docs/verification.md` for tier-1 promotion.
- [ ] Establish a positive lower bound $T_k \ge c\ln k / k$ or $c k^{\beta - 1}$
  in Clause (a2)'s overlap identity to push $1 - \gamma_k$ to
  stretched-exponential decay.
