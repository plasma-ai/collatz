---
name: theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel
desc: |
  Unconditional closed-form Theta(h^2) refutation of the binary-contact
  inverse-Hankel inequality (HS) via 4-run binary staircases (odd h = 2m + 1:
  det A = (-1)^(m+1) 2^(m^2 - 1), log_2 S_h = (1/4) h^2 - h + 3/4 + log_2 3 + o(1);
  even h = 2m: det A = (-1)^(m+1) 2^(m^2)), plus complete variable-depth
  wall/wallb x L13725(c) decoupling across gamma in (0, log_2 3 - 1) realized
  on an exact 20-anchor (floor log_2 x_0 = 1001) integer Collatz prefix.
tags: []
sources: []
id: L13738
statement: |
  (a) UNCONDITIONAL QUADRATIC REFUTATION OF BINARY-CONTACT INVERSE-HANKEL (HS):
  For a binary word w = eps_0 ... eps_(2h-3) in {0, 1}^(2h - 2) (h >= 1), put
  s_k = sum_(t=0)^(k-1) eps_t, Z_k = k - s_k, e_k = 2^(-Z_k), H_e = (e_(i+j))_(0<=i,j<h),
  Y_k = Z_(2h-2) - Z_k = #{k <= t <= 2h - 3 : eps_t = 0}, integer Hankel matrix
  A = (2^(Y_(i+j)))_(0<=i,j<h) = 2^(Z_(2h-2)) H_e, and whenever A is nonsingular
  S_h = 2^(-Z_(2h-2)) ||e_(h-1)^T H_e^(-1)||_1 = ||A^(-1) e_(h-1)||_1.
  (a1) For every integer m >= 3 and odd dimension h = 2 m + 1, the 4-run binary
  staircase w_m = 1^(m-3) 0 1^m 0^(m+1) 1^(m+1) yields a nonsingular integer
  Hankel matrix A with exact determinant
      det(A) = (-1)^(m + 1) 2^(m^2 - 1),
  and unique solution x = A^(-1) e_(2m) in Z^(2m + 1) given in closed form
  (with M = 2^(m+1) + 2 and G = (M^(m-2) - 1)/(M - 1)) by
      x_j = 2 M^j (0 <= j <= m - 3),   x_(m-1) = (2^m + 1)^(m-2) - 4 G,
      x_(m-2) = -x_(m-1) - 2 G,        x_m = 2,   x_(m+1+j) = 2^(m+1) x_j (0 <= j <= m - 1).
  Consequently S_(2m+1) > 3 * 2^(m^2 - m) for every m >= 3, and
      log_2 S_h = (1/4) h^2 - h + 3/4 + log_2 3 + O(h 2^(-h/2)) = Theta(h^2),
  refuting (HS) (log_2 S_h <= a h log_2 h + b h) for all real constants a, b.
  (a2) For every integer m >= 4 and even dimension h = 2 m, the 4-run even
  companion w_m^even = 1^(m-4) 0 1^m 0^(m+1) 1^m yields exact determinant
  det(A) = (-1)^(m+1) 2^(m^2), exact closed-form last column x = A^(-1) e_(2m-1)
  (with G_even = (M^(m-3) - 1)/(M - 1): x_j = 2 M^j for 0 <= j <= m - 4,
  x_(m-3) = 2 G_even - (1/2)(2^m + 1)^(m-3), x_(m-2) = (1/2)(2^m + 1)^(m-3) - 4 G_even,
  x_(m-1) = 0, x_m = 2, x_(m+1+j) = 2^(m+1) x_j for 0 <= j <= m - 2),
  S_(2m) > 3 * 2^(m^2 - 2m - 1), and
      log_2 S_h = (1/4) h^2 - h - 1 + log_2 3 + O(h 2^(-h/2)) = Theta(h^2).
  (b) VARIABLE-DEPTH wall/wallb x L13725(c) DECOUPLING AND INTEGER PREFIX:
  Use the shortcut map T on Z_(>= 1), alpha = log_2 3 = 1.5849625..., and
  shift-7 germ D_(3,7)(x) = max_(k >= 0) (3 v_2(T^k(x) + 7) - 2 k).
  (b1) Every sub-geometric pure-even-stretch anchor stream (d_r, g_r, m_r)_(r >= 0)
  satisfying 2^(g_r + d_(r+1)) m_(r+1) = 3^(d_r) m_r + 2^(g_r) - 1 (real banks
  m_r >= 1, h_r = d_r + log_2 m_r), d_r -> infinity, d_(r+1)/d_r -> 1,
  d_r = o(sum_(j < r) d_j), and g_r / d_r -> gamma in (0, alpha - 1) = (0, 0.5849625...)
  simultaneously satisfies for all sufficiently large r:
  (i) L577 pd-anchor clearances Q_r = 3 d_(r+1) - 2 g_r -> infinity with strictly
  decreasing B_(c_r) and growing positive headroom H_r = log_2 m_r -> infinity;
  (ii) every inequality of L332, L334 (DL-0..DL-5), and L336 (strict UC-0
  undercut-past with interior Phi-anchor depth a_r = ceil(Q_r / 5), UC-2 funding
  slack 861 (192/287 - gamma + o(1)) d_r -> infinity since alpha - 1 < 192/287
  = 0.6689895..., UC-3, UC-4, UC-5);
  (iii) if moreover m_r in Z_(2)^x for every r (so the stream is a genuine
  2-adic parity stream with g_r = v_2(3^(d_r) m_r - 1)), exact +7 boundedness
  v_2(x_t + 7) in {0, 1, 2} and D_(3,7)(x_t) <= 6 at
  every step of every block with g_r >= 2 and d_r >= 2 (cash step v_2(x + 7) = 2);
  (iv) L13725(c) window rigidity ratio -> 0 << C_rig(2/5) = 49.8235426...,
  vanishing mean unsigned log-height variation, and occupation O(log U) passing
  L13632 (nu = 0.921835...) and L13633 (0.5711) with asymptotic exponent 0.
  (b2) Lifting d_r = 20 + r (0 <= r <= 20), g_r = floor(d_r / 2) (0 <= r <= 19)
  via L13725(a) (A = 900 cylinder bits, t = 2^80) produces an explicit positive
  integer x_0 with floor(log_2 x_0) = 1001 (1002 binary bits) whose exact
  920-step shortcut Collatz prefix realizes, on the anchor horizon
  K = k_peak = 880 with present-domination read against the full future through
  the first visit to 1 (step 6398), all 21 predicted Phi-anchors, passes
  AW(i)-(ii), DL-0..DL-5, strict UC-0,
  UC-2 (minimum exact integer slack +3,648), UC-4, all interior +7 reads = 1
  and cash-step +7 reads = 2 on the 20 runs with prescribed following gaps (the
  last run's cash step x_919 has v_2(x_919 + 7) = 3), and L13725(c) window
  ratios 0.0931 (k = 1)
  and 0.9191 (full 20-hop window) against 49.8235426....
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L332
  - L334
  - L336
  - L577
  - L13632
  - L13633
  - L13725
created: 2026-12-09T02:30:00Z
updated: 2026-12-09T02:30:00Z
---

# theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/_proof|_proof]]: Complete proof of L13738: algebraic determinant and last-column inversion of
the 4-run binary staircase Hankel matrix (odd h = 2m + 1 and even h = 2m)
refuting (HS) with Theta(h^2) growth, and variable-depth wall/wallb x
L13725(c) decoupling across gamma in (0, log_2 3 - 1) with exact 20-anchor
(floor log_2 x_0 = 1001) integer Collatz replay.

[[theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/evidence/_index|evidence/]]: Zero-assert exact integer, Fraction, flint.fmpz_mat, and 256-bit flint.arb
verification for L13738 covering det(A) and closed-form A^(-1) e_(h-1) for
odd m = 3..40 and even m = 4..12, plus full 920-step exact big-integer
replay of the 20-anchor (floor log_2 x_0 = 1001) Collatz prefix.

***

**Refutes the unrestricted binary-contact inverse-Hankel inequality `(HS)`
($\log_2 S_h \le a h \log_2 h + b h$) unconditionally in closed form with
$\log_2 S_h = \frac{1}{4} h^2 - h + \frac{3}{4} + \log_2 3 + o(1) = \Theta(h^2)$
via explicit 4-run binary staircases (exact determinant $(-1)^{m+1} 2^{m^2 - 1}$
for odd $h = 2m + 1$ and $(-1)^{m+1} 2^{m^2}$ for even $h = 2m$), and proves
that variable-depth `wall/wallb` (`L332`/`L334`/`L336`, plus the `+7` germ
$D_{3,7} \le 6$) decouples completely from `L13725(c)`/`L13632`/`L13633` across
the entire open positive-drift cone $\gamma = g/d \in (0, \log_2 3 - 1)$,
explicitly realized on a `20`-anchor ($\lfloor \log_2 x_0 \rfloor = 1001$, `1002`-bit) positive-integer Collatz prefix.**

## Statement

- **(a) Unconditional closed-form quadratic refutation of `(HS)`.**
  For a binary word $w = \varepsilon_0 \dots \varepsilon_{2h-3} \in \{0, 1\}^{2h-2}$
  ($h \ge 1$), set $s_k := \sum_{t=0}^{k-1} \varepsilon_t$, $Z_k := k - s_k$,
  $e_k := 2^{-Z_k}$, $H_e := (e_{i+j})_{0 \le i, j < h}$,
  $Y_k := Z_{2h-2} - Z_k = \#\{k \le t \le 2h - 3 : \varepsilon_t = 0\}$,
  $A := (2^{Y_{i+j}})_{0 \le i, j < h} = 2^{Z_{2h-2}} H_e$, and whenever $A$ is
  nonsingular $S_h := 2^{-Z_{2h-2}}\|\mathbf{e}_{h-1}^{\mathsf{T}} H_e^{-1}\|_1 = \|A^{-1} \mathbf{e}_{h-1}\|_1$.
  1. For every integer $m \ge 3$ and odd dimension $h = 2 m + 1$, the 4-run
     binary staircase $w_m := 1^{m-3}\, 0\, 1^m\, 0^{m+1}\, 1^{m+1}$ yields a
     nonsingular integer Hankel matrix $A$ with exact determinant
     $\det(A) = (-1)^{m+1} 2^{m^2 - 1}$ and unique solution
     $x = A^{-1} \mathbf{e}_{2m} \in \mathbb{Z}^{2m+1}$ (writing
     $M := 2^{m+1} + 2$ and $G := (M^{m-2} - 1)/(M - 1)$) given by
     $x_j = 2 M^j$ ($0 \le j \le m - 3$),
     $x_{m-1} = (2^m + 1)^{m-2} - 4 G$,
     $x_{m-2} = -x_{m-1} - 2 G$, $x_m = 2$, and
     $x_{m+1+j} = 2^{m+1} x_j$ ($0 \le j \le m - 1$).
     Consequently $S_{2m+1} > 3 \cdot 2^{m^2 - m}$ for every $m \ge 3$, and
     $\log_2 S_h = \frac{1}{4} h^2 - h + \frac{3}{4} + \log_2 3 + O(h 2^{-h/2}) = \Theta(h^2)$,
     refuting `(HS)` ($\log_2 S_h \le a h \log_2 h + b h$) for every
     $a, b \in \mathbb{R}$.
  2. For every integer $m \ge 4$ and even dimension $h = 2 m$, the 4-run even
     companion $w_m^{\mathrm{even}} := 1^{m-4}\, 0\, 1^m\, 0^{m+1}\, 1^m$
     yields exact determinant $\det(A) = (-1)^{m+1} 2^{m^2}$, exact
     closed-form last column $x = A^{-1} \mathbf{e}_{2m-1}$ (with
     $G_{\mathrm{even}} := (M^{m-3} - 1)/(M - 1)$: $x_j = 2 M^j$ for
     $0 \le j \le m - 4$, $x_{m-3} = 2 G_{\mathrm{even}} - \frac{1}{2}(2^m + 1)^{m-3}$,
     $x_{m-2} = \frac{1}{2}(2^m + 1)^{m-3} - 4 G_{\mathrm{even}}$, $x_{m-1} = 0$,
     $x_m = 2$, $x_{m+1+j} = 2^{m+1} x_j$ for $0 \le j \le m - 2$),
     $S_{2m} > 3 \cdot 2^{m^2 - 2m - 1}$, and
     $\log_2 S_h = \frac{1}{4} h^2 - h - 1 + \log_2 3 + O(h 2^{-h/2}) = \Theta(h^2)$.

- **(b) Variable-depth `wall/wallb` $\times$ `L13725(c)` decoupling and integer prefix.**
  Use the shortcut map $T$ on $\mathbb{Z}_{\ge 1}$,
  $\alpha = \log_2 3 = 1.5849625...$, and the shift-$7$ germ
  $D_{3, 7}(x) := \max_{k \ge 0}(3 v_2(T^k(x) + 7) - 2 k)$.
  1. Every sub-geometric pure-even-stretch anchor stream
     $(d_r, g_r, m_r)_{r \ge 0}$ obeying
     $2^{g_r + d_{r+1}} m_{r+1} = 3^{d_r} m_r + 2^{g_r} - 1$ (real banks
     $m_r \ge 1$,
     $h_r = d_r + \log_2 m_r$), $d_r \to \infty$, $d_{r+1}/d_r \to 1$,
     $d_r = o(\sum_{j < r} d_j)$, and
     $g_r / d_r \to \gamma \in (0, \alpha - 1) = (0, 0.5849625...)$
     simultaneously satisfies for all sufficiently large $r$:
     (i) [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]
     pd-anchor clearances $Q_r = 3 d_{r+1} - 2 g_r \to \infty$ with strictly
     decreasing $B_{c_r}$ and growing headroom $H_r = \log_2 m_r \to \infty$;
     (ii) every inequality of
     [[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]],
     [[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]]
     (`DL-0`–`DL-5`), and
     [[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]]
     (strict `UC-0` undercut-past with interior $\Phi$-anchor depth
     $a_r = \lceil Q_r / 5 \rceil$, `UC-2` funding slack
     $861(192/287 - \gamma + o(1)) d_r \to \infty$ since
     $\alpha - 1 < 192/287 = 0.6689895...$, `UC-3`, `UC-4`, `UC-5`);
     (iii) if moreover $m_r \in \mathbb{Z}_{(2)}^\times$ for every $r$ (so the
     stream is a genuine $2$-adic parity stream with
     $g_r = v_2(3^{d_r} m_r - 1)$), exact `+7` boundedness
     $v_2(x_t + 7) \in \{0, 1, 2\}$ and
     $D_{3, 7}(x_t) \le 6$ at every step of every block with $g_r \ge 2$ and
     $d_r \ge 2$ (cash step $v_2(x + 7) = 2$); and
     (iv) [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725(c)]]
     window rigidity ratio $\to 0 \ll C_{\mathrm{rig}}(2/5) = 49.8235426...$,
     vanishing mean unsigned log-height variation, and occupation $O(\log U)$
     passing [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
     and [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]]
     with asymptotic exponent $0$.
  2. Lifting $d_r = 20 + r$ ($0 \le r \le 20$), $g_r = \lfloor d_r / 2 \rfloor$
     ($0 \le r \le 19$) via `L13725(a)` ($A = 900$ cylinder bits, $t = 2^{80}$)
     produces an explicit positive integer $x_0$ with
     $\lfloor \log_2 x_0 \rfloor = 1001$ (`1002` binary bits) whose exact
     `920`-step shortcut Collatz prefix realizes, on the anchor horizon
     $K = k_{\mathrm{peak}} = 880$ with present-domination read against the
     full future through the first visit to $1$ (step $6398$), all `21`
     predicted $\Phi$-anchors, passes `AW(i)`–`(ii)`, `DL-0`–`DL-5`, strict
     `UC-0`, `UC-2` (minimum exact integer slack $+3{,}648$), `UC-4`, every
     interior `+7` read $= 1$, cash-step `+7` read $= 2$ on the `20` runs with
     prescribed following gaps (the last run's cash step has
     $v_2(x_{919} + 7) = 3$), and `L13725(c)`
     ratios $0.0931$ ($k = 1$) and $0.9191$ (full $20$-hop window) against
     $49.8235426...$.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) closes the open unrestricted inverse-Hankel question `(HS)`
recorded on
[[research/spine_potential/g1_tower_kill_l527/routes/perron_orbit_theta_stratum/primitive_interval_approximation/whole_plateau_poles/proof_sketch|whole_plateau_poles/proof_sketch]]:
the 4-run binary staircase $w_m$ makes $\log_2 S_h$ grow quadratically as
$\frac{1}{4} h^2$, defeating not only $a < 1/8$ in `(HS)` but every
$O(h \log h)$ bound.

Clause (b) proves that no contradiction can be extracted by intersecting the
anchored `wall/wallb` triptych (`L332`/`L334`/`L336`, together with the `+7`
germs of
[[theory/wall/wallb/connector/L323_s5_bar_verdict/_index|L323]] and
[[theory/wall/wallb/connector/L331_prepayment_ledger/_index|L331]]) with
two-sided `H1` rigidity (`L13725(c)`) and spectral occupation/residence
(`L13632`/`L13633`): `L334`'s $5/3$ escalation is strictly intra-block
(undercut back down to $a_r \approx \frac{3 - 2\gamma}{5} d_r$ every run),
`UC-2`'s threshold $192/287$ sits strictly above the positive-drift boundary
$\alpha - 1$, and on $2$-adic unit banks $g_r \ge 2$ pins $D_{3, 7} \le 6$
identically.

## What it does not give

- **No refutation of contact-restricted whole-plateau `(WP)`.** The words
  $w_m$ refute unrestricted `(HS)` over finite binary Hankel matrices; no
  claim is made about the binary contact of their induced rational Padé
  models, so contact-restricted hypotheses on long-contact rational models
  are untouched.
- **No infinite integer `H1` orbit.** Clause (b1) analyzes the symbolic anchor
  recurrence (real banks $m_r \in \mathbb{R}_{\ge 1}$ for the height
  estimates, and $m_r \in \mathbb{Z}_{(2)}^\times$ for the parity and
  valuation conclusions); Clause (b2) realizes arbitrarily
  long finite integer prefixes via `L13725(a)` ($W = 20$ verified live).

## Standing

Proved, tier 0 (author-recorded by Plasma AI). Clause (a) is 100% zero-import
linear algebra; Clause (b) uses only the definitions and statements of `L332`,
`L334`, `L336`, `L577`, `L13632`, `L13633`, and `L13725` (with $D_{3, 7} \le 6$
proved self-contained).

**Dependency roles.**

- [[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]],
  [[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]],
  and [[theory/wall/wallb/connector/L336_theorem_uc_undercut_ledger/_index|L336]]:
  supply the anchored depth law, deep-horn ladder `DL-0`–`DL-5`, and undercut
  ledger `UC-0`–`UC-5` audited in Clause (b).
- [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]],
  [[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_index|L13725]],
  [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]],
  and [[theory/g2_divergence/L13633_spectral_h1_band_residence/_index|L13633]]:
  supply the pd-anchor clearance framework, $2$-adic cylinder lift `L13725(a)`,
  two-sided rigidity `L13725(c)`, and occupation/residence benchmarks.

## How to verify

Read [the proof page](_proof.md), then run the verification driver from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13738_quadratic_refutation_of_binary_contact_inverse_hankel/evidence/main.py
```

Both full and `--quick` runs complete in under three seconds.

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Determine whether contact-restricted inverse-Hankel bounds (for long
      binary contact $K \gg h \log h$) avoid the 4-run staircase blowup.
