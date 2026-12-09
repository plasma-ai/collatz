---
name: theory/spine_potential/L13677_effective_subspace_evertse_engine/_proof
desc: |
  Complete proof of L13677: primitive-scaling L13653 hyperplane drop-in
  lemma, Effective Evertse Theorem 2 and Corollary 1 over Q, weighted
  strictly-linear-in-log-rad Effective Evertse Theorem 1 and {2, 3}-unit
  height bound U(M), and 1-call effective L4770 and L4771.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13677_effective_subspace_evertse_engine/_proof

[[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|..]]

***

This page proves [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] conditionally on [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] (and [[theory/spine_potential/alpoge_2026_diophantine_statements/L13637_abc_inequality_rationals/_index|L13637]] for the Clause (d) comparison), using [[theory/g2_divergence/L4770_paid_two_coordinate_valuation/_index|L4770]] and [[theory/g2_divergence/L4771_charged_periodic_power_bound/_index|L4771]].

Throughout, we respect the exact specification of `L13653`: for $x \in \mathbb{Q}^r \setminus \{0\}$, $H_{\mathbb{Q}}(x)$ is the multiplicative projective height (named `relativeLogHeight` in the source specification) and $h_{\mathrm{proj}}(x) = \ln H_{\mathbb{Q}}(x)$ is the projective absolute logarithmic height (named `affineHeight`). Whenever $x' \in \mathbb{Z}^r \setminus \{0\}$ is primitive ($\gcd(x'_0, \dots, x'_{r-1}) = 1$), $\|x'\|_p = 1$ for every rational prime $p$, so $H_{\mathbb{Q}}(x') = \|x'\|_\infty$ and $h_{\mathrm{proj}}(x') = \ln \|x'\|_\infty$. For a finite set $S_0$ of rational primes, put $S := \{\infty\} \cup S_0$, $|S| = |S_0| + 1$, $P_{S_0} := \sum_{p \in S_0} \ln p$, and $[v]_{S_0} := |v| \prod_{p \in S_0} |v|_p \in \mathbb{Z}_{\ge 1}$ for $v \in \mathbb{Z} \setminus \{0\}$. Set
$$E(r, R, d, t) := \bigl(16(r + R + 1)\bigr)^{3r + 70} (d + 1)^7 (t + 1)^6 \bigl(\lfloor \log_2((d + 1)(t + 1)) \rfloor + 1\bigr)^7,$$
$$B(r, R, d, t) := 2^{E(r, R, d, t)}, \qquad B_0(r, R, S_0, t) := B(r, R, 1, t)(1 + P_{S_0}).$$

## 1. Proof of Clause (a) (Master Primitive-Scaling Drop-In Lemma)

Fix $r \ge 2$, $R \ge r$, a finite prime set $S_0$, $R$ rational linear forms $L : \operatorname{Fin} R \to \mathbb{Q}^r$ of affine list height $h(L)$, linearly independent frames $(f_I, f_F)$ at $S = \{\infty\} \cup S_0$, and $\delta > 0$. Put $n_\delta := \lceil 1/\delta \rceil$, $B_0 := B(r, R, 1, n_\delta)(1 + h(L) + P_{S_0})$, and $\Lambda := \exp(B_0)$.

Let $x \in \mathbb{Z}^r \setminus \{0\}$ satisfy
$$\prod_{v \in S} \prod_{i=0}^{r-1} |L_{f(v, i)} \cdot x|_v \;\le\; \|x\|_\infty^{-\delta}.$$
Write $x = g x'$ with $g := \gcd(x_0, \dots, x_{r-1}) \in \mathbb{Z}_{\ge 1}$ and $x' \in \mathbb{Z}^r \setminus \{0\}$ primitive. Then $\|x'\|_p = 1$ for every $p \in S_0$, $\|x'\|_\infty = \|x\|_\infty / g \le \|x\|_\infty$, $H_{\mathbb{Q}}(x') = \|x'\|_\infty$, and $h_{\mathrm{proj}}(x') = \ln \|x'\|_\infty$. By homogeneity of the $|S| \cdot r$ linear forms and $[g]_{S_0} \ge 1$,
$$\Lambda(x') = \|x'\|_\infty^{-r} \prod_{v \in S} \prod_{i=0}^{r-1} |L_{f(v, i)} \cdot x'|_v = \|x'\|_\infty^{-r} [g]_{S_0}^{-r} \prod_{v \in S} \prod_{i=0}^{r-1} |L_{f(v, i)} \cdot x|_v \;\le\; \|x'\|_\infty^{-r} \|x\|_\infty^{-\delta} \;\le\; H_{\mathbb{Q}}(x')^{-\bigl(r + \frac{1}{n_\delta + 1}\bigr)},$$
using $\|x'\|_\infty \le \|x\|_\infty$ (with equality possible when $\|x\|_\infty = 1$, where $1^{-\delta} = 1$) and $\frac{1}{n_\delta + 1} \le \delta$.

- **Case 1 ($h_{\mathrm{proj}}(x') > B_0$).** Both conditions of `L13653` over $K = \mathbb{Q}$ ($d = 1$, $|D_{\mathbb{Q}}| = 1$) hold at precision index $n_\delta$, yielding $y \in \mathbb{Q}^r \setminus \{0\}$ with $y \cdot x' = 0$ and $h_{\mathrm{proj}}(y) \le 4^r (r + 1)^2 (1 + h(L))$. Clearing denominators to a primitive integer vector $\beta \in \mathbb{Z}^r \setminus \{0\}$ gives $\beta \cdot x = 0$ and
  $$\|\beta\|_\infty = \exp\bigl(h_{\mathrm{proj}}(y)\bigr) \;\le\; \exp\bigl(4^r (r + 1)^2 (1 + h(L))\bigr) \;<\; \exp(B_0) = \Lambda,$$
  since $4^r (r + 1)^2 < B(r, R, 1, n_\delta)$ for all $r \ge 2$. When $r = 2$, $\beta \cdot x' = 0$ implies $\beta = \pm(-x'_1, x'_0)$, forcing $h_{\mathrm{proj}}(x') = h_{\mathrm{proj}}(\beta) \le 144(1 + h(L)) < B(2, R, 1, n_\delta)(1 + h(L)) \le B_0$, a contradiction. Thus the large-height branch is impossible when $r = 2$.
- **Case 2 ($h_{\mathrm{proj}}(x') \le B_0$).** Here $\|x'\|_\infty \le \exp(B_0) = \Lambda$. Since $r \ge 2$ and $x' \ne 0$, either some coordinate $x'_a = 0$ (take $\beta = e_a$, $\|\beta\|_\infty = 1 \le \Lambda$), or two coordinates $x'_a, x'_b$ are nonzero (take $\beta$ with $\beta_a = x'_b / d_{ab}$, $\beta_b = -x'_a / d_{ab}$ where $d_{ab} = \gcd(x'_a, x'_b)$, and all other entries $0$), giving a primitive $\beta \in \mathbb{Z}^r \setminus \{0\}$ with $\beta \cdot x = 0$ and $\|\beta\|_\infty \le \|x'\|_\infty \le \Lambda$. This proves Clause (a).

## 2. Proof of Clause (b) (General Effective Evertse Theorem 2 and Corollary 1)

Put $t' := \max(0, \lceil 1/\varepsilon \rceil - 1)$ (so $\frac{1}{t' + 1} \le \varepsilon$), $L_{\mathrm{eff}}(0, S_0, \varepsilon) := 0$, $L_{\mathrm{eff}}(n, S_0, \varepsilon) := 2 n |S| B_0(n + 1, n + 2, S_0, t')$ for $n \ge 1$, and $C_{\mathrm{eff}}(n, S_0, \varepsilon) := \exp(-L_{\mathrm{eff}}(n, S_0, \varepsilon))$.

### Step 0: Scale invariance and reduction to primitive tuples

For any $x \in (\mathbb{Z} \setminus \{0\})^{n+1}$, put $g := \gcd(x_0, \dots, x_n) \ge 1$ and $x' := x / g$ (primitive). Then $\prod_{k=0}^n [x_k]_{S_0} = [g]_{S_0}^{n+1} \prod_{k=0}^n [x'_k]_{S_0} \ge \prod_{k=0}^n [x'_k]_{S_0}$, the factor $\prod_{v \in T} |g|_v$ cancels identically between $\prod_{v \in T} |\sum x_k|_v$ and $\prod_{v \in T} \|x\|_v$, and $\|x\|_\infty^{-\varepsilon} \le \|x'\|_\infty^{-\varepsilon}$. Hence (b1) for primitive $x'$ implies (b1) for $x$. Assume $\gcd(x_0, \dots, x_n) = 1$, so $\|x\|_p = 1$ for every prime $p$, $H_{\mathbb{Q}}(x) = \|x\|_\infty$, and $h_{\mathrm{proj}}(x) = \ln \|x\|_\infty$.

### Step 1: Base case $n = 0$

Here $x = (\pm 1)$, $[x_0]_{S_0} = 1$, $|x_0|_v = \|x\|_v = 1$ for all $v \in T$, and $\|x\|_\infty = 1$, so (b1) holds with equality at $C_{\mathrm{eff}}(0, S_0, \varepsilon) = 1$.

### Step 2: Inductive step $n \ge 1$ ($m := n + 1 \ge 2$)

Assume (b1) holds for all $0 \le n' \le n - 1$, all nonempty $T' \subseteq S$, and all $\varepsilon' \in (0, 1]$. Put $s := \sum_{k=0}^n x_k \ne 0$, and suppose for contradiction that (b1) fails for $(x, T, \varepsilon)$:
$$\frac{\bigl(\prod_{k=0}^n [x_k]_{S_0}\bigr) \prod_{v \in T} |s|_v}{\prod_{v \in T} \|x\|_v} \;<\; C_{\mathrm{eff}}(n, S_0, \varepsilon) \cdot \|x\|_\infty^{-\varepsilon} \;\le\; \|x\|_\infty^{-\frac{1}{t' + 1}}. \tag{1}$$

- **Subcase 2a ($\ln \|x\|_\infty \le B_0(m, m + 1, S_0, t')$).** Since $s \in \mathbb{Z} \setminus \{0\}$ has $|s| \le m \|x\|_\infty \le m e^{B_0}$: if $\infty \in T$, then $|s|_\infty / \|x\|_\infty \ge e^{-B_0}$; for each finite $p \in T$, $\|x\|_p = 1$ and $|s|_p \ge |s|^{-1} \ge (m e^{B_0})^{-1}$; also $\prod_{k=0}^n [x_k]_{S_0} \ge 1$ and $\|x\|_\infty^{-\varepsilon} \le 1$. Multiplying over $v \in T$ gives
  $$\frac{\bigl(\prod_{k=0}^n [x_k]_{S_0}\bigr) \prod_{v \in T} |s|_v}{\bigl(\prod_{v \in T} \|x\|_v\bigr) \|x\|_\infty^{-\varepsilon}} \;\ge\; \bigl(m e^{B_0}\bigr)^{-|T|} \;\ge\; \exp\!\bigl(-|S|(B_0 + \ln m)\bigr).$$
  Because $\ln m < B_0(m, m + 1, S_0, t')$ for every $m \ge 2$, we have $|S|(B_0 + \ln m) < 2 |S| B_0 \le 2 n |S| B_0 = L_{\mathrm{eff}}(n, S_0, \varepsilon)$, contradicting (1).

- **Subcase 2b ($\ln \|x\|_\infty > B_0(m, m + 1, S_0, t')$).** Take $R = m + 1$ forms $L_0(x) = x_0, \dots, L_n(x) = x_n, L_m(x) = x_0 + \dots + x_n$ ($h(L) = 0$) and finite place set $S_0$. For each $v \in T$, choose $i_v \in \{0, \dots, n\}$ with $|x_{i_v}|_v = \|x\|_v$ and select the $m$ linearly independent forms $\{L_j : j \ne i_v\}$; for each $v \in S \setminus T$, select $\{L_0, \dots, L_n\}$. Using $\|x\|_p = 1$ for every $p \in S_0$,
  $$\Lambda(x) = \frac{\bigl(\prod_{k=0}^n [x_k]_{S_0}\bigr) \prod_{v \in T} |s|_v}{\|x\|_\infty^m \prod_{v \in T} \|x\|_v} \;<\; H_{\mathbb{Q}}(x)^{-\bigl(m + \frac{1}{t' + 1}\bigr)}.$$
  By `L13653`, there exists a primitive integer vector $c = (c_0, \dots, c_n) \in \mathbb{Z}^m \setminus \{0\}$ with
  $$\sum_{k=0}^n c_k x_k = 0, \qquad \|c\|_\infty \le Y_m := \exp\bigl(4^m (m + 1)^2\bigr).$$
  Put $M := 2 Y_m \ge 2$. Pick $j \in \{0, \dots, n\}$ with $c_j \ne 0$. Subtracting $\sum c_k x_k = 0$ from $c_j s = c_j \sum x_k$ gives
  $$c_j s = \sum_{k \in J} (c_j - c_k) x_k, \qquad J := \{k \in \{0, \dots, n\} : c_k \ne c_j\} \subseteq \{0, \dots, n\} \setminus \{j\}.$$
  Since $c_j s \ne 0$, $J$ is nonempty. Delete a maximal vanishing subsum of $\{(c_j - c_k) x_k : k \in J\}$, leaving a nonempty subset $J' \subseteq J$ ($1 \le |J'| \le n$) such that $y_k := (c_j - c_k) x_k$ ($k \in J'$) satisfy $\sum_{k \in J'} y_k = c_j s \ne 0$ and have no nonempty vanishing subsum. Put $K := \{0, \dots, n\} \setminus J'$. Because $j \in K$ and $|J'| \ge 1$, we have a disjoint partition $K \sqcup J' = \{0, \dots, n\}$ with $1 \le |K|, |J'| \le n$, and $(x_k)_{k \in K}$ inherits no nonempty vanishing subsum from $x$.

  Set $\alpha_\infty := \frac{1}{2 m M}$ and $\alpha_p := \frac{1}{M^2}$ for finite $p \in S_0$, and partition $T = T_{\mathrm{keep}} \sqcup T_{\mathrm{drop}}$ by
  $$T_{\mathrm{keep}} := \{v \in T : \|y'\|_v \ge \alpha_v \|x\|_v\}, \qquad T_{\mathrm{drop}} := \{v \in T : \|y'\|_v < \alpha_v \|x\|_v\},$$
  where $\|y'\|_v := \max_{k \in J'} |y_k|_v$. For every $v \in T_{\mathrm{drop}}$:

  1. If $v = p$ is finite, then $1 \le |c_j - c_k| \le M$ gives $|c_j - c_k|_p \ge M^{-1}$, so $|x_k|_p \le M |y_k|_p \le M \|y'\|_p < M^{-1} \|x\|_p < \|x\|_p$ for all $k \in J'$. Thus $\|x_K\|_p = \|x\|_p$, $|\sum_{k \in J'} x_k|_p \le M \|y'\|_p$, and $|s|_p = |c_j|_p^{-1} |\sum_{k \in J'} y_k|_p \le Y_m \|y'\|_p \le M \|y'\|_p$, whence $|\sum_{k \in K} x_k|_p = |s - \sum_{k \in J'} x_k|_p \le M \|y'\|_p$.
  2. If $v = \infty$, then $|x_k| \le |y_k| \le \|y'\|_\infty < \frac{1}{2 m M} \|x\|_\infty < \|x\|_\infty$ for all $k \in J'$. Thus $\|x_K\|_\infty = \|x\|_\infty$, $|\sum_{k \in J'} x_k| \le n \|y'\|_\infty$, and $|s| = |c_j|^{-1} |\sum_{k \in J'} y_k| \le n \|y'\|_\infty$, whence $|\sum_{k \in K} x_k|_\infty \le 2 n \|y'\|_\infty$.

  Write $\beta_\infty := 2 n$, $\beta_p := M$ for finite $p$, $n_1 := |J'| - 1 \le n - 1$, and $n_2 := |K| - 1 \le n - 1$ ($n_1 + n_2 = n - 1$).

  - Applying the inductive hypothesis to $(y_k)_{k \in J'}$ with place set $T$ and precision $\varepsilon/2$, using $[y_k]_{S_0} \le M [x_k]_{S_0}$, $\prod_{v \in T} |c_j|_v \le Y_m < M$, and $\|y'\|_\infty \le M \|x\|_\infty$, gives
    $$M^{|J'| + 1} \left(\prod_{k \in J'} [x_k]_{S_0}\right) \prod_{v \in T} |s|_v \;\ge\; e^{-L_{\mathrm{eff}}(n_1, S_0, \varepsilon/2)} M^{-\varepsilon/2} \left(\prod_{v \in T_{\mathrm{keep}}} \alpha_v \|x\|_v\right) \left(\prod_{v \in T_{\mathrm{drop}}} \|y'\|_v\right) \|x\|_\infty^{-\varepsilon/2}. \tag{2}$$
  - If $T_{\mathrm{drop}} = \emptyset$, multiply (2) by $\prod_{k \in K} [x_k]_{S_0} \ge 1$ and use $\|x\|_\infty^{-\varepsilon/2} \ge \|x\|_\infty^{-\varepsilon}$.
  - If $T_{\mathrm{drop}} \ne \emptyset$, apply the inductive hypothesis to $(x_k)_{k \in K}$ with nonempty place set $T_{\mathrm{drop}}$ and precision $\varepsilon/2$:
    $$\left(\prod_{k \in K} [x_k]_{S_0}\right) \left(\prod_{v \in T_{\mathrm{drop}}} \beta_v\right) \left(\prod_{v \in T_{\mathrm{drop}}} \|y'\|_v\right) \;\ge\; e^{-L_{\mathrm{eff}}(n_2, S_0, \varepsilon/2)} \left(\prod_{v \in T_{\mathrm{drop}}} \|x\|_v\right) \|x\|_\infty^{-\varepsilon/2}. \tag{3}$$

  Multiplying (2) and (3) and cancelling $\prod_{v \in T_{\mathrm{drop}}} \|y'\|_v > 0$, the disjoint partition $K \sqcup J' = \{0, \dots, n\}$ reassembles $\prod_{k=0}^n [x_k]_{S_0}$ with zero overlap, and each $v \in T$ contributes either $\alpha_v^{-1}$ or $\beta_v$ (at most $2 m M$ at $\infty$ and at most $M^2$ at finite $p$). Hence
  $$\left(\prod_{k=0}^n [x_k]_{S_0}\right) \prod_{v \in T} |s|_v \;\ge\; \exp(-L_{\mathrm{case2}}) \left(\prod_{v \in T} \|x\|_v\right) \|x\|_\infty^{-\varepsilon},$$
  where $L_{\mathrm{case2}} := L_{\mathrm{eff}}(n_1, S_0, \varepsilon/2) + L_{\mathrm{eff}}(n_2, S_0, \varepsilon/2) + \ln(2 m) + (n + 2|S_0| + 3)\ln M$.

### Step 3: Top-node monotonicity and inductive closure

Write $t'_1 := \max(0, \lceil 2/\varepsilon \rceil - 1) \le 2 t' + 1$. For every $2 \le m' \le n$ and $t' \ge 0$, stepping from $(m', 2 t' + 1)$ to $(m' + 1, t')$ multiplies $(16(2m' + 2))^{3m' + 70}$ by at least $96^3 = 884736$, whereas halving $t'$ decreases $(t' + 1)^6 (\lfloor \log_2(2 t' + 2) \rfloor + 1)^7$ by at most $2^6 (3/2)^7 < 1094$. Hence $B_0(a + 1, a + 2, S_0, t'_1) < B_0(n + 1, n + 2, S_0, t')$ for all $1 \le a \le n - 1$. Furthermore, using $n + 2|S_0| + 3 \le (m + 2)|S|$, we have $\ln(2 m) + (n + 2|S_0| + 3)\ln(2 Y_m) < |S| B_0(n + 1, n + 2, S_0, t')$. Since $n_1 + n_2 = n - 1$,
$$L_{\mathrm{case2}} \;\le\; 2(n - 1)|S| B_0(n + 1, n + 2, S_0, t') + |S| B_0(n + 1, n + 2, S_0, t') \;<\; 2 n |S| B_0(n + 1, n + 2, S_0, t') = L_{\mathrm{eff}}(n, S_0, \varepsilon),$$
contradicting (1). This proves (b1).

### Step 4: Deduction of Corollary 1, (b2)

Let $u = (u_0, \dots, u_{m-1})$ satisfy the hypotheses of (b2). Choose $i^*$ with $|u_{i^*}| = \|u\|_\infty$; since $m \ge 2$, permute coordinates so $i^* \ne m - 1$. Put $x := (u_0, \dots, u_{m-2})$ ($n = m - 2$). Then $\|x\|_\infty = \|u\|_\infty$, $\gcd(x_0, \dots, x_{m-2}) = \gcd(u_0, \dots, u_{m-1}) = 1$ (since $u_{m-1} = -\sum_{k=0}^{m-2} u_k$), so $\|x\|_p = 1$ for every prime $p$, and $x$ has no nonempty vanishing subsum. Applying (b1) with $T = S$ gives
$$\prod_{k=0}^{m-1} [u_k]_{S_0} = \left(\prod_{k=0}^{m-2} [u_k]_{S_0}\right) \prod_{v \in S} |-u_{m-1}|_v \;\ge\; C_{\mathrm{eff}}(m - 2, S_0, \varepsilon) \cdot \|u\|_\infty^{1 - \varepsilon}.$$

## 3. Proof of Clause (c) (Weighted Effective Evertse Theorem 1 and $\mathcal{U}(M)$)

### Proof of (c1)

Induct on $r \ge 2$. Write $H(x) := \max_{0 \le i \le r} |x_i|$ and $R_T := 1 + \sum_{p \in T} \ln p \ge 1$. Put $u = (x_0, \dots, x_{r-1}) = g_u u'$ with $g_u = \gcd(x_0, \dots, x_{r-1})$ and $u' \in \mathbb{Z}^r$ primitive. Since $g_u \mid x_0$, $g_u$ is a $T$-unit; since $\gcd(x_0, \dots, x_r) = 1$ and $g_u \mid a_r x_r$, we have $g_u \mid a_r$, hence $1 \le g_u \le A$. Also $|a_r x_r| \le r A \max_{i < r} |x_i|$ gives $\max_{i < r} |x_i| \ge H(x)/(r A)$, so $H(u') \ge H(x)/(r A^2)$.

Take $R = r + 1$ forms $L_0 = e_0, \dots, L_{r-1} = e_{r-1}, L_r = (a_0, \dots, a_{r-1})$ ($h(L) \le \ln A$, $L_r(u') = -a_r x_r / g_u$). At $\infty$, drop a max coordinate of $u'$ for $L_r$; at each $p \in T$, drop a $p$-unit coordinate of primitive $u'$ for $L_r$. Because $a_r / g_u \in \mathbb{Z}$ and $x_0 \cdots x_r / g_u^r$ is a $T$-unit, the product formula yields
$$\Lambda(u') \;\le\; \frac{|a_r / g_u|}{H(u')^{r+1}} \;\le\; \frac{A}{H(u')^{r+1}}.$$
Suppose $\ln H(x) > B(r, r + 1, 1, 1)(1 + \ln A) R_T + \ln(r A^2) + 2 \ln A$. Then $\ln H(u') > 2 \ln A$ (so $A \le H(u')^{1/2}$ and $\Lambda(u') \le H(u')^{-(r + 1/2)}$, meeting `L13653` at $n = 1$) and $\ln H(u') > B(r, r + 1, 1, 1)(1 + \ln A + \sum_{p \in T} \ln p)$. Thus `L13653` returns a primitive $y \in \mathbb{Z}^r \setminus \{0\}$ with
$$\sum_{i=0}^{r-1} y_i x_i = 0, \qquad \|y\|_\infty \le \exp\bigl(4^r (r + 1)^2 (1 + \ln A)\bigr).$$

- **Base $r = 2$:** $y \cdot u' = 0 \implies h_{\mathrm{proj}}(u') = h_{\mathrm{proj}}(y) \le 144(1 + \ln A)$, contradicting $\ln H(u') > B(2, 3, 1, 1)(1 + \ln A)$.
- **Inductive step $r \ge 3$:** Choose a minimal nonempty subset $S_1 \subseteq \operatorname{supp}(y) := \{0 \le i \le r - 1 : y_i \ne 0\}$ with $\sum_{i \in S_1} y_i x_i = 0$. Since $y_i x_i \ne 0$ for every $i \in S_1$, we have $2 \le |S_1| \le r$ and the subsum on $S_1$ is nondegenerate. Pick $j \in S_1$ ($y_j \ne 0$) and eliminate $x_j$ from $\sum_{i=0}^r a_i x_i = 0$:
  $$\sum_{i \notin S_1} (y_j a_i) x_i + \sum_{i \in S_1 \setminus \{j\}} (y_j a_i - a_j y_i) x_i = 0. \tag{4}$$
  Every coefficient in (4) has absolute value at most $2 A \|y\|_\infty \le A'(r, A)$, and every $i \notin S_1$ has nonzero coefficient $y_j a_i \ne 0$. Partition the nonzero support of (4) into disjoint minimal nonempty vanishing subsums $J_1, \dots, J_t$ ($2 \le |J_s| \le r$). Every $J_s$ must intersect $S_1 \setminus \{j\}$: if $J_s \cap S_1 = \emptyset$, then $\sum_{i \in J_s} y_j a_i x_i = 0 \implies \sum_{i \in J_s} a_i x_i = 0$, contradicting nondegeneracy of $\sum_{i=0}^r a_i x_i = 0$.

  Hence the hypergraph $\mathcal{H} := \{S_1, J_1, \dots, J_t\}$ is connected, covers $\{0, \dots, r\}$, and satisfies $\sum_{J \in \mathcal{H}} |J| \le |S_1| + r \le 2 r$. Put $M := \mathcal{E}(r - 1, A'(r, A)) R_T$ and note by induction that $\mathcal{E}(r', A')$ is nondecreasing in $r' \ge 2$ and real $A' \ge 1$. For every hyperedge $J \in \mathcal{H}$, putting $g_J := \gcd_{i \in J} |x_i|$:

  1. If $|J| = 2$, say $J = \{a, b\}$ with $c_a x_a + c_b x_b = 0$ ($1 \le |c_a|, |c_b| \le A'(r, A)$), then $(x_a / g_J, x_b / g_J) = \pm(c_b, -c_a) / \gcd(c_a, c_b)$, so $\ln \max_{l \in J} (|x_l| / g_J) \le \ln A'(r, A) \le \mathcal{E}(2, A'(r, A)) R_T \le M$.
  2. If $3 \le |J| \le r$, the inductive hypothesis at $r' = |J| - 1 \in [2, r - 1]$ gives $\ln \max_{l \in J} (|x_l| / g_J) \le \mathcal{E}(r', A'(r, A)) R_T \le M$.

  For each $J \in \mathcal{H}$ and each $p \in T$, put $m_p(J) := \min_{l \in J} v_p(x_l)$ and $M_p(J) := \max_{l \in J} v_p(x_l)$. Then
  $$\sum_{p \in T} \bigl(M_p(J) - m_p(J)\bigr) \ln p \;\le\; \sum_{p \in T} \sum_{l \in J} \bigl(v_p(x_l) - m_p(J)\bigr) \ln p \;=\; \sum_{l \in J} \ln \frac{|x_l|}{g_J} \;\le\; |J| M.$$
  Since $(x_0, \dots, x_r)$ is primitive, for every $p \in T$ there is some $i_p \in \{0, \dots, r\}$ with $v_p(x_{i_p}) = 0$. Walking a simple path from $i$ to $i_p$ in the connected hypergraph $\mathcal{H}$ visits each $J \in \mathcal{H}$ at most once, so $v_p(x_i) = v_p(x_i) - v_p(x_{i_p}) \le \sum_{J \in \mathcal{H}} (M_p(J) - m_p(J))$. Summing over $p \in T$ yields
  $$\ln |x_i| = \sum_{p \in T} v_p(x_i) \ln p \;\le\; \sum_{J \in \mathcal{H}} |J| M \;\le\; 2 r M = 2 r \mathcal{E}\bigl(r - 1, A'(r, A)\bigr) R_T.$$

### Proof of (c2)

Strong induction on $M \ge 2$ (noting $\mathcal{U}(M)$ is strictly increasing in $M$).

- **Base $M = 2$:** $A_1 + A_2 u_2 = 0 \implies u_2 = -A_1 / A_2$, so $H_{\mathbb{Q}}(1, u_2) \le \max(|A_1|, |A_2|) \le H_0$ and $h_{\mathrm{proj}}(1, u_2) \le \ln H_0 \le \mathcal{U}(2)(1 + \ln H_0)$.
- **Inductive step ($M \ge 3$, $r := M - 1 \ge 2$, $R := M$):** Put $\mathbf{x} := (A_1 u_1, \dots, A_{M-1} u_{M-1}) \in (\mathbb{Q}^\times)^r$ with $L_i := e_i$ ($0 \le i < r$) and $L_r := (1, \dots, 1)$ ($h(L) = 0$, $L_r \cdot \mathbf{x} = -A_M u_M$). At each $v \in \{\infty, 2, 3\}$, choose $j_v$ attaining $\|\mathbf{x}\|_v = |x_{j_v}|_v$ and frame $\{L_0, \dots, L_r\} \setminus \{L_{j_v}\}$. Using $|u_s|_\infty |u_s|_2 |u_s|_3 = 1$, $|A_s|_\infty |A_s|_2 |A_s|_3 \le H_0$, and $\|\mathbf{x}\|_p \le 1$ for $p \notin \{2, 3\}$ (so $H_{\mathbb{Q}}(\mathbf{x}) \le \|\mathbf{x}\|_\infty \|\mathbf{x}\|_2 \|\mathbf{x}\|_3$),
  $$\Lambda(\mathbf{x}) \;\le\; H_0^M H_{\mathbb{Q}}(\mathbf{x})^{-(r + 1)}.$$
  1. If $h_{\mathrm{proj}}(\mathbf{x}) \le \max(2 M \ln H_0, B(r, M, 1, 1)(1 + \ln 6))$, then since $u_1 = 1$, we have $\max_{s \le M} |u_s|_\infty \le (M - 1)\|\mathbf{x}\|_\infty$, $\max_{s \le M} |u_s|_p \le H_0 \|\mathbf{x}\|_p$ for $p \in \{2, 3\}$, $\max_{s \le M} |u_s|_p = 1$ for $p \notin \{2, 3\}$, and $\prod_{p \notin \{2, 3\}} \|\mathbf{x}\|_p \ge |A_1|_\infty^{-1} \ge H_0^{-1}$, whence $H_{\mathbb{Q}}(u_1, \dots, u_M) \le M H_0^3 H_{\mathbb{Q}}(\mathbf{x})$ and $h_{\mathrm{proj}}(u_1, \dots, u_M) \le h_{\mathrm{proj}}(\mathbf{x}) + \ln M + 3 \ln H_0 \le \mathcal{U}(M)(1 + \ln H_0)$.
  2. Otherwise $H_0^M < H_{\mathbb{Q}}(\mathbf{x})^{1/2}$, so $\Lambda(\mathbf{x}) \le H_{\mathbb{Q}}(\mathbf{x})^{-(r + 1/2)}$ and `L13653` at $n = 1$ returns a primitive $\mathbf{y} \in \mathbb{Z}^{M-1} \setminus \{0\}$ with $\sum_{s=1}^{M-1} y_s A_s u_s = 0$ and $\|\mathbf{y}\|_\infty \le \exp(4^{M-1} M^2)$. Eliminating $u_{s_0}$ ($y_{s_0} \ne 0$) gives
     $$\sum_{s \ne s_0, M} (y_{s_0} - y_s) A_s u_s + y_{s_0} A_M u_M = 0$$
     with nonzero support of size $\le M - 1$ and coefficients bounded by $H_1 := 2 \exp(4^{M-1} M^2) H_0$. Partitioning into minimal vanishing subsums $I_1, \dots, I_t$ ($2 \le |I_a| \le M - 1$) and applying the inductive hypothesis on each $I_a$ gives connected components $J_1, \dots, J_q$ ($1 \le q \le M - 1$) with representatives $v_b = u_{s_b}$ ($s_1 = 1$) and $u_s = \rho_s v_b$ where $h_{\mathrm{proj}}(1, \rho_s) \le M \mathcal{U}(M - 1)(1 + \ln H_1) =: L_1$. If $q = 1$, $h_{\mathrm{proj}}(u_1, \dots, u_M) \le M L_1 \le \mathcal{U}(M)(1 + \ln H_0)$. If $2 \le q \le M - 1$, clearing denominators of $\rho_s = P_s / Q_s$ by $D_0 = \prod Q_s \le e^{M L_1}$ produces a nondegenerate $q$-term equation $\sum_{b=1}^q B_b v_b = 0$ with $|B_b| \le M H_0 e^{M L_1} =: H_2$; applying the inductive hypothesis at $q \le M - 1$ yields $h_{\mathrm{proj}}(u_1, \dots, u_M) \le \mathcal{U}(M - 1)(1 + \ln M + \ln H_0 + M L_1) + M L_1 \le \mathcal{U}(M)(1 + \ln H_0)$.

## 4. Proof of Clause (d) (Effective `L4770` and `L4771`)

If $v_2(X) \ne v_2(Y)$, then $v_2(X + Y) - v_2(X) \le 0$, so the bound holds trivially. Otherwise divide out $2^{v_2(X)}$ so $X, Y$ are odd, set $g := \gcd(X, Y)$ (odd), $x := (X/g, Y/g) \in \mathbb{Z}^2$ (primitive), and $H := \|x\|_\infty \le \max(|X|, |Y|)$. Apply `L13653` at $r = 2, R = 3, d = 1, T = \{2, 3\}$ with forms $L_0 = x_0, L_1 = x_1, L_2 = x_0 + x_1$ ($h(L) = 0$) and frames $\{L_0, L_1\}$ at $\infty, 3$ and $\{L_2, L_1\}$ at $2$:
$$\Lambda(x) = \frac{\kappa(x_0) \kappa(x_1) \cdot 2^{-v_2(X + Y)}}{H^2} \;\le\; \frac{\kappa(X) \kappa(Y) \cdot 2^{-v_2(X + Y)}}{H^2}.$$
Suppose the claimed `L4770` inequality fails; then $\Lambda(x) < H^{-(2 + 1/(n_\varepsilon + 1))}$.

- If $\ln H > B_0(2, 3, \{2, 3\}, n_\varepsilon)$, applying `L13653` directly at $r = 2, R = 3, d = 1, T = \{2, 3\}, n = n_\varepsilon$ returns $y \in \mathbb{Q}^2 \setminus \{0\}$ with $y \cdot x = 0$ and $h_{\mathrm{proj}}(y) \le 4^2 \cdot 3^2 (1 + 0) = 144$. Since $x \in \mathbb{Z}^2$ is primitive, clearing denominators gives $h_{\mathrm{proj}}(x) = h_{\mathrm{proj}}(y) \le 144 < B_0(2, 3, \{2, 3\}, n_\varepsilon)$, a contradiction.
- If $\ln H \le B_0(2, 3, \{2, 3\}, n_\varepsilon)$, then $0 < |x_0 + x_1| \le 2 H \le 2 e^{B_0}$ forces $v_2(X + Y) = v_2(x_0 + x_1) \le 1 + (\log_2 e) B_0 = C_\varepsilon^{\mathrm{Sub}}$, contradicting failure of the inequality.

For the `L13637` bound and crossover comparison, reducing $X + Y = Z$ by $g$ to coprime $a + b = c$ (up to sign, with $1 \le |a|, |b| \le |c|$ or swapping so the largest term is on the RHS) and invoking `L13637` at precision index $n_\varepsilon$ (where $K_{\mathrm{abc}} = 2^{2^{2^{12 n_\varepsilon + 90}}}$ and $1/(n_\varepsilon + 1) \le \varepsilon$) together with $\operatorname{rad}(a b c) \le 6 \kappa(a) \kappa(b) |c| 2^{-v_2(c)}$ gives $v_2(X + Y) - v_2(X) \le \log_2 \kappa(X) + \log_2 \kappa(Y) + \varepsilon \log_2 \max(|X|, |Y|) + C_\varepsilon^{\mathrm{abc}}$, where $C_\varepsilon^{\mathrm{abc}} = 1 + \log_2 6 + \frac{n_\varepsilon + 1}{n_\varepsilon + 2} 2^{2^{12 n_\varepsilon + 90}}$. Taking $\log_2$ twice yields
$$\log_2 \log_2 C_\varepsilon^{\mathrm{Sub}} = \log_2 E(2, 3, 1, n_\varepsilon) + o(1), \qquad \log_2 \log_2 C_\varepsilon^{\mathrm{abc}} = 12 n_\varepsilon + 90 + o(1),$$
where the $o(1)$ terms are below $10^{-25}$ for all $n_\varepsilon \ge 0$. Because $\log_2 E(2, 3, 1, n_\varepsilon)$ starts at $76 \log_2 96 + 14 = 514.457150\dots$ ($n_\varepsilon = 0$) and grows only logarithmically in $n_\varepsilon$ (increasing by at most $6 \log_2((n_\varepsilon + 2)/(n_\varepsilon + 1)) + 7 \log_2(1 + 1/\lfloor \log_2(2 n_\varepsilon + 2) \rfloor) < 12$ per unit step for $n_\varepsilon \ge 1$), whereas $12 n_\varepsilon + 90$ starts at $90$ and grows linearly with slope $12$, the two curves cross once between $n_\varepsilon = 39$ ($559.040203\dots > 558$) and $n_\varepsilon = 40$ ($559.253947\dots < 570$). Hence $C_\varepsilon^{\mathrm{abc}} < C_\varepsilon^{\mathrm{Sub}}$ for all $0 \le n_\varepsilon \le 39$ (including $n_\varepsilon = 0$ and `L4771`'s $\varepsilon = 1/10$ at $n_\varepsilon = 9$, where $198 < 543.642215\dots$), and $C_\varepsilon^{\mathrm{Sub}} < C_\varepsilon^{\mathrm{abc}}$ for all $n_\varepsilon \ge 40$. Under both `L13653` and `L13637`, the inequality holds with $C_\varepsilon^{\min} := \min(C_\varepsilon^{\mathrm{Sub}}, C_\varepsilon^{\mathrm{abc}})$.

Finally, substituting $C_\varepsilon^{\mathrm{Sub}}$ (under `L13653` alone) or $C_\varepsilon^{\min}$ (under both) for the single ineffective `L4770` call in `L4771` leaves `(P2)` with zero extra slack ($C_{\varepsilon, \mathrm{per}} = C_\varepsilon$), gives `(Z)` explicit slack $-1 + \log_2(7 \cdot 183) + \varepsilon \log_2 183 = 9.32305... + 7.51569...\varepsilon \le 11$ for $\varepsilon \le 1/10$, and yields an explicit bound on $a + T_W + T_U$ for the finite accepted class of `L4771`. $\square$
