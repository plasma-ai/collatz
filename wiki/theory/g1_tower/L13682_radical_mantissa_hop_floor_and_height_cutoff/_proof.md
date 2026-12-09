---
name: theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_proof
desc: |
  Complete proof of L13682: L580(a) radical-mantissa floor from L13653 and
  L13649, effective L580(b) W-hop radical floor via L13677(c1) discharging
  HEIGHT-CUTOFF, and explicit d_0 <= 2^567 for change-of-depth Displays (4)-(5).
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_proof

[[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_index|..]]

***

This page proves [[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_index|L13682]] conditionally on `L13653` and `L13649`, consuming [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] Clause (c1) and `L580`, `L611`, `L612`, `L613`.

## 1. Proof of Clause (a) (Explicit `L580(a)` Radical-Mantissa Hop Floor)

### Clause (a1) (via `L13653` at $r = 3, n = 0$ with descent to $r = 2, n = 1$)

Put $x = (x_0, x_1, x_2) := (m \cdot 3^d,\; 2^g,\; -m' \cdot 2^{g + d'}) \in \mathbb{Z}^3 \setminus \{0\}$, so $x_0 + x_1 + x_2 = 1$. Since $x_0$ is odd and $x_1 = 2^g$ is a power of $2$, $\gcd(x_0, x_1) = 1$, so $x$ is primitive ($\|x\|_p = 1$ for every prime $p$) and $h_{\mathrm{proj}}(x) = \ln H$ with $H := \max(m 3^d, m' 2^{g + d'})$ (as $2^g < m' 2^{g + d'}$).

Take $r = 3$, $R = 4$, forms $L_0 = e_0, L_1 = e_1, L_2 = e_2, L_3 = (1, 1, 1)$ ($h(L) = 0$, $L_3(x) = 1$), and $T := \{2, 3\} \cup \{p \text{ prime} : p \mid m m'\}$, so $\sum_{p \in T} \ln p = \ln\operatorname{rad}(6 m m')$. Since $d, g, d' \ge 1$, the prime support of $|x_0 x_1 x_2|$ is identically $T$. Dropping a max coordinate at $\infty$ and a $p$-unit coordinate at each $p \in T$ in favor of $L_3$ gives frames of determinant $\pm 1$ and, by the product formula,
$$\Lambda(x) = \frac{|x_0 x_1 x_2|}{H^4} \prod_{p \in T} |x_0 x_1 x_2|_p = H^{-4} = \exp\bigl(-(3 + 1) h_{\mathrm{proj}}(x)\bigr),$$
meeting `L13653` Condition (1) at $n = 0$. Moreover, $B(3, 4, 1, 0) = 2^{(16 \cdot 8)^{79} \cdot 2^7 \cdot 1^6 \cdot 2^7} = 2^{2^{567}}$.

Suppose for contradiction that $\ln H > 2^{2^{567}}(1 + \ln\operatorname{rad}(6 m m'))$. Then `L13653` returns a primitive $y = (y_0, y_1, y_2) \in \mathbb{Z}^3 \setminus \{0\}$ with $y \cdot x = 0$ and $\|y\|_\infty \le \exp(4^3 \cdot 4^2) = e^{1024}$. Not all $y_i$ are equal (else $y_0 \cdot 1 = 0$, impossible). Fix $j$ with $y_j \ne 0$ and $\{i_1, i_2\} = \{0, 1, 2\} \setminus \{j\}$; eliminating $x_j$ gives
$$a_1 x_{i_1} + a_2 x_{i_2} = y_j \ne 0, \qquad a_1 := y_j - y_{i_1},\; a_2 := y_j - y_{i_2},\; |a_1|, |a_2| \le 2 e^{1024}.$$

- **Case 1 (one of $a_1, a_2$ vanishes, say $a_2 = 0$):** Then $|x_{i_1}| \le |y_j| \le e^{1024} < H$, so $\max(|x_{i_2}|, |x_j|) = H$. Put $c := 1 - x_{i_1} = x_{i_2} + x_j$. Because $x_0 \ge 3, x_1 \ge 2, x_2 \le -4$, we always have $c \ne 0$ and $1 \le |c| \le e^{1024} + 1$. Write $(x_{i_2}, x_j) = g_z z'$ with $z' \in \mathbb{Z}^2$ primitive and $g_z \mid c$ ($1 \le g_z \le |c|$, a $T$-unit), so $H(z') \ge H / (e^{1024} + 1)$. Applying `L13653` at $r = 2, R = 3, n = 1$ with $L'_0 = e_0, L'_1 = e_1, L'_2 = (1, 1)$ ($h(L') = 0$) gives $\Lambda(z') \le (e^{1024} + 1) H(z')^{-3} \le H(z')^{-5/2}$ and $\ln H(z') > B(2, 3, 1, 1)(1 + \ln\operatorname{rad}(6 m m'))$ (since $\log_2\log_2 B(2, 3, 1, 1) = 524.5518... \ll 567$), forcing $h_{\mathrm{proj}}(z') \le 4^2 \cdot 3^2 = 144$, contradiction.
- **Case 2 ($a_1 \ne 0$ and $a_2 \ne 0$):** Here $\max(|x_{i_1}|, |x_{i_2}|) \ge (H - 1)/2$. Write $(x_{i_1}, x_{i_2}) = g_z z'$ with $z' \in \mathbb{Z}^2$ primitive and $g_z \mid y_j$ ($1 \le g_z \le e^{1024}$), so $H(z') \ge (H - 1)/(2 e^{1024})$. Applying `L13653` at $r = 2, R = 3, n = 1$ with $L'_0 = e_0, L'_1 = e_1, L'_2 = (a_1, a_2)$ ($1 + h(L') \le 1026$) gives $\Lambda(z') \le e^{1024} H(z')^{-3} \le H(z')^{-5/2}$ and $\ln H(z') > B(2, 3, 1, 1)(1026 + \ln\operatorname{rad}(6 m m'))$ (since $1026 B(2, 3, 1, 1) + 2050 < 2^{2^{567}}$), forcing $h_{\mathrm{proj}}(z') \le 144 \cdot 1026 = 147744$, contradiction.

### Clause (a2) (via `L13649` `AllDegrees.Siegel`)

Set $X := \frac{m 3^d}{m' 2^{g + d'}}$, $1 - X = \frac{2^g - 1}{m' 2^{g + d'}}$, and $Y := (X(X - 1))^{-1}$. Then $(X, Y)$ is an $S$-integral point on $G(X, Y) = X(X - 1)Y - 1 = 0$ ($\delta = 3, g = 0, n = 3, H = 0$) for $S = \{p : p \mid 6 m m' (2^g - 1)\}$, so `L13649` gives $h(X) \le 3^{2^{420}}(1 + \ln\operatorname{rad}(6 m m' (2^g - 1)))$. Since $g_0 := \gcd(m 3^d, m' 2^{g + d'}) = \gcd(m 3^d, m')$ divides $2^g - 1 < 2^g$, we have $\ln g_0 < g \ln 2$ and $\ln\max(m 3^d, m' 2^{g + d'}) = h(X) + \ln g_0 \le (3^{2^{420}} + 1)(1 + g \ln 2 + \ln\operatorname{rad}(6 m m'))$. On a single-run peak $3^d m = 2^g w + 1$, $\gcd(2^g w, 3^d m) = 1$ gives $\ln(3^d m) \le 3^{2^{420}}(1 + \ln\operatorname{rad}(6 m w))$ with zero gcd loss.

## 2. Proof of Clause (b) (Effective `L580(b)` $W$-Hop Floor and `HEIGHT-CUTOFF`)

By `L580(b)`, every $W$-hop anchor bridge satisfies the $(2 W + 2)$-term equation
$$m_0 3^{D_0} + \sum_{i=0}^{W-1} 2^{A_i + g_i} 3^{D_{i+1}} - \sum_{i=0}^{W-1} 2^{A_i} 3^{D_{i+1}} - m_W 2^{A_W} = 0,$$
with coefficients $a_i = \pm 1$ ($A = 1$), prime support $T = \{p : p \mid 6 m_0 m_W\}$ (endpoint-only), and no proper nonempty vanishing subsum (by the strict $2$-adic valuation ladder of `L580(b)`). The $(2 W + 2)$-tuple is already primitive: when $W = 1$, the term $i = 0$ of the second sum is $-2^{A_0} 3^{D_1} = -1$ (since $A_0 = D_1 = 0$); when $W \ge 2$, the terms $i = 0$ ($-3^{D_1}$, power of $3$) and $i = W - 1$ ($-2^{A_{W-1}}$, power of $2$, since $D_W = 0$) are coprime, so the gcd of all $2 W + 2$ terms is identically $1$. Applying `L13677(c1)` at $r = 2 W + 1, A = 1$ yields
$$\max(D_0 \ln 3, A_W \ln 2) \;\le\; \mathcal{E}_{\mathrm{wt}}(2 W + 1, 1)\bigl(1 + \ln\operatorname{rad}(6 m_0 m_W)\bigr).$$
For $m_0, m_W \le M$, $d_0 \le D_0$ immediately gives $h(x_{c_0}) = d_0 + \log_2 m_0 \le h_{\max}(M, W)$, discharging `ESS-EFFECTIVE` Bridge 1 (`HEIGHT-CUTOFF`) on `L580`/`L612`.

## 3. Proof of Clause (c) (Explicit $d_0 \le 2^{567}$ for Change-of-Depth Displays (4)–(5))

For any $A > 0$, $x / \log_2 x$ is strictly increasing on $x \ge 16$, and at $x = 4 A \log_2(8 A + 4) \ge 16$ we have $\log_2 x = \log_2(4 A) + \log_2\log_2(8 A + 4) < 4 \log_2(8 A + 4)$, so $M \ge \max(16, 4 A \log_2(8 A + 4))$ implies $M / \log_2 M > A$. Thus every $M \ge M_0(c, c', \eta)$ satisfies $M^{2 c'} < 2^{(\eta/2) M}$, $M^{c'} < 2^{M/2}$, and $M^{c'} < 3^{(c/2) M} < 2^{c M}$.

Suppose $|w| \le 2^{v - \eta M}$. Since $2^{c M} > M^{c'} \ge |a|$, $w \ne 0$. Put $x = (g 3^m w, a) \in \mathbb{Z}^2 \setminus \{0\}$, $h_0 = \gcd(g 3^m w, a) \mid a$ ($1 \le h_0 \le M^{c'}$), and primitive $x' = x / h_0$. Applying `L13653` at $r = 2, R = 3$, $L_0 = e_0, L_1 = e_1, L_2 = (1, -1)$ ($h(L) = 0$), frames $\{L_0, L_1\}$ at $\infty, 3$ and $\{L_2, L_1\}$ at $2$, gives
$$\Lambda(x') \;\le\; \frac{g |a| |w| 2^{-v}}{\|x'\|_\infty^2} \;\le\; \frac{M^{2 c'} 2^{-\eta M}}{\|x'\|_\infty^2}.$$
Because $\|x'\|_\infty \le M^{c'} 6^{c' M} < 2^{(c' \log_2 6 + 1/2) M}$ and $n_* = \lceil (2 c' \log_2 6 + 1) / \eta \rceil$, we have $\frac{1}{n_* + 1}\log_2 \|x'\|_\infty < \frac{\eta}{2} M$ while $M^{2 c'} < 2^{(\eta/2) M}$, so $\Lambda(x') \le \|x'\|_\infty^{-(2 + 1/(n_* + 1))}$. Meanwhile $\|x'\|_\infty \ge 3^{c M} / M^{c'} > 3^{(c/2) M}$, so $h_{\mathrm{proj}}(x') > \frac{c \ln 3}{2} M > B(2, 3, 1, n_*)(1 + \ln 6)$. `L13653` at $r = 2$ then forces $h_{\mathrm{proj}}(x') \le 144$, contradiction.

For Clause (c2), fix any integer depth $d \ge 6$ and letter pair $(c_d, c_e) \in \{0, 1\}^2$, and set $e := d + 1$, $M := 2^{d - 6}$, $L := \lceil 2 M / d \rceil$, $H := M 2^{6 M}$, $a_f := \lfloor \alpha f \rfloor - 2$, $q_f := a_f + c_f$, $D_f := 3^f$, $C_f := 3^f - 2^f$, $F_f := D_f - 2^{q_f}$ ($f \in \{d, e\}$), $b := F_d F_e$, $K := F_e C_d - F_d C_e$, $T := 3^{d L}$, and $S := 2^{q_e L}$ (cf. [[research/spine_potential/g1_tower_kill_l527/log_depth_case/change_of_depth|change_of_depth]] Statement (iii)). We prove Displays (4)–(5) in four steps:

1. **Exact $2$-adic valuation $v_2(K) = d$, nonvanishing $K \ne 0$, and size bounds:** Since $a_f = \lfloor \alpha f \rfloor - 2$ and $\alpha f \notin \mathbb{Z}$ for every $f \ge 1$, we have $q_f \le \lfloor \alpha f \rfloor - 1 < \alpha f - 1$, so $2^{q_f} < \frac{1}{2} 3^f$, giving $F_f > \frac{1}{2} 3^f > \frac{1}{2} C_f > 0$ (hence $0 < C_f < 2 F_f$ and $\gcd(F_f, 6) = 1$). Expanding $K = F_e C_d - F_d C_e$ with $e = d + 1$ gives
   $$K = -3^d 2^d + 2^{q_d} 3^e - 2^{q_e} 3^d + 2^{d + q_e} - 2^{e + q_d}.$$
   For every $d \ge 6$, $(\alpha - 1) d > 3$, so $q_d \ge a_d \ge d + 1$ and $q_e \ge a_e \ge d + 2$. Thus the first term has $v_2(-3^d 2^d) = d$ while all four remaining terms have $2$-adic valuation $\ge d + 1$, forcing $v_2(K) = d$ identically. In particular, $K \ne 0$ and $K / 2^d$ is an odd integer. Moreover, $0 < C_f < 2 F_f$ yields $|K| < 2 F_d F_e = 2 b < 2 \cdot 3^{2 d + 1} = 6 \cdot 9^d < 2^{4 d + 1}$ (as $3 < (16/9)^d$ for $d \ge 2$), and $2^{4 d + 1} \le 2^{5(d - 6)} = M^5$ for all $d \ge 31$.
2. **Display (4) via Clause (c1) at $(c, c', \eta) = (2, 5, 1/3)$:** Specializing Clause (c1) gives $n_* = \lceil 3(10 \log_2 6 + 1) \rceil = 81$, with $(5 \log_2 6 + 1/2)/82 = 0.163717... \le 1/6$. For $d \ge 31$, $L = \lceil 2 M / d \rceil$ obeys $m = d L \in [2 M, 4 M]$, $v = q_e L \in [2 M, 4 M]$, and $0 < |K| \le M^5$. Taking $g = 1$ and $a = K$ in Clause (c1), for every $M \ge M_0(2, 5, 1/3)$ the least non-negative residue $w_4 \in [0, S)$ of $K T^{-1} \pmod S$ obeys $w_4 > 2^{q_e L - M/3}$. Since $q_e \ge \lfloor \alpha(d + 1) \rfloor - 2 > \alpha d - (3 - \alpha)$ and $L \ge 2 M / d$,
   $$\log_2(T w_4) \;>\; (\alpha d + q_e) L - \frac{M}{3} \;>\; \left(4 \alpha - \frac{1}{3} - \frac{2(3 - \alpha)}{d}\right) M.$$
   Meanwhile $H + 2 < 2 M 2^{6 M}$ and $b < 3^{2 d + 1}$ give $\log_2(b(H + 2)) < 6 M + (d - 5) + (2 d + 1)\alpha < 6 M + 5 d$. Subtracting $6 M$, Display (4) ($w_4 > b(H + 2)/T$) holds whenever $s(d) M \ge 5 d$, where $s(d) := (4\alpha - 6 - 1/3) - 2(3 - \alpha)/d$. In 256-bit ball arithmetic, $s(434) = -4.240... \times 10^{-6} < 0 < 1.07500... \times 10^{-5} = s(435)$, and $s(d)$ is strictly increasing for $d \ge 435$. At $d = 435$, $s(435) M > 10^{-5} \cdot 2^{429} \gg 2175 = 5 \cdot 435$, and $M = 2^{d - 6}$ doubles while $5 d$ grows linearly, so $s(d) M > 5 d$ and Display (4) holds for all $d \ge \max(435, 6 + \lceil \log_2 M_0(2, 5, 1/3) \rceil)$.
3. **Deduction of Display (5) from Display (4):** Let $w_5 \in [0, S / 2^d)$ be the least non-negative residue of $(K / 2^d)(F_e T)^{-1} \pmod{S / 2^d}$. Multiplying $F_e T w_5 \equiv K / 2^d \pmod{S / 2^d}$ by $2^d$ shows that $w'_4 := 2^d F_e w_5 \ge 0$ satisfies $T w'_4 \equiv K \pmod S$. By minimality of $w_4$ among non-negative residues modulo $S$, we have $w'_4 \ge w_4$. Combining Display (4) with $b = F_d F_e$ and $C_d < 2 F_d$ (Step 1) gives
   $$2^d F_e w_5 = w'_4 \ge w_4 > \frac{F_d F_e (H + 2)}{T} \;>\; \frac{F_e(F_d H + C_d)}{T},$$
   and dividing by $2^d F_e > 0$ yields Display (5): $w_5 > (F_d H + C_d)/(2^d T)$.
4. **Explicit bound $d_0 \le 2^{567}$:** At $(c, c', \eta) = (2, 5, 1/3)$, $A_0 = \max(60, 10, 5/\alpha) = 60$, so $4 A_0 \log_2(8 A_0 + 4) < 2200 \ll B(2, 3, 1, 81)$. Because $\frac{2}{2 \ln 3}(1 + \ln 6) = \frac{1 + \ln 6}{\ln 3} = 2.541... < 4$, we have $\log_2 M_0(2, 5, 1/3) < E(2, 3, 1, 81) + 2$. Direct evaluation gives $\log_2 E(2, 3, 1, 81) = 566.602462... < 567$, i.e., $E(2, 3, 1, 81) = 0.75915... \cdot 2^{567}$, whence
   $$d_0 := \max\bigl(435,\; 6 + \lceil \log_2 M_0(2, 5, 1/3) \rceil\bigr) \;\le\; E(2, 3, 1, 81) + 9 \;<\; 0.76 \cdot 2^{567} \;<\; 2^{567}. \quad \square$$
