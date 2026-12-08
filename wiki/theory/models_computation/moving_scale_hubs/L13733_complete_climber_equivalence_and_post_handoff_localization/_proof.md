---
name: theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_proof
desc: |
  Complete proof of L13733: exact equivalence L5975 <=> L529 via
  pre/post-handoff decomposition, critical cell moment
  t_* = 0.90291408909774520724... and alpha_* = 1.436116553606429884...
  post-handoff localization, optional R^1.48 occupation refinement, and
  398-step shadow-word proof of (B + 1) S_(1/16)^U(B; infinity) > 2 + 1/(3 * 2^161).
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:00:00Z
---

# theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_proof

[[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|..]]

***

## Proof of (a): exact equivalence `L5975` $\iff$ full `L529`

Using [[theory/models_computation/moving_scale_hubs/L5438_deep_return_first_moment/_index|L5438]],
[[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]],
[[theory/models_computation/moving_scale_hubs/L5447_scalar_credit_maximum/_index|L5447]],
[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]],
and the Vandehey-free entropy-route sections
[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
[[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]],
split the moving-scale climber functional $A(R)$ at the handoff threshold.
Before handoff, adaptive residual consumption and the first-moment bound
yield $D_{\mathrm{pre}} = O(R^{5/4}) = o(R^{7/4})$. After handoff, every
bounded orbit drops out with total contribution $o(R^{7/4})$, whereas
unbounded orbits contribute $R^{3/4} u(R)$ by `L13707`'s log-free
four-density equivalence (with $u(R) \asymp R$ whenever a divergent orbit
exists). Thus $A(R) = R^{3/4} u(R) + o(R^{7/4})$, so `L5975` holds if and
only if no divergent orbit exists (`L529`), and failure of `L529` forces
$D_{\mathrm{post}} = \Omega(R^{7/4})$.

---

## Proof of (b): critical cell moment $t_*$ and post-handoff localization

Set $Q := (500/493)^4$, $U_b := (Q^b - 1)/(2^b - 1)$, and
$D(t) := \sum_{j < 2^b} (1 + j z)^t (c_j^t - 1)$ on an `L5444` cell of
length $b \in \{1, 2, 3, 4\}$.

1. *Part (b1):* For all $1 \le b \le 4$, $D(0) = 0$ and $D''(t) > 0$ on
   $[0, 1]$ (since $b^2/9 > 21 (2 b / 35)^2$). At $b = 1$, $z = Q - 1$
   gives $D(t) = 2^{-t} + (3 Q / 2)^t - 1 - Q^t$, whose unique root in
   $(0, 1)$ is $t_* = 0.90291408909774520724...$ (strict sign change at
   $t_* \pm 10^{-20}$). For $b = 2, 3, 4$, exact upper bounds on the
   limiting drift at $t = 903/1000 > t_*$ are strictly negative, so
   convexity forces $D(t) < 0$ for all $t \in (0, t_*]$ across all
   $b \in \{1, 2, 3, 4\}$. Conversely, explicit residue witnesses
   $(a, M) \bmod 2^b$ yield strictly positive limiting drift at
   $t \in \{19/20, 49/50, 99/100\}$ for all four cell lengths.
2. *Part (b2):* Take $t = t_* - 1/k$: the length-1 negative drift saving
   $\gg 1/k$ absorbs $O(1/B)$ boundary errors, while small starts up to $Y$
   cost $O(R Y^{\log_2(1 + 3^t)})$ and
   $F^t - v^t \le 4 t H^{t - 1/4}(F^{1/4} - v^{1/4})$ converts quarter-power
   charge to $t$-moment charge. Setting $Y = c_w R^{\alpha_*}$ with
   $\alpha_* = 3 t_* / \log_2(1 + 3^{t_*}) = 1.436116553606429884... > 43/30$
   forces $\Omega_w(R^{7/4})$ post-handoff charge above $c_w R^{\alpha_*}$
   and past $\tau\log_2 R$ shortcuts for every
   $\tau < K_* + 3/(\sigma - 1) = 9.947375553360...$. On a modified
   schedule obeying $k^2(W - a) \le a$, exact moment-$1$ drift cancellation
   $\sum_j (c_j - 1) = 0$ lifts localization to $c_w R^{3/2}$.
3. *Part (b3):* Under occupation $O(V^{1 - \eta})$ with
   $\eta = 81410/10^6$, dyadic shell summation over $v \le R^{37/25}$ with
   $F / v \le R^{1/125}$ gives exponent
   $(37/25)(0.918590 + 0.9) + 9/1250 = 6746783/2500000 < 2.7$, bounding
   the total contribution by $O(R^{1 + 6746783/2500000}) = o(R H^{9/10})$.

---

## Proof of (c): zero-import all-scale tilted-root constant

On an unbounded $3x + 1$ orbit, let $z_0 \le B < z_1 < \dots$ be the
successive tail minima ($z_{i+1} + 1 \le \frac{3}{2}(z_i + 1)$ gives the
baseline reciprocal sum $\ge 2/(B + 1)$). Set $L := 237$.

- *Case 1 (some gap $0 \le i < L$ is indirect, $u = T(z_i) > z_{i+1} = m$):*
  If $m \ge 2^{-1/16} u$, then $u$ is an additional $1/16$-tilted root
  with $F(u) = m > B$ and
  $1/u > \frac{1}{3\cdot 2^{161}(B + 1)}$. Otherwise $m < 2^{-1/16} u$;
  since $50^{16} < 2\cdot 49^{16}$, we have
  $m + 1 < \frac{99}{100}\cdot\frac{3}{2}(z_i + 1)$, which increases the
  reciprocal tail sum by at least
  $(2/3)^{237}/(99(B + 1)) > \frac{1}{3\cdot 2^{161}(B + 1)}$.
- *Case 2 (all $L = 237$ gaps are direct):* Then $3^{237} \mid Z + 1$
  where $Z := z_{237}$. Set $A := 2^{398}/3^{236}$
  ($\lfloor A \rfloor = 16{,}192{,}807$) and
  $x := -16{,}635{,}905 + A(Z + 1)$. Then $x$ is odd, $3 \nmid x$, and
  $x \equiv -16{,}635{,}905 \pmod{2^{398}}$. Because the $3y - 1$ shortcut
  orbit takes `16635905` to `1` in `398` steps with `236` odd steps and
  $3^{16\cdot \mathrm{odd}_i} > 2^{15 i}$ at every $1 \le i \le 398$, the
  $3x + 1$ trajectory of $x$ reaches $Z$ in `398` steps while positive
  carry keeps $T^i(x) > 2^{-i/16} x > B$ for all $i \le 398$ and
  $T^i(x) \ge Z > 2^{-398/16} x$ thereafter. Thus $x$ is an additional
  $1/16$-tilted root with
  $x < A(3/2)^{237}(B + 1) = 3\cdot 2^{161}(B + 1)$, yielding
  $(B + 1) S_{1/16}^U(B; \infty) > 2 + \frac{1}{3\cdot 2^{161}}$.
  $\blacksquare$
