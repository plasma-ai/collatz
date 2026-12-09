---
name: theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/_proof
desc: |
  Complete proof of L13704: primitivity divisibility d | (2^n - 3^K), L13637
  lower bound on n from rad(d) <= d^theta, L328-only m = 1 upper bound,
  general fixed-m finiteness via L13693, and exact sharpness at theta = 1.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/_proof

[[theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/_index|..]]

***

This page proves [[theory/g0_cycles/L13704_effective_finiteness_small_radical_3xd_cycles/_index|L13704]] conditionally on `L13637` and `L13653`, using `L13693` and `L328`. Throughout, $b := \log_2(3/2)$, $\alpha := \log_2 3 = 1.5849625007...$, and $Q := 1 + 2 b = 2 \log_2 3 - 1$.

## 1. Exact Arithmetic Prerequisites & `L13637` Lower Bound on $n$

Let $C$ be a primitive positive $m$-circuit $T_d$-cycle with odd $d \ge 1$, $K \ge 1$ odd elements, period $n = K + \sum_{i=0}^{m-1} G_i$, and least odd element $y_{\min} = x_0 \ge 1$. Because $C$ is primitive, $\gcd(x_0, d) = 1$ (any odd $g \mid \gcd(y, d)$ divides every $T_d$-iterate of $y$, reducing non-primitive cycles to scalar multiples $g \cdot C'$ of primitive $T_{d/g}$-cycles).

- **$\gcd(d, 6) = 1$:** $d$ is odd by hypothesis. If $3 \mid d$, then after one odd step $3 \mid (3 x_0 + d) = 2^{a_0} y_1 \implies 3 \mid y_1$, and inductively $3$ divides every subsequent odd term of $C$. By periodicity $3 \mid x_0$, contradicting $\gcd(x_0, d) = 1$.
- **$d \mid (2^n - 3^K)$:** Iterating $T_d$ around the cycle gives the exact cycle equation $x_0 (2^n - 3^K) = d \cdot \rho(w)$, where $\rho(w) \in \mathbb{Z}_{\ge 1}$. Since $\gcd(x_0, d) = 1$, Euclid's lemma forces $d \mid (2^n - 3^K)$.

Write $D := 2^n - 3^K = d \cdot u$ with $u \in \mathbb{Z}_{\ge 1}$. Since $\gcd(3^K, 2^n) = 1$, $(3^K, D, 2^n)$ is a coprime positive $abc$-triple with
$$\operatorname{rad}(3^K \cdot d u \cdot 2^n) \;\le\; 6\,\operatorname{rad}(d)\, u \;=\; 6\,\frac{\operatorname{rad}(d)}{d}\, D \;<\; 6\,\frac{\operatorname{rad}(d)}{d}\, 2^n.$$
Applying `L13637` at any integer $n_{\mathrm{abc}} \ge 0$ ($\varepsilon := 1/(n_{\mathrm{abc}} + 1)$) gives
$$2^n \;\le\; K_{\mathrm{abc}}(n_{\mathrm{abc}})\left(6\,\frac{\operatorname{rad}(d)}{d}\, 2^n\right)^{1 + \varepsilon}.$$
Taking $(1 + \varepsilon)$-th roots, rearranging, and taking $\log_2$ yields
$$\frac{d}{\operatorname{rad}(d)} \;\le\; 6\, K_{\mathrm{abc}}(n_{\mathrm{abc}})^{\frac{1}{1 + \varepsilon}}\cdot 2^{\frac{\varepsilon}{1 + \varepsilon} n} \implies \log_2 d - \log_2\operatorname{rad}(d) \;\le\; \frac{\varepsilon}{1 + \varepsilon}\, n + \log_2\bigl(6\, K_{\mathrm{abc}}(n_{\mathrm{abc}})\bigr). \tag{2.1}$$
When $\operatorname{rad}(d) \le d^\theta$ ($\theta \in [0, 1)$), the left-hand side of (2.1) is at least $(1 - \theta)\log_2 d$, giving
$$(1 - \theta)\log_2 d \;\le\; \frac{\varepsilon}{1 + \varepsilon}\, n + \log_2\bigl(6\, K_{\mathrm{abc}}(n_{\mathrm{abc}})\bigr). \tag{2.2}$$

## 2. Proof of Clause (a) (Primitive $1$-Circuit Cycles, `L13637` + `L328` Alone)

For a $1$-circuit cycle ($m = 1$) starting at $y_0 = y_{\min}$, write $y_0 + d = 2^K a_0$ with $a_0 \ge 1$ odd. Then $K \le \log_2(y_0 + d) = h_d(y_0)$. By `L328` (effective irrationality measure $(143/10, 360, 1)$ valid for all $K \ge 1$),
$$\frac{\ln 2}{360} K^{-133/10} \;<\; n\ln 2 - K\ln 3 \;=\; \sum_{y \text{ odd}} \ln\!\left(1 + \frac{d}{3 y}\right) \;<\; \frac{d K}{3 y_0} \implies y_0 \;<\; \frac{120}{\ln 2}\, d\, K^{143/10}.$$
Since $\log_2(1 + 120/\ln 2) = 7.44397... < 7.45$, this gives
$$K \;\le\; h_d(y_0) \;<\; \log_2 d + 14.3\log_2 K + 7.45.$$
The function $f(K) := 14.3\log_2 K - 0.25 K$ achieves its unique global maximum at $K_* = 14.3/(0.25 \ln 2) = 82.522...$, with maximum value $f(K_*) = 70.4134... < 70.42$. Therefore $0.75 K < \log_2 d + 7.45 + 70.42 = \log_2 d + 77.87$, whence
$$K \;<\; \frac{4}{3}\log_2 d + 103.83 \;<\; \frac{4}{3}\log_2 d + 104, \qquad h_d(y_0) \;<\; \log_2 d + 0.25 K + 77.87 \;<\; \frac{4}{3}\log_2 d + 103.83.$$
The single even run has length $G_0$ satisfying $2^{G_0} \le 3^K a_0 - d < (3/2)^K(y_0 + d)$, so $G_0 < b K + h_d(y_0)$. Hence
$$n = K + G_0 \;<\; (1 + b) K + h_d(y_0) \;<\; (1 + \alpha)\left(\frac{4}{3}\log_2 d + 103.83\right) \;<\; 3.45\log_2 d + 269,$$
using $(1 + \alpha)\cdot \frac{4}{3} = 3.44661... < 3.45$ and $(1 + \alpha)\cdot 103.83 = 268.396... < 269$.

Now set $n_{\mathrm{abc}} := n_1(\theta) = \lceil 7/(1 - \theta) \rceil$. Then $\frac{\varepsilon}{1 + \varepsilon} = \frac{1}{n_1(\theta) + 2} < \frac{1 - \theta}{7}$, so $\frac{\varepsilon}{1 + \varepsilon}\cdot 3.45 < \frac{1 - \theta}{2}$ and $\frac{\varepsilon}{1 + \varepsilon}\cdot 269 < 269$. Substituting $n < 3.45\log_2 d + 269$ into (2.2) and subtracting $\frac{1 - \theta}{2}\log_2 d$ from both sides yields
$$\frac{1 - \theta}{2}\log_2 d \;<\; 269 + \log_2\bigl(6\, K_{\mathrm{abc}}(n_1(\theta))\bigr),$$
proving Clause (a). In particular, for all prime powers $d = p^e$ ($e \ge 2$) and all powerful odd shifts, $\operatorname{rad}(d) \le d^{1/2}$, so $\theta = 1/2$, $n_1(1/2) = 14$, and $K_{\mathrm{abc}}(14) = \operatorname{tower}(3, 258)$.

## 3. Proof of Clause (b) (General Fixed-$m$ Primitive Cycles via `L13693`)

Along the $m$ circuits starting from $y_{\min}$, each odd step increases $h_d(y) = \log_2(y + d)$ by $b$ and each even step decreases $h_d(y)$, so every even run obeys $G_i < h_d(y_{\min}) + b K$ (`L13693` Clause (b)). Summing over $i = 0, \dots, m - 1$ and using $h_d(y_{\min}) < \log_2 d + 14.3\log_2 K + 7.45$, $\log_2 K < K$, and $14.3 + b = 14.88496... < 15$ gives
$$n = K + \sum_{i=0}^{m-1} G_i \;<\; (1 + m b) K + m(\log_2 d + 14.3\log_2 K + 7.45) \;<\; (1 + 15 m) K + m\log_2 d + 7.45 m.$$
By `L13693` Clause (b) instantiated at $r = 2 m$ (where $Q^{m/r} = \sqrt{Q}$, $Q^{2m/r} = Q$, $\lceil 1/\varepsilon_{2m, 2} \rceil = \lceil 2m + 2 + 2(2m + 1)b \rceil$, and $C_d(2m, 2) = \Gamma_m(1 + \ln 6 + (\ln 2)\log_2\operatorname{rad}(d))$),
$$K \;<\; 8 A_0^2 Q + \frac{2 Q^{3/2}}{b}\left(\log_2 d + 7.45 + \frac{1}{2}\Gamma_m\bigl(1 + \ln 6 + (\ln 2)\log_2\operatorname{rad}(d)\bigr)\right).$$
Substituting this into the $n$-bound yields
$$n \;<\; \alpha_m \log_2 d + \beta_m \log_2\operatorname{rad}(d) + \gamma_m \;\le\; (\alpha_m + \theta \beta_m)\log_2 d + \gamma_m.$$
Setting $n_{\mathrm{abc}} := n_m(\theta) = \lceil 2(\alpha_m + \theta \beta_m)/(1 - \theta) \rceil$ ensures $\frac{\varepsilon}{1 + \varepsilon}(\alpha_m + \theta \beta_m) = \frac{\alpha_m + \theta \beta_m}{n_m(\theta) + 2} < \frac{1 - \theta}{2}$ and $\frac{\varepsilon}{1 + \varepsilon}\gamma_m < \gamma_m$. Plugging into (2.2) and subtracting $\frac{1 - \theta}{2}\log_2 d$ yields
$$\log_2 d \;<\; \frac{2}{1 - \theta}\Bigl(\gamma_m + \log_2\bigl(6\, K_{\mathrm{abc}}(n_m(\theta))\bigr)\Bigr).$$
Bounding $d$ immediately bounds $n$, $K$, $y_{\min} < \frac{120}{\ln 2} d K^{143/10}$, and $y_{\max} < (3/2)^K(y_{\min} + d)$, proving effective finiteness of all primitive $m$-circuit pairs $(d, C)$ with $\operatorname{rad}(d) \le d^\theta$. For $S$-smooth shifts $\operatorname{rad}(d) \le R_0$, one obtains effective finiteness either by applying $\theta = 1/2$ to all $d > R_0^2$ (with $d \le R_0^2$ bounded directly), or by inserting $\operatorname{rad}(d) \le R_0$ directly into (2.1) at $\theta = 0$ (adding $+\log_2 R_0$ to the right-hand side).

## 4. Proof of Clause (c) (Exact Sharpness at $\theta = 1$)

For every integer $n \ge 3$, $d := 2^n - 3 \ge 5$ is odd and satisfies $d \equiv 2^n \not\equiv 0 \pmod 3$, so $\gcd(d, 6) = 1$. Starting at $y_0 = 1$, $T_d(1) = (3 + d)/2 = 2^{n - 1}$, and the next $n - 1$ halvings return $2^{n - 1} \to 2^{n - 2} \to \dots \to 1$. This unconditionally gives a primitive ($\gcd(1, d) = 1$) positive $1$-circuit $T_d$-cycle with $K = 1$ and period $n$. Assuming `L13637`, since infinitely many $n \ge 3$ produce distinct shifts $d = 2^n - 3$, Clause (a) implies that for every fixed $\theta \in [0, 1)$, $\operatorname{rad}(2^n - 3) \le (2^n - 3)^\theta$ can hold for only finitely many $n$. $\square$
