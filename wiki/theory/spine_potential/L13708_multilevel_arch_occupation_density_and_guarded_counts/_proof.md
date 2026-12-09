---
name: theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_proof
desc: |
  Complete proof of L13708: joint Group-1/2 marginal retention lemma,
  translated-interval d in {-1, 1, 5} parity lift and tilted-head
  local-to-global transfer giving unconditional E_d(X, B) <<_d X B^(-0.0781)
  via L13632 + L13707(a), parametric 14-state guarded-clock transfer
  (< 15.513 < 16), parametric two-window negative-variation transfer
  (K = 42, 224), freely-placed return 697/2304 chord bound, and zero-import
  single-peak obstruction.
tags: []
sources: []
created: 2026-12-08T15:05:00Z
updated: 2026-12-08T21:40:00Z
---

# theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_proof

[[theory/spine_potential/L13708_multilevel_arch_occupation_density_and_guarded_counts/_index|..]]

***

## Setup

Let $T_d(x) = x/2$ ($x$ even) and $T_d(x) = (3x + d)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$ for $d \in \{-1, 1, 5\}$, $F_d(x) := \min_{j \ge 0} T_d^j(x)$,
$E_d(X, B) := \#\{1 \le x \le X : F_d(x) > B\}$, $\alpha := \log_2 3$,
$\theta := 1/\alpha$, and $B(j/h) := (\alpha a_j(x) - j)/h$ (linearly
interpolated), where $a_j(x)$ counts odd steps among $x, T_d(x), \dots, T_d^{j-1}(x)$.

---

## Proof of (a): joint Group-1/2 allocation, general transfer, and `L13632`-backed density

### Part (i): joint Group-1/2 marginal retention lemma

Fix horizon $L > 1$, budget $B_0 := L - 1$, selected disjoint arches of total
length $u \in (0, B_0)$, joint arch retention probability $q := 1/12$, omission
weight $t_A := 1 - q = 11/12$, and remaining fine length $v := L - u$. In a
regular cell of odd-step density $p \in [0, 1]$, set
$c(p) := \max(1, \alpha p)$ and $r(p) := \min(1, \alpha p)/c(p)$. Assign
separate fine-piece fractions $x_{1k}, x_{2k} \ge 0$ to Group 1 (carrying all
selected arches) and Group 2 at spectral order $k$ (with omission probability
$t_k := 1 - 1/k \ge 1/12$) subject to $\sum_k x_{gk} \le r(p)$ ($g \in \{1, 2\}$)
and $\sum_{g, k} x_{gk} \le 1$, satisfying the three fine-width budgets

$$
\mathbb{E}\sum_k c\, t_k x_{1k} \le \frac{B_0 - t_A u}{v},
\qquad
\mathbb{E}\sum_k c\, (t_k - q) x_{1k} \le \frac{t_A (B_0 - u)}{v},
\qquad
\mathbb{E}\sum_k c\, t_k x_{2k} \le \frac{B_0}{v}. \tag{1}
$$

Write $W := v\,\mathbb{E}\sum_k c x_{1k}$ for Group 1's total active fine
width and $O := v\,\mathbb{E}\sum_k c t_k x_{1k}$ for its unconditional mean
omitted fine width. Retain all Group-1 arches together with probability
$q = 1/12$ (and omit them together with probability $t_A = 11/12$).

- If $O \le B_0 - u$, use the original fine omission probabilities $t_k$
  independently of the arch draw: when arches are retained, omitted width is
  $O \le B_0 - u < B_0$; when arches are omitted, omitted width is
  $O + u \le B_0$.
- If $O > B_0 - u$, set $s := O - (B_0 - u) > 0$. The first two budgets in (1)
  give $O + t_A u \le B_0 \implies O + 11 s \le B_0$ and
  $O - q W \le t_A (B_0 - u) = t_A (O - s) \implies 11 s \le W - O$.
  Hence $\gamma := 11 s / (W - O) \in (0, 1]$. Conditioned on retaining the
  arches (probability $1/12$), replace each Group-1 fine omission probability
  $t_k$ by $t_k^+ := t_k + \gamma(1 - t_k) \in [t_k, 1]$; conditioned on
  omitting the arches (probability $11/12$), replace $t_k$ by
  $t_k^- := t_k - \frac{\gamma}{11}(1 - t_k)$. Since $t_k \ge 1/12$ and
  $\gamma \le 1$, $t_k^- \ge t_k - \frac{1}{11}(1 - t_k) = \frac{12 t_k - 1}{11} \ge 0$.
  The marginal omission probability is
  $\frac{1}{12} t_k^+ + \frac{11}{12} t_k^- = t_k$ identically. The conditional
  omitted widths are $O + \gamma(W - O) = O + 11 s \le B_0$ (arches retained)
  and $u + O - \frac{\gamma}{11}(W - O) = u + O - s = B_0$ (arches omitted).

Group 2 satisfies budget $\le B_0$ directly from the third inequality of (1).
This supplies the exact marginal retention hypothesis of
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
Lemma 2.1.

### Part (ii): `d in {-1, 1, 5}` parity lift and local-to-global tilted-head transfer

1. **Translated-interval parity lift to $d \in \{-1, 1, 5\}$.** Fix $q \ge 1$
   and $d \in \{-1, 1, 5\}$. Because $\gcd(d, 2^q) = 1$, for each residue class
   $r \bmod |d|$ there is a unique $0 \le j_r < |d|$ with
   $r + j_r 2^q \equiv 0 \pmod{|d|}$. On any interval $I$ of $2^h$ consecutive
   integers, partitioning $z \in I$ by $z \bmod |d|$ and mapping
   $z \mapsto u := (z + j_r 2^q)/d$ injects each class into a set of at most
   $2^h$ consecutive integers (reversing order for $d = -1$) satisfying
   $d u \equiv z \pmod{2^q}$. Since $T_d(d u) = d T_1(u)$ whenever $u$ and
   $d u$ share parity (which holds identically for $d$ odd), induction on
   $0 \le j < q$ shows that $z$ under $T_d$ and $u$ under $T_1$ have the
   exact same first $q$ parity bits. Thus every translated-interval count on
   $2^h$ consecutive integers depending only on the first $q$ parity bits
   transfers from $T_1$ to $T_d$ ($d \in \{-1, 1, 5\}$) with multiplicative
   factor at most $|d|$.

2. **Occupation, survivors, tilted heads, and all-$X$ natural density.**
   Assume for fixed $L > 1$, $\beta \in (0, 1)$, $C_* > 0$, and strict reserve
   $\sigma_0 > 0$ that for all sufficiently large $h$ and every $d_0 \ge 0$,
   every translated interval $I$ of $2^h$ consecutive integers has at most
   $2^{(\beta - \sigma_0 + C_* d_0) h}$ starts under $T_1$ obeying
   $\min_{[0, L]} B \ge -d_0$. By Step 1, the same bound holds for $T_d$
   ($d \in \{-1, 1, 5\}$) up to a factor $|d|$.
   - *Distinct-segment occupation and full-floor survivors:* Taking $d_0 = 0$,
     the product identity of
     [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528(a)]]
     transfers $\min_{0 \le j \le \lfloor L h \rfloor} T_d^j(z) \ge z$ to
     $\min_{[0, L]} B \ge -O_d(h 2^{-h}) \ge -d_0$ for any tiny $d_0 > 0$ with
     $C_* d_0 < \sigma_0/2$, giving at most $O_d(2^{(\beta - \sigma_0/2) h})$
     no-drop starts in shell $I_h = [2^{h-1}, 2^h)$. Feeding this strict-reserve
     count into the shell recurrence of
     [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
     ($A(h) \le A(h - 1) + O(h) + 2^{(\beta - \sigma_0/2) h} + O(h) A(\lceil (1 - \varepsilon) h \rceil)$)
     gives pairwise-distinct occupation $A(h) \ll_d 2^{\beta h}$, hence
     $O_d(V^\beta)$ visits $\le V$, and full-floor $24 h$-survivor count
     $O_d(2^{\beta h})$.
   - *Direct $c$-tilted head count and log-free all-$X$ natural density:*
     Fix any $0 < c \le 1/16$ with $C_* L c < \sigma_0$. A $c$-tilted head
     $z \in I_h$ satisfies $T_d^j(z) \ge 2^{-c j} z$ for all $j \ge 0$ (note
     that it may dip below $z$, so full-floor survivors do not contain it).
     For $0 \le j \le q := \lfloor L h \rfloor$, since $c L < 1$, every
     $T_d^i(z)$ ($i < q$) is $\ge 2^{(1 - c L) h - 1}$, so the logarithmic
     product formula gives
     $B(j/h) = (\alpha a_j(z) - j)/h \ge -c j / h - O_d(h 2^{-(1 - c L) h}) \ge -L c - o(1)$
     simultaneously across $[0, L]$. Choosing $d_0 > L c$ with
     $C_* d_0 < \sigma_0$, the local head bound directly yields
     $\#\{z \in I_h : z \text{ is a } c\text{-tilted head}\} \ll_d 2^{(\beta - \sigma_0 + C_* d_0) h} \le 2^{\beta h}$.
     Applying
     [[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707(a)]]
     (which consumes ONLY the Vandehey-free sections `s02`, `s04`, `s08`, and
     `s14` Sections 14.1–14.3, without `s14.4–14.8` / `L13549` / Vandehey)
     transfers this shell bound directly with zero logarithmic loss to
     $E_d(X, B) \ll_d X B^{-(1 - \beta)}$ for all $X, B \ge 1$.

### Part (iii): unconditional `L13632`-backed instance (`B^(-0.0781)`)

By [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]
(Proposition 2.1 and Step 3 of its proof, resting on `L13533(c)` + `L13609(e)` +
`L13630` + `L13631`), at $L = 44/25$ and $p_0 = 15773/25000 < 1/\alpha$
($1 - \alpha p_0 > 1.545 \times 10^{-5}$), for all sufficiently large $h$ and
$q = \lfloor L h \rfloor$, every set of $2^h$ consecutive integers contains at
most $2^{\nu h}$ integers with $a_q(x) \ge p_0 q$, where
$\nu = 5761472256199/6250000000000 < 9219/10000 = \beta$. Fix
$c := 2^{-18} < (1 - \alpha p_0)/2$. Every $c$-tilted head $z \in I_h$ under
$T_d$ ($d \in \{-1, 1, 5\}$) satisfies
$\alpha a_q(z) \ge (1 - c) q - O_d(h 2^{-(1 - c L) h})$, hence
$a_q(z) \ge p_0 q$ for all sufficiently large $h$. By Part (ii) Step 1 and
`L13632`, $\#\{z \in I_h : z \text{ is a } c\text{-tilted head}\} \le |d|\, 2^{\nu h} \ll_d 2^{(9219/10000) h}$.
By `L13707(a)`, $E_d(X, B) \ll_d X B^{-781/10000} = X B^{-0.0781}$ for all
$d \in \{-1, 1, 5\}$ and all $X, B \ge 1$.

---

## Proof of (b): parametric 14-state guarded-clock transfer

Assume the translated local head bound of (a)(ii) holds at $L = 1.756$,
$b_* = 1 - \beta = 0.082506$, $C_* = 0.587$ with strict reserve $\sigma_0 > 0$
at $d_0 = 0$. Set $p := 0.58$ and $e := 0.018$. The exact integer inequality
$(29^{29} 21^{21})^{500} 2^{24550} > 50^{25000}$ certifies
$1 - H_2(0.58) > 0.018$.

At normalized height $s + x$ ($0 < s < 1$, $x \ge 0$) with accumulated
predecessor discount $E \ge 0$, apply the short-prefix heavy-parent drop
$r := \min\{x,\, (b_* x + E + \delta)/C_*\}$ ($\delta > 0$ small). A passing
light prefix loses at least $(1 - \alpha p) r H - O(1)$ bits at cost at most
$p r H + O(1)$ odd steps; on a heavy pass, tiling the predecessor interval at
scale $2^{r H}$ yields permanent discount $e r H$; a long-test failure saves
at least $b_*(s + x) - C_* r + E - o(1)$. Tracking the effective rate
$z := b_* + E / x$, every light drop increases $E/x$ and hence strictly
increases $z$, so the worst-case heavy-step count is dominated by the pure
heavy comparison $X_0 = 1$, $E_j = e(1 - X_j)$,
$X_{j+1} = X_j - ((b_* - e) X_j + e)/C_*$ (equivalently
$z_0 = b_*$, $w_j = z_j / C_*$, $z_{j+1} = (z_j - (b_* - e) w_j)/(1 - w_j)$,
$X_{j+1} = (1 - w_j) X_j$, stopping when $z_j \ge C_*$).

Rounding excesses upward in units of $10^{-9}$ via
$X_0^{\mathrm{int}} = 10^9$ and
$X_{j+1}^{\mathrm{int}} = \max\!\bigl(0,\, \lceil (522494 X_j^{\mathrm{int}} - 18000 \cdot 10^9)/587000 \rceil\bigr)$
produces exactly $14$ positive states with exact sum
$\sum_{j=0}^{13} X_j^{\mathrm{int}} = 5{,}451{,}578{,}319$ (strictly exceeding
the exact rational sum $\sum_{j=0}^{13} X_j$). With odd-step clock coefficient
$c_{\mathrm{long}} := 1.756 \cdot 0.631$ (using $1/\alpha < 0.631$) and light
tail $0.58 / (1 - 0.58 \cdot 1.584963)$ (using $\alpha < 1.584963$), the
all-floor odd clock across $s \in [0, 1]$ is bounded by

$$
14 c_{\mathrm{long}} s + (1 - s)\!\left(c_{\mathrm{long}} \cdot \frac{5451578319}{10^9} + \frac{0.58}{1 - 0.58(1.584963)}\right) < 15.513 < 16,
$$

evaluating to $15.512504$ at $s = 1$ and $13.2257470858\dots < 13.225748$ at
$s = 0$. Letting $\delta \downarrow 0$ gives $d_\tau \le 1 - 0.082506\tau$
for every $0 < \tau < 1$, and at half floor $\tau = 1/2$ yields
$N(H) \le C H^3 2^{0.958748 H}$ (asymptotic exponent $1 - b_*/2 = 0.958747$)
via [[theory/spine_potential/L13528_starts_above_floor_counts/_index|L13528(a)]]
and [[theory/spine_potential/L13537_guarded_count_horizon_171/_index|L13537]].

---

## Proof of (c): parametric two-window negative-variation stopping transfer

Consider protected paths whose normalized total negative variation over the
$4 h$ test is at most $1/K$. Suppose variable-order affine schedules
$(C, M, m)$ and $(C_0, M_0, m_0)$ (with $q := M - m > 0$, $M_0 > 0$) obey
$f \le C a - M s$ for $s < 0$, $f \le C a - m s$ for $s \ge 0$, $a \ge 1/2$,
and $a \ge 27/52 - s_+/2$ across all cuts (and similarly for
$(C_0, M_0, m_0)$), stopping Window 1 at unit integrated progress $a = 1$.

Let Window 1 end at gain $b \ge 0$ after spending negative variation $N_1$.
Its head exponent is at most $C + q N_1 - m b$. At fixed elapsed time, odd
count, and Window-2 start, the product enclosure on a protected first window
costs only a subexponential number of Window-1 heads. Run Window 2 under
$(C_0, M_0, m_0)$ to integrated progress $1 + b$ in original height units;
discarding positive-slope credit bounds Window 2's exponent by
$C_0(1 + b) + M_0 N_2$ (permitting drops below the Window-2 start).

If neither window achieves exponent $< T$, then $C + q N_1 - m b \ge T$ and
$C_0(1 + b) + M_0 N_2 \ge T$, forcing

$$
N_1 + N_2 \ge \frac{T - C + m b}{q} + \max\!\left(0,\, \frac{T - C_0(1 + b)}{M_0}\right).
$$

Whenever $m / q < C_0 / M_0$, the right-hand side is piecewise linear with
negative slope $m/q - C_0/M_0 < 0$ on $[0, T/C_0 - 1]$ and positive slope
$m/q > 0$ for $b > T/C_0 - 1$, so its minimum over $b \ge 0$ occurs at
$b = T/C_0 - 1$ with value $(T - C + m(T/C_0 - 1))/q$. Moreover, if Window 1
does not succeed under $N_1 \le 1/K$, then
$b \le b_{\max} := (q/K + C - T)/m$, and the pointwise bounds $a \ge 1/2$ and
$a \ge 27/52 - s_+/2$ bound total duration of both windows by
$\frac{52}{27}(1 + \frac{b_{\max} + 1/K}{2}) + 2(1 + b_{\max})$.

Direct exact rational evaluation (verified in `evidence/main.py`) confirms
$m/q < C_0/M_0$, minimum $> 1/K$, and total duration $< 4$ for:

- Schedule I `(0.91011, 0.39710, 0.1129)` + Schedule II `(0.908208, 0.45031, 0.034)`
  at $K = 42, T = 0.9159799$ (pullback $(1 + T)/2 < 0.95799$);
- Schedule II twice at $K = 224, T = 0.9099999$ (pullback $(1 + T)/2 < 0.955$).

---

## Proof of (d): freely-placed return chord bound and single-peak obstruction

### Part (i): freely-placed return positive-part chord bound

Let $S_{12}(\theta)$ be any valid order-12 spectral bound from
[[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]]
and
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]].
Consider protected paths on $[0, 24/13]$ returning to $0$ at both endpoints
whose every connected component of $\{B > 0\}$ has length at most $m$. Fix
$\eta > 0$ and cut recursively at the first zero at lag $\ge \eta$ after the
previous cut (terminating at $24/13$). Every resulting zero-gain arch has
length at most $M := m + \eta$, and the number of arches is bounded for fixed
$\eta$. Greedily assign each arch to the lighter of two groups, then to the
lightest of $12$ batches within that group. Then the two group totals
$W_1, W_2$ ($W_1 + W_2 = 24/13$) satisfy $|W_1 - W_2| \le M$, so
$|W_g - 12/13| \le M/2$, and within each group $g \in \{1, 2\}$ the $12$ batch
weights $w_{g, 1}, \dots, w_{g, 12}$ have range at most $M$.

Retaining one uniformly random batch per group omits weight $W_g - w_{g, i}$
in group $g$. Binning omitted pair differences into boxes of log-width just
below $11/13$ makes the projection injective inside each box by `L13533(a)`,
so the fiber multiplicity in log-height units is at most
$(W_g - w_{g, i} - 11/13)_+$. By `L13533` Lemmas 2.1–2.2, the resulting fiber
excess charge is
$\frac{1}{2}\sum_{g=1}^2 \mathbb{E}[(W_g - w_{g, i} - 11/13)_+] = \frac{1}{2}\sum_{g=1}^2 \mathbb{E}[(c_g + X_g)_+]$,
where $X_g := W_g / 12 - w_{g, i}$ has mean $0$ and range $\le M$, and
$c_1 = -c_2 = a := \frac{11}{12}(W_1 - 12/13)$ satisfies $|a| \le 11 M / 24$.

For any zero-mean random variable $X$ supported on an interval $[u, u + M]$ of
length $M$ and any $|c| \le M$, convexity of $x \mapsto (c + x)_+$ bounds
$\mathbb{E}[(c + X)_+]$ by its linear chord between $u$ and $u + M$: when
$u < -c < u + M$, $\mathbb{E}[(c + X)_+] \le \frac{-u}{M}(u + M + c)$, whose
maximum over $u \in [-M, 0]$ is $(M + c)^2 / (4 M)$ (attained at
$u = -(M + c)/2$). Averaging at $c = a$ and $c = -a$ gives

$$
\frac{1}{2}\left(\frac{(M + a)^2}{4 M} + \frac{(M - a)^2}{4 M}\right)
= \frac{M}{4} + \frac{a^2}{4 M}
\le \left(\frac{1}{4} + \frac{1}{4}\left(\frac{11}{24}\right)^2\right) M
= \frac{697}{2304} M.
$$

Sending $\eta \downarrow 0$ (absorbing infinitesimal width trims before the
limit) proves $\text{head} \le \frac{24}{13} S_{12}(\theta) + \frac{697}{2304} m$.
Whenever $S_{12}(\theta) \le 0.491970$,
$b_0 := \frac{24}{13} S_{12}(\theta) < 0.908253$, and at $m = 1/175$ we get
$\text{head} < 0.908253 + \frac{697}{2304 \cdot 175} < 0.91$, hence
half-floor pullback $(1 + \text{head})/2 < 0.955$.

### Part (ii): zero-import single-peak obstruction

On $B(t) = \min(t, L - t)/4$ over $[0, L]$, $B(0) = B(L) = 0$ and $B \ge 0$
(so endpoint drop and negative excursion excess are both $0$). Every
subinterval $[a_j, b_j]$ lying wholly on one side of $L/2$ has
$|\Delta_j| = |B(b_j) - B(a_j)| = (b_j - a_j)/4$, and at most one piece of any
disjoint family straddles $L/2$ (contributing length $\le w$). Summing over
the remaining pieces proves $\sum |\Delta_j| \ge (u - w)/4$. $\blacksquare$
