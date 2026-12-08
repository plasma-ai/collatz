---
name: theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization
desc: |
  Exact unconditional equivalence between the complete maximal bound L5975
  and full L529 (A(R) = R^(3/4) u(R) + o(R^(7/4))), pre-handoff O(R^(5/4))
  vs post-handoff Omega(R^(7/4)) localization above R^(1.436116...) after
  9.947375... log_2 R shortcuts via exact critical cell moment
  t_* = 0.90291408909774520724..., and zero-import all-scale tilted-root
  constant (B + 1) S_(1/16)^U(B; infinity) > 2 + 1/(3 * 2^161).
tags: []
sources: []
id: L13733
statement: |
  Use the shortcut map T on Z_(>= 1), sigma = log_2 3, K_* = 1/(1 - sigma/2)
  = 4.818841679306..., Q = (500/493)^4, and the moving-scale climber
  functional A(R) and L5444 cell schedule.
  (a) EXACT EQUIVALENCE L5975 <=> FULL L529: Relative to L5438, L5444,
  L5447, L13707, and the Vandehey-free entropy-route sections s02, s04,
  s08, s14 (zero Subspace Theorem), the complete climber functional obeys
      A(R) = R^(3/4) u(R) + o(R^(7/4)),
  where u(R) tracks the unbounded-orbit mass. Consequently, the open
  complete maximal bound L5975 is unconditionally equivalent to full L529
  (no divergent Collatz orbit), with pre-handoff charge D_pre = O(R^(5/4))
  and failure of L529 forcing post-handoff charge D_post = Omega(R^(7/4)).
  (b) CRITICAL CELL MOMENT t_* AND POST-HANDOFF LOCALIZATION:
  (b1) Zero-import critical moment: the unique root in (0, 1) of
  2^(-t) + (3 Q / 2)^t - 1 - Q^t = 0 is
      t_* = 0.90291408909774520724... .
  Every L5444 cell of length b in {1, 2, 3, 4} has strictly negative
  limiting drift for t < t_*, while all four cell lengths admit positive
  limiting drift at t in {19/20, 49/50, 99/100}.
  (b2) Original-schedule localization (zero Subspace Theorem): setting
  alpha_* = 3 t_* / log_2(1 + 3^(t_*)) = 1.436116553606429884... (> 43/30)
  and tau_* = K_* + 3/(sigma - 1) = 9.947375553360..., failure of L529
  forces Omega_w(R^(7/4)) positive post-handoff quarter-power charge in
  blocks starting above c_w R^(alpha_*) and finishing after tau log_2 R
  shortcuts for every fixed tau < tau_*. Imposing k^2(W - a) <= a on a
  modified schedule lifts localization to c_w R^(3/2) without the Subspace
  Theorem.
  (b3) Optional dual-spectral occupation refinement: under occupation
  exponent 1 - eta with eta >= 81410/10^6, starts with v <= R^(37/25)
  = R^(1.48) and F/v <= R^(1/125) contribute at most
  O(R^(1 + 6746783/2500000)) = o(R H^(9/10)).
  (c) ZERO-IMPORT ALL-SCALE TILTED-ROOT CONSTANT: If an unbounded 3x + 1
  orbit exists, then for every sufficiently large B,
      (B + 1) S_(1/16)^U(B; infinity) > 2 + 1 / (3 * 2^161).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L5438
  - L5444
  - L5447
  - L13707
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:00:00Z
---

# theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization

[[theory/models_computation/moving_scale_hubs/_index|..]]

[[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_proof|_proof]]: Complete proof of L13733: exact equivalence L5975 <=> L529 via pre/post-handoff decomposition, critical cell moment t_* = 0.90291408909774520724... and alpha_* = 1.436116553606429884... post-handoff localization, optional R^1.48 occupation refinement, and 398-step shadow-word proof of (B + 1) S_(1/16)^U(B; infinity) > 2 + 1/(3 * 2^161).

[[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/evidence/_index|evidence/]]: Pure-Python 60-digit mpmath.iv and exact integer/rational verification suite for L13733 checking tau_* = 9.947375553360..., t_* = 0.90291408909774520724..., alpha_* = 1.436116553606429884... > 43/30, D''(t) > 0, the 398-step 3y - 1 shadow trajectory of 16635905, and the R^1.48 dyadic exponent.

***

**Establishes the exact unconditional equivalence
[[theory/models_computation/moving_scale_hubs/L5975_complete_maximal_bound/_index|L5975]]
$\iff$ full
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]
($A(R) = R^{3/4} u(R) + o(R^{7/4})$, zero Subspace Theorem), pins the
exact critical `L5444` cell moment $t_* = 0.90291408909774520724...$
localizing post-handoff charge above $c_w R^{1.436116553606429884...}$
after $9.947375553360...\log_2 R$ shortcuts (and past $R^{1.48}$ under
optional occupation), and proves the zero-import all-scale tilted-root
bound $(B + 1) S_{1/16}^U(B; \infty) > 2 + \frac{1}{3\cdot 2^{161}}$.**

## Statement

Use the shortcut map $T$ on $\mathbb{Z}_{\ge 1}$, $\sigma = \log_2 3$,
$K_* = (1 - \sigma/2)^{-1} = 4.818841679306...$, $Q = (500/493)^4$, and
the moving-scale climber functional $A(R)$ and
[[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]]
cell schedule.

- **(a) Exact equivalence `L5975` $\iff$ full `L529` (zero Subspace Theorem).**
  Relative to
  [[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|L5438]],
  [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]],
  [[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_index|L5447]],
  [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]],
  and the Vandehey-free entropy-route sections
  [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]],

  $$
  A(R) = R^{3/4} u(R) + o(R^{7/4}).
  $$

  Hence the open complete maximal bound
  [[theory/models_computation/moving_scale_hubs/L5975_complete_maximal_bound/_index|L5975]]
  is unconditionally equivalent to full
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]], with
  pre-handoff charge $D_{\mathrm{pre}} = O(R^{5/4})$ and failure of `L529`
  forcing post-handoff charge $D_{\mathrm{post}} = \Omega(R^{7/4})$.

- **(b) Critical cell moment $t_*$ and post-handoff localization.**
  - *(b1) Exact critical cell moment (zero-import):* The unique root in
    $(0, 1)$ of $2^{-t} + (3 Q / 2)^t - 1 - Q^t = 0$ is
    $t_* = 0.90291408909774520724...$. Every `L5444` cell of length
    $b \in \{1, 2, 3, 4\}$ has strictly negative limiting drift for
    $t < t_*$, while all four cell lengths admit positive limiting drift at
    $t \in \{19/20, 49/50, 99/100\}$.
  - *(b2) Original-schedule localization (zero Subspace Theorem):* With
    $\alpha_* = 3 t_* / \log_2(1 + 3^{t_*}) = 1.436116553606429884... > 43/30$
    and $\tau_* = K_* + 3/(\sigma - 1) = 9.947375553360...$, failure of
    `L529` forces $\Omega_w(R^{7/4})$ positive post-handoff quarter-power
    charge in blocks starting above $c_w R^{\alpha_*}$ and finishing after
    $\tau\log_2 R$ shortcuts for every fixed $\tau < \tau_*$. Imposing
    $k^2(W - a) \le a$ on a modified schedule lifts localization to
    $c_w R^{3/2}$ without the Subspace Theorem.
  - *(b3) Segregated dual-spectral occupation refinement:* Under an
    occupation bound $O(V^{1 - \eta})$ with $\eta \ge 81410/10^6$, starts
    with $v \le R^{37/25} = R^{1.48}$ and $F/v \le R^{1/125}$ contribute at
    most $O(R^{1 + 6746783/2500000}) = o(R H^{9/10})$.

- **(c) Zero-import all-scale tilted-root constant.** If an unbounded
  $3x + 1$ orbit exists, then for every sufficiently large $B$,

  $$
  (B + 1) S_{1/16}^U(B; \infty) > 2 + \frac{1}{3\cdot 2^{161}}.
  $$

The complete proof is on [the proof page](_proof.md).

## What it says

Closes the moving-scale climber equivalence: proving `L5975` is neither
stronger nor weaker than proving full `L529` (no divergent Collatz orbit),
and isolates the entire post-handoff charge $D_{\mathrm{post}} = \Omega(R^{7/4})$
to deep blocks starting above $c_w R^{1.436116...}$ after
$9.947375...\log_2 R$ shortcuts. Clause (c) strengthens the elementary
baseline $(B + 1) S_{1/16}^U(B; \infty) \ge 2$ on unbounded orbits by an
explicit strictly positive constant $\frac{1}{3\cdot 2^{161}}$ at every
large scale.

## What it does not give

- Does not prove `L5975` or `L529`.
- Reaching $c_w R^{3/2}$ localization on the unmodified `L5444` schedule
  without an extra wide-cell hypothesis remains open.

## What was on file and what is new

- **On file:** `L5438`, `L5444`, and `L5447` set up the moving-scale hub
  and adaptive residual consumer machinery aimed at open `L5975`.
- **New here:** exact equivalence `L5975` $\iff$ `L529`; exact critical
  cell moment $t_* = 0.90291408909774520724...$ and $R^{\alpha_*}$
  ($1.436116...$) / $9.947375...\log_2 R$ localization; optional $R^{1.48}$
  occupation refinement; and the zero-import all-scale tilted-root constant
  $2 + \frac{1}{3\cdot 2^{161}}$.

## Standing

Proved, tier 0 (author-recorded). Zero Alpöge premises, zero Vandehey
imports (`L13548`/`L13549` are NOT used), and zero Subspace Theorem in
Clauses (a), (b1), (b2), and (c) (Clauses (b1) and (c) are 100%
zero-import).

**Dependency roles.**

- [[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|L5438]],
  [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]],
  and
  [[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_index|L5447]]:
  supply the moving-scale hub schedule and residual consumer.
- [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]]:
  supplies the log-free four-density equivalence and tilted-head transfer.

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
