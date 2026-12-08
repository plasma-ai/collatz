---
name: theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/_proof
desc: |
  Complete proof of L13683: single-window summation-by-parts hop collapse
  from L13653, uniform all-late-anchor limsup <= 20.398796..., zero
  exponential anchor-height growth lim (log h_{c_r})/r = 0, all-windows
  depth-ratio rate, and exact conditional scaling barrier for full L527.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/_proof

[[theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/_index|..]]

***

This page proves [[theory/g1_tower/L13683_h1_single_window_collapse_and_zero_exp_growth/_index|L13683]] conditionally on `L13653`, using `L13677`, `L577`, `L593`, `L599`, `L1453`, `L13493`, `L13494`, and `L13622`. Throughout, $\alpha = \log_2 3$ and $\lambda_* := (1 - 3\alpha/5)^{-1} = 20.398796...$.

## 1. Proof of Clause (a) (Single-Window Min-Hop Collapse)

Follow `L13493` §§1–5 verbatim (elementary and self-contained). For a $k$-hop window $c_0 < \dots < c_k$ ($r := k + 1$), define the positive window vector $z = (z_0, \dots, z_k) \in \mathbb{Z}_{>0}^{k+1}$ by $z_0 = 3^D m_0$, $z_{i+1} = 2^{S_i} 3^{D_{>i}} A_i$, where $S_0 = 0$, $S_i = K_0 + \dots + K_{i-1}$, $S_k = N$, and the prefix sums obey
$$P_i := z_0 + \dots + z_i = 2^{S_i} 3^{D_{\ge i}} m_i \qquad (0 \le i \le k),$$
with $m_i$ odd, so $v_2(P_i) = S_i$ identically for every $0 \le i \le k$. Let $g = \gcd(z_0, \dots, z_k)$ (odd) and $x = z / g \in \mathbb{Z}^{k+1}$ primitive, with $H = \|x\|_\infty = \exp(h_{\mathrm{proj}}(x))$. Since $N \ge 1000(k + 1)\log_2(2 k + 2)$ and $N \ge \lambda h$, `L13493` `(H)` gives $\frac{999}{1000} N \le \log_2 H \le \alpha(1 + 1/\lambda) N < 2 N$.

Take $r = k + 1$, $R = k + 2$, forms $L_0 = e_0, \dots, L_k = e_k, L_{k+1} = (1, \dots, 1)$ ($h(L) = 0$), and frames $\{L_0, \dots, L_k\}$ at $\infty, 3$ and $\{L_{k+1}, L_1, \dots, L_k\}$ at $2$. Using $\log_2 m_0 \le h \le N / \lambda$, $\sum_{i=0}^{k-1} \log_2 A_i \le \alpha \sum G_i < \frac{3\alpha}{5} N$ (from $2 G_i < 3 d_{i+1}$), and $\log_2 H < 2 N$, `L13493` `(M)` yields
$$\Lambda(x) \;\le\; 2^{-N} m_0 A_0 \cdots A_{k-1} H^{-(k+1)}, \qquad N - \log_2 m_0 - \sum_{i=0}^{k-1} \log_2 A_i \;>\; \left(1 - \frac{1}{\lambda} - \frac{3\alpha}{5}\right) N = 2\eta N \;>\; \eta \log_2 H.$$
Thus $\Lambda(x) < H^{-(k + 1 + \eta)} \le H^{-(k + 1 + 1/(n_\lambda + 1))}$. Since $N > N_0(k, \lambda)$, we also have $h_{\mathrm{proj}}(x) = \ln H \ge \frac{999 \ln 2}{1000} N > B(k + 1, k + 2, 1, n_\lambda)(1 + \ln 6)$.

Applying `L13653` returns a primitive integer vector $y = (y_0, \dots, y_k) \in \mathbb{Z}^{k+1} \setminus \{0\}$ with $y \cdot x = 0$ (hence $y \cdot z = 0$) and $\|y\|_\infty \le \exp(4^{k+1}(k + 2)^2)$. Summation by parts gives
$$0 = y \cdot z = \sum_{i=0}^{k-1} (y_i - y_{i+1}) P_i + y_k P_k.$$
We cannot have $y_0 = y_1 = \dots = y_k$ (otherwise $y_0 \ne 0$ gives $y \cdot z = y_0 P_k = y_0 2^N m_k \ne 0$). Hence $i^* := \min\{0 \le i < k : y_i \ne y_{i+1}\}$ exists, and
$$(y_{i^*} - y_{i^* + 1}) P_{i^*} = -\sum_{i = i^* + 1}^{k-1} (y_i - y_{i+1}) P_i - y_k P_k.$$
Because every $K_j = G_j + d_{j+1} \ge 2 > 0$, every term on the RHS has $2$-adic valuation at least $S_{i^* + 1} = S_{i^*} + K_{i^*}$, whereas $v_2(P_{i^*}) = S_{i^*}$ and $y_{i^*} - y_{i^* + 1} \ne 0$. Hence $2^{K_{i^*}} \mid (y_{i^*} - y_{i^* + 1})$, so
$$2^{K_{i^*}} \;\le\; |y_{i^*} - y_{i^* + 1}| \;\le\; 2 \|y\|_\infty \;\le\; 2 \exp\bigl(4^{k+1}(k + 2)^2\bigr) \;\implies\; K_{i^*} \;\le\; 1 + \frac{4^{k+1}(k + 2)^2}{\ln 2}.$$

## 2. Proof of Clause (b) (Uniform All-Late-Anchor `limsup`)

On any divergent positive `H1` orbit, `L13494` `(P3)–(P4)` (together with `L577(E)` and `L1453`) force $d_r \to \infty$ and $2 G_r < 3 d_{r+1}$ along successive pd anchors $c_0 < c_1 < \dots$. Fix $k \ge 2$ and $\lambda > \lambda_*$. For all sufficiently large $r$, every $j \in \{0, \dots, k - 1\}$ satisfies $2 G_{r+j} < 3 d_{r+j+1}$ and $K_{r+j} \ge d_{r+j+1} > \max\bigl(1 + \frac{4^{k+1}(k+2)^2}{\ln 2}, \frac{N_0(k, \lambda)}{k}\bigr)$. Thus Clause (a) forbids $\sum_{j=0}^{k-1} K_{r+j} \ge \lambda h_{c_r}$ for every such $r$. Letting $\lambda \downarrow \lambda_*$ yields Clause (b).

## 3. Proof of Clause (c) (Zero Exponential Height Growth and All-Windows Depth Rate)

- **Clause (c1):** For any fixed $k \ge 2$, $\lambda > \lambda_*$, and all sufficiently large $r$, $c_{r+k} - c_r = N + d_r - d_{r+k} < (\lambda + 1) h_{c_r}$. By `L13493` `(T4)` ($\log_2 y_s \le \log_2 y_t + (\alpha - 1)(s - t)$),
  $$h_{c_{r+k}} \;\le\; h_{c_r} + (\alpha - 1)(c_{r+k} - c_r) \;<\; \bigl(\alpha + (\alpha - 1)\lambda\bigr) h_{c_r}.$$
  Letting $\lambda \downarrow \lambda_*$ gives $\limsup_{r \to \infty} h_{c_{r+k}} / h_{c_r} \le \alpha + (\alpha - 1)\lambda_* = 13.517493... < 14$. Taking $\log$ and telescoping along residue classes modulo $k$ yields $\limsup_{r \to \infty} (\log h_{c_r})/r \le (\ln 14)/k$ for every $k \ge 2$, hence $\lim_{r \to \infty} (\log h_{c_r})/r = 0$.
- **Clause (c2):** Take $\lambda = 21$, where $\eta(21) = \frac{1}{2}(1 - 3\alpha/5 - 1/21) = 0.0007017... > 1/1500$, so $n = 1500 \ge \lceil 1/\eta(21) \rceil = 1426$ is strictly valid. For $k = k_r = \lfloor \frac{\ln\ln h_{c_r}}{10 \ln\ln\ln h_{c_r}} \rfloor$, we have $\log_2\log_2 B(k + 1, k + 2, 1, 1500) = (3 k + 73)\log_2(32 k + 64) + O(1) \sim \frac{3}{10\ln 2}\ln\ln h_{c_r} = 0.4328...\ln\ln h_{c_r} < \frac{1}{2}\ln\ln h_{c_r}$, so $N_0(k_r, 21) \ll 21 h_{c_r}$ while $1 + 4^{k_r + 1}(k_r + 2)^2 / \ln 2 \ll \ln h_{c_r} \ll 21 h_{c_r} / k_r$. Assuming $\min_{1 \le j \le k_r} d_{r+j} \ge 21 h_{c_r} / k_r$ forces $N = \sum_{j=0}^{k_r - 1} K_{r+j} \ge 21 h_{c_r} > N_0(k_r, 21)$ and $\min_{0 \le j < k_r} K_{r+j} > 1 + 4^{k_r + 1}(k_r + 2)^2 / \ln 2$, contradicting Clause (a).

## 4. Proof of Clause (d) (Exact Conditional Scaling Barrier for Full `L527`)

On the log-depth family ($d_j = \lfloor \log_2(j + 1) \rfloor + 6$, plateau length $M_d = 2^{d - 6}$), $h_{c_r} = \Theta(r)$ satisfies $\lim (\log h_{c_r})/r = 0$ and $d_r \approx \log_2 r \ll h_{c_r} / \ln\ln h_{c_r}$ with exponential slack, while generic odd banks $m_r \approx 2^{\Theta(r)}$ can have $\ln\operatorname{rad}(m_r) = \Theta(r) \gg d_r$. Every direct $k$-hop $S$-unit elimination on `L527` has rank $r = \Omega(k)$ and threshold $B(r, R, 1, n) \ge 2^{(16(2 r + 1))^{3 r + 70}}$, capping usable hop rank at $k \lesssim \frac{\ln\ln N}{\ln\ln\ln N}$ (already at $k = 10, r = 11$, $\log_2\log_2 B(11, 12, 1, 99) > 952$), far short of $M_d = 2^{d - 6}$. Neither `L13622(c)` nor `L593`/`L599` nor any of the remaining 40 statements compresses unbounded-rank Collatz carry equations. $\square$
