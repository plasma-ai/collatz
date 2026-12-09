---
name: theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/_proof
desc: |
  Complete proof of L13741: physical-shell obstructions to L13709(d) on
  3x - 1, 3x + 5, hypothetical nontrivial 3x + 1 cycles (via Vandehey-free
  s02/s04/s08/s14.1-14.3), shifted 3x + 1 intervals (L13538(c)), and k = 2
  marginal-window walls (L13735(f)(2)), plus the zero-import post-handoff
  singleton concentration witness v = 2^(h+1) - 1 for L13733(a)-(b).
tags: []
sources: []
created: 2026-12-09T02:30:00Z
updated: 2026-12-09T08:21:53Z
---

# theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/_proof

[[theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/_index|..]]

***

## Proof of (a): Physical-shell obstructions to `L13709(d)`

Throughout, $\sigma = \log_2 3$, $p = 1/\sigma$, $\eta = 1 - H_2(p)$,
$K_* = (1 - \sigma/2)^{-1} = 2/(2 - \sigma) = 4.818841679306418...$, and
$f(q) = q\log_2(2 p) + (1 - q)\log_2(2(1 - p))$. Because
$2 p > 1 > 2(1 - p)$, $f$ is strictly increasing on $[0, 1]$.

### Part (a1): Zero-import $3x - 1$ physical-shell obstruction

On $T_{-1}$, the single start $n = 2^L \in I_L = [2^L, 2^{L+1})$ takes $L$
consecutive even steps $2^L \to 2^{L-1} \to \dots \to 1$, followed by $19 L$
consecutive odd fixed-point steps $1 \to 1$. Hence $s_{20 L}^{(-1)}(2^L) = 19 L$,
and dropping all other nonnegative summands in $I_L$ gives, for every $L \ge 1$,

$$
\Delta_{20, L}^{(-1)}
\ge \frac{1}{L}\log_2\!\left(\frac{1}{2^L} (2(1 - p))^L (2 p)^{19 L}\right)
= \log_2(1 - p) + 19\log_2(2 p)
= 4.937441899093899...,
$$

exceeding `L13709(d1)`'s threshold $20\eta - 1 = 0.000889456233387...$ by
more than $5{,}550$-fold. Meanwhile, by the parity bijection on
$\mathbb{Z}/2^{20 L}\mathbb{Z}$ (valid for every odd carry $c$, including
$c = -1$), the full-period average
$2^{-20 L}\sum_{r = 0}^{2^{20 L} - 1} F_{20 L}^{(-1)}(r) = (p + (1 - p))^{20 L} = 1$
identically, confirming that full-period averaging cannot control the
physical shell $I_L$. (In the (3, +1) shortcut case, this is the parity-vector residue bijection of [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]]; attribution only.)

### Part (a2): Cycle-basin physical-shell obstruction via Vandehey-free `s02`/`s04`/`s08`/`s14.1`–`14.3`

Let $(c, a)$ be either $(5, 19)$ on $T_5$ (where $19 \to 31 \to 49 \to 76 \to 38 \to 19$
is a period-$5$ shortcut cycle with $3$ odd vertices and exact odd density
$K/N = 3/5$) or $(1, a)$ with $a$ an odd vertex on any hypothetical nontrivial
positive $3x + 1$ cycle. In both cases $\gcd(c, 6) = 1$ and $3 \nmid a$
(directly $3 \nmid 19$, and on any $T_1$ cycle every odd vertex $a$ has the
form $(3 a_{\mathrm{prev}} + 1)/2^g$ so $3 \nmid a$). For a nontrivial
positive $3x + 1$ cycle, every odd vertex satisfies $a_j \ge 7$ (since
$1, 2, 3, 4, 5, 6$ all reach the trivial cycle $1 \leftrightarrow 2$), so the
cycle product identity gives
$2^N = \prod_{j=1}^K (3 + 1/a_j) \le (22/7)^K$, forcing
$K/N \ge 1/\log_2(22/7) = 0.6052987746... > 3/5$ (as
$22^3 = 10{,}648 < 10{,}976 = 2^5 \cdot 7^3$).

Invoke the author-recorded Vandehey-free `entropy_route` sections
[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
[[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
and
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
Sections 14.1–14.3 (equations (74) and (79)–(83) only; Sections 14.4–14.8,
Theorem 9.1, `L13549`, and Vandehey are not used). They supply a fixed depth
$q$ ($q = 3{,}561{,}250$), a favorable residue class $y \pmod{3^q}$, and a
constant $\kappa' \in (0, 1/900)$ such that for every residue
$r \equiv y \pmod{3^q}$ and all sufficiently large $d$, the selected
fixed-length final density at depth $d$ and total valuation $s = 2 d$ obeys
$G_{\mathrm{fin}}^{d, 2 d}(r \bmod 3^d) \ge \kappa' \pi_d(2 d)$, where every
selected gap word $w = (g_1, \dots, g_d)$ satisfies $0 < Y_i \le Y_d < 1$ for
all $1 \le i \le d$ (with $L_i = \sum_{j=1}^i g_j$ and
$Y_i = \sum_{j=1}^i 3^{j-1} 2^{-L_j}$). Both facts are proved here directly
from these sections, strictly before Theorem 9.1 or `L13549` enters:

- *Selected-density bound.* Equation (83) of `s14` bounds the full density
  $R_d^{d, 2 d} \ge G_{\mathrm{fin}}^{d, 2 d}$, which is weaker than needed.
  Instead telescope (79), (81), (82), and the final-error estimate
  $\|G_{\mathrm{fin}}^{d, s} - \operatorname{Lift} G_j^{d, s}\|_\infty = o_j(1)\pi_d(s)$
  of `s14` Section 14.3 directly to the selected density
  $G_{\mathrm{fin}}^{d, 2 d}$, with the same choice of $N$ and $d$ that
  precedes (83). This gives
  $G_{\mathrm{fin}}^{d, 2 d}(r \bmod 3^d) \ge \kappa' \pi_d(2 d)$.
- *Offset bound.* Each selected word is $w = u v$, a selected prefix
  $u \in \Gamma_j$ followed by a tail $v$ with $|v| < Q_j$. By `s08` (31) and
  (33), $\operatorname{off}(u) \le 3/4 + 2^{-8}$ and
  $3^{Q_j} \operatorname{wt}(u) < 2^{-8}$, while
  $\operatorname{off}(v) < 3^{|v|} < 3^{Q_j}$. Hence
  $Y_d = \operatorname{off}(u) + \operatorname{wt}(u)\operatorname{off}(v) < 3/4 + 2^{-8} + 2^{-8} < 1$,
  and $Y_i \le Y_d$ since $Y_i$ increases in $i$.

1. **Routing $a$ into the favorable cylinder.** Because $\gcd(a, 3) = \gcd(c, 3) = 1$
   and $2$ is a primitive root modulo $3^{q+1}$
   ($\operatorname{ord}_{3^{q+1}}(2) = 2 \cdot 3^q$), there exists an integer
   $e \ge 1$ solving $2^e a \equiv c(1 + 3 y) \pmod{3^{q+1}}$ with
   $2^e a > 7 c$. Then $b := (2^e a - c)/3 > 2 c$ is a positive odd integer
   satisfying $T_c^e(b) = a$ ($1$ odd step to $2^{e-1} a$ followed by $e - 1$
   even steps) and $3 b \equiv 3 c y \pmod{3^{q+1}}$, hence
   $c^{-1} b \equiv y \pmod{3^q}$.
2. **Inverse-word count at depth $d$, total $2 d$.** Take
   $r := c^{-1} b \pmod{3^d}$ ($r \equiv y \pmod{3^q}$). Each gap word $w$ of
   length $d$ with $L_d = 2 d$ has fair probability $2^{-2 d} = 4^{-d}$, so
   the selected-density bound above yields at least
   $4^d \cdot 3^{-d} G_{\mathrm{fin}}^{d, 2 d}(r \bmod 3^d) \ge \kappa'(4/3)^d \pi_d(2 d) = \kappa'(4/3)^d \binom{2 d - 1}{d - 1} 4^{-d} \gg (4/3)^d / \sqrt{d}$
   selected gap words $w$ of length $d$ with $L_d = 2 d$, $0 < Y_i \le Y_d < 1$,
   and $Y_d \equiv c^{-1} b \pmod{3^d}$.
3. **Positive odd integer starts in at most two dyadic shells.** For each
   such word $w$, set $x_w := (b - c Y_d)(4/3)^d$. By induction on $d$,
   $b - c Y_d \equiv 0 \pmod{3^d}$ implies $x_w \in \mathbb{Z}$, the $2$-adic
   numerator $2^{2 d} b - c \sum_{i=1}^d 3^{i-1} 2^{2 d - L_i}$ is odd (only
   the $i = d$ term $-c \cdot 3^{d-1}$ is odd), and every intermediate odd
   state $x_i = (b - c Y_{d - i}) 2^{L_{d - i}} / 3^{d - i}$ satisfies
   $b - c Y_{d - i} > b - c > b/2 > 0$. Thus $x_w$ is a positive odd integer
   whose forward $T_c$-orbit stays positive, reaches $b$ in exactly
   $L_d = 2 d$ shortcut steps ($d$ odd, $d$ even), and recovers the gap word
   $w$ uniquely; hence distinct words $w$ yield pairwise distinct starts $x_w$.
   Moreover, since $0 < Y_d < 1$ and $b > 2 c$, we have
   $\frac{1}{2} b (4/3)^d < (b - c)(4/3)^d < x_w < b (4/3)^d$,
   an interval of multiplicative width $b/(b - c) < 2$. Hence all
   $\gg (4/3)^d / \sqrt{d}$ distinct starts $x_w$ lie in at most two
   consecutive dyadic shells $I_L, I_{L+1}$ with
   $L = d\log_2(4/3) + O_b(1)$. By pigeonhole, one shell $I_{L_d}$
   ($L_d \in \{L, L + 1\}$) contains $\gg_b 2^{L_d}/\sqrt{L_d}$ starts $x_w$.
4. **Evaluating $\Delta_{20, L_d}^{(c)}$.** From
   $L_d = d(2 - \sigma) + O_b(1)$, we have
   $2 d = \frac{2}{2 - \sigma} L_d + O_b(1) = K_* L_d + O_b(1)$. In its first
   $20 L_d$ shortcut steps, each counted start $x_w \in I_{L_d}$ spends
   $2 d = K_* L_d + O_b(1)$ steps with odd density $1/2$ reaching $b$,
   $e = O_b(1)$ steps reaching $a$, and the remaining
   $(20 - K_*) L_d + O_b(1)$ steps cycling on the periodic orbit of $a$ with
   odd density $\rho_{\mathrm{cyc}} = K/N$ ($3/5$ for $T_5$ on $a = 19$, and
   $\ge 1/\log_2(22/7) > 3/5$ for any nontrivial $T_1$ cycle). Consequently
   $\log_2 F_{20 L_d}^{(c)}(x_w) \ge (K_* f(1/2) + (20 - K_*) f(\rho_{\mathrm{cyc}})) L_d - O_b(1)$.
   Summing over the $\gg_b 2^{L_d}/\sqrt{L_d}$ starts in $I_{L_d}$ and
   dividing by $2^{L_d}$ adds only $-O_b(\log L_d / L_d)$, so sending
   $d \to \infty$ yields
   $\limsup_{L \to \infty} \Delta_{20, L}^{(c)} \ge K_* f(1/2) + (20 - K_*) f(3/5) = 0.149576377344424...$
   (and $\ge K_* f(1/2) + (20 - K_*) f(1/\log_2(22/7)) = 0.211804658845508...$
   for any nontrivial $3x + 1$ cycle). Both exceed `L13709(d1)`'s threshold
   $0.000889456233387...$.

### Part (a3): Shifted-interval and $k = 2$ interior obstructions

Set $z_* := p/(1 - p) > 1$. Since $1 + z_* = (1 - p)^{-1}$, we have
$D(z_*) := \log_2((1 + z_*)/2) = -\log_2(2(1 - p))$, and hence identically
$F_{k L}^{(1)}(n) = (2(1 - p))^{k L} z_*^{s_{k L}^{(1)}(n)} = 2^{-k L D(z_*)} z_*^{s_{k L}^{(1)}(n)}$.
Therefore, on any interval $I$ of $2^L$ consecutive positive integers,

$$
\Delta_{k, L}^{(1)}(I)
= \frac{1}{L}\log_2\!\left(\frac{1}{2^L}\sum_{n \in I} z_*^{s_{k L}^{(1)}(n)}\right) - k D(z_*).
$$

Applying the zero-import Clause (c) of
[[theory/g2_divergence/L13538_odd_count_horizon_criterion/_index|L13538]] at
tilt $z = z_*$ and horizon $20 > 2\kappa = K_*$, for every $\varepsilon > 0$
and all sufficiently large $L$ there exists an interval $I$ of $2^L$
consecutive positive integers on which
$2^{-L}\sum_{n \in I} z_*^{s_{20 L}^{(1)}(n)} \ge 2^{-\varepsilon L} z_*^{(20 - \kappa) L}$,
giving

$$
\Delta_{20, L}^{(1)}(I)
\ge (20 - \kappa)\log_2 z_* - 20 D(z_*) - \varepsilon
= 20\log_2(2 p) - \frac{K_*}{2}\log_2\!\left(\frac{p}{1 - p}\right) - \varepsilon
= 4.847136556165791... - \varepsilon.
$$

At $k = 2$,
[[theory/spine_potential/L13735_nonmaximal_fiber_renewal_and_anchored_mixed_mass_cutoffs/_index|L13735(f)(2)]]
(wholly zero-import) proves directly that at $z = z_*$, $K = 2$, and
$\nu_1 = 5761472256199 / 6250000000000$, every terminal exponent in
$[1.284\sigma - 1, 1.583\sigma - 1]$ admits a continuous $2$-phase profile
with formal real-order marginal-window loss
$\ge 0.022280 > 0.021924506615178... = \Delta(\nu_1)$.

---

## Proof of (b): Post-handoff late-label concentration witness for `L13733(a)`–`(b)`

Fix $k \ge 1$, $R = 2^k$, $H = R^3 = 2^{3 k}$, $h := \lceil 3 k / \sigma \rceil \ge 2$,
and $v := 2^{h + 1} - 1$.

1. **Height and own-length step count.** Since $2^h < 2^{h+1} - 1 < 2^{h+1}$
   for $h \ge 1$, we have $\lfloor \log_2 v \rfloor = h$, so the
   [[theory/models_computation/moving_scale_hubs/L5444_adaptive_residual_consumer/_index|L5444]]
   residual rule advances a packet at $v$ by $\max(1, \lfloor \log_2 v \rfloor) = h$
   shortcut steps (stopping early only upon exceeding $H$ or hitting a cycle
   minimum). Because $3 k / \sigma \le h < 3 k / \sigma + 1$, we have
   $R^{3/\sigma} = 2^{3 k / \sigma} \le 2^h < v = 2^{h + 1} - 1 < 2^{3 k / \sigma + 2} = 4 R^{3/\sigma}$,
   with $3/\sigma = 1.892789260714372...$. This strictly exceeds
   [[theory/models_computation/moving_scale_hubs/L13733_complete_climber_equivalence_and_post_handoff_localization/_index|L13733(b2)]]'s
   original cutoff $c_w R^{\alpha_*}$ ($\alpha_* = 1.4361165536...$), its
   modified cutoff $c_w R^{3/2}$, and `L13733(b3)`'s occupation cutoff
   $R^{37/25}$ ($1.48$) for all sufficiently large $k$.
2. **Single-block escape past $H = R^3$.** Because $v + 1 = 2^{h + 1}$,
   induction on $0 \le j \le h$ gives $T_1^j(v) + 1 = 3^j 2^{h + 1 - j}$, so
   every step $0 \le j < h$ of the uncapped orbit is odd and
   $T_1^h(v) = 2 \cdot 3^h - 1 > 3^h \ge 2^{3 k} = R^3 = H$
   (using $h \ge 3 k / \log_2 3 \iff 3^h \ge 2^{3 k}$). The scheduled block
   freezes at the first value $\ge H$ (the stopping rule of `L5442`), and
   already $T_1^{h-1}(v) = 4 \cdot 3^{h-1} - 1 > 3^h \ge H$ for every
   $h \ge 2$. Thus the residual block from $v$ exits $H$ by step $h - 1$,
   inside its own-length $h$-step block, and freezes at $H = R^3$.
3. **Singleton-support cell bypass and quarter-power charge.** In `L5444`,
   every arithmetic cell $(a, M, b)$ ($b \in \{1, 2, 3, 4\}$) spans
   $2^b \ge 2$ distinct integers $a + j M$ ($0 \le j < 2^b$) and extracts
   common weight $w = \min_{0 \le j < 2^b} m(a + j M)$. On any singleton
   support $\{v\}$ carrying multiplicity $m$ (with $0$ mass at neighboring
   cell sites), $w = 0$ for every admissible cell regardless of the cell
   contraction inequalities (`L5443` / `L13733(b1)`). Consequently all $m$
   labels enter the residual block at $v$, freeze at $H = R^3$, and deposit
   exact positive quarter-power charge
   $m(H^{1/4} - v^{1/4}) = m(R^{3/4} - v^{1/4}) = m R^{3/4}(1 - O(R^{-(3/4)(1 - 1/\sigma)}))$
   (since $v^{1/4} < \sqrt{2} R^{3/(4\sigma)}$ and
   $\frac{3}{4}(1 - 1/\sigma) = 0.2768026848... > 0$). For $m \asymp R$,
   this single residual block delivers the full $\Theta(R^{7/4})$ charge
   order. $\blacksquare$
