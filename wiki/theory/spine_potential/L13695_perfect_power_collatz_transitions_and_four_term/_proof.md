---
name: theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/_proof
desc: |
  Complete proof of L13695: N = 2 infinite Pell family, elementary L13649 and
  L13637 bounds for N = 3 and N >= 4, asymmetric signed-remainder minimax
  splits for L13656 (N >= 7, N != 8) on odd-run and 2-run mantissa hits, and
  dominance comparison with L13665, L13637, and L13653.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/_proof

[[theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/_index|..]]

***

This page proves [[theory/spine_potential/L13695_perfect_power_collatz_transitions_and_four_term/_index|L13695]] conditionally on `L13656`, `L13649`, `L13637`, `L13665`, and `L13653`, using the run-transition identities of `L580` and `L13499`.

## 1. Proof of Clause (a) (Odd-Run-to-Valley Perfect $N$-th Power Hits)

Multiplying $3^{d_0} a_0 - 1 = 2^{G_0} z_1$ by $2^{d_0}$ and substituting $2^{d_0} a_0 = z + 1$ gives the exact 4-term identity
$$3^{d_0} z + 3^{d_0} - 2^{d_0} - 2^{d_0 + G_0} z_1 = 0.$$

### Clause (a1) ($N = 2$ infinite Pell family)

Multiplying $(2 v_k + u_k \sqrt{3})(7 + 4\sqrt{3}) = 2(7 v_k + 6 u_k) + (8 v_k + 7 u_k)\sqrt{3}$ preserves $(2 v_k)^2 - 3 u_k^2 = 1$ and odd parity of $(u_k, v_k)$ inductively from $(1, 1)$. Since $u_k$ is odd, $u_k^2 \equiv 1 \pmod 4$, so $d_0 = v_2(u_k^2 + 1) = 1$, the odd-run exit is $(3 u_k^2 + 1)/2 = 2 v_k^2$, and since $v_k$ is odd, $G_0 = v_2(2 v_k^2) = 1$ and $z_1 = v_k^2$.

### Clause (a2) ($N = 3$ and $N \ge 4$ via `L13649` and `L13637`)

Writing $d_0 + G_0 = N q_2 + r_2$ ($0 \le r_2 < N$), $X = u$, $Y = 2^{q_2} v$ gives $G(X, Y) = 3^{d_0} X^N - 2^{r_2} Y^N + (3^{d_0} - 2^{d_0}) = 0$. Since $d_0 \ge 1$, all three coefficients are nonzero integers with max absolute value $\max(3^{d_0}, 2^{r_2})$, so $H = H_{d_0, r_2}$ and the projective closure $3^{d_0} X^N - 2^{r_2} Y^N + (3^{d_0} - 2^{d_0}) Z^N = 0$ is smooth in $\mathbb{P}^2(\overline{\mathbb{Q}})$ of genus $g = \frac{(N - 1)(N - 2)}{2}$ with $n = N$ distinct points at $Z = 0$.

- At $N = 3$: $g = 1, n = 3, 2 g + n = 5 > 2$; `L13649` (`AllDegrees.Siegel` over $\mathbb{Q}$, $S = \emptyset$) gives $\max(\ln u, q_2 \ln 2 + \ln v) \le 3^{2^{420}}(H_{d_0, r_2} + 1)$.
- At $N \ge 4$: $g \ge 3 \ge 2$; `L13649` (`AllDegrees.Mordell` and `SmoothPlane`) gives the stated bounds for all rational points.
- On $d_0 = 1$ ($3 u^N + 1 = 2^{1 + G_0} v^N$, pairwise coprime), `L13637` at $n = 6$ ($\varepsilon = 1/7$) gives $2^{1 + G_0} v^N \le \operatorname{tower}(3, 162)(6 u v)^{8/7}$. Since $3 u^N < 2^{1 + G_0} v^N$, the geometric mean gives $(u v)^{N/2} < (3 u^N)^{1/2}(2^{1 + G_0} v^N)^{1/2} < 2^{1 + G_0} v^N \le \operatorname{tower}(3, 162)(6 u v)^{8/7}$, bounding $u, v, G_0$ for all $N \ge 4$ ($N/2 \ge 2 > 8/7$) and also bounding $N$ whenever $\max(u, v) \ge 3$ (the trivial $(1, 1, G_0 = 1)$ solves $3 \cdot 1^N + 1 = 4 \cdot 1^N$ for all $N \ge 4$).

### Clause (a3) ($N \ge 7, N \ne 8$ uniform breakthrough via `L13656`)

Put $q_0 := \lceil (d_0 - \frac{2}{5} N) / N \rceil \ge 0$ and $q_2 := \lceil (d_0 + G_0 - \frac{11}{20} N) / N \rceil \ge 0$, with signed remainders $r_0 := d_0 - N q_0 \in (-\frac{3}{5} N, \frac{2}{5} N]$ and $r_2 := (d_0 + G_0) - N q_2 \in (-\frac{9}{20} N, \frac{11}{20} N]$. Set $c := (3^{r_0}, 3^{r_0}, -2^{r_0}, -2^{r_2}) \in (\mathbb{Q}^\times)^4$ and $X := (3^{q_0} u, 3^{q_0}, 2^{q_0}, 2^{q_2} v) \in \mathbb{Z}_{\ge 1}^4$.

1. $\sum_{i=0}^3 c_i X_i^N = 3^{d_0} u^N + 3^{d_0} - 2^{d_0} - 2^{d_0 + G_0} v^N = 0$.
2. **`OffLines`:** $T_0 + T_1 > 0$, $T_2 + T_3 < 0$, and the remaining four pair-sums are odd minus even ($\ne 0$ for $d_0, G_0 \ge 1$).
3. **Finite-place support:** Only $v \in \{2, 3\}$ can have $|c_i|_v \ne 1$, so $\sum \ln N(v) \le \ln 6$.
4. **Minimax bound on $\operatorname{logHeight}(c^{-1})$:** For $c^{-1} = (3^{-r_0}, 3^{-r_0}, -2^{-r_0}, -2^{-r_2})$, $\|c^{-1}\|_3 = 3^{\max(0, r_0)}$, $\|c^{-1}\|_2 = 2^{\max(0, r_0, r_2)}$, $\|c^{-1}\|_\infty = \max(3^{-r_0}, 2^{-r_0}, 2^{-r_2})$. Across all four sign regimes:
   - $r_0 \ge 0, r_2 \ge 0$: product $\le 3^{2N/5} 2^{11N/20} = (2.2720\dots)^N < \gamma_0^N$;
   - $r_0 \ge 0, r_2 < 0$: product $\le 3^{2N/5} 2^{17N/20} = (2.7972\dots)^N < \gamma_0^N$;
   - $r_0 < 0, r_2 \ge 0$: product $\le 3^{3N/5} 2^{11N/20} = \gamma_0^N$ ($\gamma_0 = 2.830344\dots < 3$);
   - $r_0 < 0, r_2 < 0$: product $\le 3^{3N/5} = (1.9331\dots)^N < \gamma_0^N$.
5. **Primitivity:** $\gcd(X_0, X_1, X_2, X_3) \mid \gcd(3^{q_0}, 2^{q_0}) = 1$, so $\operatorname{logHeight}(X) = \ln \max(3^{q_0} u, 2^{q_2} v)$.

Applying `L13656` for $N \ge 7, N \ne 8$ gives $N \ln \max(3^{q_0} u, 2^{q_2} v) \le N \ln \gamma_0 + C_{\mathrm{ack}}$. If $\max(u, v) \ge 3$, then $\max(3^{q_0} u, 2^{q_2} v) \ge 3$, yielding $N \le \lfloor C_{\mathrm{ack}} / \ln(3/\gamma_0) \rfloor$ ($\ln(3/\gamma_0) = 0.058213\dots > 1/18$). Moreover, $N q_0 \ge d_0 - \frac{2}{5} N$ and $N q_2 \ge d_0 + G_0 - \frac{11}{20} N$ give
$$N \ln u + d_0 \ln 3 \le N(\ln \gamma_0 + \tfrac{2}{5}\ln 3) + C_{\mathrm{ack}} < 1.48 N + C_{\mathrm{ack}},$$
$$N \ln v + (d_0 + G_0)\ln 2 \le N(\ln \gamma_0 + \tfrac{11}{20}\ln 2) + C_{\mathrm{ack}} < 1.48 N + C_{\mathrm{ack}},$$
since $\ln \gamma_0 + \frac{2}{5}\ln 3 = 1.47984\dots < 1.48$ and $\ln \gamma_0 + \frac{11}{20}\ln 2 = 1.421629\dots < 1.48$. Neither `L13637` (vacuous whenever $3^{d_0} - 2^{d_0}$ is squarefree, e.g. $3^{19} - 2^{19} = 1161737179$, and $3^{d_0} \gg u^N$) nor `L13653` (blocked by wild primes dividing $u v$) yields this bound.

## 2. Proof of Clauses (b) and (c) (2-Run Mantissa Hits & `L13665` Comparison)

For $3^{d_0} u^N + 2^{G_0} - 2^{G_0 + d_1} v^N - 1 = 0$, put $q_0 = \lceil (d_0 - \frac{7}{20} N)/N \rceil$, $q_1 = \lceil (G_0 - \frac{1}{2} N)/N \rceil$, $q_2 = \lceil (G_0 + d_1 - \frac{1}{2} N)/N \rceil$ with $r_0 \in (-\frac{13}{20} N, \frac{7}{20} N]$ and $r_1, r_2 \in (-\frac{1}{2} N, \frac{1}{2} N]$, $c = (3^{r_0}, 2^{r_1}, -2^{r_2}, -1)$, and primitive $X = (3^{q_0} u, 2^{q_1}, 2^{q_2} v, 1)$. All six pair-sums are nonzero unconditionally (`OffLines`: $T_0 + T_1 > 0$, $T_2 + T_3 < 0$, $T_0 + T_2$ odd minus even, $T_0 + T_3 \ge 2$, $T_1 + T_3 \ge 1$, $T_1 + T_2 = 2^{G_0}(1 - 2^{d_1} v^N) < 0$). For $r_0 \ge 0$, $H_\mathbb{Q}(c^{-1}) \le 3^{7N/20} 2^N = \gamma_1^N$ ($\gamma_1 = 2.937801\dots < 3$); for $r_0 < 0$, $H_\mathbb{Q}(c^{-1}) \le 3^{13N/20} 2^{N/2} = (2.8883\dots)^N < \gamma_1^N$. Applying `L13656` for $N \ge 7, N \ne 8$ gives $N \ln \max(3^{q_0} u, 2^{q_1}, 2^{q_2} v) \le N \ln \gamma_1 + C_{\mathrm{ack}}$, yielding $N \le \lfloor C_{\mathrm{ack}} / \ln(3/\gamma_1) \rfloor$ ($\ln(3/\gamma_1) = 0.02095\dots > 1/49$) when $\max(u, v) \ge 3$ and the 5-variable ceiling via $\ln \gamma_1 + \frac{7}{20}\ln 3 = \ln 2 + \frac{7}{10}\ln 3 = 1.46217\dots < 1.47$.

Finally, for Clause (c), `L13665` carries Ackermann constants `ack 16`–`ack 19` on 1D curves, so elementary `L13649` strictly dominates `L13665` on fixed-curve Collatz slices, whereas `L13656` (`ack 13`) strictly dominates both on un-sliced 2D diagonal Fermat surfaces with variable $(d_0, G_0, d_1, N)$. $\square$
