---
name: theory/g2_divergence/L13679_effective_h1_multiblock_band_residence/_proof
desc: |
  Complete proof of L13679: effective L13587 closed-form B_0, effective
  L13588 with explicit B_sub and orbit-modulus-effective L13613, effective
  L13591 width-8 shifted agreement, and effective L13611, L13612, and L13633.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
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
- **Clauses (b2)–(b3):** For `L13588(b)` at fixed $M \ge 2$ and tolerance $\delta > 0$, put $\varepsilon = \varepsilon(M, \delta) := \min(1/(100 M),\, \delta / 60) < (1 - 2/5)/32$. In `L13588` §3 ($L = \lfloor 10 B / 7 \rfloor$, $K = M$, $\beta = 2/5$, $q = (1/\alpha - 2/5)/(3/5) < 1/2$), the height-envelope discrepancy satisfies $|f(t) - f_{\mathrm{ideal}}(t)| \le \alpha r_B + \alpha(L / r_B + M)$ across the at most $L / r_B + M$ sub-blocks, and the internal rise satisfies $R_w(J) \le \alpha r_B$. Requiring
  $$B \;\ge\; B_*(M, \delta, B_{\mathrm{sub}}, B_{\mathrm{low}}) := \max\!\left(B_{\min}\bigl(M, 2/5, \varepsilon, B_{\mathrm{sub}}(\varepsilon)\bigr),\; B_{\mathrm{sub}}\!\left(\frac{\varepsilon}{16 M}\right),\; B_{\mathrm{low}}\!\left(\left\lceil \frac{16}{\varepsilon} \right\rceil\right),\; \left\lceil \frac{60 M}{\varepsilon} \right\rceil,\; \left\lceil \frac{8 + 4 M}{\delta} \right\rceil\right)$$
  enforces $r_B \le \frac{\varepsilon}{16 M} B$ (controlling both $R_w(J) \le \frac{\alpha}{16 M} \varepsilon B < \frac{\varepsilon B}{2 M}$ and the at most $M$ incomplete end sub-blocks) and $r_B \ge \lceil 16 / \varepsilon \rceil$ (controlling $\alpha L / r_B \le \frac{10\alpha}{112}\varepsilon B < 0.15\varepsilon B$), so every linear margin of `L13588` §3 holds explicitly. Since $0 \le \lfloor q r \rfloor / r \le q < 1/2$ and $H_2$ is increasing on $[0, 1/2]$, each complete sub-block contributes $\binom{r}{\lfloor q r \rfloor} \le 2^{H_2(q) r}$ with zero positive rounding loss, giving $W_{\max} \le 2^{(10/7) s^* B + M r_B}$ and
  $$8 |\mathcal{F}_B| \sqrt{W_{\max}} \;\le\; 2^{3 + \lceil 16\varepsilon L \rceil + 2 M + \frac{5}{7} s^* B + \frac{M}{2} r_B} \;\le\; 2^{\left(\frac{5}{7} s^* + \delta\right) B},$$
  since $\frac{160}{7}\varepsilon + \frac{\varepsilon}{32} < 23\varepsilon < \frac{1}{2}\delta$ and $4 + 2 M \le \frac{1}{2}\delta B$, with $\frac{5}{7} s^* = 0.4120361985... < 1/2$.
  For `L13588(c)` at tolerance $\delta > 0$, given explicit onset bounds $B_{\mathrm{sub}}(\varepsilon)$ (for $r_B \le \varepsilon B$), $B_{\mathrm{fam}}(\delta)$ (for $\log_2 |\mathcal{F}_B| \le (\delta/3) B$), and $B_{\mathrm{word}}(\delta)$ (for $\log_2 W_{\max} \le h L + (\delta/2) B$), setting $B_*(K, \beta, \delta, B_{\mathrm{sub}}, B_{\mathrm{fam}}, B_{\mathrm{word}}) := \max(B_{\min}(K, \beta, \varepsilon, B_{\mathrm{sub}}(\varepsilon)),\, B_{\mathrm{fam}}(\delta),\, B_{\mathrm{word}}(\delta),\, \lceil 18/\delta \rceil)$ gives
  $$8 |\mathcal{F}_B| \sqrt{W_{\max}} \;\le\; 2^{3 + \frac{\delta}{3} B + \frac{1}{2}\left(h L + \frac{\delta}{2} B\right)} \;\le\; 2^{\left(\frac{h}{1 + \beta} + \delta\right) B}$$
  for every $B \ge B_*$ (since $3 \le (\delta/6) B$ and $\frac{1}{6} + \frac{1}{3} + \frac{1}{4} = \frac{3}{4} < 1$).
  Substituting effective `L13588` into `L13613` (whose remaining steps are elementary) yields an explicit threshold $i_{\mathrm{eff}}(K, \beta, c_0, \delta, i_{\mathrm{ht}}, i_{\mathrm{run}}, i_{\mathrm{dep}})$ once finite onset moduli for the orbit hypotheses are supplied (vacuous under `L13612`'s $\forall\varepsilon > 0$ height-flatness hypothesis).

## 3. Proof of Clause (c) (Effective `L13591`)

Fix $\eta \in (0, 1]$ and put $\varepsilon = \eta / 4$, $\varepsilon_0 = \varepsilon / 100$, $\delta = \varepsilon / 5 = \eta / 20$, and $\Lambda_\eta := \Lambda(3, 5, \eta / 20)$. In `L13591` §1, every generic difference vector $X = (P^2 dU, P D_- dw, D_- D_+ dV) \in \mathbb{Z}^3 \setminus \{0\}$ ($P = 3^n$) satisfies
$$\prod_{v \in \{\infty, 2, 3\}} \prod_{i=1}^3 |L_{i, v}(X)|_v \;\le\; 4 P^{-\varepsilon + 3\varepsilon_0} \;\le\; (2 P^{3 + \varepsilon_0})^{-\delta} \;\le\; \|X\|_\infty^{-\delta}$$
for all $n \ge \lceil \log_3(8) / (0.36\varepsilon) \rceil$, using the $R = 5$ integer forms $e_0, e_1, e_2, (-1, 1, 0), (0, -1, 1)$ ($h(L) = 0$). By `L13677(a)`, $X$ lies in a plane $\ell_0 X_0 + \ell_1 X_1 + \ell_2 X_2 = 0$ with primitive integer vector $\|\ell\|_\infty \le \Lambda_\eta$.

- Any plane with $\ell_0 + \ell_1 + \ell_2 \ne 0$ satisfies $1 \le |\ell_0 + \ell_1 + \ell_2| \le 4 \Lambda_\eta P^{-0.97\varepsilon}$, impossible for $n \ge \lceil \log_3(4 \Lambda_\eta + 1) / (0.97\varepsilon) \rceil$.
- Every surviving plane has $\ell_1 = -\ell_0 - \ell_2$, so at most $(2 \Lambda_\eta + 1)^2$ such planes exist, each contributing at most $9(1 + 4 \Lambda_\eta) P^{5\varepsilon_0}$ triples per interval. Adding the small-$|dw|$ ($18 P^{\varepsilon + 3\varepsilon_0}$) and $dC \cdot dF = 0$ ($27 P^{4\varepsilon_0}$) cases and multiplying by $1 + P^{1 + \varepsilon} / M \le 2 P^\varepsilon (1 + P / M)$ yields at most $C(\eta) P^{2\varepsilon + 5\varepsilon_0} (1 + P / M) = C(\eta) P^{0.5125\eta} (1 + P / M) \le P^\eta (1 + P / M)$ for all $n \ge n_0(\eta)$, where $C(\eta) = 45(2 \Lambda_\eta + 1)^2(1 + 4 \Lambda_\eta) + 90$.

Substituting $n_0(\eta / 6)$ into `L13591` §§2–3 makes `L13591(b)–(c)` ($\gamma_{\mathrm{shift}}(0) = 0.47670248...$, $\gamma_{\mathrm{shift}}(9/1000) = 0.49944576... < 1/2$) 100% effective with explicit $X_0(c, \kappa)$.

## 4. Proof of Clause (d) (Effective `L13611`, `L13612`, and `L13633`)

- **Clause (d1):** In `L13611(b)` and `L13633(a)`, the sole non-effective ingredient is the call to `L13533(a)`; all finite-block moment certificates in `L13611`, `L13612`, and `L13630`/`L13633`'s 420-pair Base-2 spectral menu are already completely explicit. Substituting `L13678(a1)`'s explicit threshold $X_1(d, C, c)$ yields an explicit finite-interval threshold $h_0(b, \mathcal{Z}, \mathcal{K}_{\mathrm{fin}}, L, e)$ without any orbit-level hypotheses.
- **Clause (d2):** Every Diophantine step in `L13611(c)–(d)`, `L13612(b)`, and `L13633(b)–(c)` is discharged by Clause (d1)'s explicit finite-interval threshold $h_0$.
  - For any supplied sequence of rows $(B_i, N_i)$ equipped with explicit finite onset moduli for $B_i \to \infty$, $B_i = o(N_i)$, the `H1`-depth condition ($i \ge i_{\mathrm{dep}}(d, \eta)$), and (where used in `L13612(b)` and `L13633(c)`) the height hypothesis ($i \ge i_{\mathrm{ht}}(\varepsilon)$), taking $i$ past the maximum of these onset moduli and the index where $B_i \ge h_0$ makes the row-level bound $(\log_2 N_i)/B_i \le \sigma^* + \varepsilon$ 100% explicit on the supplied rows.
  - For the orbit-wide residence and window-maximum conclusions of `L13611(d)` ($\sigma^* = 5719/10000$) and `L13633(b)` ($\sigma^* = 5711/10000$), controlling only a sparse subsequence of rows does not bound maximizing windows at intermediate heights. Supplying instead an orbit-wide finite upper bound $C_{\mathrm{pd}}(d) := \#\{t \ge 0 : t \text{ is pd with depth} < d\} < \infty$ (finite under `H1`) controls every maximizing residence window $[s, s + N)$ in $[1, X]$ simultaneously: if $N := R_n(X) > X^{\sigma^* + \varepsilon}$ with $B := \lceil \log_2(X + 1) \rceil$, then `L13495` Lemma 3(iii) gives at least $\frac{2}{5} N - \frac{3}{5}\log_2((3 X + 3)/2) - C_{\mathrm{pd}}(d)$ present-dominated times of depth $\ge d$ in the window, while $B/N \le B / 2^{(\sigma^* + \varepsilon)(B - 1)}$. Hence choosing $X_0(\varepsilon)$ explicitly large enough that $B \ge h_0$ and both $\frac{3}{5}\log_2((3 X + 3)/2) + C_{\mathrm{pd}}(d)$ and $B$ fall below the margin required by Clause (d1) contradicts $R_n(X) > X^{\sigma^* + \varepsilon}$ for every $X \ge X_0(\varepsilon)$. Finally, for any window $[s, s + M]$ with $M \ge M_0(\varepsilon) := R_n(X_0(\varepsilon))$ (explicit once an upper bound on the finite orbit residence $R_n(X_0(\varepsilon))$ is supplied), setting $X := \max_{s \le t \le s + M} x_t$ gives $R_n(X) \ge M + 1 > R_n(X_0(\varepsilon))$, forcing $X > X_0(\varepsilon)$ and hence $M + 1 \le R_n(X) \le X^{\sigma^* + \varepsilon}$, i.e., $X \ge (M + 1)^{1/(\sigma^* + \varepsilon)}$. $\square$
