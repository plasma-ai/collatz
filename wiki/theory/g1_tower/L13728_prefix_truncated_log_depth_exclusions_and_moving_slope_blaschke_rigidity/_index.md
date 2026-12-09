---
name: theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity
desc: |
  Zero-import prefix-truncated log_depth_case exclusions breaching the 50%
  wild-corruption wall (42.03% high phase, 46.96% stabilizing, all
  arbitrary-cut 2-piece tubes, plus random-halves no-go), Blaschke-Hankel
  stationary rigidity (power-of-two endpoints, Piece-1 Mahler < 5/2,
  unique positive Piece-2 mate +8/27, Piece-3 |Q(0)| = 32), moving-slope
  exclusions (53/52, 25/23, 74/73, 321/320, widened 9-cut chains), and
  exact sharp 1/120 oscillation threshold for 10 equal moving cuts.
tags: []
sources: []
id: L13728
statement: |
  Use the shortcut map T on Z_(>= 1), alpha = log_2 3, mu = 2 alpha - 1,
  q = 2 alpha / (2 alpha - 1), and C_chain = 2 + sum_(j >= 1) 2^(-j) {-j alpha}
  = 2.507486475969... (L13621). On a logarithmic-depth plateau of depth d >= 8
  and length M = 2^(d - 6) with recurrence 2^(a + b_i) X_(i+1) = 3^d X_i + 3^d - 2^d
  (a = floor(alpha d) - 2, ell_d = alpha d - a in (2, 3), L(t) = sum_(i < t) (ell_d - b_i),
  H_0 = log_2(X_0^(d) + 2), R_d = ceil(3 M / (alpha d))):
  (a) PREFIX-TRUNCATED EXCLUSIONS, 2-PIECE TUBES, AND RANDOM-HALVES NO-GO:
  (a1) On any sub-interval [u, v) subset [0, M) with W = L(v) - L(u) asymp M
  and W <= (3/alpha) M = 1.8927892607... M that is an o(d)-tube of slope
  rho_d in [0, 1] at radius R_d, every positive integer follower obeys
  H_0 >= mu W - L(u) - o(M).
  (a2) Consequently (applying (a1) to a shortened prefix [0, f' M) with
  f_* < f' < min(f, 1/alpha) so W' <= 3 f' M < (3/alpha) M), a prefix
  o(d)-tube of length f M with completely arbitrary (1 - f) M suffix
  excludes cheap entry at all phases for p_1 = 1/4 whenever
  f > 2/(2 mu - (mu - 1)/4) = 0.494148204003... (sufficient: 49.42%);
  excludes all positive realizers at high phase {alpha d_m} -> 1^- for
  p_1 = 1/4 whenever f > C_chain / (2.75 mu) = 0.420204967168... (sufficient:
  42.03%, tolerating 57.97% wild suffix); and excludes all realizers for
  arbitrary stabilizing prefix density p_1 in [0, 1] whenever
  f > C_chain / (2 mu + 1) = 0.469579945993... (sufficient: 46.96%).
  (a3) Every word with stabilizing global density b_bar in [0, 1] that
  partitions along infinitely many high-phase depths at any cut v_m in [0, M]
  into two o(d)-tubes [0, v_m) and [v_m, M) has no positive integer realizer
  (q^2 - 1 = 1.134069342941... < 3/C_chain = 1.196417220491...).
  (a4) Probabilistic no-go: for independent Bernoulli b_i with p_i in {1/4, 3/4}
  and r_0 = floor(c M / d), with probability 1 - O(d^3 / sqrt(r_0)) no subset
  T subset {0, ..., M - r_0} of size >= kappa M / d satisfies
  sum_(j = ceil(r_0/2))^(r_0 - 1) delta_j^+ <= B M, even for adaptive T and
  nonlinear lag centers chosen after seeing the word.
  (b) BLASCHKE-HANKEL STATIONARY RIGIDITY ON (3/4, 1/2, 1/4): Along a
  hypothetical descending (3/4, 1/2, 1/4) chain at full Delta = o(d) and
  third jump {3 alpha}^+ (mu_0 = 27/4, U_1 = 0.3260207385...,
  U_2 = 0.7873585466..., U_3 = 1.3275625738...):
  (b1) On all three pieces, the pinned irreducible factor F_i (and entire
  stationary polynomial f_times) has power-of-two constant term and
  2/lambda algebraic integrality, and admits a unique real inward mate
  lambda_- with |lambda_-| -> 2^(2 rho_i) / mu_0; on Piece 2,
  lambda_- -> +8/27 uniquely (negative -8/27 excluded).
  (b2) On each piece either lambda_*^2 lambda_-^2 = 2^(4 rho) exactly
  (forcing 4 | m, F_1(0) = (-8)^(m/4), v_2(lambda_i) = 3/4 on Piece 1 and
  monicity of f_3 on Piece 3) or |1 - lambda_*^2 lambda_-^2 / 2^(4 rho)|
  >= 2^(-O(m(1 + Delta))). On Piece 1, every limiting fourth-power quotient
  g = c P / Q obeys M(P), M(Q) <= 2^(4 U_1) = 2.469267191369... < 5/2
  (excluding -1/2 as a zero/pole in |z| < 1); on Piece 3, |lc f_3| = 2
  forces a unique simple 2-adic pole congruent to 32 mod 512 with |Q(0)| = 32.
  (b3) The global enclosure U_i < min(c_i, 2 + t - rho_i - 1/6) with
  (c_1, c_2, c_3) = (11/10, 7/5, 9/5) holds across all t in [0, 1],
  extending the unique real mate (and +2/mu_0 on Piece 2) to all
  transcendental mu_0 and all jumps t = {j alpha} (j >= 3); for distinct
  slopes rho_i != rho_j, [Q(lambda_i, lambda_j) : Q] = Omega(M).
  (c) MOVING-SLOPE EXCLUSIONS AND SHARP 1/120 TEN-CUT THRESHOLD:
  (c1) Depth-varying moving-slope plateaus are excluded through Delta <= 53/52
  (3 pieces, all phases), Delta <= 25/23 (3 pieces, high phase),
  Delta <= 74/73 (6 pieces, high plateau), and Delta <= 321/320 (7 pieces
  on a high plateau preceded by <= 8 pieces).
  (c2) At Delta <= 1 + 1/2500, every fixed-seed chain with 9 moving pieces
  per plateau obeying |9 n_i - 1| <= 13/200 + o(1) (unrestricted density
  oscillation) or |9 n_i - 1| <= 1/10 + o(1) (oscillation <= 1/100) is
  excluded.
  (c3) Exact sharp 1/120 threshold for 10 equal fixed-seed moving cuts
  (n_i = 1/10 + o(1), Delta <= 1 + 1/2500): density oscillation strictly
  below 1/120 is excluded, whereas at oscillation = 1/120 an explicit
  phase-dependent schedule satisfies all 500 pooled prefix inequalities
  across 50 exact phase intervals with minimum normalized slack
  4803835365011 / 78643200000000000 > 0.
  (c4) On every ordinary closed-one-bit piece of reduced slope p/q (q >= 2),
  z^q - 2^p | f_times, D^q - 2^p A^q | I, and log_2 J_o >= (q - 1) alpha d - 1.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13619
  - L13621
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:00:00Z
---

# theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_proof|_proof]]: Complete zero-import proof of L13728: prefix-truncated Hoeffding two-sided divisibility, arbitrary-cut two-piece exclusion, Fourier-inversion random-halves no-go, follower-column mixed-pencil and Blaschke-Hankel stationary rigidity (with uniform Bezoutian denominator bound and Piece-2 positive mate +8/27), interpolated chart minima for moving-slope exclusions, and exact sharp 1/120 ten-cut threshold.

[[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/evidence/_index|evidence/]]: Pure-Python 60-digit mpmath.iv and complete outward-directed exact Fraction verification suite for L13728 checking all Clause (a) thresholds and DP, the 1,024-interval global enclosure and jump table for Clause (b), and all live moving-slope enumerations (53/52, 25/23, 74/73, 321/320, 9-cut LP/DP, and the full 10-cut < 1/120 exclusion + 500-inequality sharp 1/120 equality witness).

***

**Breaches the 50% `log_depth_case` wild-corruption barrier unconditionally
(controlled prefix $> 42.0204967168...\%$, sufficient two-decimal `42.03%`,
at high phase; $> 46.9579945993...\%$, sufficient `46.96%`, for arbitrary
stabilizing slope; all arbitrary-cut two-piece tubes; paired with a rigorous
random-halves no-go), establishes Blaschke–Hankel stationary rigidity on
`(3/4, 1/2, 1/4)` (Piece-1 Mahler measure `< 5/2`, unique positive Piece-2
mate `+8/27`, Piece-3 nonmonic `|Q(0)| = 32`), and proves exact moving-slope
exclusions (`53/52`, `25/23`, `74/73`, `321/320`, widened 9-cut chains)
culminating in the exact sharp `1/120` oscillation threshold for 10 equal
fixed-seed moving cuts.**

## Statement

Use the shortcut map $T$ on $\mathbb{Z}_{\ge 1}$, $\alpha = \log_2 3$,
$\mu = 2\alpha - 1 = 2.169925001442...$,
$q = \frac{2\alpha}{2\alpha - 1} = 1.460845420618...$, and
$C_{\mathrm{chain}} = 2 + \sum_{j \ge 1} 2^{-j}\{-j\alpha\} = 2.507486475969...$
([[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]]).
On a depth-$d$ plateau ($d \ge 8$, length $M = 2^{d - 6}$,
$2^{a + b_i} X_{i+1} = 3^d X_i + 3^d - 2^d$, $a = \lfloor \alpha d \rfloor - 2$,
$\ell_d = \alpha d - a \in (2, 3)$, $L(t) = \sum_{i < t}(\ell_d - b_i)$,
$H_0 = \log_2(X_0^{(d)} + 2)$, $R_d = \lceil 3 M / (\alpha d) \rceil$):

- **(a) Prefix-truncated exclusions, arbitrary-cut 2-piece tubes, and random-halves no-go.**
  - *(a1)* If $[u, v) \subseteq [0, M)$ has $W = L(v) - L(u) \asymp M$ and
    $W \le \frac{3}{\alpha} M = 1.8927892607...\, M$ and is an $o(d)$-tube
    of slope $\rho_d \in [0, 1]$ at radius $R_d$, then every positive integer
    follower satisfies $H_0 \ge \mu W - L(u) - o(M)$.
  - *(a2)* Applying (a1) to a shortened prefix $[0, f' M)$ with
    $f_* < f' < \min(f, 1/\alpha)$ (so $W' \le 3 f' M < \frac{3}{\alpha} M$),
    a prefix $o(d)$-tube of length $f M$ with completely arbitrary
    $(1 - f) M$ suffix excludes cheap entry at all phases for $p_1 = 1/4$
    whenever $f > \frac{2}{2\mu - (\mu - 1)/4} = 0.494148204003...$
    (sufficient: `49.42%`); excludes all positive realizers at high phase
    ($\{\alpha d_m\} \to 1^-$) for $p_1 = 1/4$ whenever
    $f > \frac{C_{\mathrm{chain}}}{2.75\mu} = 0.420204967168...$
    (sufficient: `42.03%`, tolerating `< 57.9795...%`, safe `57.97%` wild
    suffix); and excludes all realizers for any stabilizing prefix density
    $p_1 \in [0, 1]$ whenever
    $f > \frac{C_{\mathrm{chain}}}{2\mu + 1} = 0.469579945993...$
    (sufficient: `46.96%`).
  - *(a3)* Every word with stabilizing global density $\bar b \in [0, 1]$
    that partitions at any cut $v_m \in [0, M]$ along infinitely many
    high-phase depths into two $o(d)$-tubes $[0, v_m)$ and $[v_m, M)$ has no
    positive integer realizer
    ($q^2 - 1 = 1.134069342941... < 3/C_{\mathrm{chain}} = 1.196417220491...$).
  - *(a4)* For independent Bernoulli $b_i$ with $p_i \in \{1/4, 3/4\}$ and
    $r_0 = \lfloor c M / d \rfloor$, with probability
    $1 - O(d^3/\sqrt{r_0}) = 1 - o(1)$, no subset
    $T \subseteq \{0, \dots, M - r_0\}$ of size $\ge \kappa M / d$ obeys
    $\sum_{j=\lceil r_0/2 \rceil}^{r_0 - 1} \delta_j^+ \le B M$, even for
    adaptive $T$ and nonlinear lag centers chosen after seeing the word.

- **(b) Blaschke–Hankel stationary rigidity on `(3/4, 1/2, 1/4)`.**
  Along a hypothetical descending `(3/4, 1/2, 1/4)` chain at full
  $\Delta = o(d)$ and third jump $\{3\alpha\}^+$ ($\mu_0 = 27/4$,
  $U_1 = 0.3260207385...$, $U_2 = 0.7873585466...$, $U_3 = 1.3275625738...$):
  - *(b1)* On all three pieces, the pinned irreducible factor $F_i$ (and full
    stationary polynomial $f_\times$) has power-of-two leading and constant
    terms and $2/\lambda$ algebraic integrality, and admits a unique real
    inward mate $\lambda_-$ with $|\lambda_-| \to 2^{2\rho_i}/\mu_0$; on
    Piece 2, $\lambda_- \to +8/27$ uniquely (excluding $-8/27$).
  - *(b2)* On each piece either $\lambda_*^2 \lambda_-^2 = 2^{4\rho}$ exactly
    (forcing $4 \mid m$, $F_1(0) = (-8)^{m/4}$, $v_2(\lambda_i) = 3/4$ on
    Piece 1 and monicity of $f_3$ on Piece 3) or
    $|1 - \lambda_*^2 \lambda_-^2 / 2^{4\rho}| \ge 2^{-O(m(1 + \Delta))}$.
    On Piece 1, every limiting fourth-power quotient $g = c P / Q$ satisfies
    $M(P), M(Q) \le 2^{4 U_1} = 2.469267191369... < 5/2$ (excluding $-1/2$ as
    a zero or pole in $|z| < 1$); on Piece 3, $|\operatorname{lc} f_3| = 2$
    forces a unique simple $2$-adic pole congruent to $32 \pmod{512}$ with
    $|Q(0)| = 32$.
  - *(b3)* The global enclosure
    $U_i < \min(c_i, 2 + t - \rho_i - 1/6)$ with
    $(c_1, c_2, c_3) = (11/10, 7/5, 9/5)$ holds for all $t \in [0, 1]$,
    extending the unique real mate (and $+2/\mu_0$ on Piece 2) to all
    transcendental $\mu_0$ and all jumps $t = \{j\alpha\}$ ($j \ge 3$); for
    distinct limiting slopes $\rho_i \ne \rho_j$,
    $[\mathbb{Q}(\lambda_i, \lambda_j) : \mathbb{Q}] = \Omega(M)$.

- **(c) Moving-slope exclusions and exact sharp `1/120` ten-cut threshold.**
  - *(c1)* Depth-varying moving-slope plateaus are excluded through
    $\Delta \le 53/52$ (3 pieces, all phases), $\Delta \le 25/23$ (3 pieces,
    high phase), $\Delta \le 74/73$ (6 pieces, high plateau), and
    $\Delta \le 321/320$ (7 pieces on a high plateau preceded by $\le 8$
    pieces).
  - *(c2)* At $\Delta \le 1 + 1/2500$, every fixed-seed chain with 9 moving
    pieces per plateau obeying $|9 n_i - 1| \le 13/200 + o(1)$ (no density
    stabilization) or $|9 n_i - 1| \le 1/10 + o(1)$ (oscillation $\le 1/100$)
    is excluded.
  - *(c3)* For 10 equal fixed-seed moving cuts ($n_i = 1/10 + o(1)$,
    $\Delta \le 1 + 1/2500$), density oscillation strictly below $1/120$ is
    excluded, whereas at oscillation $= 1/120$ an explicit phase-dependent
    schedule satisfies all $500$ pooled prefix inequalities across $50$ exact
    phase intervals with minimum normalized slack
    $4803835365011 / 78643200000000000 > 0$.
  - *(c4)* On every ordinary closed-one-bit piece of reduced slope $p/q$
    ($q \ge 2$), $z^q - 2^p \mid f_\times$, $D^q - 2^p A^q \mid I$, and
    $\log_2 J_o \ge (q - 1)\alpha d - 1$.

The complete proof is on [the proof page](_proof.md).

## What it says

Pricing the two-sided divisibility kernel $Z = \sum w_\nu X_{t_\nu}$ at the
sub-interval endpoint $v$ rather than the plateau end $M$ breaches the
50% wild-corruption barrier on `log_depth_case` down to `42.03%` (and
eliminates every arbitrary-cut two-piece tube), while Clause (a4) proves
that lag-by-lag discrepancy cannot reach i.i.d. random halves. Clauses (b)
and (c) establish Blaschke–Hankel stationary rigidity (pinning the unique
positive Piece-2 mate $+8/27$ and bounding Piece-1 fourth-power Mahler
measures strictly below $5/2$) and exact moving-slope exclusions culminating
in the exact sharp $1/120$ oscillation threshold for 10 equal moving cuts.

## What it does not give

- Unrestricted descending `(3/4, 1/2, 1/4)` exclusion at $\Delta = 7/4$ or
  full $\Delta = o(d)$ remains open.
- Arbitrary-cut 9-piece chains and constant-density 11-piece chains remain
  open against ordered-inequality + historical-density systems.

## What was on file and what is new

- **On file:**
  [[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]]
  and
  [[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]]
  required $> 63.75\%$ (or $> 58.31\%$ at density $1/2$) plateau coverage for
  partial-tube exclusions.
- **New here:** prefix-truncated sub-interval pricing breaching 50% down to
  `42.03%` / `46.96%` and killing all arbitrary-cut two-piece tubes;
  random-halves no-go; Blaschke–Hankel stationary rigidity (power-of-two
  endpoints, Piece-1 Mahler `< 5/2`, positive Piece-2 mate `+8/27`, Piece-3
  `|Q(0)| = 32`); interpolated-chart moving-slope exclusions (`53/52`,
  `25/23`, `74/73`, `321/320`, widened 9-cut chains); and the exact sharp
  `1/120` ten-cut threshold.

## Standing

Proved, tier 0 (author-recorded). **100% zero-import** (zero external
literature, zero Diophantine black boxes); builds only on zero-import corpus
cards `L13619` and `L13621`.

**Dependency roles.**

- [[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]]:
  supplies the Hoeffding-sharpened two-sided divisibility engine adapted in
  Clause (a).
- [[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]]:
  supplies the chain-entry ceiling $C_{\mathrm{chain}}$ and lag radius $R_d$.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Combine the positive Piece-2 mate $+8/27$ and Mahler `< 5/2` rigidity
  with multi-piece coupling to close the `(3/4, 1/2, 1/4)` benchmark.
