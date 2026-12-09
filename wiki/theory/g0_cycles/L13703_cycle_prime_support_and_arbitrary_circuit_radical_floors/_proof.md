---
name: theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_proof
desc: |
  Complete proof of L13703: unconditional omega(C) >= 3 and omega(C) = 3
  prime/radical ceilings, L13653 arbitrary-circuit smoothness and negative-cycle
  swapped-frame bounds, and L13637 radical, geometric-mean, and peak-drop bounds.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_proof

[[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|..]]

***

This page proves [[theory/g0_cycles/L13703_cycle_prime_support_and_arbitrary_circuit_radical_floors/_index|L13703]]. Part (a) is completely unconditional, using only `L3`, `L77`, `L328`, and `L13628`. Parts (b) and (c) are conditional on `L13653` and `L13637`, respectively.

## 1. Proof of Part (a) (Unconditional Prime-Support Classification)

Let $C$ be a nontrivial positive $T$-cycle with $K \ge 1$ odd elements $y_1, \dots, y_K$ in Syracuse traversal order $3 y_i + 1 = 2^{a_i} y_{i+1}$ (indices mod $K$), $n = \sum_{i=1}^K a_i$, $y_{\min} = \min_i y_i$, and $y_{\max} = \max_i y_i$. By `L77`, $3 \nmid y_i$ for every $i$, and every prime $p \in S_C$ is an odd prime $\ge 5$.

Since the $K$ odd elements of $C$ are distinct positive odd integers $\ge 5$ coprime to $3$, sorting them increasingly gives $y_{(j)} \ge 2 j + 3$ for every $1 \le j \le K$. Therefore
$$\prod_{i=1}^K \left(1 + \frac{1}{3 y_i}\right) \;\le\; \exp\!\left(\sum_{j=1}^K \frac{1}{3(2 j + 3)}\right) \;<\; \exp\!\left(\frac{1}{3} \int_0^K \frac{dx}{2 x + 3}\right) = \left(\frac{2 K + 3}{3}\right)^{1/6}.$$
Traversing $s \le K - 1$ Syracuse steps from $y_{\min}$ to $y_{\max}$, each step multiplies by $(3 + 1/y_i)/2^{a_i} \le \frac{3}{2}(1 + 1/(3 y_i))$, so
$$y_{\max} \;\le\; \left(\frac{3}{2}\right)^{K - 1} \left(\frac{2 K + 3}{3}\right)^{1/6} y_{\min}.$$
By `L3` ($2^n = \prod_{i=1}^K (3 + 1/y_i)$) and `L328` (effective irrationality measure $(143/10, 360, 1)$ for all $K \ge 1$),
$$\frac{\ln 2}{360} K^{-133/10} \;<\; n \ln 2 - K \ln 3 \;=\; \sum_{i=1}^K \ln\!\left(1 + \frac{1}{3 y_i}\right) \;<\; \frac{K}{3 y_{\min}},$$
whence $y_{\min} < \frac{120}{\ln 2} K^{143/10}$ for all $K \ge 1$. Combining these two bounds yields
$$\ln y_{\max} \;<\; U(K) := (K - 1)\ln\!\left(\frac{3}{2}\right) + \frac{1}{6}\ln\!\left(\frac{2 K + 3}{3}\right) + \ln\!\left(\frac{120}{\ln 2}\right) + \frac{143}{10}\ln K.$$

For every $i$, $\gcd(y_i, y_{i+1}) = \gcd(y_i, 3 y_i + 1) = 1$, and $y_i > 1$ because $C$ is nontrivial. Hence $\operatorname{supp}(y_i)$ and $\operatorname{supp}(y_{i+1})$ are disjoint nonempty subsets of $S_C$:

- **$\omega(C) = 1$:** Impossible immediately, since $S_C$ cannot contain two disjoint nonempty subsets.
- **$\omega(C) = 2$ ($S_C = \{p, q\}$ with $5 \le p < q$, so $q \ge 7$):** No $y_i$ can be divisible by $p q$ (else $\operatorname{supp}(y_{i+1}) = \emptyset$, forcing $y_{i+1} = 1$). Thus $y_1, \dots, y_K$ alternate strictly between pure powers of $p$ and pure powers of $q$. Consequently $K = 2 r$ is even, and the $r$ distinct powers of $q$ satisfy $y_{\max} \ge q^r \ge 7^{K/2}$, so $\frac{K}{2}\ln 7 < U(K)$. Since $U(K)/K$ is strictly decreasing for $K \ge 100$ and $\frac{134}{2}\ln 7 > U(134)$, this forces $K \le 132$, contradicting `L13628(1a)`'s unconditional lower bound $K \ge 12276$. Hence $\omega(C) \ge 3$.
- **$\omega(C) = 3$ ($S_C = \{p, q, r\}$ with $5 \le p < q < r$):** No $y_i$ is divisible by $p q r$, so every $y_i$ has support of size $1$ or $2$. If $\operatorname{supp}(y_i) = \{p, q\}$, disjointness forces $\operatorname{supp}(y_{i+1}) = \{r\}$. Because $y_i \mapsto y_{i+1}$ is a bijection on the odd elements of $C$, the counts $c_p, c_q, c_r$ of pure prime powers and $c_{pq}, c_{pr}, c_{qr}$ of $2$-prime elements satisfy $c_{pq} \le c_r$, $c_{pr} \le c_q$, and $c_{qr} \le c_p$. Therefore
  $$K = c_p + c_q + c_r + c_{pq} + c_{pr} + c_{qr} \le 2(c_p + c_q + c_r).$$
  Since the $c_p$ distinct positive powers of $p$ satisfy $p^{c_p} \le y_{\max}$ (so $c_p \le (\ln y_{\max})/\ln p$, and similarly for $q, r$),
  $$\frac{K}{2} \;\le\; c_p + c_q + c_r \;\le\; \left(\frac{1}{\ln p} + \frac{1}{\ln q} + \frac{1}{\ln r}\right)\ln y_{\max} \;<\; \left(\frac{1}{\ln p} + \frac{1}{\ln q} + \frac{1}{\ln r}\right) U(K).$$
  For $K \ge 12276$ (`L13628(1a)`), $U(K)/K \le U(12276)/12276 = 0.41694201...$, forcing
  $$\frac{1}{\ln p} + \frac{1}{\ln q} + \frac{1}{\ln r} \;>\; \frac{1}{2 \cdot U(12276)/12276} = 1.19920753...$$
  Because $3/\ln 13 < 1.19920753... < 3/\ln 11$, we must have $p \in \{5, 7, 11\}$. Then $2/\ln 37 < 1.19920753... - 1/\ln 5 < 2/\ln 31$ forces $q \le 31$, and $1/\ln r > 1.19920753... - 1/\ln 5 - 1/\ln 7$ forces $r \le 6{,}145{,}850$ (asymptotically as $K \to \infty$, $U(K)/K \to \ln(3/2)$, giving $r \le 27{,}243$). Exhaustive maximization over all valid prime triples $5 \le p < q < r$ gives $R_C = p q r \le 5 \cdot 7 \cdot 6{,}145{,}850 = 215{,}104{,}750 < 2.16 \times 10^8$. For each of the finitely many admissible triples $\{p, q, r\}$, every step $3 y_i - 2^{a_i} y_{i+1} = -1$ is a solution to the $S$-unit equation $u - v = -1$ in $\{2, 3, p, q, r\}$-units, which has only finitely many solutions by Mahler/Győry; hence unconditionally at most finitely many nontrivial positive $T$-cycles have $\omega(C) = 3$.

(At $\omega(C) = 4$, alternating $2$-prime elements $p_1^a p_2^b \leftrightarrow p_3^c p_4^d$ supply $\Theta((\ln y_{\max})^2) \gg K$ lattice points, so the elementary counting barrier ends at $\omega = 3$.)

## 2. Proof of Part (b) (`L13653` Arbitrary-Circuit Smoothness & Swapped-Frame Negative-Cycle Floor)

Consider the Syracuse step starting at $y_{\max}$: $3 y_{\max} + 1 = 2^{a_*} y'$, where both $y_{\max}$ and $y'$ are $S_C$-units (`L77`). Set $S_0 := \{2, 3\} \cup S_C$, so $\sum_{v \in S_0} \ln N(\mathfrak{p}_v) = \ln(6 R_C)$, and define the primitive vector $\mathbf{x} := (3 y_{\max},\; -2^{a_*} y') \in \mathbb{Z}^2$. Because $3 y_{\max} - 2^{a_*} y' = -1$, we have $\gcd(3 y_{\max}, 2^{a_*} y') = 1$, $H_{\mathbb{Q}}(\mathbf{x}) = \max(3 y_{\max}, 2^{a_*} y') = 3 y_{\max} + 1$, $h_{\mathrm{proj}}(\mathbf{x}) = \ln(3 y_{\max} + 1)$, and $\|\mathbf{x}\|_v = 1$ for every $v \in S_0$.

Apply `L13653` over $\mathbb{Q}$ ($d = 1$, $\ln |\Delta_{\mathbb{Q}}| = 0$) at $r = 2, R = 3, d = 1, n = 0, T = S_0$ with linear forms $L_0 = e_0$, $L_1 = e_1$, $L_2 = (1, 1)$ ($h_{\mathrm{aff}}(L) = 0$) and frames $f_I(\infty) = \{L_0, L_2\}$, $f_F(v) = \{L_0, L_1\}$ for all $v \in S_0$. Since $3 y_{\max}$ and $2^{a_*} y'$ are $S_0$-units, the product formula gives $\prod_{v \in S_0} |3 y_{\max}|_v = (3 y_{\max})^{-1}$ and $\prod_{v \in S_0} |2^{a_*} y'|_v = (2^{a_*} y')^{-1}$. Hence
$$\Lambda(\mathbf{x}) = H_{\mathbb{Q}}(\mathbf{x})^{-2} \cdot (3 y_{\max}) \cdot 1 \cdot \left(\prod_{v \in S_0} |3 y_{\max}|_v\right)\left(\prod_{v \in S_0} |2^{a_*} y'|_v\right) = H_{\mathbb{Q}}(\mathbf{x})^{-2} \cdot (2^{a_*} y')^{-1} = H_{\mathbb{Q}}(\mathbf{x})^{-3},$$
discharging Condition (1) of `L13653` at $n = 0$ with exact equality.

Write $B_{2,3,1,0} := \operatorname{singleBound}(2, 3, 1, 0) = 2^{96^{76}\cdot 2^{14}}$ ($\log_2\log_2 B_{2,3,1,0} = 514.457...$). If $h_{\mathrm{proj}}(\mathbf{x}) > B_{2,3,1,0}(1 + \ln(6 R_C))$, then Condition (2) of `L13653` returns a nonzero hyperplane $\mathbf{y} = (y_0, y_1) \in \mathbb{Q}^2 \setminus \{0\}$ with $\mathbf{y} \cdot \mathbf{x} = 0$ and $h_{\mathrm{proj}}(\mathbf{y}) \le 4^2 \cdot 3^2 = 144$. For $r = 2$, $\mathbf{y} \cdot \mathbf{x} = 0$ forces $\mathbf{x}$ to be a scalar multiple of $(-y_1, y_0)$, so $h_{\mathrm{proj}}(\mathbf{x}) = h_{\mathrm{proj}}(\mathbf{y}) \le 144 < B_{2,3,1,0}$, contradiction. Thus
$$\ln(3 y_{\max} + 1) \;\le\; B_{2,3,1,0}\cdot\bigl(1 + \ln(6 R_C)\bigr).$$

By Schoenfeld (1976, Addendum p. 360, improving (5.1*); cf. Dusart 2010, Proposition 5.1), $\theta(x) = \sum_{p \le x} \ln p < 1.000081 x$ unconditionally for all $x > 0$. Since $\ln R_C \le \theta(P^+(C)) < 1.000081 P^+(C)$, rearranging yields
$$P^+(C) \;>\; \frac{1}{1.000081}\left(\frac{\ln(3 y_{\max} + 1)}{B_{2,3,1,0}} - 1 - \ln 6\right).$$
If $P^+(C) \le Y$, then $\ln(3 y_{\max} + 1) \le B_{2,3,1,0}(1 + \ln 6 + 1.000081 Y)$. For $\omega(C) = 3$, Part (a) gives $R_C \le 215{,}104{,}750$, so $1 + \ln(6 R_C) = 21.978... < 22$, yielding $\ln(3 y_{\max} + 1) < 22 B_{2,3,1,0}$; moreover $c_p + c_q + c_r \ge K/2$ forces $\max(c_p, c_q, c_r) \ge K/6$, hence $5^{K/6} \le y_{\max}$ and $K < \frac{6}{\ln 5} \cdot 22 B_{2,3,1,0} < 83 B_{2,3,1,0}$.

**Swapped-frame bound for negative $T$-cycles (positive $3x - 1$ cycles):** On a negative $T$-cycle, the maximum odd magnitude satisfies $3 |y|_{\max} - 1 = 2^{a_*} |y'|$, so $\mathbf{x} = (3 |y|_{\max},\; -2^{a_*} |y'|)$ has $H_{\mathbb{Q}}(\mathbf{x}) = 3 |y|_{\max}$. Switching the Archimedean frame to $f_I(\infty) = \{L_1, L_2\}$ cancels $2^{a_*} |y'|$ against $\prod_{v \in S_0} |2^{a_*} |y'||_v$, restoring exact equality $\Lambda(\mathbf{x}) = H_{\mathbb{Q}}(\mathbf{x})^{-2} \cdot (3 |y|_{\max})^{-1} = H_{\mathbb{Q}}(\mathbf{x})^{-3}$ at $n = 0$. The same $r = 2$ contradiction yields $\ln(3 |y|_{\max}) \le B_{2,3,1,0}(1 + \ln(6 R_C))$.

## 3. Proof of Part (c) (`L13637` Radical, Geometric-Mean, & Peak-Drop Bounds)

Fix any integer $n_{\mathrm{abc}} \ge 0$, $\varepsilon = 1/(n_{\mathrm{abc}} + 1)$, and $K_{\mathrm{abc}}(n_{\mathrm{abc}}) = \operatorname{tower}(3, 12 n_{\mathrm{abc}} + 90)$. For every $i \in \{1, \dots, K\}$, $(3 y_i,\; 1,\; 2^{a_i} y_{i+1})$ is a coprime positive $abc$-triple with $\operatorname{rad}(3 y_i \cdot 2^{a_i} y_{i+1}) = 6 \operatorname{rad}(y_i y_{i+1}) \le 6 R_C$ (since $3 \nmid y_i y_{i+1}$ and $y_i, y_{i+1}$ are odd).

- **(c1):** At $y_i = y_{\max}$, `L13637` yields $3 y_{\max} + 1 \le K_{\mathrm{abc}}(n_{\mathrm{abc}})(6 R_C)^{1 + \varepsilon}$, giving $R_C \ge \frac{1}{6}((3 y_{\max} + 1)/K_{\mathrm{abc}}(n_{\mathrm{abc}}))^{1/(1+\varepsilon)}$. Taking logarithms and applying $\ln R_C \le \theta(P^+(C)) < 1.000081 P^+(C)$ yields the stated slope-$1$ $P^+(C)$ floor.
- **(c2):** Applying `L13637` to each step $i = 1, \dots, K$ gives $2^{a_i} y_{i+1} \le K_{\mathrm{abc}}(n_{\mathrm{abc}})(6 \operatorname{rad}(y_i)\operatorname{rad}(y_{i+1}))^{1 + \varepsilon}$. Multiplying over $i = 1, \dots, K$ yields
  $$2^n \prod_{i=1}^K y_i \;\le\; \bigl(6^{1 + \varepsilon} K_{\mathrm{abc}}(n_{\mathrm{abc}})\bigr)^K \left(\prod_{i=1}^K \operatorname{rad}(y_i)\right)^{2(1 + \varepsilon)}.$$
  Taking $2(1 + \varepsilon) K$-th roots yields the first inequality of (c2); the second follows from $2^{n/K} > 3$ (`L3`) and $(\prod_{i=1}^K y_i)^{1/K} \ge y_{\min}$.
- **(c3):** Suppose $y_0 \in C_{\mathrm{odd}}$ satisfies $\operatorname{rad}(y_0) \le y_0^\theta$ ($\theta \in [0, 1)$) and $3 y_0 + 1 = 2^a y_1$ with $2^a \ge y_0^{\theta + \delta}$ ($\delta > 0$). Since $y_0 \ge 1$, $3 y_0 + 1 \le 4 y_0$, so
  $$\operatorname{rad}(3 y_0 \cdot 2^a y_1) \;\le\; 6 \operatorname{rad}(y_0) y_1 \;=\; 6 \operatorname{rad}(y_0)\frac{3 y_0 + 1}{2^a} \;\le\; 24\, y_0^{1 - \delta}.$$
  Taking $n_\delta := \lceil 2/\delta \rceil$ gives $\varepsilon_\delta = 1/(n_\delta + 1) < \delta/2$, so $(1 - \delta)(1 + \varepsilon_\delta) = 1 - \delta + \varepsilon_\delta - \delta \varepsilon_\delta < 1 - \delta/2$. Applying `L13637` at $n_\delta$ yields
  $$3 y_0 \;<\; 3 y_0 + 1 \;\le\; K_{\mathrm{abc}}(n_\delta)\bigl(24\, y_0^{1 - \delta}\bigr)^{1 + \varepsilon_\delta} \;<\; K_{\mathrm{abc}}(n_\delta) \cdot 24^{1 + \varepsilon_\delta} \cdot y_0^{1 - \delta/2},$$
  and dividing by $3 y_0^{1 - \delta/2}$ proves (c3). $\square$
