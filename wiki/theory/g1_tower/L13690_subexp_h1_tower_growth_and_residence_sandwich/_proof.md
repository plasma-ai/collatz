---
name: theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_proof
desc: |
  Complete proof of L13690: coarse-skip single-window collapse on arbitrary
  anchor subsequences, convex stopping-time potential Phi(y) = y ln y / ln ln y
  for sub-exponential H1 height/time ceilings and dual pd-anchor density, sharp
  all-windows depth rate 3*lambda_*, and two-sided L13633 residence sandwich.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_proof

[[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_index|..]]

***

This page proves [[theory/g1_tower/L13690_subexp_h1_tower_growth_and_residence_sandwich/_index|L13690]] conditionally on `L13653`, building on `L13677`, `L13679`, `L13683`, `L577`, `L1453`, `L13493`, `L13494`, `L13495`, `L13611`, `L13612`, `L13622`, and `L13633`. Throughout, $\alpha := \log_2 3 = 1.5849625007\dots$ and $B(r, R, 1, n) := 2^{(16(r + R + 1))^{3r + 70} \cdot 2^7 \cdot (n + 1)^6 \cdot (\lfloor\log_2(2(n + 1))\rfloor + 1)^7}$ is the `L13653` `singleBound` threshold.

## 1. Proof of Clause (a) (Generalized Aggregate-Stretch Single-Window Collapse)

Follow `L13493` verbatim, noting that `L13493` requires only that $c'_0 < c'_1 < \dots < c'_k$ be strictly increasing anchors (each stretch $G'_i \ge 1$ may contain arbitrary whole odd runs, contributing $o'_i \le G'_i$ odd steps). Define the window vector $z = (z_0, \dots, z_k) \in \mathbb{Z}_{>0}^{k+1}$ by $z_0 = 3^{D'} m'_0$ and $z_{i+1} = 2^{S'_i} 3^{D'_{>i}} A'_i$, where $S'_i = \sum_{j < i} K'_j$ ($S'_0 = 0$, $S'_k = N'$), $D'_i = d'_i + o'_i$, $D' = \sum_{i < k} D'_i$, and $A'_i$ is the odd toll of stretch $i$. By `L13493` `(P)` and `(T1)–(T4)`:

- The exact prefix sums $P'_i := z_0 + \dots + z_i = 2^{S'_i} 3^{D'_{\ge i}} m'_i$ obey $v_2(P'_i) = S'_i$ identically for all $0 \le i \le k$;
- $\log_2 A'_i \le \alpha G'_i$ for all $0 \le i < k$;
- Putting $g := \gcd(z_0, \dots, z_k)$ (odd), $x := z / g \in \mathbb{Z}^{k+1}$ is primitive with $H := \|x\|_\infty = \exp(h_{\mathrm{proj}}(x))$ satisfying
  $$2^{N'} \le x_0 + \dots + x_k \le (k + 1) H \implies \log_2 H \ge N' - \log_2(k + 1) \ge \frac{999}{1000} N'$$
  (using $N' > 1000(k + 1)\log_2(2k + 2)$), and by `L13493` `(T4)` ($2^{N'} m'_k \le 3^{N' + d'_0} m'_0$) with $N' \ge \max(\lambda \log_2 m'_0, \gamma d'_0)$,
  $$\log_2 H \le \alpha(N' + d'_0) + \log_2 m'_0 \le \left(\alpha + \frac{\alpha}{\gamma} + \frac{1}{\lambda}\right) N' = C_{\gamma, \lambda} N'.$$

Apply `L13653` at $r = k + 1$, $R = k + 2$, forms $L_0 = e_0, \dots, L_k = e_k, L_{k+1} = (1, \dots, 1)$ ($h(L) = 0$), $T = \{2, 3\}$, identity frames at $\infty$ and $3$, and $\{L_{k+1}, e_1, \dots, e_k\}$ at $2$. By `L13493` `(M)`,
$$\Lambda(x) \le 2^{-N'} m'_0 A'_0 \cdots A'_{k-1} H^{-(k+1)},$$
where the aggregate-stretch and bank hypotheses give
$$N' - \log_2 m'_0 - \sum_{i=0}^{k-1} \log_2 A'_i \;\ge\; N' - \frac{N'}{\lambda} - \alpha \theta N' \;=\; \mu N' \;\ge\; \frac{\mu}{C_{\gamma, \lambda}} \log_2 H \;>\; \frac{1}{n_{\mathrm{win}} + 1} \log_2 H$$
(since $n_{\mathrm{win}} = \lceil C_{\gamma, \lambda} / \mu \rceil \ge C_{\gamma, \lambda} / \mu \implies n_{\mathrm{win}} + 1 > C_{\gamma, \lambda} / \mu$). Thus $\Lambda(x) < H^{-(k + 1 + 1/(n_{\mathrm{win}} + 1))}$. By $N' > N_0(k, \lambda, \gamma, \theta)$, $h_{\mathrm{proj}}(x) = \ln H \ge \frac{999 \ln 2}{1000} N' > B(k + 1, k + 2, 1, n_{\mathrm{win}})(1 + \ln 6)$.

`L13653` returns a primitive vector $y = (y_0, \dots, y_k) \in \mathbb{Z}^{k+1} \setminus \{0\}$ with $y \cdot z = 0$ and $\|y\|_\infty \le \exp(4^{k+1}(k + 2)^2)$. Summation by parts yields
$$0 = y \cdot z = \sum_{i=0}^{k-1} (y_i - y_{i+1}) P'_i + y_k P'_k.$$
Not all $y_i$ coincide (else $y_0 P'_k = y_0 2^{N'} m'_k \ne 0$). Setting $i^* := \min\{0 \le i < k : y_i \ne y_{i+1}\}$, every term on the right of $(y_{i^*} - y_{i^*+1}) P'_{i^*} = -\sum_{i = i^*+1}^{k-1} (y_i - y_{i+1}) P'_i - y_k P'_k$ has $2$-adic valuation at least $S'_{i^*+1} = S'_{i^*} + K'_{i^*}$, while $v_2(P'_{i^*}) = S'_{i^*}$. Hence $2^{K'_{i^*}} \mid (y_{i^*} - y_{i^*+1}) \ne 0$, giving $2^{K'_{i^*}} \le 2 \|y\|_\infty \le 2 \exp(4^{k+1}(k + 2)^2)$, i.e., $K'_{i^*} \le C_{\mathrm{hop}}(k)$.

## 2. Proof of Clause (b) (Sub-Exponential `H1` Growth, Dual PD-Anchor Count, & All-Windows Rate)

Fix $\varepsilon \in (0, 1/10)$. Since $a_0 \in [2/5, 1/\alpha)$ and $\limsup G_r / K_r \le 1 - a_0$, choose $\delta_0 > 0$ small enough that $\theta_0 := 1 - a_0 + \delta_0 < 1/\alpha$, $\theta := 1 - a_0 + 2\delta_0 < 1/\alpha$, and $\lambda := \lambda_*(a_0) + \varepsilon$ satisfy $\mu := 1 - 1/\lambda - \alpha\theta > 0$. Set $\gamma := \varepsilon$, $\Lambda := 1 + (\alpha - 1)\lambda = \Lambda_*(a_0) + (\alpha - 1)\varepsilon$, and choose $\delta_1 > 0$ so that $a_0 \delta_1 (\frac{1}{\lambda} + \frac{1}{\gamma}) \le \delta_0$. By `L13494` `(P3)–(P4)` and the asymptotic ratio hypothesis at $a_0$, there exists $r_0 \ge 1$ such that $2 G_r < 3 d_{r+1}$ and $G_r \le \theta_0 K_r$ for all $r \ge r_0$.

### Clause (b1) (Fixed-$k$ height ratio)

Fix $k \ge 2$. Since $d_r \to \infty$ under `H1`, for all large $r \ge r_0$ every $j \in \{0, \dots, k - 1\}$ obeys $K_{r+j} \ge d_{r+j+1} > \max(C_{\mathrm{hop}}(k), N_0(k, \lambda, \gamma, \theta)/k)$. Clause (a) applied to $(c_r, \dots, c_{r+k})$ rules out $N' \ge \max(\lambda \log_2 m_r, \gamma d_r)$. Since $c_{r+k} - c_r = N' + d_r - d_{r+k} \le N' + d_r$, `L13493` `(T4)` gives $h_{r+k} \le h_r + (\alpha - 1)(N' + d_r)$:

- If $N' < \lambda(h_r - d_r)$: since $\lambda > 1$, $N' + d_r < \lambda h_r - (\lambda - 1) d_r \le \lambda h_r$, so $h_{r+k} < \Lambda h_r$.
- If $N' < \gamma d_r$: $N' + d_r < (1 + \gamma) h_r$, so $h_{r+k} < (1 + (\alpha - 1)(1 + \gamma)) h_r < 2 h_r < \Lambda h_r$.

Letting $\varepsilon \downarrow 0$ yields $\limsup_{r \to \infty} h_{r+k}/h_r \le \Lambda_*(a_0)$ (at the unconditional `H1` baseline $a_0 = 2/5$, conditionally on `L13653`, $\Lambda_*(2/5) = 12.932531\dots < 13$).

### Clause (b2) (Sub-exponential ceiling via coarse-skip stopping times, conditional on `L13653`)

Here $n_{\mathrm{win}} = \lceil C_{\gamma, \lambda}/\mu \rceil$ depends only on $(a_0, \varepsilon)$, not on $k$. From `L13653`,
$$\ln\ln B(k + 1, k + 2, 1, n_{\mathrm{win}}) = (3k + 73)\ln(32k + 64) + O_{a_0, \varepsilon}(1) = 3 k \ln k + O_{a_0, \varepsilon}(k).$$
Choose $H_* = H_*(a_0, \varepsilon) \ge \exp(\exp(\exp(10)))$ such that for every $H \ge H_*$, setting $k(H) := \lfloor \frac{\ln\ln H}{(3 + \varepsilon)\ln\ln\ln H} \rfloor$:

1. $k(H) \ge 2$ and $k(H) \ge \frac{\ln\ln H}{(3 + 2\varepsilon)\ln\ln\ln H}$;
2. $\ln\ln B(k(H) + 1, k(H) + 2, 1, n_{\mathrm{win}}) \le \frac{3 + \varepsilon/2}{3 + \varepsilon}\ln\ln H$, whence $N_0(k(H), \lambda, \gamma, \theta) \le \varepsilon H$;
3. $C_{\mathrm{hop}}(k(H)) \le H^{1/4}$, whence $\Delta_{\max}(H) := \lfloor \frac{\delta_1 H}{C_{\mathrm{hop}}(k(H))} \rfloor \ge \max(k(H), H^{1/2})$;
4. For the convex potential $\Phi(y) := \frac{y \ln y}{\ln\ln y}$ (with $\Phi'(y) = \frac{\ln y}{\ln\ln y}(1 + \frac{1}{\ln y} - \frac{1}{\ln y \ln\ln y}) > 0$ and $\Phi''(y) > 0$ for all $y \ge e^{e^2}$), putting $y := \ln H \ge \ln H_*$:
   $$\Phi'(y + \ln \Lambda) \le \left(1 + \frac{\varepsilon}{10}\right)\frac{\ln y}{\ln\ln y}, \qquad \Phi(y + k(H)\ln(16\alpha) + \ln 3) - \Phi(y) \le H^{1/4} \le \Delta_{\max}(H).$$

Put $H_r := \max(H_*, \max_{r_0 \le s \le r} h_s)$ and $y_r := \ln H_r$. Define stopping indices $r_0 < r_1 < r_2 < \dots$ recursively: given $r_m$, set $k_m := k(H_{r_m})$, $C_m := C_{\mathrm{hop}}(k_m)$, and $\Delta_m := \Delta_{\max}(H_{r_m})$. Call $j \in [r_m, r_m + \Delta_m)$ a **big hop** if $K_j > C_m$, and a **small hop** otherwise.

- **Case A (at least $k_m$ big hops in $[r_m, r_m + \Delta_m)$):** Let $r_m \le j_0 < \dots < j_{k_m - 1} < r_m + \Delta_m$ be the first $k_m$ big hops, set $r_{m+1} := j_{k_m - 1} + 1 \le r_m + \Delta_m$ ($\Delta r_m := r_{m+1} - r_m \ge k_m$), and form the coarse anchor window $c'_0 := c_{r_m}$, $c'_{q+1} := c_{j_q + 1}$ ($0 \le q < k_m$). Putting $u_0 := r_m$ and $u_q := j_{q-1} + 1$ ($q \ge 1$), each coarse hop telescopes as $K'_q = \sum_{j = u_q}^{j_q} K_j \ge K_{j_q} > C_m$, with total length $N' = \sum_{j = r_m}^{r_{m+1} - 1} K_j$. The small hops sum to $S_{\mathrm{small}} \le \Delta r_m \cdot C_m \le \Delta_m C_m \le \delta_1 H_{r_m}$, and since $G'_q = (\sum_{j = u_q}^{j_q - 1} K_j) + G_{j_q}$ with $G_{j_q} \le \theta_0 K_{j_q}$,
  $$\sum_{q=0}^{k_m - 1} G'_q \;\le\; S_{\mathrm{small}} + \theta_0 (N' - S_{\mathrm{small}}) \;=\; \theta_0 N' + (1 - \theta_0) S_{\mathrm{small}} \;\le\; \theta_0 N' + a_0 \delta_1 H_{r_m}.$$
  If $N' > \max(\lambda(H_{r_m} - d_{r_m}), \gamma d_{r_m}, N_0(k_m, \lambda, \gamma, \theta))$, then $N' > \max(\lambda \log_2 m_{r_m}, \gamma d_{r_m})$ and $H_{r_m} = (H_{r_m} - d_{r_m}) + d_{r_m} < (\frac{1}{\lambda} + \frac{1}{\gamma}) N'$, giving $\sum_{q < k_m} G'_q \le (\theta_0 + \delta_0) N' = \theta N'$ and contradicting Clause (a) since every $K'_q > C_m$. Therefore $N' \le \max(\lambda(H_{r_m} - d_{r_m}), \gamma d_{r_m}, \varepsilon H_{r_m})$, so every $s \in [r_m, r_{m+1}]$ obeys $h_s \le H_{r_m} + (\alpha - 1)(N' + d_{r_m}) \le \Lambda H_{r_m}$. Thus $y_{r_{m+1}} \le y_{r_m} + \ln \Lambda$, and by convexity of $\Phi$,
  $$\Phi(y_{r_{m+1}}) - \Phi(y_{r_m}) \;\le\; (\ln \Lambda)\,\Phi'(y_{r_m} + \ln \Lambda) \;\le\; (3 + 3\varepsilon)(\ln \Lambda)\, k_m \;\le\; (3 + 3\varepsilon)(\ln \Lambda)\, \Delta r_m.$$
- **Case B (fewer than $k_m$ big hops in $[r_m, r_m + \Delta_m)$):** Set $r_{m+1} := r_m + \Delta_m$. Across $j \in [r_m, r_{m+1})$: big hops (at most $k_m - 1$) obey $h_{j+1} < 16 h_j$ by `L13494` `(P5)`; a small hop right after a big hop (or at $j = r_m$) obeys $h_{j+1} \le \alpha h_j + (\alpha - 1) C_m$; and a small hop after a small hop obeys $h_{j+1} \le h_j + 2(\alpha - 1) C_m$. Propagating gives $h_s \le 16^{k_m - 1} \alpha^{k_m}(H_{r_m} + 2 \Delta_m C_m) < 3 (16\alpha)^{k_m} H_{r_m}$ for every $s \in [r_m, r_{m+1}]$, whence $y_s \le y_{r_m} + k_m \ln(16\alpha) + \ln 3$ and $\Phi(y_{r_{m+1}}) - \Phi(y_{r_m}) \le \Delta_m < (3 + 3\varepsilon)(\ln \Lambda)\, \Delta r_m$.

Telescoping from $0$ to $m$ gives $\Phi(y_{r_m}) \le \Phi(y_{r_0}) + (3 + 3\varepsilon)(\ln \Lambda)(r_m - r_0)$. For any large $r \ge r_0$ with $r_m \le r < r_{m+1}$, inverting $y \ln y / \ln\ln y \le (3 + 4\varepsilon)(\ln \Lambda) r$ gives $y_{r_m} \le (3 + 5\varepsilon)(\ln \Lambda) \frac{r \ln\ln r}{\ln r}$, and since $y_r \le y_{r_m} + O(\ln y_{r_m})$, letting $\varepsilon \downarrow 0$ yields $\limsup_{r \to \infty} (\ln h_r)/(r \ln\ln r / \ln r) \le 3 \ln \Lambda_*(a_0)$. Finally, $c_{s+1} - c_s = d_s + G_s < d_s + \frac{3}{2} d_{s+1} \le h_s + \frac{3}{2} h_{s+1}$ sums to $c_r \le c_{r_0} + \frac{5}{2} r H_r$, giving the identical ceiling for $\ln c_r$.

### Clause (b3) (Dual pd-anchor count)

For any $C > 3 \ln \Lambda_*(a_0)$ and all large $T$, putting $r := P(T)$ gives $c_r > T$, so $\ln T < \ln c_r \le C \frac{r \ln\ln r}{\ln r}$. Evaluating at $r_0(T) := \frac{1 - \varepsilon}{C} \frac{(\ln T)(\ln\ln T)}{\ln\ln\ln T}$ gives $C \frac{r_0 \ln\ln r_0}{\ln r_0} = (1 - \varepsilon + o(1)) \ln T < \ln T$, forcing $P(T) \ge r_0(T)$. Letting $C \downarrow 3 \ln \Lambda_*(a_0)$ and $\varepsilon \downarrow 0$ gives Clause (b3).

### Clause (b4) (Sharp all-windows depth rate)

Fix $\varepsilon \in (0, 1)$, put $\delta := \frac{\varepsilon}{3 \lambda_*(a_0)}$, $\lambda := \lambda_*(a_0) + \delta / 2$, $\gamma := 1$, and pick $\delta_0 > 0$ so that $\theta := 1 - a_0 + \delta_0 < 1/\alpha$ satisfies $1 - 1/\lambda - \alpha\theta > 0$. On $k_r = \lfloor \frac{\ln\ln h_r}{(3 + \delta)\ln\ln\ln h_r} \rfloor$, for all large $r$ we have $k_r \ge \frac{\ln\ln h_r}{(3 + 2\delta)\ln\ln\ln h_r}$, $N_0(k_r, \lambda, 1, \theta) \le \delta h_r$, and $C_{\mathrm{hop}}(k_r) \le h_r^{1/4} < \frac{\lambda h_r}{k_r}$. If $\min_{1 \le j \le k_r} d_{r+j} \ge \frac{\lambda h_r}{k_r}$, then every consecutive hop in $(c_r, \dots, c_{r + k_r})$ satisfies $K_{r+j} \ge d_{r+j+1} > C_{\mathrm{hop}}(k_r)$ and $N' \ge \lambda h_r \ge \max(\lambda \log_2 m_r, d_r, N_0)$, contradicting Clause (a). Since $\lambda_*(a_0) \ge \frac{1}{2 - \alpha} = 2.409420\dots > 2.4$,
$$\lambda(3 + 2\delta) = 3\lambda_*(a_0) + \varepsilon\!\left(\frac{2}{3} + \frac{1}{2\lambda_*(a_0)} + \frac{\varepsilon}{9\lambda_*(a_0)^2}\right) < 3\lambda_*(a_0) + 0.9\,\varepsilon < 3\lambda_*(a_0) + \varepsilon,$$
proving Clause (b4).

## 3. Proof of Clause (c) (Two-Sided `L13633` Running-Orbit Residence Sandwich)

All $c_r + 1$ consecutive iterates $x_0, \dots, x_{c_r}$ lie in $[1, 2^{H_r^{\mathrm{orb}}})$, so by the definition of consecutive band residence $R_n(X)$,
$$r + 1 \;\le\; c_r + 1 \;\le\; R_n(2^{H_r^{\mathrm{orb}}}) \;\le\; 2^{(\beta + o(1)) H_r^{\mathrm{orb}}},$$
where $\beta = 5711/10000$ in Clause (c1) via `L13633(b)` (with effective threshold from `L13679` under `L13653`) and $\beta = 4999/10000$ in Clause (c2). Thus $H_r^{\mathrm{orb}} \ge (\beta^{-1} - o(1))\log_2 c_r$; for every $\varepsilon \in (0, \beta^{-1})$, since $\beta^{-1} - \varepsilon > 0$ and $c_r \ge r$, this yields $(\beta^{-1} - \varepsilon)\log_2 r \le (\beta^{-1} - \varepsilon)\log_2 c_r \le H_r^{\mathrm{orb}}$ for all sufficiently large $r$. For the upper bound, for every $s \in [r_0, r - 1]$ and $t \in [c_s, c_{s+1}]$, `L13494` `(F1)` and `(P4)` yield $h_t \le h_{c_s} + (\alpha - 1)(d_s + G_s) < h_{c_s} + (\alpha - 1)(d_s + \frac{3}{2} d_{s+1}) \le \frac{5\alpha - 3}{2} H_r < 2.5 H_r$, whence $\ln H_r^{\mathrm{orb}} \le \ln H_r + O(1)$, preserving the identical sub-exponential ceiling from Clause (b2) (conditional on `L13653`).

For Clause (c2), let $(B_i, N_i)$ be any sequence of orbit rows $[b_i, b_i + N_i)$ ($x_t < 2^{B_i}$ for all $t \in [b_i, b_i + N_i)$, $B_i \to \infty$) satisfying $B_i = o(N_i)$ (so in particular $N_i \to \infty$). Fix any target depth $d \ge 1$ and $\eta > 0$; since $d_s \to \infty$ and $\limsup_{s \to \infty} G_s / d_{s+1} \le (1 - a_0)/a_0$, choose an index $R_0 = R_0(\eta, d) \ge r_0$ such that every $s \ge R_0$ satisfies $d_s \ge d$, $d / d_s \le \eta$, and $G_s \le (\frac{1 - a_0}{a_0} + \eta) d_{s+1}$. Let $c_{r_1} < \dots < c_{r_2}$ be all pd anchors inside $[b_i, b_i + N_i)$, and split at $r_1' := \max(r_1, R_0)$. At the left edge, `L13494` `(P4)` and `L13495` Lemma 3(i) give $c_{r_1} - b_i \le \frac{5}{2} B_i = o(N_i)$, while the fixed prefix $[c_{r_1}, c_{r_1'})$ (nonempty only when $r_1 < R_0$, e.g. if $b_i$ stays bounded) has length at most $c_{R_0} = O_{\eta, d}(1) = o(N_i)$. At the right edge $t_{\mathrm{end}} := b_i + N_i$, `L13495` Lemma 3(i) gives $D_{t_{\mathrm{end}}} \le 3 \log_2(x_{t_{\mathrm{end}}} + 1) \le 3 B_i + 3$, whence $2(t_{\mathrm{end}} - e_{r_2}) < 3 d_{r_2 + 1} - 2(c_{r_2 + 1} - t_{\mathrm{end}}) \le D_{t_{\mathrm{end}}} \le 3 B_i + 3$, so $t_{\mathrm{end}} - c_{r_2} = d_{r_2} + (t_{\mathrm{end}} - e_{r_2}) \le \frac{5}{2} B_i + 2 = o(N_i)$, and $|d_{r_2} - d_{r_1'}| \le B_i + d_{R_0} = o(N_i)$. Consequently $L_i := c_{r_2} - c_{r_1'} = \sum_{s = r_1'}^{r_2 - 1} (d_s + G_s) = (1 - o(1)) N_i$, while $L_i \le (\frac{1}{a_0} + \eta)\sum_{s = r_1'}^{r_2 - 1} d_s + (\frac{1 - a_0}{a_0} + \eta)(d_{r_2} - d_{r_1'})$, forcing $\sum_{s = r_1'}^{r_2 - 1} d_s \ge \frac{a_0}{1 + a_0 \eta}(1 - o(1)) N_i$. On each hop $[c_s, c_{s+1})$ ($r_1' \le s < r_2$), all $d_s - d \ge (1 - \eta) d_s$ times $c_s, \dots, c_s + d_s - d - 1$ satisfy $2^d \mid (x_t + 1)$; summing and letting $i \to \infty$ then $\eta \downarrow 0$ gives $\liminf_{i \to \infty} \frac{1}{N_i} \#\{t \in [b_i, b_i + N_i) : 2^d \mid (x_t + 1)\} \ge a_0$ for every fixed $d \ge 1$, verifying the depth condition of `L13611` at $a_0 = 541/1250 = 0.4328$ under $B_i = o(N_i)$. Now split on $\sigma := \limsup_{X \to \infty} (\log_2 R_n(X))/\log_2 X$: if $\sigma = 0$, then $R_n(X) \le X^{o(1)} \le X^{4999/10000 + o(1)}$ holds directly (without claiming the `L13611` depth condition, which needs $B_i = o(N_i)$); if $\sigma > 0$, then the maximizing residence rows $(B_i, N_i)$ satisfy $N_i \ge 2^{(\sigma/3) B_i}$ for all large $i$, so $B_i = o(N_i)$ holds automatically, the depth condition above applies at $a_0 = 541/1250$, and combined with `L13612`'s height hypothesis, `L13633(c.2)` yields $R_n(X) \le X^{4999/10000 + o(1)}$. In both cases, feeding $\beta = 4999/10000$ into the preceding sandwich argument tightens both ends simultaneously for every $\varepsilon \in (0, 10000/4999)$. $\square$
