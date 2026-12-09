---
name: theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization
desc: |
  Complete climber asymptotics A_theta(R) = R^theta u(R) + o(R^(1 + theta))
  giving L5975 => L529 <=> [exists dyadic R_j -> inf: A(R_j) = o(R_j^(7/4))],
  pre-handoff O(R^(5/4)) vs post-handoff Omega_w(R^(7/4)) charge in blocks
  starting above c_w R^(1.436116...) and finishing after tau log_2 R shortcuts
  (tau < 9.947375...) via exact critical cell moment
  t_* = 0.90291408909774520724..., and zero-import all-scale tilted-root
  constant (B + 1) S_(1/16)^U(B; infinity) > 2 + 1/(3 * 2^161).
tags: []
sources: []
id: L13733
statement: |
  Use the shortcut map T on Z_(>= 1), sigma = log_2 3, K_* = 1/(1 - sigma/2)
  = 4.818841679306..., Q = (500/493)^4, dyadic scale R = 2^k, upper barrier
  H = R^3, and the L5444 moving-scale cell schedule. Stop a start 1 <= n < R
  at its exit above H or at the minimum of its internal cycle. Let
  u(R) = #{1 <= n < R : n has unbounded T-orbit},
  N(R, Z) = #{1 <= n < R : sup_(j >= 0) T^j(n) >= Z}, and for 0 < theta <= 1
  put s = theta/3, let Q_j^(s) be the sum at cut j of live v^s and frozen H^s
  (with killed labels worth 0), and set
      A_theta(R) = max_(j >= 1) (Q_j^(s) - Q_1^(s))_+,
      A(R) = A_(3/4)(R)  (quarter-power exponent s = 1/4).
  At s = 1/4, split positive residual charges at the handoff threshold
  (first visit to <= B = 2^(floor(k/4)) or completion of a heavy descent head)
  into pre-handoff charge D_pre and post-handoff charge D_post.
  (a) COMPLETE CLIMBER ASYMPTOTICS AND RELAXED L529 EQUIVALENCE (VANDEHEY-FREE):
  Relative to L5438, L5444, L5447, and the Vandehey-free entropy-route
  sections s02, s04, s07, s08, and s14.1-s14.3 plus elementary two-parent and
  primitive-root routing mod 3^(q+1) (zero Subspace Theorem, zero s14.4 / L13549):
      N(R, R g(R)) = u(R) + o(R)   for every g(R) -> infinity,
      A_theta(R) = R^theta u(R) + o(R^(1 + theta))   for every fixed 0 < theta <= 1.
  In particular A(R) = R^(3/4) u(R) + o(R^(7/4)), and
      L5975  ==>  L529  <==>  [exists dyadic R_j -> infinity : A(R_j) = o(R_j^(7/4))]
  (whereas literal L5975 requires cofinal o(R_j^(45/32)), strictly stronger
  by 11/32 in the exponent). Moreover D_pre = O(R^(5/4)), and failure of L529
  forces D_post = Omega_w(R^(7/4)) on every sufficiently large dyadic scale
  (for any fixed fertile unbounded target w).
  (b) CRITICAL CELL MOMENT t_* AND POST-HANDOFF LOCALIZATION:
  (b1) Zero-import critical moment: the unique root in (0, 1) of
  2^(-t) + (3 Q / 2)^t - 1 - Q^t = 0 is
      t_* = 0.90291408909774520724... .
  For every L5444 cell of length b in {1, 2, 3, 4}, the limiting mean drift
  D(t)/2^b is strictly negative for all 0 < t < t_* (with D(0) = 0, and at
  t = t_*, D(t_*) <= 0 for b = 1 and D(t_*) < 0 for b in {2, 3, 4}), while
  all four cell lengths admit strictly positive limiting drift at
  t in {19/20, 49/50, 99/100}.
  (b2) Original-schedule localization (zero Subspace Theorem): setting
  alpha_* = 3 t_* / log_2(1 + 3^(t_*)) = 1.436116553606429884... (> 43/30)
  and tau_* = K_* + 3/(sigma - 1) = 9.947375553360..., if L529 fails then
  for every fixed tau < tau_* an Omega_w(R^(7/4)) amount of positive
  post-handoff quarter-power charge occurs in blocks starting above
  c_w R^(alpha_*) and finishing after tau log_2 R shortcuts (where c_w > 0
  depends on a fixed fertile unbounded target w). Imposing k^2(W - a) <= a
  on a modified schedule lifts the starting height to c_w R^(3/2) without the
  Subspace Theorem.
  (b3) Optional dual-spectral occupation refinement: under occupation
  exponent 1 - eta with eta >= 81410/10^6, starts with v <= R^(37/25)
  = R^(1.48) and F/v <= R^(1/125) contribute at most
  O(R^(1 + 6746783/2500000)) = o(R H^(9/10)).
  (c) ZERO-IMPORT ALL-SCALE TILTED-ROOT CONSTANT: Let U be the set of starts
  with unbounded T-orbit, F(z) = min_(j >= 0) T^j(z),
  R_c = {odd z >= 1 : T^j(z) >= 2^(-c j) z for all j >= 0}, and
      S_c^U(B; infinity) = sum_(z in R_c cap U, 3 nmid z, F(z) > B) 1/z.
  If an unbounded 3x + 1 orbit exists, then for every sufficiently large B,
      (B + 1) S_(1/16)^U(B; infinity) > 2 + 1 / (3 * 2^161).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L5438
  - L5444
  - L5447
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_proof|_proof]]: Complete proof of L13733: complete climber asymptotics A_theta(R) = R^theta u(R) + o(R^(1 + theta)) and L5975 => L529 <=> cofinal A(R) = o(R^(7/4)), pre/post-handoff decomposition, critical cell moment t_* = 0.90291408909774520724... (b = 1..4) and alpha_* = 1.436116553606429884... post-handoff localization, optional R^1.48 occupation refinement, and 398-step shadow-word proof of (B + 1) S_(1/16)^U(B; infinity) > 2 + 1/(3 * 2^161).

[[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence/_index|evidence/]]: Pure-Python 60-digit mpmath.iv and exact integer/rational verification
suite for L13733 checking tau_* = 9.947375553360...,
t_* = 0.90291408909774520724..., alpha_* = 1.436116553606429884... > 43/30,
exact b = 1..4 directed drift bounds at t = 903/1000 and 12/12 positive
drift witnesses at t in {19/20, 49/50, 99/100}, D''(t) > 0, the 398-step
3y - 1 shadow trajectory of 16635905, and the R^1.48 dyadic exponent.

***

**Establishes the complete climber asymptotic
$A_\theta(R) = R^\theta u(R) + o(R^{1 + \theta})$ (zero Subspace Theorem,
Vandehey-free), yielding the exact relation
[[theory/models_computation/moving_scale_hubs/L5975_complete_maximal_bound/_index|L5975]]
$\Longrightarrow$
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
$\Longleftrightarrow [\exists\text{ dyadic } R_j \to \infty : A(R_j) = o(R_j^{7/4})]$
(with literal `L5975`'s cofinal $o(R_j^{45/32})$ strictly stronger by
$11/32$), pins the exact critical `L5444` cell moment
$t_* = 0.90291408909774520724...$ proving an $\Omega_w(R^{7/4})$
post-handoff charge in blocks starting above $c_w R^{1.436116553606429884...}$
and finishing after $\tau\log_2 R$ shortcuts for every fixed
$\tau < 9.947375553360...$, and proves the zero-import all-scale
tilted-root bound
$(B + 1) S_{1/16}^U(B; \infty) > 2 + \frac{1}{3\cdot 2^{161}}$.**

## Statement

Use the shortcut map $T$ on $\mathbb{Z}_{\ge 1}$, $\sigma = \log_2 3$,
$K_* = (1 - \sigma/2)^{-1} = 4.818841679306...$, $Q = (500/493)^4$, dyadic
scale $R = 2^k$, upper barrier $H = R^3$, and the
[[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]]
moving-scale cell schedule. Stop a source $1 \le n < R$ at its exit above $H$
or at the minimum of its internal cycle. Let
$u(R) = \#\{1 \le n < R : n \text{ has unbounded } T\text{-orbit}\}$,
$N(R, Z) = \#\{1 \le n < R : \sup_{j \ge 0} T^j(n) \ge Z\}$, and for
$0 < \theta \le 1$ set $s = \theta/3$, let $Q_j^{(s)}$ be the sum at cut $j$
of live $v^s$ and frozen $H^s$ (killed labels worth $0$), and define

$$
A_\theta(R) = \max_{j \ge 1}\bigl(Q_j^{(s)} - Q_1^{(s)}\bigr)_+,
\qquad
A(R) = A_{3/4}(R).
$$

At $s = 1/4$, split positive residual charges according to whether their
block starts before or after the handoff threshold (the first visit to
$\le B = 2^{\lfloor k/4 \rfloor}$ or completion of a heavy descent head) into
pre-handoff charge $D_{\mathrm{pre}}$ and post-handoff charge
$D_{\mathrm{post}}$.

- **(a) Complete climber asymptotics and relaxed `L529` equivalence (Vandehey-free, zero Subspace Theorem).**
  Relative to
  [[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|L5438]],
  [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]],
  [[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_index|L5447]],
  and the Vandehey-free entropy-route sections
  [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s07_inverse_words_transport|s07]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
  and subsections `s14.1`–`s14.3` of
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
  (zero `s14.4` / `L13549`),

  $$
  N(R, R g(R)) = u(R) + o(R) \quad (g(R) \to \infty),
  \qquad
  A_\theta(R) = R^\theta u(R) + o(R^{1 + \theta}) \quad (0 < \theta \le 1).
  $$

  In particular $A(R) = R^{3/4} u(R) + o(R^{7/4})$, so

  $$
  \mathrm{L5975}
  \ \Longrightarrow\
  \mathrm{L529}
  \ \Longleftrightarrow\
  \bigl[\exists\text{ dyadic } R_j \to \infty : A(R_j) = o(R_j^{7/4})\bigr],
  $$

  where literal
  [[theory/models_computation/moving_scale_hubs/L5975_complete_maximal_bound/_index|L5975]]
  asks for a cofinal dyadic sequence with $A(R_j) = o(R_j^{45/32})$ (strictly
  stronger by $11/32$ in the exponent). Moreover $D_{\mathrm{pre}} = O(R^{5/4})$,
  and failure of
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
  forces $D_{\mathrm{post}} = \Omega_w(R^{7/4})$ on every sufficiently large
  dyadic scale.

- **(b) Critical cell moment $t_*$ and post-handoff localization.**
  - *(b1) Exact critical cell moment (zero-import):* The unique root in
    $(0, 1)$ of $2^{-t} + (3 Q / 2)^t - 1 - Q^t = 0$ is
    $t_* = 0.90291408909774520724...$. For every `L5444` cell of length
    $b \in \{1, 2, 3, 4\}$, the limiting mean drift $D(t)/2^b$ is strictly
    negative for all $0 < t < t_*$ (with $D(0) = 0$, $D(t_*) \le 0$ for
    $b = 1$, and $D(t_*) < 0$ for $b \in \{2, 3, 4\}$), while all four cell
    lengths admit strictly positive limiting drift at
    $t \in \{19/20, 49/50, 99/100\}$.
  - *(b2) Original-schedule localization (zero Subspace Theorem):* With
    $\alpha_* = 3 t_* / \log_2(1 + 3^{t_*}) = 1.436116553606429884... > 43/30$
    and $\tau_* = K_* + 3/(\sigma - 1) = 9.947375553360...$, failure of
    `L529` forces an $\Omega_w(R^{7/4})$ amount of positive post-handoff
    quarter-power charge in blocks starting above $c_w R^{\alpha_*}$ and
    finishing after $\tau\log_2 R$ shortcuts for every fixed $\tau < \tau_*$
    (where $c_w > 0$ depends on a fixed fertile unbounded target $w$).
    Imposing $k^2(W - a) \le a$ on a modified schedule lifts the starting
    height to $c_w R^{3/2}$ without the Subspace Theorem.
  - *(b3) Segregated dual-spectral occupation refinement:* Under an
    occupation bound $O(V^{1 - \eta})$ with $\eta \ge 81410/10^6$, starts
    with $v \le R^{37/25} = R^{1.48}$ and $F/v \le R^{1/125}$ contribute at
    most $O(R^{1 + 6746783/2500000}) = o(R H^{9/10})$.

- **(c) Zero-import all-scale tilted-root constant.**
  Let $U$ be the set of starts with unbounded $T$-orbit,
  $F(z) = \min_{j \ge 0} T^j(z)$,
  $\mathcal{R}_c = \{\text{odd } z \ge 1 : T^j(z) \ge 2^{-c j} z \text{ for all } j \ge 0\}$,
  and

  $$
  S_c^U(B; \infty) = \sum_{\substack{z \in \mathcal{R}_c \cap U \\ 3 \nmid z,\ F(z) > B}} \frac{1}{z}.
  $$

  If an unbounded $3x + 1$ orbit exists, then for every sufficiently large $B$,

  $$
  (B + 1) S_{1/16}^U(B; \infty) > 2 + \frac{1}{3\cdot 2^{161}}.
  $$

The complete proof is on [the proof page](_proof.md).

## What it says

Pins the exact asymptotic size of the moving-scale climber functional:
$A(R) = R^{3/4} u(R) + o(R^{7/4})$, so a cofinal dyadic bound
$A(R_j) = o(R_j^{7/4})$ is unconditionally equivalent to full `L529` (no
divergent Collatz orbit), while literal `L5975` ($o(R_j^{45/32})$) is a
strictly stronger sufficient condition (by $11/32$ in the exponent). If
`L529` fails, an $\Omega_w(R^{7/4})$ amount of positive post-handoff
quarter-power charge occurs in deep blocks starting above
$c_w R^{1.436116553606429884...}$ and finishing after $\tau\log_2 R$
shortcuts for every fixed $\tau < 9.947375553360...$. Clause (c) strengthens
the elementary baseline $(B + 1) S_{1/16}^U(B; \infty) \ge 2$ on unbounded
orbits by an explicit strictly positive constant $\frac{1}{3\cdot 2^{161}}$
at every large scale.

## What it does not give

- Does not prove `L5975`, `L529`, or the converse implication
  `L529` $\Longrightarrow$ `L5975` (a bounded-orbit sequence with
  $u = 0$ and $A(R) = R^{3/2}$ satisfies $o(R^{7/4})$ yet fails `L5975`'s
  $o(R^{45/32})$ rate).
- Does not localize the entire post-handoff charge or attain the endpoint
  time $\tau_*$; reaching starting height $c_w R^{3/2}$ on the unmodified
  `L5444` schedule without an extra wide-cell hypothesis remains open.

## What was on file and what is new

- **On file:** `L5438`, `L5444`, and `L5447` set up the moving-scale hub
  and adaptive residual consumer machinery aimed at open `L5975`.
- **New here:** exact complete-climber identity
  $A_\theta(R) = R^\theta u(R) + o(R^{1 + \theta})$ and the sharp relation
  `L5975` $\Longrightarrow$ `L529` $\Longleftrightarrow [\exists R_j \to \infty : A(R_j) = o(R_j^{7/4})]$;
  exact critical cell moment $t_* = 0.90291408909774520724...$ across
  $b \in \{1, 2, 3, 4\}$ and $R^{\alpha_*}$ ($1.436116...$) /
  $\tau_* = 9.947375...$ post-handoff localization; optional $R^{1.48}$
  occupation refinement; and the zero-import all-scale tilted-root constant
  $2 + \frac{1}{3\cdot 2^{161}}$.

## Standing

Proved, tier 0 (author-recorded). Zero Alpöge premises, zero Vandehey
imports (uses only Vandehey-free `s02`, `s04`, `s07`, `s08`, and
`s14.1`–`s14.3`, zero `s14.4`, zero `L13548`/`L13549`), and zero Subspace
Theorem in Clauses (a), (b1), (b2), and (c) (Clauses (b1) and (c) are 100%
zero-import).

**Dependency roles.**

- [[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|L5438]],
  [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]],
  and
  [[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_index|L5447]]:
  supply the moving-scale hub schedule and residual consumer.

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Determine whether unmodified `L5444` wide-cell weights satisfy
  $\sum w(M + 1) = o(R H)$ to push original-schedule localization to $R^{3/2}$.
