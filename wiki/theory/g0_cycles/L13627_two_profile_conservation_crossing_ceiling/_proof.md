---
name: theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_proof
desc: |
  Self-contained proof of L13627: orbit identities (F1)-(F4), (F6), (F7);
  anchored crossings at B = 7/4; x >= 1025 floor and height-canceling L_H
  bound; 3-adic conservation and two-profile discretization via
  Evertse-Ferretti Theorem 3.1; reverse-diagonal 2-adic determinant lemma;
  exact s = 2 bound at B_2 = 9/4 (q = 1, 242 types); deductions of (b),
  (c1)-(c3), and (d); and check of Theorem 3.1 hypotheses (3.1)-(3.10)
  and its L^infinity norm convention.
tags: []
sources:
  - Evertse and Ferretti, A further improvement of the Quantitative Subspace
    Theorem, Annals of Mathematics 177 (2013), 513-590, Theorem 3.1
    (library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1).
created: 2026-12-07T10:45:41Z
updated: 2026-12-09T06:54:00Z
---

# theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_proof

[[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|..]]

***

This page proves
[[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627]].
It consumes Theorem 3.1 of
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse and Ferretti (2013)]]
as published and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1)
for clause (c). Every other step is proved inline below.

## 0. Conventions and elementary facts

Work with the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd)
on $\mathbb{Z}_{\ge 1}$. Put $\theta := \log_2 3 = 1.58496250...$,
$b := \theta - 1 = \log_2(3/2) = 0.58496250...$,
$\lambda_0 := \ln \theta = 0.46056074...$, $h(x) := \log_2(x + 1)$, and
write $\ln$ for the natural logarithm.

- **`(F1)` Runs.** For odd $z$ with $z + 1 = 2^d a$ ($a$ odd), induction
  gives $T^k(z) + 1 = 3^k 2^{d - k} a$ ($0 \le k \le d$), odd for
  $k < d$ and even at $k = d$. Hence the maximal odd run starting at $z$
  has depth $d = v_2(z + 1)$, bank $a$, and exit (first even term)
  $3^d a - 1$.
- **`(F2)` Heights.** An odd step satisfies
  $T(x) + 1 = \frac{3}{2}(x + 1)$, adding $b = \log_2(3/2)$ to
  $h(x) = \log_2(x + 1)$; an even step satisfies
  $T(x) + 1 = \frac{(x + 1) + 1}{2} \le x + 1$, so $h$ does not increase.
- **`(F3)` Depth vs. height.** $2^d \le 2^d a = z + 1 \implies d \le h(z)$.
- **`(F4)` One circuit.** By `(F2)` and `(F3)`,
  $h_{i+1} \le h_i + b d_i \le (1 + b) h_i = \theta h_i$.
- **`(F6)` Stretches.** Any stretch of $G \ge 1$ consecutive steps
  beginning with an even step and containing $o$ odd steps acts on
  $y = x + 1$ as $y \mapsto (3^o y + B)/2^G$, with $B \in \mathbb{Z}_{\ge 1}$
  odd and $B \le 2^G (3/2)^o$. Indeed, writing the $t$-step map as
  $y \mapsto (3^{o_t} y + B_t)/2^t$ ($B_0 = 0$), an odd step sets
  $B_{t+1} = 3 B_t$ and an even step sets $B_{t+1} = B_t + 2^t$. Since
  step $1$ is even, $B_1 = 1$; each later step multiplies by $3$ or adds
  an even integer, keeping $B_t \ge 1$ odd. For $w_t := B_t / 2^t$, an
  odd step multiplies $w_t$ by $3/2$ and an even step maps
  $w_t \mapsto (w_t + 1)/2 \le \max(w_t, 1)$, so $w_t \le (3/2)^{o_t}$
  by induction.
- **`(F7)` Hops.** Across a stretch $(G, o, B)$ from the exit
  $y = 3^d a$ of one run to the start $y' = 2^{d'} a'$ of a later run,
  $2^{d'} a' = (3^o \cdot 3^d a + B)/2^G$, giving
  $2^{G + d'} a' = 3^{d + o} a + B$.

Define the explicit constants at $B := 7/4$, $b_e := 5855/10000$:

$$
D_U := \frac{3}{4b} - \frac{1}{120000}, \qquad c_U := \frac{1}{D_U}, \qquad \sigma_U := \frac{3}{4b} - 1 - \frac{1 + 2b}{120000}, \qquad L_{H,\mathrm{lo}} := \sigma_U - 10^{-6},
$$

$$
L_{H,\mathrm{hi}} := (1 + b_e) + \left(1 + \frac{1 + b_e + b}{120000} + 10^{-6}\right) c_U, \qquad \eta_{\mathrm{sav}} := \frac{1 - (1 + b/120000) c_U}{L_{H,\mathrm{hi}}},
$$

$$
\varepsilon := \frac{37}{10000}, \qquad \operatorname{err}_{\mathrm{om}} := \frac{\theta}{40000\, L_{H,\mathrm{lo}}}, \qquad \delta_{\mathrm{grid}} := \eta_{\mathrm{sav}} - \varepsilon - \operatorname{err}_{\mathrm{om}} - \frac{4}{20000},
$$

$$
R_{\mathrm{sum}} := 2 + \frac{10^{-6}}{L_{H,\mathrm{lo}}} + \operatorname{err}_{\mathrm{om}} + \frac{1}{40000}, \qquad \rho := \frac{R_{\mathrm{sum}}}{\delta_{\mathrm{grid}}},
$$

$$
A := 2\bigl((\rho + 1)\ln(\rho + 1) - \rho\ln\rho\bigr) + \ln 4, \qquad C := A \ln(7/4), \qquad T(\delta) := \frac{4000}{\delta}\!\left(1 + \ln\frac{1}{\delta}\right)\quad (0 < \delta \le 1).
$$

Certified 256-bit ball enclosures (`evidence/main.py`) give
$9.65524 < A < 9.65525$, $5.40322 < C < 5.40323$, and $1/C > 0.18507$.

## 1. Anchored crossings and retained runs at $B = 7/4$

Fix $r \ge 2$ and an index $j \ge 0$ such that
$t_{j+1} := t_{j+1}^{(7/4)}$ is defined and $t_{j+1} - t_j \le r$. Put
$U := (7/4)^j h_0$ and define the **anchored start**
$i_0 := \max(0, t_j - 1)$:

- If $j = 0$, $t_0 = 0$, so $h_{i_0} = h_0 = U$. If $j \ge 1$,
  $t_j \ge 1$ (since $h_0 < (7/4)^j h_0$), so minimality of $t_j$ gives
  $h_{t_j - 1} < U$. In both cases $h_{i_0} \le U$, every $i < t_{j+1}$
  has $h_i < \frac{7}{4} U$, $h_{t_{j+1}} \ge \frac{7}{4} U$, and the
  anchored crossing $[i_0, t_{j+1})$ contains
  $p := t_{j+1} - i_0 \le r + 1$ circuits.
- By `(F2)`, the total odd depth $W$ of the $p$ runs satisfies
  $\frac{7}{4} U \le h_{t_{j+1}} \le h_{i_0} + b W \le U + b W$, so
  $W \ge \frac{3}{4b} U$.
- Retain every run of $[i_0, t_{j+1})$ of depth
  $\ge \frac{U}{40000(r+1)^2}$, and call the remaining runs **omitted**.
  Let $s \le p \le r + 1$ be the number of retained runs, $D$ their
  total depth, $V = W - D$ the total omitted depth, $h_f$ the height of
  the first retained run start, and $O \le V$ the total depth of omitted
  runs strictly between the first and last retained runs.
- Because at most $p \le r + 1$ runs are omitted,
  $V < \frac{U}{40000(r+1)} \le \frac{U}{120000}$ (using $r \ge 2$).
  Hence

$$
D = W - V > D_U U, \qquad h_f \le h_{i_0} + b(V - O) \le U + b V < \left(1 + \frac{b}{120000}\right) U,
$$

$$
D - h_f > \left(\frac{3}{4b} - 1 - \frac{1 + b}{120000}\right) U > \sigma_U U > 0.282\, U.
$$

In particular $s \ge 2$: for $s = 1$, `(F3)` gives $D = d_0 \le h_f$,
contradicting $D - h_f > 0$.

## 2. Crossing vector, height-canceling bound, and exact $3$-adic conservation

Index the retained run starts as $\tilde{z}_0, \dots, \tilde{z}_{s-1}$
(heights $\tilde{h}_k := h(\tilde{z}_k)$, so $\tilde{h}_0 = h_f$) with
depths $d_k$ and banks $a_k$, and the intervening stretches
$0, \dots, s - 2$ with lengths $G_i \ge 1$, odd counts $o_i$
($\sum o_i = O$), and odd positive tolls $B_i$. Put
$L_i := G_i + d_{i+1}$, $E_i := d_i + o_i$, $S_0 := 0$,
$S_k := \sum_{i < k} L_i$, $N := S_{s-1}$,
$e_k := \sum_{i=k}^{s-2} E_i$ ($e_{s-1} := 0$). Define
$Z_0 := 3^{e_0} a_0$ and $Z_{i+1} := 2^{S_i} 3^{e_{i+1}} B_i$
($0 \le i \le s - 2$). By induction on `(F7)`
($2^{L_i} a_{i+1} = 3^{E_i} a_i + B_i$), the partial sums satisfy
$\sum_{j=0}^k Z_j = 2^{S_k} 3^{e_k} a_k$ (exact $2$-adic valuation
$S_k$), and the total sum is $Z_* := \sum_{k=0}^{s-1} Z_k = 2^N a_{s-1}$.
Let $g := \gcd(Z_0, \dots, Z_{s-1})$ (odd since $Z_0$ is odd),
$\mu := v_3(g) = \min_k v_3(Z_k) \ge 0$, $g' := g / 3^\mu$
($\gcd(g', 6) = 1$), $H := \max_k Z_k / g$, and $L_H := \log_2 H$.

Call a scale $U$ **eligible** when $U \ge 10^6 (r + 1)^3$. On an
eligible scale:

1. **Exact $x \ge 1025$ floor.** Every retained run has
   $d_k \ge \frac{U}{40000(r+1)^2} \ge 25(r+1) \ge 75$, so
   $\tilde{z}_{s-1} \ge 2^{75} - 1 > 125252$. Direct exact integer
   iteration (`evidence/main.py`) certifies that every integer
   $1 \le x \le 1024$ reaches $1$ under $T$ with maximum iterate
   $\le 125252$; since $T(\{1, 2\}) = \{1, 2\}$, no iterate between
   $\tilde{z}_0$ and $\tilde{z}_{s-1}$ can lie in $[1, 1024]$. Thus
   every odd iterate $x$ on this segment satisfies $x \ge 1025$, whence
   $T(x) = \frac{3x+1}{2} \le \frac{1538}{1025} x < 2^{b_e} x$ (as
   $1538^{10000} < 1025^{10000} \cdot 2^{5855}$).
2. **$\tilde{h}_{s-1}$-canceling upper bound on $L_H$.** Between
   $\tilde{z}_0$ and $\tilde{z}_{s-1}$ there are
   $O_{\mathrm{tot}} = D - d_{s-1} + O$ odd steps and
   $E_{\mathrm{tot}} = \sum_{i=0}^{s-2} G_i - O$ even steps, so
   $\tilde{z}_{s-1} \le 2^{b_e O_{\mathrm{tot}} - E_{\mathrm{tot}}} \tilde{z}_0$,
   i.e., $E_{\mathrm{tot}} + \log_2 \tilde{z}_{s-1} \le b_e(D - d_{s-1} + O) + \log_2 \tilde{z}_0$.
   Since $\log_2 a_{s-1} = \log_2(\tilde{z}_{s-1} + 1) - d_{s-1} \le \log_2 \tilde{z}_{s-1} - d_{s-1} + 1$,
   adding $N = E_{\mathrm{tot}} + O + D - d_0$ cancels
   $\log_2 \tilde{z}_{s-1}$ identically:

$$
L_H \le \log_2 Z_* = N + \log_2 a_{s-1} \le (1 + b_e)(D + O) + (\log_2 \tilde{z}_0 - d_0) - (1 + b_e) d_{s-1} + 1 < (1 + b_e) D + U + (1 + b_e + b) V + 1 \le L_{H,\mathrm{hi}} D.
$$

3. **Lower bound on $L_H$ and height cutoff.** Since
   $g \mid 2^N a_{s-1}$ and $g$ is odd, $g \mid a_{s-1}$, so
   $s H \ge Z_*/g = 2^N (a_{s-1}/g) \ge 2^N$, giving
   $L_H \ge N - \log_2 s$. Meanwhile
   $\sigma := N - \log_2 a_0 - \sum_{i=0}^{s-2} \log_2 B_i \ge D - h_f - b O > \sigma_U U$
   and $N \ge \sigma$, while
   $\frac{\log_2 s}{U} \le \frac{\log_2(r+1)}{10^6(r+1)^3} < 10^{-6}$.
   Thus
   $L_H > L_{H,\mathrm{lo}} U > 2.8 \times 10^5 (r + 1)^3 > \frac{s}{\varepsilon}\log_2 s$
   (since $\frac{10000}{37} < 271$), certifying $H \ge s^{s/\varepsilon}$.
4. **Exact $3$-adic conservation law.** Define $x_k := S_k / L_H$
   ($0 = x_0 < x_1 < \dots < x_{s-1} = N/L_H$),
   $Y_k := \theta e_k / L_H$ ($Y_0 > Y_1 > \dots > Y_{s-1} = 0$),
   $\mu_1 := \theta \mu / L_H$, $\alpha_0 := (\log_2 a_0)/L_H$,
   $\beta_{\mathrm{last}} := d_{s-1}/L_H$, and
   $\delta_{\mathrm{om}} := \theta O / L_H$.
   - Because $g' = g / 3^\mu$ is prime to $6$ and divides
     $Z_0 = 3^{e_0} a_0$, we have $g' \mid a_0$, hence $g' \le a_0$.
     Therefore
     $3^{e_0} a_0 = Z_0 \le \max_k Z_k = 3^\mu g' H \le 3^\mu a_0 H$,
     so $3^{e_0} \le 3^\mu H$, i.e., $Y_0 \le 1 + \mu_1$.
   - Because $3^\mu \mid g \mid Z_{s-1} = 2^{S_{s-2}} B_{s-2}$, we have
     $3^\mu \mid B_{s-2}$, so by `(F6)`,
     $\theta\mu \le \log_2 B_{s-2} \le G_{s-2} + b o_{s-2} = N - S_{s-2} - d_{s-1} + b o_{s-2}$.
     Dividing by $L_H$ and using $x_{s-1} \le 1 + \frac{\log_2 s}{L_H}$
     gives $x_{s-2} \le 1 - \mu_1 + \frac{\log_2 s}{L_H} + \delta_{\mathrm{om}}$.
   - Note
     $\delta_{\mathrm{om}} < \frac{\theta U / (40000(r+1))}{L_{H,\mathrm{lo}} U} = \frac{\operatorname{err}_{\mathrm{om}}}{r+1} \le \frac{\operatorname{err}_{\mathrm{om}}}{s} =: \overline{\delta}_{\mathrm{om}}$,
     so $(s - 1)\overline{\delta}_{\mathrm{om}} < \operatorname{err}_{\mathrm{om}}$,
     and since $x_{s-2} \ge 0$ and $r \ge 2$,
     $\mu_1 \le 1 + \frac{\log_2 s}{L_H} + \delta_{\mathrm{om}} < 1 + \frac{10^{-6}}{L_{H,\mathrm{lo}}} + \frac{1}{3}\operatorname{err}_{\mathrm{om}} < 1.0005$.

## 3. Two-profile discretization, Evertse-Ferretti Theorem 3.1, and independence

At $S = \{\infty, 2, 3\}$ over $K = \mathbb{Q}$, take the rank-$s$
linear forms $F_{k,\infty} = F_{k,3} = X_k$ ($0 \le k \le s - 1$),
$F_{0,2} = \sum_{j=0}^{s-1} X_j$, and $F_{k,2} = X_k$ ($1 \le k \le s - 1$);
every determinant is $\pm 1$ ($A_v = 1$), all coefficients lie in
$\{0, 1\}$ ($H^* = D = 1$), and $R = s + 1$ distinct forms appear across
$S$. Put $u_{k,v} := -\log_H(|F_{k,v}(Z)|_v / \|Z\|_v) \ge 0$ (where
$\|Z\|_v = \max_k |Z_k|_v$). Since $\|Z\|_\infty = 3^\mu g' H \ge 3^\mu H$,
$\log_2\|Z\|_\infty \ge L_H + \theta\mu$. By `(F6)`, for every
$1 \le k \le s - 2$,

$$
\log_2 B_{k-1} \le G_{k-1} + b o_{k-1} = (S_k - S_{k-1}) - d_k + b o_{k-1} = (S_k - S_{k-1}) - (e_k - e_{k+1}) + o_k + b o_{k-1},
$$

so $\log_2 Z_k = S_{k-1} + \theta e_k + \log_2 B_{k-1} \le S_k + b e_k + e_{k+1} + o_k + b o_{k-1}$.
Using $e_k/L_H = Y_k/\theta$ and $o_k + b o_{k-1} \le O < \theta O$
(so $(o_k + b o_{k-1})/L_H \le \delta_{\mathrm{om}} < \overline{\delta}_{\mathrm{om}}$),
the local exponents satisfy:

- At $v = 2$: $\|Z\|_2 = 1$ (since $Z_0$ is odd), $u_{0,2} = x_{s-1}$,
  $u_{1,2} = 0 = x_0$, and $u_{k,2} = x_{k-1}$ ($2 \le k \le s - 1$).
- At $v = 3$: $\|Z\|_3 = 3^{-\mu}$,
  $u_{k,3} = \theta(e_k + v_3(w_k) - \mu)/L_H \ge \max(0, Y_k - \mu_1)$
  ($0 \le k \le s - 1$, where $w_0 = a_0$ and $w_{i+1} = B_i$).
- At $v = \infty$: $u_{0,\infty} \ge \max(0, 1 + \mu_1 - Y_0 - \alpha_0)$;
  for $1 \le k \le s - 2$,
  $u_{k,\infty} \ge \max(0, 1 + \mu_1 - x_k - \frac{b}{\theta} Y_k - \frac{1}{\theta} Y_{k+1} - \overline{\delta}_{\mathrm{om}})$;
  and
  $u_{s-1,\infty} \ge \max(0, 1 + \mu_1 - x_{s-1} + \beta_{\mathrm{last}} - \overline{\delta}_{\mathrm{om}})$.

Discretize the four scalars with $\Delta_\mu := \frac{1}{20000 s}$ and
$\Delta_{\mathrm{sc}} := \frac{1}{20000}$, enumerating only
**realizable** values arising from eligible crossings:

- $\underline{\mu}_1 := \lfloor \mu_1 / \Delta_\mu \rfloor \Delta_\mu \in \bigl[0,\, 1 + \frac{10^{-6}}{L_{H,\mathrm{lo}}} + \frac{1}{3}\operatorname{err}_{\mathrm{om}}\bigr)$,
  $\bar{\mu}_1 := \underline{\mu}_1 + \Delta_\mu$ ($\le 20011 s$ values
  since the upper endpoint is $< 1.0005$);
- $\tilde{x}_{s-1} := \lfloor x_{s-1} / \Delta_{\mathrm{sc}} \rfloor \Delta_{\mathrm{sc}}$
  ($\le 20003$ values since $x_{s-1} < 1.0001$);
- $\bar{\alpha}_0 := \lceil \alpha_0 / \Delta_{\mathrm{sc}} \rceil \Delta_{\mathrm{sc}}$
  ($\le 80001$ values since $\alpha_0 \le h_f/L_H < 4$);
- $\underline{\beta}_{\mathrm{last}} := \lfloor \beta_{\mathrm{last}} / \Delta_{\mathrm{sc}} \rfloor \Delta_{\mathrm{sc}}$
  ($\le 140001$ values since $\beta_{\mathrm{last}} < \frac{7/4}{0.28} < 7$).

For each realizable $\underline{\mu}_1$, put
$R_2 := 1 - \underline{\mu}_1 + \frac{10^{-6}}{L_{H,\mathrm{lo}}} + \operatorname{err}_{\mathrm{om}}$
and $R_3 := 1 + \underline{\mu}_1 + \Delta_\mu$. Since
$\underline{\mu}_1 < 1 + \frac{10^{-6}}{L_{H,\mathrm{lo}}} + \frac{1}{3}\operatorname{err}_{\mathrm{om}}$,
we have
$R_2 > \frac{2}{3}\operatorname{err}_{\mathrm{om}} > 9.36 \times 10^{-5} > 2.5 \times 10^{-5} \ge \Delta_\mu > 0$,
$x_{s-2} < R_2$, $Y_0 < R_3$, and
$R_2 + R_3 = 2 + \frac{10^{-6}}{L_{H,\mathrm{lo}}} + \operatorname{err}_{\mathrm{om}} + \Delta_\mu \le R_{\mathrm{sum}}$.
Set adaptive grid steps
$\Delta_2 := \frac{R_2}{R_2 + R_3}\cdot\frac{\delta_{\mathrm{grid}}}{s}$
and
$\Delta_3 := \frac{R_3}{R_2 + R_3}\cdot\frac{\delta_{\mathrm{grid}}}{s}$,
so $s(\Delta_2 + \Delta_3) = \delta_{\mathrm{grid}}$ and
$R_2/\Delta_2 = R_3/\Delta_3 \le \rho s$. Put
$a_k := \lfloor x_k / \Delta_2 \rfloor$ ($1 \le k \le s - 2$,
nondecreasing in $[0, \lfloor\rho s\rfloor]$),
$\tilde{x}_k := a_k \Delta_2$ ($\tilde{x}_0 := 0$),
$b_k := \lfloor Y_k / \Delta_3 \rfloor$ ($0 \le k \le s - 2$,
nonincreasing in $[0, \lfloor\rho s\rfloor]$), and
$\tilde{Y}_k := b_k \Delta_3$ ($\tilde{Y}_{s-1} := 0$). Define the fixed
type exponents $d_{k,v} \le 0$ (depending strictly on $s$ and the
discretized type alone, independent of the crossing $Z$):

$$
d_{0,2} := -\tilde{x}_{s-1}, \qquad d_{k,2} := -\tilde{x}_{k-1}\;\; (1 \le k \le s - 1,\text{ so } d_{1,2} = 0), \qquad d_{k,3} := -\max(0, \tilde{Y}_k - \bar{\mu}_1),
$$

$$
d_{0,\infty} := -\max(0,\, 1 + \underline{\mu}_1 - \tilde{Y}_0 - \Delta_3 - \bar{\alpha}_0), \qquad d_{s-1,\infty} := -\max(0,\, 1 + \underline{\mu}_1 - \tilde{x}_{s-1} - \Delta_{\mathrm{sc}} + \underline{\beta}_{\mathrm{last}} - \overline{\delta}_{\mathrm{om}}),
$$

$$
d_{k,\infty} := -\max\!\left(0,\, 1 + \underline{\mu}_1 - \tilde{x}_k - \Delta_2 - \frac{b}{\theta}(\tilde{Y}_k + \Delta_3) - \frac{1}{\theta}(\tilde{Y}_{k+1} + \Delta_3) - \overline{\delta}_{\mathrm{om}}\right)\quad (1 \le k \le s - 2).
$$

Every $u_{k,v} \ge -d_{k,v}$ holds by construction (since
$\delta_{\mathrm{om}} < \overline{\delta}_{\mathrm{om}}$). For any
**realized** type (admitting at least one eligible crossing $Z$),
applying $\max(0, X) \ge X$ to each $d_{k,\infty}$ and noting
$\max(0, \tilde{Y}_k - \bar{\mu}_1) + \underline{\mu}_1 \ge \tilde{Y}_k - \Delta_\mu$
in both regimes ($\tilde{Y}_k \ge \bar{\mu}_1$ and
$\tilde{Y}_k < \bar{\mu}_1$, including $k = s - 1$ where
$\tilde{Y}_{s-1} = 0$), together with $\frac{b}{\theta} + \frac{1}{\theta} = 1$
and $1 - \frac{b}{\theta} = \frac{1}{\theta}$, summing over
$k = 0, \dots, s - 1$ telescopes $\tilde{x}_k$ to $\tilde{x}_0 = 0$ and
$\tilde{Y}_k$ to $\frac{1}{\theta}\tilde{Y}_1$ (for both $s = 2$, where
$\tilde{Y}_1 = 0$, and $s \ge 3$):

$$
-\sum_{v,k} d_{k,v} \ge s + \frac{\tilde{Y}_1}{\theta} + \underline{\beta}_{\mathrm{last}} - \bar{\alpha}_0 - (s - 2)\Delta_2 - (s - 1)\Delta_3 - s\Delta_\mu - \Delta_{\mathrm{sc}} - (s - 1)\overline{\delta}_{\mathrm{om}}.
$$

Since $\frac{\tilde{Y}_1}{\theta} > \frac{e_1}{L_H} - \Delta_3$ (also at
$s = 2$, where $\tilde{Y}_1 = e_1 = 0$),
$\underline{\beta}_{\mathrm{last}} > \frac{d_{s-1}}{L_H} - \Delta_{\mathrm{sc}}$,
$\bar{\alpha}_0 < \frac{\log_2 a_0}{L_H} + \Delta_{\mathrm{sc}}$,
$e_1 + d_{s-1} - \log_2 a_0 = (D - d_0) + (O - o_0) - (h_f - d_0) \ge D - h_f$,
and $(s - 1)\overline{\delta}_{\mathrm{om}} = \frac{s-1}{s}\operatorname{err}_{\mathrm{om}} < \operatorname{err}_{\mathrm{om}}$,
we obtain

$$
-\sum_{v,k} d_{k,v} > s + \frac{D - h_f}{L_H} - s(\Delta_2 + \Delta_3) - s\Delta_\mu - 3\Delta_{\mathrm{sc}} - \operatorname{err}_{\mathrm{om}} \ge s + \eta_{\mathrm{sav}} - \delta_{\mathrm{grid}} - \frac{4}{20000} - \operatorname{err}_{\mathrm{om}} = s + \varepsilon.
$$

Rescaling $d'_{k,v} := \kappa d_{k,v}$ with the type-fixed factor
$\kappa := (s + \varepsilon)/(-\sum_{v,k} d_{k,v}) \in (0, 1)$ gives a
fixed system with $\sum_{v,k} d'_{k,v} = -(s + \varepsilon)$ satisfying
every hypothesis `(3.1)–(3.9)` of
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse and Ferretti (2013), Theorem 3.1]]
($K = \mathbb{Q}$, $S = \{\infty, 2, 3\}$, $n = s \ge 2$, rank $s$ with
$A_v = 1$, $H^* = D = 1$, $R = s + 1$, $\varepsilon = 37/10000$, and
height cutoff $H \ge s^{s/\varepsilon}$ under the theorem's $L^\infty$
sup-norm convention; verified item by item in Section 6 below). Define
the Theorem 3.1 subspace count at $n = s$, $R = s + 1$, $D = 1$ (with
$2^{2s} = 4^s$ and natural logarithms):

$$
N_{\mathrm{EF}}(s, \varepsilon)
:= 10^9 \cdot 4^s \cdot s^{14} \cdot \varepsilon^{-3}
\ln\bigl(3\varepsilon^{-1}(s + 1)\bigr)
\ln\bigl(\varepsilon^{-1}\ln(3(s + 1))\bigr).
$$

Types not realized by any eligible crossing contribute $0$ crossings and
$0$ subspaces.

The number of monotone sequences $(a_k)$ and $(b_k)$ is at most
$\binom{\lfloor \rho s \rfloor + s - 2}{s - 2}\binom{\lfloor \rho s \rfloor + s - 1}{s - 1} \le \binom{\lfloor \rho s \rfloor + s}{s}^2$.
For any real $\rho > 0$ and integer $s \ge 1$, setting
$p := 1/(\rho + 1)$ in
$(p + 1 - p)^{\lfloor\rho s\rfloor + s} \ge \binom{\lfloor\rho s\rfloor + s}{s} p^s (1 - p)^{\lfloor\rho s\rfloor}$
gives
$\binom{\lfloor\rho s\rfloor + s}{s} \le \bigl((\rho + 1)^{\rho + 1}/\rho^\rho\bigr)^s$.
Multiplying by the scalar counts ($< 4.5 \times 10^{18} s$) and
$N_{\mathrm{EF}}(s, \varepsilon)$ shows that for each
$2 \le s \le r + 1$, all eligible crossing vectors with $s$ retained
runs lie in at most
$(4.5 \times 10^{18} s) N_{\mathrm{EF}}(s, \varepsilon) e^{2((\rho + 1)\ln(\rho + 1) - \rho\ln\rho) s}$
proper subspaces of $\mathbb{Q}^s$.

**Separated-scale linear independence.** Because every retained run
starts before $t_{j+1}$ at height $< \frac{7}{4} U$, `(F3)` gives
$d_k < \frac{7}{4} U$ and $D < \frac{7}{4} s U \le \frac{7}{4}(r + 1) U$,
so every hop satisfies

$$
\frac{U}{40000(r + 1)^2} \le d_{i+1} < L_i \le N \le \log_2 Z_* < L_{H,\mathrm{hi}} D < L_{H,\mathrm{hi}}\frac{7}{4}(r + 1) U < 4.14(r + 1) U.
$$

Put $q(r) := \lceil \log_{7/4}(166000 (r + 1)^3) \rceil$, so
$(7/4)^{q(r)} \ge 166000(r + 1)^3 > 40000(r + 1)^2 \cdot 4.14(r + 1)$.
For any $s$ eligible crossings $j_1 < \dots < j_s$ with $s$ retained
runs and all congruent modulo $q(r)$, every pair $a < c$ has
$U_c \ge (7/4)^{q(r)} U_a$, forcing $L_i^{(c)} > L_i^{(a)}$ for all $i$,
hence $S_k^{(c)} - S_i^{(c)} > S_k^{(a)} - S_i^{(a)}$ for all $i < k$.
Right-multiplying the $s \times s$ matrix $(Z_k^{(a)})_{0 \le a, k < s}$
by the unit-determinant upper-triangular column-prefix-sum matrix
transforms entry $(a, i)$ into
$\sum_{j=0}^i Z_j^{(a)} = 2^{S_i^{(a)}} 3^{e_i^{(a)}} a_i^{(a)}$, whose
$2$-adic valuation is exactly $S_i^{(a)}$. In the determinant expansion
over permutations $\pi \in S_s$, term $\pi$ has $2$-adic valuation
$V(\pi) = \sum_{a=0}^{s-1} S_{\pi(a)}^{(a)}$. If $a < c$ and
$\pi(a) < \pi(c)$, swapping $\pi(a)$ and $\pi(c)$ changes $V(\pi)$ by
$-\bigl[(S_{\pi(c)}^{(c)} - S_{\pi(a)}^{(c)}) - (S_{\pi(c)}^{(a)} - S_{\pi(a)}^{(a)})\bigr] < 0$.
Hence the reversal $\pi_*(a) = s - 1 - a$ is the unique minimizer of
$V$, so $v_2(\det) = V(\pi_*)$ and $\det \ne 0$:
$Z^{(1)}, \dots, Z^{(s)}$ are linearly independent over $\mathbb{Q}$.
Thus each proper subspace contains at most $s - 1$ crossings per
congruence class modulo $q(r)$, giving at most

$$
t(s) := (s - 1) \cdot (4.5 \times 10^{18} s) \cdot N_{\mathrm{EF}}(s, \varepsilon) \cdot e^{2\bigl((\rho + 1)\ln(\rho + 1) - \rho\ln\rho\bigr) s}
$$

crossings per congruence class. Including the
$I(r) := \lceil \log_{7/4}(10^6(r + 1)^3) \rceil < 10^{-3} q(r) t(r + 1)$
ineligible scales and using $\ln(\frac{30000}{37}(s + 1)) < 8(s + 1)$,
$\ln(\frac{10000}{37}\ln(3(s + 1))) < 7(s + 1)$,
$q(r) \le 10(r + 1)$, and $\frac{r + 2}{r + 1} \le \frac{4}{3}$ for
$r \ge 2$ gives $F(r) < (r + 1)^{20} e^{A r + 98}$ for all $r \ge 2$,
establishing **(a1)**.

*(Remark at $b_e = 1$.)* Omitting the $1 \le x \le 1024$ check and using
$T(x) = (3x + 1)/2 \le 2x$ ($b_e = 1$) gives
$L_{H,\mathrm{hi}}(1)\cdot \frac{7}{4} < 4.87$ and $C(1) < 5.59$; setting
$q(r) := \lceil \log_{7/4}(195000(r + 1)^3) \rceil \le 10(r + 1)$ still
satisfies $\ln(\text{pref\_const}) < 98$ and $2 C(1) + 1 < 13$, with
$r \ge 367 > 100$ in Section 5 (so $r + 1 \le 1.01 r$ and `(T1)` remain
valid), leaving $T(\delta)$ unchanged.

## 4. Exact $s = 2$, $q = 1$, 2D-grid bound at $B_2 = 9/4$

At $B_2 = 9/4 > \theta$, no $1$-circuit crossing exists at $j = 0$
(since $h_1 \le \theta h_0 < \frac{9}{4} h_0$ by `(F4)`), so every
$j \ge 0$ with $t_{j+1}^{(9/4)} - t_j^{(9/4)} \le 1$ has $j \ge 1$ and
anchored segment $[t_j - 1, t_{j+1})$ consisting of exactly two circuits
($p = s = 2$, zero omitted runs). Writing
$\tilde{z}_0, \tilde{z}_1, \tilde{z}_2$ ($\tilde{h}_k := h(\tilde{z}_k)$)
for the run starts $t_j - 1, t_j, t_{j+1}$:
$\tilde{h}_0 < U := (9/4)^j h_0$, $\tilde{h}_1 \in [U, \theta U)$,
$\tilde{h}_2 \ge \frac{9}{4} U$, whence
$d_1 > \frac{9/4 - \theta}{b} U > 1.1368 U$ and
$d_0 + d_1 > \frac{5/4}{b} U > 2.1368 U$. Form $Z = (Z_0, Z_1)$ with
$Z_0 = 3^{d_0} a_0$, $Z_1 = 2^{g_0} - 1$, and
$Z_0 + Z_1 = 2^N a_1$ ($N = g_0 + d_1$). Then:

- $Z_1 = 2^{g_0} - 1 \le 2^{g_0} \tilde{z}_1 - 1 = Z_0 - 2 < Z_0$, so
  $\|Z\|_\infty = Z_0 = (3/2)^{d_0}(\tilde{z}_0 + 1) \le 2^{\theta U}$,
  hence $L_H \le \theta U$ and $u_{0,\infty} = 0$ identically.
- Since $2^N (a_1 / g) = (Z_0 + Z_1)/g < 2 H$, we have
  $u_{0,2} = N/L_H < 1 + 1/L_H$; and $u_{1,2} = 0$ (since $Z_1$ is odd).
- Writing $g = 3^\mu g'$ ($\mu = \min(v_3(Z_0), v_3(Z_1))$), at least
  one of $u_{0,3}, u_{1,3}$ vanishes identically; for the other
  $k \in \{0, 1\}$, $g' \mid (Z_k / 3^{v_3(Z_k)})$ forces
  $3^{v_3(Z_k) - \mu} \le Z_k/(3^\mu g') \le Z_0/g = H$, so
  $u_{k,3} \le 1$.
- The exact product is
  $\Pi = 2^{-N} \frac{(Z_0 |Z_0|_3)(Z_1 |Z_1|_3)}{(Z_0/3^\mu)^2} < 2^{-(g_0 + d_1)} \frac{2^{\tilde{h}_0 - d_0} 2^{g_0}}{H^2} = 2^{-(d_0 + d_1 - \tilde{h}_0)} H^{-2}$,
  giving saving
  $\frac{\sigma}{L_H} = \frac{d_0 + d_1 - \tilde{h}_0}{L_H} > \frac{5/(4b) - 1}{\theta} > 0.71729$.
- Take eligible scales $U \ge 200$ ($I = \lceil \log_{9/4}(200) \rceil = 7$)
  and $\varepsilon_2 := 1/2$. Then
  $L_H \ge N - 1 \ge \sigma - 1 > 226 > 4 = \log_2(2^{2/\varepsilon_2})$,
  so $u_{0,2} < 1.005$. Discretizing the two nonzero exponents
  $(u_{0,2}, u_{k,3}) \in [0, 1.005] \times [0, 1]$ on step $1/10$
  ($11 \times 11$ grid $\times 2$ choices of $k \in \{0, 1\} = 242$
  fixed types) and applying Theorem 3.1 only to **realized** types
  (unrealized grid pairs contribute $0$ crossings and $0$ subspaces),
  setting
  $d_{1,\infty} := -(2 + 1/2) - d_{0,2} - d_{k,3}$ gives
  $u_{1,\infty} > 2.71729 - (u_{0,2} + u_{k,3}) > 2.51729 + d_{0,2} + d_{k,3} > -d_{1,\infty}$;
  since every realized crossing satisfies $0 < u_{1,\infty} = \log_H(Z_0/Z_1) \le 1$,
  every realized type satisfies $-1 < d_{1,\infty} \le -1/2 < 0$ and all
  hypotheses `(3.1)–(3.9)` of Theorem 3.1 (Section 6).
- For any two eligible scales $j_1 < j_2$, $U_{j_2} \ge \frac{9}{4} U_{j_1}$
  gives
  $N^{(2)} \ge d_1^{(2)} > 1.1368 \cdot 2.25 U_{j_1} > 2.55 U_{j_1} > \theta U_{j_1} + 1 > N^{(1)}$,
  so
  $\det \binom{Z_0^{(1)}\;\; Z_0^{(1)}+Z_1^{(1)}}{Z_0^{(2)}\;\; Z_0^{(2)}+Z_1^{(2)}} \equiv 2^{N^{(1)}}(\text{odd}) \pmod{2^{N^{(1)}+1}} \ne 0$:
  no two eligible crossings lie in the same proper subspace of
  $\mathbb{Q}^2$ ($q = 1$). Evaluating
  $N_{\mathrm{EF}}(2, 1/2) = 10^9 \cdot 4^2 \cdot 2^{14} \cdot 2^3 \ln(18)\ln(2\ln 9) = 10^9 \cdot 2^{21} \ln(18)\ln(2\ln 9)$
  gives
  $F_{9/4}(1) \le 7 + 242 N_{\mathrm{EF}}(2, 1/2) < 2.18 \times 10^{18}$,
  establishing **(a2)**.

## 5. Deductions of (b), (c1)-(c3), and (d)

- **Clause (b).** Put
  $J := \lfloor \log_{B_0}(\max_{0 \le i \le M} h_i / h_0) \rfloor \ge 0$;
  the $J$ crossings $[t_j^{(B_0)}, t_{j+1}^{(B_0)})$ ($0 \le j < J$) are
  pairwise disjoint subsets of $\{0, \dots, M - 1\}$. At most
  $M/(r + 1)$ take $\ge r + 1$ circuits and at most $F_{B_0}(r)$ take
  $\le r$, giving the crossing bound

$$
\ln\!\left(\frac{\max_{0 \le i \le M} h_i}{h_0}\right) < \ln B_0 \left(1 + \frac{M}{r + 1} + F_{B_0}(r)\right).
$$

  Specialize to $B_0 = 7/4$. For $0 < \delta \le 1$,
  $\lambda := \ln(1/\delta) \ge 0$, and
  $x \ge T(\delta) = \frac{4000}{\delta}(1 + \lambda)$, set
  $\eta := \delta / (2\ln(7/4))$, $B_{\mathrm{st}} := A + \eta$, and
  $r := \lfloor x / B_{\mathrm{st}} \rfloor$. Then
  $2\ln(7/4) B_{\mathrm{st}} = 2 C + \delta < 12$, so
  $\eta/B_{\mathrm{st}} > \delta/12$, $r > 370 > 100$ (hence
  $r + 1 \le 1.01 r \le 1.01 x / A$), and $r + 1 > x / B_{\mathrm{st}}$.
  Using **(a1)**, `(T1)` $F(r) \le (\eta/2) e^x / x$ reduces to
  $\frac{\delta x}{12} - 21\ln x \ge 98 - 20\ln(A/1.01) + \ln(4\ln(7/4)) + \lambda$
  (right-hand side $< 53.9 + \lambda$); the left-hand side has positive
  derivative for $x \ge 252/\delta < T(\delta)$ and at $x = T(\delta)$
  is at least
  $(\frac{4000}{12} - 21\ln 4000) + (\frac{4000}{12} - 42)\lambda > 53.9 + \lambda$.
  Likewise `(T2)` $(2x + 7/2)/\ln(7/4) + 1 \le (\eta/2) e^x / x$ holds
  for all $x \ge T(\delta) \ge 4000$ since the left-hand side is $< 5x$
  while $\delta \ge 4000/x$ gives right-hand side
  $\ge \frac{4000 e^x}{4\ln(7/4) x^2} > 5x$. Taking $x = \ln M$ gives
  $\ln(\max_i h_i/h_0) < \ln(7/4)(B_{\mathrm{st}} + \eta/2 + \eta/2) M/\ln M = (C + \delta) M / \ln M$,
  establishing **(b)**.

- **Cycles (`L328` to $h_0$ and (c1)-(c3)).** Let a positive $T$-cycle
  have least period $n$, $K \ge 2$ odd elements, and $m$ circuits. Its
  least element $x_{\min}$ is odd (else $T(x_{\min}) < x_{\min}$) and
  its predecessor $y$ is even (else $x_{\min} = (3y + 1)/2 > y$), so
  $x_{\min}$ starts a circuit. Listing the circuit starts as
  $z_0 = x_{\min}, \dots, z_{m-1}, z_m = z_0$, `(F1)` and `(F3)` give
  $K = \sum_{i=0}^{m-1} d_i \le m \max_{0 \le i \le m} h_i$. Multiplying
  $T(x)/x$ around the cycle gives
  $1 = 2^{-n} 3^K \prod_{x \text{ odd}} (1 + \frac{1}{3x})$, hence
  $0 < n - K\theta = \sum_{x \text{ odd}} \log_2(1 + \frac{1}{3x}) < \frac{K}{3 x_{\min}\ln 2}$.
  By `L328` at $p = n, q = K$,
  $n - K\theta > \frac{1}{360 K^{133/10}}$, so
  $x_{\min} < \frac{120}{\ln 2} K^{143/10}$. Since
  $\frac{120}{\ln 2} + 1 < 175$ and
  $\log_2 175 < \frac{77}{10} \le \frac{77}{10}\log_2 K$ ($K \ge 2$),
  we obtain $h_0 = h(x_{\min}) < 22\log_2 K$ and
  $\ln h_0 < \ln(22/\ln 2) + \ln\ln K < \frac{7}{2} + \ln\ln K$.
  Putting $Y := \ln K$, the crossing bound applied to
  $K \le m \max_i h_i$ yields

$$
Y - \ln Y < a_{B_0}(r) := \ln m + \frac{7}{2} + \ln B_0 \left(1 + \frac{m}{r + 1} + F_{B_0}(r)\right).
$$

  For any real $Y_1 \ge 1$ with $Y_1 - \ln Y_1 \ge a_{B_0}(r)$, one must
  have $Y < Y_1$ (trivially if $Y < 1$; if $Y \ge 1$, because
  $u \mapsto u - \ln u$ increases on $[1, \infty)$).

  - **(c1):** At $B_0 = 7/4$, $x = \ln m \ge T(\delta)$, and
    $Y_1 := (C + \delta) m / x > 1$, `(T1)` and `(T2)` give
    $Y_1 - a_{7/4}(r) > \ln(7/4)(\eta/2) m/x - x - 7/2 - \ln(7/4) \ge x$,
    while $\ln Y_1 = \ln(C + \delta) + x - \ln x \le x$ (since
    $C + \delta < 7 < x$). Thus $Y_1 - \ln Y_1 > a_{7/4}(r)$, forcing
    $\ln K < (C + \delta) m / \ln m$.
  - **(c2):** At $B_0 = 9/4$, $r = 1$, and $Y_1 := \lambda_0 m > 1$, the
    condition $Y_1 - \ln Y_1 \ge a_{9/4}(1)$ is
    $\psi(x) := (\lambda_0 - \frac{1}{2}\ln(9/4)) e^x - 2x - \frac{7}{2} - \ln\lambda_0 - \ln(9/4)(1 + F_{9/4}(1)) \ge 0$
    at $x = \ln m$. Since
    $\lambda_0 - \frac{1}{2}\ln(9/4) > 0.05509 > 0$, $\psi'(x) > 0$ for
    $x \ge 4$, and 256-bit ball arithmetic certifies
    $\psi(45) > 1.63 \times 10^{17} > 0$, establishing
    $\ln K < m \ln(\log_2 3)$ for all $\ln m \ge 45$.
  - **(c3):** By `(F4)`, $\max_i h_i \le \theta^{m-1} h_0$, so
    $\ln K \le \ln m + \lambda_0 m + \frac{7}{2} + \ln\ln K$; using
    $\ln\ln K \le \frac{1}{2}\ln K$, $\ln m \le m - 1$, and
    $2\lambda_0 < 1$ gives $\ln K < 3m + 5$. Put $L := \ln K$ and
    suppose $\ln L \ge T(\delta) + 2$. If $\ln m < T(\delta)$, then
    $L < 3 e^{T(\delta)} + 5 < e^{T(\delta) + 2}$, contradiction. Hence
    $\ln m \ge T(\delta)$ (so $m > e$), and **(c1)** gives
    $L < (C + \delta) m / \ln m$. If $m \le L\ln L / (C + \delta)$,
    monotonicity of $t / \ln t$ on $[e, \infty)$ yields
    $L < \frac{L\ln L}{\ln L + \ln\ln L - \ln(C + \delta)} < L$ (as
    $\ln L \ge T(\delta) + 2 > C + \delta$), contradiction. Thus
    $m > (\ln K)(\ln\ln K)/(C + \delta)$.

- **Clause (d).** Let $N_t$ be the number of maximal odd runs starting
  before time $t$ on the orbit of $n \ge 1$; then $E_t \ge N_t - 1$,
  $h_0 \le h(n)$, and the odd-step count $O_t = t - E_t$ satisfies
  $O_t \le N_t \max_{0 \le i < N_t} h_i$ by `(F3)`. Fix any
  $\delta \in (0, 1]$. For all $t$ with $E_t < t/2$, $O_t > t/2$, and
  since $O_t \le N_t h(n) \theta^{N_t}$ by `(F4)`, $N_t \to \infty$ as
  $t \to \infty$. Once $\ln(N_t - 1) \ge T(\delta)$, Clause (b) at
  $M = N_t - 1$ yields
  $\ln(t / 2) < \ln O_t \le \ln(N_t h(n)) + (C + \delta)(N_t - 1)/\ln(N_t - 1)$,
  forcing
  $N_t \ge \bigl(\frac{1}{C + \delta} - o(1)\bigr) \ln t \ln\ln t$.
  Letting $\delta \to 0^+$ yields
  $\liminf_{t \to \infty} \frac{E_t}{\ln t \ln\ln t} \ge \frac{1}{C} > 0.18507$.
  $\square$

## 6. Evertse–Ferretti (2013), Theorem 3.1: hypotheses `(3.1)–(3.10)` and norm convention

Sections 3 and 4 consume Theorem 3.1 (displays `(3.1)–(3.10)`, journal
pp. 523–524) of
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse and Ferretti (2013)]]
(held in the library at read status *claims checked; proof not
verified*), using the exact height and norm conventions recorded on
[[../library/evertse_ferretti_2013_quantitative_subspace/definitions|its definitions page]].

**Norm and height convention ($L^\infty$, not $L^2$).** Theorem 3.1 is
stated with the **sup-norm ($L^\infty$)** at every place $v \in S$,
$\|x\|_v = \max_j \|x_j\|_v$, the absolute projective **sup-norm**
height $H(x) = \prod_{w \in M_E} \max_j \|x_j\|_w$, and the
inhomogeneous **sup-norm** coefficient height
$H^*(L) = H(1, \alpha_1, \dots, \alpha_n)$ for
$L = \sum_{j=1}^n \alpha_j X_j$. For a nonzero integer vector
$Z \in \mathbb{Z}^s$ with coordinate gcd $g = \gcd(Z_0, \dots, Z_{s-1})$,
this gives $H(Z) = \|Z\|_\infty / g = \max_k |Z_k| / g$ identically,
matching Section 2's $H$. Evertse and Ferretti define the Euclidean
($L^2$) height $H_2$ separately in Section 6 for subspaces, not in
Theorem 3.1. Consequently, an $L^2$-norm test vector such as the
primitive pair $(Z_0, Z_1) = (901, 635)$ ($Z_0 + Z_1 = 3 \cdot 2^9$)
does not violate Theorem 3.1 or Section 4: under Theorem 3.1's actual
$L^\infty$ convention, $H^*(X_0 + X_1) = H(1, 1, 1) = 1$,
$H(Z) = \max(901, 635) = 901$, $|F_{0,2}(Z)|_2 / \|Z\|_2 = 2^{-9}$, and
$901^9 < 2^{90}$ holds (giving $2^{-9} \le H(Z)^{-9/10}$); the
inequality $(901^2 + 635^2)^9 > 2^{180}$ applies only to the Euclidean
height $H_2(Z)$, which is not the height in Theorem 3.1.

**Item-by-item check of `(3.1)–(3.10)` (Sections 3 and 4).**

- **Field and Galois group.** $K = \mathbb{Q}$. The normalized absolute
  values on $\mathbb{Q}$ are $|\cdot|_\infty$ and $|\cdot|_p$. Since
  $Z \in \mathbb{Q}^s$, $G_{\mathbb{Q}}$ acts trivially on $Z$ and the
  Galois maximum $\max_{\sigma \in G_{\mathbb{Q}}}$ in `(3.7)` equals
  the value at $Z$ itself.
- **Dimension and places.** $n = s \ge 2$ (Section 3: $2 \le s \le r+1$;
  Section 4: $s = 2$) and $S = \{\infty, 2, 3\} \subset M_{\mathbb{Q}}$
  finite.
- **Rank-$s$ forms, `(3.1)`.** At $v \in \{\infty, 3\}$, the $s$ forms
  $(X_0, \dots, X_{s-1})$ are the coordinate basis; at $v = 2$, the $s$
  forms $(\sum_{j=0}^{s-1} X_j, X_1, \dots, X_{s-1})$ have an
  upper-triangular coefficient matrix with $1$'s on the diagonal. All
  three tuples have rank $s$.
- **Coefficient heights and degrees, `(3.2)`.** Every coefficient lies
  in $\{0, 1\} \subset \mathbb{Q}$. Under the sup-norm definition
  $H^*(L) = H(1, \alpha_1, \dots, \alpha_s)$, every form satisfies
  $H^*(F_{k,v}) = 1$ (including $H^*(F_{0,2}) = H(1, 1, \dots, 1) = 1$)
  and $[\mathbb{Q}(F_{k,v}):\mathbb{Q}] = 1$, so $H^* = 1$ and $D = 1$.
- **Number of distinct forms, `(3.3)`.** The union across $v \in S$ is
  $\{X_0, \dots, X_{s-1}, \sum_{j=0}^{s-1} X_j\}$, of cardinality
  $s + 1$, so $R = s + 1$.
- **Exponents, `(3.4)–(3.5)`.** For every realized type, all exponents
  are nonpositive and fixed by the type alone (independent of $Z$), with
  $\sum_{v,k} d'_{k,v} = -(s + \varepsilon)$ at
  $\varepsilon = 37/10000 \in (0, 1]$ in Section 3 and
  $\sum_{v,k} d_{k,v} = -(2 + \varepsilon_2)$ at
  $\varepsilon_2 = 1/2 \in (0, 1]$ in Section 4.
- **Determinants, `(3.6)`.** Each $s \times s$ coefficient matrix has
  determinant $+1$, so $A_v = \|\det(F_{0,v}, \dots, F_{s-1,v})\|_v^{1/s} = 1$
  for every $v \in S$.
- **System inequalities, `(3.7)–(3.8)`.** For every nonzero crossing
  vector $Z$ belonging to a realized type,
  $\|F_{k,v}(Z)\|_v / \|Z\|_v = H(Z)^{-u_{k,v}} \le H(Z)^{d'_{k,v}} = A_v H(Z)^{d'_{k,v}}$
  in Section 3 (and with $d_{k,v}$ in Section 4), using the theorem's
  $L^\infty$ norm $\|Z\|_v = \max_k |Z_k|_v$ and sup height $H(Z)$.
- **Height cutoff, `(3.9)`.**
  $C_1 = \max\{(H^*)^{1/(3RD)}, n^{n/\varepsilon}\} = \max\{1, s^{s/\varepsilon}\} = s^{s/\varepsilon}$.
  Section 2 certifies $H(Z) \ge s^{s/\varepsilon}$ for every eligible
  scale $U \ge 10^6(r + 1)^3$ ($\varepsilon = 37/10000$); Section 4
  certifies $H(Z) > 2^{226} > 16 = 2^{2/(1/2)}$ for every eligible scale
  $U \ge 200$ ($s = 2, \varepsilon_2 = 1/2$).
- **Subspace count, `(3.10)`.** Theorem 3.1 bounds the number of proper
  $\overline{\mathbb{Q}}$-linear subspaces (all defined over
  $\mathbb{Q}$) covering the solutions above $C_1$ by
  $10^9 \cdot 2^{2n} n^{14} \varepsilon^{-3} \ln(3\varepsilon^{-1} R D) \ln(\varepsilon^{-1} \ln(3 R D))$
  (natural logarithms). Substituting $n = s$, $R = s + 1$, $D = 1$, and
  $2^{2s} = 4^s$ yields $N_{\mathrm{EF}}(s, \varepsilon)$ identically in
  Section 3 and $N_{\mathrm{EF}}(2, 1/2) = 10^9 \cdot 2^{21} \ln(18)\ln(2\ln 9)$
  in Section 4.
