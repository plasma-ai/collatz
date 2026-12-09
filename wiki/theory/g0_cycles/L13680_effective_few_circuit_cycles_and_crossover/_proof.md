---
name: theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/_proof
desc: |
  Complete proof of L13680: effective L13499(i)-(ii) via L13677(b) and L328,
  sharp r = 2 L13637 bound beating L13653 by >10^114 in log_2 C, exact
  growing-m crossover 6 ln Q = 4.648155... vs unconditional L13627, and
  obstructions for L13674, L13647, L13638, and L13649.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/_proof

[[theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/_index|..]]

***

This page proves [[theory/g0_cycles/L13680_effective_few_circuit_cycles_and_crossover/_index|L13680]] conditionally on `L13653`, `L13637`, `L13638`, `L13647`, `L13649`, and `L13674`, consuming [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] Clause (b), [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]], and [[theory/g0_cycles/L13627_two_profile_conservation_crossing_ceiling/_index|L13627]].

Throughout, $b = \log_2(3/2)$, $Q = 1 + 2 b = 2 \log_2 3 - 1$, $h(x) = \log_2(x + 1)$, and $B_0(r, n) := (1 + \ln 6) B(r, r + 1, 1, n)$ from `L13653`.

## 1. Proof of Clause (a) (Effective `L13499(i)–(ii)`)

- **Clause (a1):** Specializing `L13677(b1)` to $S_0 = \{2, 3\}$ ($|S| = 3$), $T = \{2\}$, and tuple size $n = r - 1 \ge 1$ with conservative precision index $t' = \lceil 1/\varepsilon \rceil$ (so $\frac{1}{t' + 1} < \varepsilon$), every $r$-tuple $x \in (\mathbb{Z} \setminus \{0\})^r$ with no nonempty vanishing subsum obeys
  $$\frac{\left(\prod_{k=0}^{r-1} [x_k]_{\{2, 3\}}\right) \left|\sum_{k=0}^{r-1} x_k\right|_2}{\|x\|_2} \;\ge\; 2^{-c_0(r, \varepsilon)} \|x\|_\infty^{-\varepsilon}, \qquad c_0(r, \varepsilon) := \frac{6(r - 1)}{\ln 2}\, B_0\bigl(r,\, \lceil 1/\varepsilon \rceil\bigr).$$
  Substituting this explicit $c_0(r, \varepsilon)$ verbatim into `L13499` §§2–4 (display `(E)`) at $\varepsilon = (\lambda - 1) / (2 + (2 + b)\lambda) \in (0, 1)$ gives $D_r(z) < \lambda h(z) + C(r, \lambda)$ with
  $$C(r, \lambda) = \frac{6(r - 1)(2 + (2 + b)\lambda)}{(4 + b)\ln 2}\, B_0\!\left(r,\, \left\lceil \frac{2 + (2 + b)\lambda}{\lambda - 1} \right\rceil\right).$$
- **Clause (a2):** `L13499` §5 derives display `(R)`,
  $$\ln K \;<\; 2 \ln m + \frac{2 m}{r} \ln Q + 2 g_r, \qquad g_r := \frac{7}{2} + \ln Q + \ln\!\left(1 + \frac{C^*(r, 2)}{2}\right),$$
  unconditionally from Clause (a1) (or Clause (b) at $r = 2$) and `L328`. For fixed $m \ge 1$, exponentiating yields $K < m^2 Q^{2 m / r} e^{2 g_r}$ for every $r \ge 2$. For $m < c \ln K$ ($c > 0$), setting $r_c := \max(2, \lceil 4 c \ln Q \rceil)$ gives $\frac{2 c \ln Q}{r_c} \le \frac{1}{2}$, so `(R)` yields $m < 4 c \ln m + 4 c g_{r_c}$. Applying $\ln u \le u - 1$ at $u = m / (8 c) > 0$ gives $4 c \ln m \le m/2 + 4 c \ln(8 c) - 4 c$, hence $m/2 < 4 c \ln(8 c) + 4 c g_{r_c}$ and $m \le M_c := \lfloor 8 c \ln(8 c) + 8 c g_{r_c} \rfloor$. If $M_c \le 0$, then no cycle with $m \ge 1$ and $m < c \ln K$ exists; if $M_c \ge 1$, substituting $m \le M_c$ back into `(R)` and `L328` display `(L)` yields $\ln K < 2 \ln M_c + M_c / (2 c) + 2 g_{r_c}$ and $x_{\min} < (120 / \ln 2) K^{143/10}$.

## 2. Proof of Clause (b) (Sharp $r = 2$ Constant via `L13637`)

From `L13499` display `(H)` at $i = 0$, $3^{d_0} a_0 + (2^{G_0} - 1) = 2^{G_0 + d_1} a_1$. Put $g := \gcd(3^{d_0} a_0, 2^{G_0} - 1)$ (odd, dividing $a_1$). Then
$$\operatorname{rad}\!\left(\frac{3^{d_0} a_0}{g} \cdot \frac{2^{G_0} - 1}{g} \cdot \frac{2^{G_0 + d_1} a_1}{g}\right) \;\le\; \frac{6 a_0 (2^{G_0} - 1) a_1}{g}.$$
Applying `L13637` at $n := \lceil (3 + (1 + b)\lambda) / (\lambda - 1) \rceil - 1 \ge 1$ ($\varepsilon = 1 / (n + 1)$, $K_n = \operatorname{tower}(3, 12 n + 90)$) gives
$$2^{G_0 + d_1} a_1 \;\le\; K_n (6 a_0 2^{G_0} a_1)^{1 + \varepsilon} g^{-\varepsilon} \;\le\; K_n (6 a_0 2^{G_0} a_1)^{1 + \varepsilon}.$$
Taking $\log_2$, substituting $\log_2 a_0 = h(z) - d_0$, and using `L13499` `(F5)` ($G_0 \le D_2(z) + h(z)$) and `(F2)` ($\log_2 a_1 \le h(z) + b D_2(z)$) gives
$$d_0 + d_1 \;\le\; (1 + \varepsilon) d_0 + d_1 \;\le\; (1 + \varepsilon) h(z) + \varepsilon\bigl(2 h(z) + (1 + b) D_2(z)\bigr) + \log_2 K_n + (1 + \varepsilon)\log_2 6,$$
so $(1 - (1 + b)\varepsilon) D_2(z) \le (1 + 3\varepsilon) h(z) + 2^{2^{12 n + 90}} + (1 + \varepsilon)\log_2 6$. By choice of $n$, $\frac{1 + 3\varepsilon}{1 - (1 + b)\varepsilon} \le \lambda$, giving $D_2(z) \le \lambda h(z) + C_{\mathrm{abc}}(2, \lambda)$.

At $\lambda = 2$, $n = 6$ ($\varepsilon = 1/7$) achieves $(1 + 3/7)/(1 - (1 + b)/7) = 1.84671... < 2$ and yields $C_{\mathrm{abc}}(2, 2) < \frac{7}{5} \cdot 2^{2^{162}} + 5$, so $\log_{10}\log_2 C_{\mathrm{abc}}(2, 2) = 162 \log_{10} 2 + o(1) = 48.766...$ (retaining $(1 + \varepsilon) d_0 + d_1$ directly without relaxing to $d_0 + d_1$ even reaches $n = 4$, $\operatorname{tower}(3, 138)$). By contrast, `L13653` at $r = 2, \lambda = 2$ uses $n = \lceil 6 + 2 b \rceil = 8$, where $\log_{10} E(2, 3, 1, 8) = 163.378...$, so $\log_2 C_{\mathrm{abc}}(2, 2)$ is smaller than $\log_2 C(2, 2)$ by more than $114$ orders of magnitude.

## 3. Proof of Clause (c) (Exact Growing-$m$ Crossover and Tool Comparisons)

- **Clause (c1) (`L13653` crossover):** At $\lambda = 2$, $n = 8$ is fixed, so $\ln C(r, 2) = (\ln 2)(32 r + 32)^{3 r + 70} \cdot c_1 + O(\ln r)$ with $c_1 = 2^7 \cdot 9^6 \cdot 5^7$. Setting $r(m) = \left\lfloor \frac{\ln m}{3 \ln\ln m}\bigl(1 - \frac{2 \ln\ln\ln m}{\ln\ln m}\bigr) \right\rfloor$ gives $(3 r + 70)\ln(32 r + 32) \le \ln m - \frac{3}{2}\frac{\ln m \ln\ln\ln m}{\ln\ln m}$, so $\ln C(r(m), 2) = o(m / \ln m)$ while $\frac{2 m \ln Q}{r(m)} = (6 \ln Q + o(1))\frac{m \ln\ln m}{\ln m}$ with $6 \ln Q = 4.648155...$. Conversely, any $r \ge \frac{(1 + \delta)\ln m}{3 \ln\ln m}$ ($\delta > 0$) forces $\ln C(r, 2) \ge m^{1 + \delta/2} \gg m$. Thus $\Theta(\frac{m \ln\ln m}{\ln m})$ is the exact optimum of `L13653` in `L13499`, losing by $\Theta(\ln\ln m)$ to unconditional `L13627` ($\ln K < 5.4033 m / \ln m$).
- **Clause (c2) (`L13674`, `L13647`, `L13638`, `L13649`):**
  1. *Rate-only comparison for `L13674` (conditional on missing run-bound derivation):* `L13674` (`VojtaConjecture` on $\mathbb{P}^{r-1}_{\mathbb{Q}}$) has `tower 5` growth in $O(r^5)$ (`fiveExponentials`), and its exceptional locus $\Delta.\mathrm{exceptional}$ is in general a nonlinear hypersurface (not just hyperplanes), which is NOT treated here. Conditionally on supplying a derivation that treats those exceptional hypersurfaces and produces an $r$-run bound $D_r(z) < 2 h(z) + C_{\mathrm{Voj}}(r)$ with $\ln C_{\mathrm{Voj}}(r) \ge \operatorname{tower}(4, c r^5)$, balancing $\frac{2 m \ln Q}{r}$ against $\ln C_{\mathrm{Voj}}(r)$ in `L13499` display `(R)` obeys $\min_{r \ge 2}(\frac{2 m \ln Q}{r} + 2 \ln C_{\mathrm{Voj}}(r)) = \Omega(m / (\log^{(4)} m)^{1/5})$ (since any $r$ with $\operatorname{tower}(4, c r^5) \le m$ satisfies $r = O((\log^{(4)} m)^{1/5})$). Hence this optimization cannot improve the upper bound on $\ln K$ past $\Omega(m / (\log^{(4)} m)^{1/5})$; attaining an upper rate $O(m / (\log^{(4)} m)^{1/5})$ would additionally require a matching upper growth bound on $\ln C_{\mathrm{Voj}}(r)$.
  2. *Rate-only comparison for `L13647` (unverified application, conditional on missing run-bound derivation):* `L13647` (`EffectiveFaltingsCosets.CosetsUniform`) requires constructing a group law, closed spanning logarithmic forms, and explicit bounds on the defining data, and its disjunction allows an infinite subgroup translate $(P + H) \subseteq \sigma$; neither excluding that branch nor deriving an $r$-run bound $D_r(z) < 2 h(z) + C_{\mathrm{Cos}}(r)$ from the height branch is proved here. Conditionally on supplying those missing derivations at `L13647`'s Ackermann lower constant scale $\ln C_{\mathrm{Cos}}(r) \ge \operatorname{ack}(16, c r)$, balancing $\frac{2 m \ln Q}{r}$ against $\ln C_{\mathrm{Cos}}(r)$ in `L13499` display `(R)` obeys $\min_{r \ge 2}(\frac{2 m \ln Q}{r} + 2 \ln C_{\mathrm{Cos}}(r)) = \Omega(m / \alpha_{16}(m))$ (since $\operatorname{ack}(16, c r) \le m$ forces $r = O(\alpha_{16}(m))$). Hence this optimization cannot improve the upper bound on $\ln K$ past $\Omega(m / \alpha_{16}(m))$; attaining a matching upper rate would additionally require a matching upper growth bound on $\ln C_{\mathrm{Cos}}(r)$.
  3. *Provable $r = 2$ obstruction for `L13638` and `L13649`:* On $3^{d_0} a_0 + (2^{G_0} - 1) = 2^{G_0 + d_1} a_1$, any radical bound with exponent $A > 1 + \delta$ (`L13638` `SlopeTwoExplicit` has $A = 2 + \varepsilon$; `L13649` `AllDegrees.Siegel` has $A = 3^{2^{420}}$) leaves a positive coefficient $(A - 1) G_0$ on the RHS and fails to cancel $G_0$ (witnessed by $a_0 = (2^{G_0} + 1)/3$ for odd $G_0 \ge 3$, where $3 a_0 + (2^{G_0} - 1) = 2^{G_0 + 1}$ has $d_0 = d_1 = 1$, $a_1 = 1$). Moreover, `L13649` applies only to 1D affine curves and cannot encode $r \ge 3$ consecutive runs. $\square$
