---
name: theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation
desc: |
  Zero-import unconditional post-horizon tilted parity-bias cancellation
  across all dyadic shells j in Z for m <= c log_2 L steps past Terras horizon
  L (c < c_* = 0.2260795096590187...); exact zero-float h = 12 certificate
  giving pi_L^(j) < 0.521668064 < 0.5292389043... (all j in Z, L >= 2^25);
  orbit identity and checkpoint-cut equivalence (post-cut mass -> 1/2, pruning
  theta < 0.8398522818046581...); plus Syracuse, Fourier-band, and shift-flip
  identities.
tags: []
sources: []
id: L13710
statement: |
  Fix any odd integer d in Z (in particular d in {+1, -1, +5}) and let
  T_d(x) = x/2 for even x and T_d(x) = (3 x + d)/2 for odd x. Put
  p := 1 / log_2 3, eta := 1 - H_2(p) = 0.050044472811669...,
  A := 2 (p^2 + (1 - p)^2) = 1.06857040...,
  c_* := (1 - log_2 A) / 4 = 0.2260795096590187..., and
  lambda := log_3(p / (1 - p)) = 0.4880771320938716... .
  For L >= 1, B = 2^L, j in Z, and t >= 0, let F_t(n) := (2 p)^(s_t(n)) (2 (1 - p))^(t - s_t(n)),
  Z_t^(j) := B^(-1) sum_(j B <= n < (j + 1) B) F_t(n), and
  pi_t^(j) := (B Z_t^(j))^(-1) sum_(j B <= n < (j + 1) B) F_t(n) 1_(T_d^t(n) odd).
  Then (100% zero-import):
  (a) UNIFORM POST-HORIZON PARITY-BIAS CANCELLATION: For every fixed
  0 < c < c_*, there exists delta = delta(c) > 0 such that
    sup_(j in Z) max_(0 <= m <= c log_2 L) |pi_(L + m)^(j) - 1/2| = O_c((1 + log L) L^(-delta)) -> 0,
    sup_(j in Z) max_(0 <= m <= c log_2 L) |Z_(L + m)^(j) - 1| = O_c((1 + log L)^2 L^(-delta)) -> 0.
  (b) EFFECTIVE DIRECTED-ENCLOSURE h = 12 ONE-STEP CERTIFICATE (d = +1): For every
  j in Z and every L >= 2^25,
    |pi_L^(j) - 1/2| < 0.021668064,
  and in particular pi_L^(j) < 0.521668064 < 0.5292389043... (strictly below
  the two-window benchmark of L13709 Clause (d3)).
  (c) MULTIPLICATIVE IDENTITY, CHECKPOINT-CUT EQUIVALENCE, POST-CUT MASS 1/2,
  AND ENDPOINT PRUNING (d = +1):
  (c1) For every positive integer n and every t >= 0,
    F_t(n) = 2^(eta t) (x_t / n)^lambda * prod_(i < t, x_i odd) (1 + 1 / (3 x_i))^(-lambda),
  where x_i := T^i(n).
  (c2) Letting Delta_(k, L)^cut := L^(-1) log_2(B^(-1) sum_(n in [B, 2 B), x_(r L) >= B for 1 <= r <= k) F_(k L)(n)),
  every fixed k >= 1 satisfies
    limsup_(L -> infinity) Delta_(k, L)^cut < k eta - 1
      <=> every sufficiently large shell [B, 2 B) has zero k-checkpoint survivors.
  (c3) Restricting to starts in [B, 2 B) with x_t > B for all L <= t <= L + m,
  the normalized F_(L + m)-mass tends uniformly to 1/2 over all 0 <= m <= c log_2 L
  for every fixed 0 < c < c_*.
  (c4) In Z_(2 L)^(1), starts with x_(2 L) <= B^theta contribute at most
  2^((2 eta - lambda (1 - theta)) L), which beats the L13632 benchmark
  0.07816443900816 for every theta < 1 - 0.07816443900816 / lambda = 0.8398522818046581... .
  (d) EXACT STRUCTURAL IDENTITIES (d = +1; recursion for general odd d):
  (d1) For 0 <= r < 2^L with odd-step indices 0 <= d_1 < ... < d_a < L,
  0 <= T^L(r) < 3^a and T^L(r) = [sum_(i = 1)^a 3^(i - 1) 2^(-(L - d_(a + 1 - i)))]_(3^a).
  (d2) With hat_F_(t, d)(xi) := 2^(-t) sum_(x mod 2^t) F_(t, d)(x) e(-xi x / 2^t)
  and Phi_L(xi) := 2^(-L) sum_(r < 2^L) F_L(r) e(xi (T^L(r) + j * 3^(s_L(r))) / 2^L),
  we have hat_F_(t, d)(xi) = (1 - p) hat_F_(t - 1, d)(xi) + p e_(2^t)(d * 3^(-1) xi) hat_F_(t - 1, d)(3^(-1) xi)
  and sum_(ord(xi) = 2^b) hat_F_L(xi) Phi_L(xi) = Z_(L + b)^(j) - Z_(L + b - 1)^(j)
  for every 1 <= b <= L.
  (d3) For every L, m >= 0 and j in Z, pi_(L + m)^(j + 2^m) = 1 - pi_(L + m)^(j).
  [map: shortcut T_d]
status: proved
tier: 0
depends_on:
  - L13709
created: 2026-12-08T14:34:51Z
updated: 2026-12-09T08:08:24Z
---

# theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/_proof|_proof]]: Proof of L13710: prefix-carry Fourier decomposition over the multiplicative
subgroup <3> mod 2^(v+1), binomial equidistribution, exact h = 12 integer
certificate 24,134,219,581,312,724, multiplicative identity and r-fold smoothed
cutoff for post-cut mass 1/2, and exact Syracuse/Fourier-band/shift-flip proofs.

[[theory/g2_divergence/L13710_uniform_post_horizon_tilted_parity_bias_cancellation/evidence/_index|evidence/]]: Exact zero-float integer and 100-dps mpmath.iv verification suite for L13710:
live bit-for-bit recomputation of the h = 12 integer certificate
24,134,219,581,312,724 proving |pi_L^(j) - 1/2| < 0.021668064 for L >= 2^25,
100-dps c_*, log_2 A, lambda, and theta_* constants, exact multiplicative
identity and Syracuse/DFT/shift-flip checks at L = 7..10.

***

**This card proves — with zero external imports — that the critically-tilted
shortcut Collatz parity bias vanishes uniformly across all dyadic shells
`j in Z` for `c log_2 L` steps past the Terras horizon `L`
(`c < 0.2260795096590187...`), certifies `pi_L^(j) < 0.521668064` for every
`j` and every `L >= 2^25` via an exact `h = 12` integer sum, and establishes
exact checkpoint-cut rigidity and post-cut mass `1/2`.**

## Statement

Fix any odd integer $d \in \mathbb{Z}$ and let $T_d(x) = x/2$ ($x$ even),
$(3x + d)/2$ ($x$ odd). With $p = 1/\log_2 3$,
$\eta = 1 - H_2(p) = 0.050044472811669...$, $A = 2[p^2 + (1-p)^2] = 1.06857040...$,
$c_* = (1 - \log_2 A)/4 = 0.2260795096590187...$, and
$\lambda = \log_3(p/(1-p)) = 0.4880771320938716...$:

- **(a) Uniform post-horizon parity-bias cancellation.** For every fixed
  $0 < c < c_*$, there exists $\delta = \delta(c) > 0$ such that
  $\sup_{j \in \mathbb{Z}} \max_{0 \le m \le c \log_2 L} |\pi_{L+m}^{(j)} - \frac{1}{2}| = O_c((1 + \log L) L^{-\delta}) \to 0$
  and
  $\sup_{j \in \mathbb{Z}} \max_{0 \le m \le c \log_2 L} |Z_{L+m}^{(j)} - 1| = O_c((1 + \log L)^2 L^{-\delta}) \to 0$.
- **(b) Effective directed-enclosure $h = 12$ one-step certificate ($3x + 1$).** For
  every $j \in \mathbb{Z}$ and every $L \ge 2^{25}$,
  $|\pi_L^{(j)} - \frac{1}{2}| < 0.021668064$, so
  $\pi_L^{(j)} < 0.521668064 < 0.5292389043...$.
- **(c) Multiplicative identity, checkpoint-cut equivalence, post-cut mass
  $1/2$, and endpoint pruning ($3x + 1$).**
  1. $F_t(n) = 2^{\eta t} (x_t / n)^\lambda \prod_{i < t,\, x_i\text{ odd}} (1 + \frac{1}{3 x_i})^{-\lambda}$
     for every $n \ge 1$ and $t \ge 0$.
  2. For every fixed $k \ge 1$, $\limsup_{L \to \infty} \Delta_{k, L}^{\mathrm{cut}} < k\eta - 1$
     holds if and only if every sufficiently large shell $[B, 2B)$ has zero
     $k$-checkpoint survivors.
  3. On $[B, 2B)$, keeping starts with $x_t > B$ for all $L \le t \le L + m$,
     the normalized $F_{L+m}$-mass tends uniformly to $1/2$ across
     $0 \le m \le c \log_2 L$ ($0 < c < c_*$).
  4. In $Z_{2L}^{(1)}$, starts with $x_{2L} \le B^\theta$ contribute at most
     $2^{[2\eta - \lambda(1-\theta)] L}$, beating the `L13632` benchmark for
     every $\theta < 1 - 0.07816443900816 / \lambda = 0.8398522818046581...$.
- **(d) Exact structural identities.** Exact Syracuse canonical representative
  $T^L(r) = [\sum_{i=1}^a 3^{i-1} 2^{-(L - d_{a+1-i})}]_{3^a} \in [0, 3^a - 1]$,
  exact Fourier-band increment identity
  $\sum_{\operatorname{ord}(\xi) = 2^b} \widehat{F}_L(\xi)\Phi_L(\xi) = Z_{L+b}^{(j)} - Z_{L+b-1}^{(j)}$,
  and exact shift-flip symmetry $\pi_{L+m}^{(j + 2^m)} = 1 - \pi_{L+m}^{(j)}$.

The complete proof is on [the proof page](_proof.md).

## What it says and why it matters

[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709]]
showed that bounding the average post-horizon tilted parity bias
$\bar\pi_L = L^{-1}\sum_{t=L}^{2L-1} \pi_t$ below $0.5292389043...$ improves
global dyadic-shell survival beyond `L13632`. While the Terras bijection
fixes $Z_L^{(j)} = 1$ exactly at step $L$, step $L$ itself is the first
post-horizon parity bit. Clause (a) proves unconditionally — using only
prefix-carry Fourier analysis and binomial equidistribution modulo
$|\langle 3 \rangle \bmod 2^{v+1}| = 2^{v-1}$ — that $\pi_{L+m}^{(j)} \to 1/2$
uniformly in $j \in \mathbb{Z}$ for up to $c \log_2 L$ steps past the horizon.
Clause (b) makes the first post-horizon step $m = 0$ completely effective via
an exact integer certificate sum `24,134,219,581,312,724` at $h = 12$. Clause
(c) gives the exact multiplicative law behind $F_t(n)$, proves checkpoint-cut
rigidity, and shows via an $r$-fold moving-average smoothed cutoff that the
post-cut surviving mass stays $1/2 + o(1)$ across the entire $c\log_2 L$ range.

## Dependency roles

- [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709]]:
  defines the critically-tilted weights $F_t$, shell moments $Z_t^{(j)}$,
  parity bias $\pi_t^{(j)}$, and the two-window benchmark `0.5292389043...`.
  All proofs in `L13710` are 100% self-contained and zero-import.

## What it does not give

- **No linear-depth ($m \asymp L$) cancellation.** The subgroup equidistribution
  step stops at $m = O(\log L)$ because $S = 2^{v-1}$ grows exponentially in
  $v$ while $s_\ell(r) \in \{0, \dots, \ell\}$ takes only $\ell + 1$ values.
  Extending from $O(\log L)$ to $\delta L$ requires retaining the conditional
  phase $\Psi_{\ell, a}(\xi) := \mathbb{E}[e_P(\xi T^\ell(r)) \mid s_\ell(r) = a]$
  that is bounded by $1$ in the triangle-inequality step.
- **No improvement on full two-window $\bar\pi_L$ or 20-window $\Delta_{20, L}^{\mathrm{cut}}$.**

## Standing

Proved, tier 0: author-recorded by Plasma AI. 100% zero-import and
self-contained. No tier-granting review record is filed under the verification
contract, and no Lean declaration covers this claim.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (zero-import).
- [ ] Extend post-horizon tilted parity-bias cancellation from $m = O(\log L)$ to linear depth $m \asymp \delta L$ by retaining conditional phase cancellation, and improve full two-window $\bar\pi_L$ and 20-window $\Delta_{20, L}^{\mathrm{cut}}$.
