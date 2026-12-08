---
name: theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_proof
desc: |
  Complete proof of L13708: joint Group-1/2 fine-piece spectral
  allocation and depth-14 Base-2 order-12 row yielding 0.917494
  occupation and B^(-0.082506) log-free all-X natural density, 14-state
  light-drop-monotone guarded clock (< 15.513 < 16), 8-case scalar
  pretest schedule for protected E_(2, 3) <= 0.978975 and ordered
  first-exit 0.072 h, two-window variable-order stopping (K = 42, 224),
  balanced-batch 697/2304 chord bound, and zero-import single-peak
  obstruction.
tags: []
sources: []
created: 2026-12-08T15:05:00Z
updated: 2026-12-08T15:05:00Z
---

# theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_proof

[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|..]]

***

## Proof of (a): joint Group-1/2 allocation, occupation `0.917494`, and density `B^(-0.082506)`

### Part (i): local head bound `0.917494 + 0.587 d_0`

Fix horizon $L = 1.756$, arch total target $A = 0.205$, and ratio
$\rho = 205 / 1551$. Endpoint-minimum arch selection with $18$ erasures
produces disjoint arches of total length $u \in [0.204999, 0.205]$,
total variation $D = \sum |\Delta_j| \le \rho(b - 2 m)$, and per-arch
slope $|\Delta_j| / u_j \le (b - 2 m) / (L - A)$. Place all selected
arches into Group 1 with joint retention probability $q = 1/12$,
omission weight $t_A = 11/12$, budget $B_0 = 0.756$, and remaining
fine length $v = L - u$.

In a regular cell of density $p$, set $c := \max(1, \alpha p)$ and
$r := \min(1, \alpha p) / c$. Assign separate fine-piece fractions
$x_{1 k}, x_{2 k} \ge 0$ to Group 1 and Group 2 at spectral order $k$
subject to $\sum_k x_{g k} \le r$ ($g \in \{1, 2\}$) and
$\sum_{g, k} x_{g k} \le 1$, imposing the three fine budgets

$$\mathbb{E}\sum_k c\, t_k x_{1 k} \le \frac{B_0 - t_A u}{v}, \qquad \mathbb{E}\sum_k c\, (t_k - q) x_{1 k} \le \frac{t_A(B_0 - u)}{v}, \qquad \mathbb{E}\sum_k c\, t_k x_{2 k} \le \frac{B_0}{v}.$$

Retaining all arches together with probability $q = 1/12$ and scaling
Group-1 conditional fine omission probabilities by
$\gamma = 11 s / (W - O) \in (0, 1]$ whenever $O > B_0 - u$ preserves
every piece's marginal retention $1 - t_k$ identically while meeting
budget $\le B_0$ in every realization of both groups
([[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
Lemma 2.1). Decomposing any finite density law into mean-$P$ two-atom
laws ($P = 63092975/10^8 < \theta$) plus unmatched single atoms with
credit $\Phi(z) = \min(0.31 z, 0.72 z)$, exact fraction-free GMP dual
simplex across `27,190` crossing boxes plus `4` and `19` single-density
boxes certifies target $R = 52652812/10^8$ (flat cost $\le 0.917499$
with the prior order-12 row `0.491970`). Incorporating the depth-14
Base-2 order-12 spectral row (`41/25 -> 3692184807 / 10^9`, giving
$S_{12}(\theta) = 0.4919454588... < 0.4919455$) saves strictly more
than $0.204999(0.491970 - 0.4919455) > 0.000005$, lowering the flat
head cost to `0.917494` with strict exponential reserve at $d_0 = 0$.
The drift excess obeys
$D + (a - \kappa)\Delta - a b \le (a + t) d_0 < 0.587 d_0$
($a \in \{0.31/\alpha, 0.72/\alpha\}$, positive ternary width for
$d_0 \le 0.15$).

### Parts (ii) and (iii): occupation and log-free all-$X$ natural density

Using Part (i)'s strict reserve at $d_0 = 0$, the shell induction of
[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
($A(h) \le A(h - 1) + O(h) + 2^{(0.917494 - c) h} + O(h) A(\lceil (1 - \varepsilon) h \rceil)$)
yields distinct-segment occupation $O_d(V^{0.917494})$ and full-floor
$24 h$-survivor count $O_d(2^{0.917494 h})$ for $d \in \{-1, 1, 5\}$.
Applying the inverse-packing equivalence of
[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]]
(using the author-recorded `entropy_route/s02, s04, s08, s14` pages
without invoking `L13548`'s `L13549` routing theorem) and summing over
geometric shells $B < z \le 4 X$ proves
$E_d(X, B) \ll_d X B^{-0.082506}$ for all $X, B \ge 1$.

---

## Proof of (b): unified fixed-floor `1 - 0.082506 tau` and guarded count `0.958748`

Apply short-prefix heavy-parent predecessor tiling with
$b_* = 0.082506$, $C_* = 0.587$, $p = 0.58$, and $e = 0.018$. The
exact integer inequality $(29^{29} 21^{21})^{500} 2^{24550} > 50^{25000}$
certifies $1 - H_2(0.58) > 0.018$. Tracking $z = b_* + E / x$
(strictly increasing on both light and heavy drops) compares every
trajectory against the exact 14-state sequence $(X_j, Z_j)$ defined by
$E_j = e(1 - X_j)$ and $X_{j+1} = X_j - ((b_* - e) X_j + e)/C_*$,
whose upward-rounded sum is at most `5451578319 / 10^9`. Across all
$s \in [0, 1]$, the all-floor odd clock is bounded by

$$14 c s + (1 - s)\!\left(c \cdot 5.451578319 + \frac{0.58}{1 - 0.58(1.584963)}\right) \;<\; 15.513 \;<\; 16$$

(`15.512504` at $s = 1$, `13.225747` at $s = 0$), proving
$d_\tau \le 1 - 0.082506\tau$ for every $0 < \tau < 1$ and
$N(H) \le C H^3 2^{0.958748 H}$ (asymptotic exponent `0.958747`) at
half floor via
[[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528(a)]]
and
[[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537]].

---

## Proof of (c): protected `E_(2, 3) <= 0.978975` and ordered first-exit `0.072 h`

Using the 1,600-cell scalar projection hull ($Q = 5000$,
$|H_2''| < 40$ on $[0.32, 0.95]$, exterior bound $3 - 2 L$ for
$\lambda > 3/2$), an 8-case translated scalar pretest schedule (scale
`2115/5000`, heavy pretest discount `71/10000` at
`2883/5000 < 1 - 2115/5000`) achieves saving $> 0.021025 H$ at every
failing state with exact branch clocks
`144701463050 / 50000000000 = 2.894029261 < 3` and
`149936247700 / 50000000000 = 2.998724954 < 3`, proving
$E_{2, 3} \le 0.978975$. Shared-price ordered-mean optimization over
all 1,847 time cells yields ordered first-exit head `<= 0.9099276075`
at `0.072 h` (cell `960`), giving pullback
`763971043 / 800000000 = 0.95496380375 < 0.955`.

---

## Proof of (d): two-window stopping, balanced arches, and single-peak obstruction

1. **Two-window negative variation:** Cascading variable-order
   Schedules I (`(0.91011, 0.39710, 0.1129)`) and II
   (`(0.908208, 0.45031, 0.034)`, incorporating the depth-14 order-12
   row) obeys $f \le C a - M s$ ($s < 0$) and $f \le C a - m s$
   ($s \ge 0$) across all cuts. Charging two consecutive windows
   (stopping the second at progress $1 + b$, discarding positive
   credit) forces
   $N_1 + N_2 \ge (T - C + m b)/q + \max(0, (T - C_0(1 + b))/M_0)$,
   minimized at $b = T / C_0 - 1$ strictly above $1/K$ for
   `(K = 42, T = 0.9159799)` and `(K = 224, T = 0.9099999)` with total
   duration $< 4$.
2. **Balanced arches and freely-placed returns:** When zero-gain
   arches pack into 12 equal batches per group (total length $u$),
   deterministic omitted arch width $\frac{11}{12} u$ preserves scalar
   fine budget $g = 8297/9726$ at horizon
   $L(u) = (2 + (11/12 - g) u)/(2 - g)$ and fine cost
   $R_* = 8539329/16210000$, yielding head `< 0.917216, 0.915812, 0.914408`
   at $u = 1/4, 1/2, 3/4$. For protected paths on $[0, 24/13]$
   returning to $0$ at both ends with all positive components of length
   $\le m$, cutting at first zeros at lag $\ge \eta$ gives arches of
   length $\le M = m + \eta$, greedily balanced into 12 batches per
   group (batch range $\le M$). Applying the positive-part chord
   inequality $\mathbb{E}(c + X)_+ \le (M + c)^2 / (4 M)$ (for zero-mean
   $X$ supported on an interval of length $M$, with $|a| \le 11 M / 24$)
   bounds fiber excess by $M / 4 + a^2 / (4 M) \le \frac{697}{2304} M$;
   sending $\eta \downarrow 0$ yields head $\le b_0 + \frac{697}{2304} m$
   ($b_0 < 0.908249415$, pullback `< 0.955` at $m = 1/175$).
3. **Zero-import single-peak obstruction:** On
   $B(t) = \min(t, L - t)/4$, every subinterval lying wholly on one
   side of $L/2$ has $|\Delta_j| = u_j / 4$, while at most one piece
   straddles $L/2$ (contributing length $\le w$), so any disjoint
   family of total length $u$ and max piece length $w$ satisfies
   $\sum |\Delta_j| \ge (u - w)/4$ despite $b = m = 0$. $\blacksquare$
