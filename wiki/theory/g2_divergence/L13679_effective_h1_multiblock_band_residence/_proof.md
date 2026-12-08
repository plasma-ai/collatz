---
name: theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/_proof
desc: |
  Complete proof of L13679: effective L13587 closed-form B_0, effective
  L13588 with explicit B_sub and orbit-modulus-effective L13613, effective
  L13591 width-8 shifted agreement, and effective L13611, L13612, and L13633.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/_proof

[[theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/_index|..]]

***

This page proves [[theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/_index|L13679]] conditionally on [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] via [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] Clause (a) and [[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_index|L13678]] Clause (a1). Throughout, $\Lambda(r, R, \delta) := \Lambda(r, R, \{2, 3\}, \delta, 0) = \exp(B(r, R, 1, \lceil 1/\delta \rceil)(1 + \ln 6))$ denotes the hyperplane bound of `L13677(a)` over $S_0 = \{2, 3\}$ with integer forms of height $h(L) = 0$.

## 1. Proof of Clause (a) (Effective `L13587`)

Follow `L13587` §§1–4 verbatim (inductive property $\mathcal{P}(k)$ for $0 \le k \le K$ with multiplier parameter $M \ge 1$).

- At $k = 0$: $B_1(0, C, \varepsilon, M) = \varepsilon^{-1} \log_2 M + 1$.
- At $k \ge 1$: for $x = (U, T_1, \dots, T_k) \in (\mathbb{Z} \setminus \{0\})^{k+1}$ satisfying `L13587` (i)–(iv) with $\delta = \varepsilon / (2 C)$ and $B \ge \frac{2}{\varepsilon}(1 + \frac{\varepsilon}{2C}) \log_2 M$, `L13587` verifies the product inequality of `L13677(a)` with $r = k + 1$, $R = k + 2$, and integer forms $U, T_1, \dots, T_k$ at $\infty, 3$ and $U + \sum T_m, T_1, \dots, T_k$ at $2$ ($h(L) = 0$). Thus `L13677(a)` returns a primitive integer vector $\lambda = (\lambda_0, \dots, \lambda_k) \in \mathbb{Z}^{k+1} \setminus \{0\}$ with $\lambda \cdot x = 0$ and $\|\lambda\|_\infty \le \Lambda_k := \Lambda(k + 1, k + 2, \varepsilon / (2 C))$.
- If $\lambda_0 \ne 0$, `L13587` excludes this branch once $B > \varepsilon^{-1} \log_2(k \Lambda_k M + 1)$.
- If $\lambda_0 = 0$, `L13587` yields $A = |\lambda_j| + \sum_{m \ne j} |\lambda_j - \lambda_m| \le (2 k - 1) \Lambda_k$ and
  $$M' = M |\lambda_j| \prod_{m \in S'} |\lambda_j - \lambda_m| + M A \;\le\; M\bigl(\Lambda_k (2 \Lambda_k)^{k-1} + (2 k - 1)\Lambda_k\bigr) \;\le\; M (3 \Lambda_k)^k$$
  for all $k \ge 1$ and $\Lambda_k \ge 2$.
- Unrolling the recursion from $k = K$ down to $0$ starting at $M = 1$ multiplies $M$ at step $j$ by at most $(3 \Lambda_j)^j$, so every intermediate $M_j \le \prod_{i=1}^K (3 \Lambda_i)^i$, and every threshold along the descent is dominated by
  $$B_0(K, C, \varepsilon) := \max\!\left(\frac{\log_2 K}{\varepsilon} + 1,\;\; \frac{2}{\varepsilon}\!\left(1 + \frac{\varepsilon}{2 C}\right) \sum_{j=1}^K j \log_2(3 \Lambda_j) + \frac{\log_2(K \Lambda_K + 1)}{\varepsilon} + 2\right).$$

## 2. Proof of Clause (b) (Effective `L13588` and Orbit-Modulus-Effective `L13613`)

- **Clause (b1):** In `L13588` Step 3, the sole non-effective step is a call to `L13587` with $C = 6$ (passing $\varepsilon / 4$ is strictly conservative relative to $\varepsilon$). Substituting Clause (a)'s explicit $B_0(K, 6, \varepsilon / 4)$ and requiring $B \ge B_{\min}(K, \beta, \varepsilon, B_{\mathrm{sub}}) := \max(B_0(K, 6, \varepsilon / 4), \lceil 16 / \varepsilon \rceil, B_{\mathrm{sub}})$ guarantees both $r_B \le \varepsilon B$ (from $B \ge B_{\mathrm{sub}}$) and all remaining finite-size inequalities of `L13588` Steps 1–4 ($L > B$, $L - c_t \ge 4\varepsilon B \ge 1$, $E - 2\varepsilon B \ge 1$, $2^{-2\varepsilon B} \le 1/6$, $\log_2(2 B) \le \varepsilon B$, and $K \log_2(2 B) + 2 \le 3.5\varepsilon B$, combining with $r_B \le \varepsilon B$ to give $K \log_2 L + r_B + 2 \le 4.5\varepsilon B$). All other steps of `L13588` (Terras's bijection, two-half decomposition, Fejér Parseval) are elementary and already explicit.
- **Clauses (b2)–(b3):** Substituting $B_{\min}(M + 1, 2/5, \varepsilon(M, \delta), B_{\mathrm{sub}})$ into `L13588(b)–(c)` gives explicit $B_*(M, \delta, B_{\mathrm{sub}})$ with $\frac{5}{7} s^* = 0.4120361985... < 1/2$. Substituting effective `L13588` into `L13613` (whose remaining steps are elementary) yields an explicit threshold $i_{\mathrm{eff}}(K, \beta, c_0, \delta, i_{\mathrm{ht}}, i_{\mathrm{run}}, i_{\mathrm{dep}})$ once finite onset moduli for the orbit hypotheses are supplied.

## 3. Proof of Clause (c) (Effective `L13591`)

Fix $\eta \in (0, 1]$ and put $\varepsilon = \eta / 4$, $\varepsilon_0 = \varepsilon / 100$, $\delta = \varepsilon / 5 = \eta / 20$, and $\Lambda_\eta := \Lambda(3, 5, \eta / 20)$. In `L13591` §1, every generic difference vector $X = (P^2 dU, P D_- dw, D_- D_+ dV) \in \mathbb{Z}^3 \setminus \{0\}$ ($P = 3^n$) satisfies
$$\prod_{v \in \{\infty, 2, 3\}} \prod_{i=1}^3 |L_{i, v}(X)|_v \;\le\; 4 P^{-\varepsilon + 3\varepsilon_0} \;\le\; (2 P^{3 + \varepsilon_0})^{-\delta} \;\le\; \|X\|_\infty^{-\delta}$$
for all $n \ge \lceil \log_3(8) / (0.36\varepsilon) \rceil$, using the $R = 5$ integer forms $e_0, e_1, e_2, (-1, 1, 0), (0, -1, 1)$ ($h(L) = 0$). By `L13677(a)`, $X$ lies in a plane $\ell_0 X_0 + \ell_1 X_1 + \ell_2 X_2 = 0$ with primitive integer vector $\|\ell\|_\infty \le \Lambda_\eta$.

- Any plane with $\ell_0 + \ell_1 + \ell_2 \ne 0$ satisfies $1 \le |\ell_0 + \ell_1 + \ell_2| \le 4 \Lambda_\eta P^{-0.97\varepsilon}$, impossible for $n \ge \lceil \log_3(4 \Lambda_\eta + 1) / (0.97\varepsilon) \rceil$.
- Every surviving plane has $\ell_1 = -\ell_0 - \ell_2$, so at most $(2 \Lambda_\eta + 1)^2$ such planes exist, each contributing at most $9(1 + 4 \Lambda_\eta) P^{5\varepsilon_0}$ triples per interval. Adding the small-$|dw|$ ($18 P^{\varepsilon + 3\varepsilon_0}$) and $dC \cdot dF = 0$ ($27 P^{4\varepsilon_0}$) cases and multiplying by $1 + P^{1 + \varepsilon} / M \le 2 P^\varepsilon (1 + P / M)$ yields at most $C(\eta) P^{2\varepsilon + 5\varepsilon_0} (1 + P / M) = C(\eta) P^{0.5125\eta} (1 + P / M) \le P^\eta (1 + P / M)$ for all $n \ge n_0(\eta)$, where $C(\eta) = 45(2 \Lambda_\eta + 1)^2(1 + 4 \Lambda_\eta) + 90$.

Substituting $n_0(\eta / 6)$ into `L13591` §§2–3 makes `L13591(b)–(c)` ($\gamma_{\mathrm{shift}}(0) = 0.47670248...$, $\gamma_{\mathrm{shift}}(9/1000) = 0.49944576... < 1/2$) 100% effective with explicit $X_0(c, \kappa)$.

## 4. Proof of Clause (d) (Effective `L13611`, `L13612`, and `L13633`)

- **Clause (d1):** In `L13611(b)` and `L13633(a)`, the sole non-effective ingredient is the call to `L13533(a)`; all finite-block moment certificates in `L13611`, `L13612`, and `L13630`/`L13633`'s 420-pair Base-2 spectral menu are already completely explicit. Substituting `L13678(a1)`'s explicit threshold $X_1(d, C, c)$ yields an explicit finite-interval threshold $h_0(b, \mathcal{Z}, \mathcal{K}_{\mathrm{fin}}, L, e)$ without any orbit-level hypotheses.
- **Clause (d2):** In the orbit-level statements `L13611(c)–(d)`, `L13612(b)`, and `L13633(b)–(c)`, every Diophantine step is discharged by Clause (d1), leaving only the user-supplied finite onset moduli $i_{\mathrm{dep}}(d)$ (for `H1` depth) and $i_{\mathrm{ht}}(\varepsilon)$ (for height flatness in `L13612` and `L13633(c)`). Given explicit onset moduli, every threshold $B_0, M_0$ in `L13611(c)–(d)`, `L13612(b)`, and `L13633(b)–(c)` is 100% explicit. $\square$
