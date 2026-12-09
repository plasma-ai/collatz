---
name: theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_proof
desc: |
  Complete proof of L13678: effective L13533(a),(c)-(e), explicit b_2, b_3,
  C*, Lambda', and h_0, flagship effective L13632(a)-(f) and L13583,
  effective L13503/L13504(a)/L13635(a)-(b), and effective upgraded
  9219/10000 L13626(a)-(b) and L13628(2a)-(2c).
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_proof

[[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_index|..]]

***

This page proves [[theory/spine_potential/L13678_effective_l13533_l13632_occupation_cascade/_index|L13678]] conditionally on [[theory/spine_potential/alpoge_2026_diophantine_statements/L13653_effective_subspace/_index|L13653]] via [[theory/spine_potential/L13677_effective_subspace_evertse_engine/_index|L13677]] Clause (a), using the published effective steps of `L118`, `L328`, `L980`, `L12950`, `L13496`, `L13503`, `L13504`, `L13528`, `L13531`, `L13533`, `L13583`, `L13595`, `L13609`, `L13617`, `L13626`, `L13628`, `L13630`, `L13631`, `L13632`, and `L13635`.

## 1. Proof of Clause (a) (Effective `L13533(a)`, Explicit $b_2, b_3, C^*, \Lambda'$, and Effective `L13533(c)–(e)`)

### 1.1 Effective `L13533(a)` (Clause (a1))

For integer $d \ge 1$ and reals $C, c > 0$, put $n := \lceil 2 C / c \rceil$, $B_0(d, C, c) := B(d + 1, d + 2, 1, n)(1 + \ln 6)$, $\beta^*(d, C, c) := \exp(B_0(d, C, c))$, and $X_1(d, C, c) := \exp((1 + B_0(d, C, c))/c)$. Because $B(r, r + 1, 1, n)$ is strictly increasing in $r \ge 2$, we have $X_1(d, C, c) > X_1(d - 1, C, c)$.

Induct on $d \ge 1$ (vacuous base $d = 0$). Fix $X \ge X_1(d, C, c)$. Following `L13533` §1, set $P = 2^{q - s_1}$, $D = 3^{e_d}$, $R_j = 2^{s_j - s_1}$, $K_j = 3^{e_d - e_j}$, and let $u \in \mathbb{Z}$ satisfy $u \equiv \sum_{j=1}^d R_j D'_j w_j \pmod{P}$ with $|u| \le P/2$, so $|u| \le 2 P / M$ and $D u = P v + \sum_{j=1}^d K_j R_j w_j$ for some $v \in \mathbb{Z}$. Form
$$\mathbf{x} := (D u,\; P v,\; K_1 R_1 w_1,\; \dots,\; K_{d-1} R_{d-1} w_{d-1}) \in \mathbb{Z}^{d+1}.$$
If $\mathbf{x} = \mathbf{0}$, then $w_1 = \dots = w_{d-1} = 0$ and $R_d w_d = 0$, giving $w_d = 0$. Otherwise $\mathbf{x} \ne \mathbf{0}$; take $r = d + 1 \ge 2$, $R = d + 2$, $S_0 = \{2, 3\}$, forms $L_i = e_i$ ($0 \le i \le d$) and $L_{d+1} = (1, -1, \dots, -1)$ ($h(L) = 0$, $L_{d+1} \cdot \mathbf{x} = R_d w_d$), and frames $f_I(\infty) = \{L_0, L_2, \dots, L_{d+1}\}$, $f_F(2) = \{L_1, L_2, \dots, L_{d+1}\}$, $f_F(3) = \{L_0, \dots, L_d\}$ (all $|\det| = 1$). By `L13533` §1,
$$\prod_{v \in \{\infty, 2, 3\}} \prod_{i=0}^d |L_{f(v, i)} \cdot \mathbf{x}|_v \;\le\; \frac{|u|}{P} \prod_{j=1}^d |w_j| \;\le\; \frac{2}{M} \prod_{j=1}^d Y_j \;\le\; 2 X^{-c},$$
while $\|\mathbf{x}\|_\infty \le (d + 1) D P \le (d + 1) X^C$. If $c > C$, then $X \ge X_1 > 1$ gives $1 \le Y_1 \le X^{-c} 2^{s_2 - s_1} \le X^{-c} 2^q \le X^{C - c} < 1$, so the hypothesis is vacuous; assume $c \le C$, whence $(d + 1)^{c/(2C)} \le d + 1$. Since $X \ge X_1(d, C, c)$, we have $X^{c/2} \ge \exp((1 + B_0)/2) > 2(d + 1)$, so $2 X^{-c} \le ((d + 1) X^C)^{-c/(2C)} \le \|\mathbf{x}\|_\infty^{-c/(2C)}$. Applying `L13677(a)` with $\delta = c / (2 C)$ (so $n_\delta = n$) returns a primitive integer vector $\boldsymbol{\beta} \in \mathbb{Z}^{d+1} \setminus \{0\}$ with $\boldsymbol{\beta} \cdot \mathbf{x} = 0$ and $\|\boldsymbol{\beta}\|_\infty \le \beta^*(d, C, c)$. Because $X^c \ge e \cdot \beta^* > \beta^*$, the three modular branches of `L13533` §1 ($\beta_1 \ne 0$, largest $\beta_{j+1} \ne 0$ with $\beta_1 = 0$, or only $\beta_0 \ne 0$) force some $w_j = 0$, reducing to $d - 1$ pieces with $X > X_1(d - 1, C, c)$ and closing the induction.

### 1.2 Explicit simultaneous finite block lengths $b_2, b_3$ and constants $C^*, \Lambda'$ (Clause (a2))

1. **Base-2 ($b_2 = 4 \times 10^9$):** For each of the $273$ pairs $(k, z)$ certified by `L13630` at $d \le 9$ with $V \in \{1, \dots, 10^6\}^{P_d \times 2^d}$ and $k \ge 2$, `L13630` gives for every $b \ge d$:
   $$F_{k, b}(z) \;\le\; \frac{1}{2}\log_2 \lambda + \frac{\log_2\bigl(C_0^k \lambda^{-k d} \sum_{w \bmod 2^d} V(0, w)^k\bigr)}{2 k b},$$
   with $\lambda \ge 1$ (since $A_{k, b}(z) \ge 1$), $\Gamma_{d, \Delta}(w; z) \le 2^9 \cdot 3^{18}$, and $1 \le V(r, w) \le 10^6$. Hence the numerator divided by $2 k$ is at most $(9 + 18 \log_2 3 + \log_2(10^6) + 9/2)/2 < 30.99 < 31.5$, so at $b_2 = 4 \times 10^9$ the remainder is $< 31.5 / (4 \times 10^9) < 10^{-8}$, giving $F_{k, b_2}(z) < \overline{F}_2(k, z)$ simultaneously for all $273$ pairs.
2. **Base-3 ($b_3 = 2 \times 10^9$):** For each of the $11$ triples $(k, y, d)$ certified by `L13631` at $d \le 6$, $k \in \{2, 3, 4\}$, $y \in [17/50, 21/50]$, with $1 \le V(r, w) \le 2 \times 10^6$, we have $\Lambda = p_R / q_R \ge 44068086 / 10^8 > 0.44$ and $\overline{W}_{d+1}^{(d)}(r, w) \le 3^{1/k} < 2$. Thus the remainder numerator divided by $2 k$ is at most $(1 + 7 \log_2(1/0.44) + \log_2(2 \times 10^6) + 3 \log_2 3)/2 < 17.51 < 18$, so at $b_3 = 2 \times 10^9$ the remainder is $< 18 / (2 \times 10^9) < 10^{-8}$, giving $F_{k, b_3}^{(3)}(y) < \overline{F}_3(k, y)$ simultaneously for all $11$ triples.
3. **Constants $C^*$ and $\Lambda'$:** With $z^* = 3$, $(1 + z^*)^{b_2} = 2^{8 \times 10^9}$. For Base-3, $C_{k, b_3}(y) \le (1 - y)^{-(b_3 - 1)} \le (50/29)^{b_3} < 2^{b_3} < 2^{8 \times 10^9}$, so $C^* \le 2^{8 \times 10^9}$. Since $\max |\log_2 z| = \log_2 3 < 2$ and $\max |F_{k, b_3}^{(3)}(y)| \le \log_2(50/17) < 2$, we have $\Lambda' \le 3$.

### 1.3 Explicit regularity threshold $h_0$ (Clause (a3))

Given any finite dual menu $(b_2, b_3, \mathcal{Z}_2, \mathcal{Y}_3, \mathcal{K}, L, e)$ with $g = 2(1 - 1/L)$, $K_\Sigma = 1 + \sum_{k \in \mathcal{K}_{\mathrm{fin}}} k$, explicit $\Lambda' \ge 1$, and explicit $C^* \ge 1$, choose $(t, \delta, P_0, D, N)$ satisfying $0 < t \le 1/4$, $0 < \delta \le \min(t^2, t/18)$, $P_0 \in 2\mathbb{Z}_{\ge 5}$, $D = \lceil 4 P_0 / \delta \rceil$, $\kappa_0 = (\delta / (4 P_0))^2$, $N = \lceil 8 / (e \kappa_0) \rceil$, $6\delta + t < g$, and `L13533(4.1)`:
$$\frac{6\delta + t}{g - 6\delta - t} + 4 t + \frac{10 + 2 K_\Sigma}{P_0} + 2 H_2(2\sqrt{\delta}) + (2\Lambda' + 1)\sqrt{\delta} \;\le\; \frac{e}{4}. \tag{1}$$
Set $d_{\max} := D^N P_0$, $\rho := L / (2 d_{\max})$, $c_0 := (2 P_0 + 3) D^N$,
$$h_{\mathrm{sub}} := \left\lceil \log_2 X_1\!\left(d_{\max},\; 3 L,\; \frac{t \rho}{2}\right) \right\rceil, \qquad h_{\mathrm{elem}} := \max\!\left(\left\lceil \frac{4 \max(1, \log_2(4/\delta))}{\delta \rho} \right\rceil,\; \left\lceil \frac{16(2 + \log_2 C^*) d_{\max}}{e L} \right\rceil,\; \left\lceil \frac{16 c_0^2}{e^2 L} \right\rceil,\; 200\right),$$
and $h_0 := \max(h_{\mathrm{sub}}, h_{\mathrm{elem}})$. For every $h \ge h_0$ ($q = \lfloor L h \rfloor$):

1. $r_l = \lfloor \lfloor q / D^l \rfloor / P_0 \rfloor \ge \rho h \ge \max(4/\delta, P_0 + 1, 1/t)$ for all $0 \le l \le N$, discharging all block-length inequalities of `L13533` §§4–5.
2. $\log_2(2 u) \le \log_2(2 r) \le \delta r$ for all $u \le r = r_l$ (since $\frac{\log_2(2 x)}{x} < \delta$ at $x = \frac{4}{\delta}\log_2(4/\delta)$ for $\delta \in (0, 1/4]$).
3. In `L13533` Lemma 4.3, $d \le d_{\max}$, $2^q 3^q = 6^q \le 2^{3 L h} = X^{3 L}$, and $X = 2^h \ge X_1(d_{\max}, 3 L, t \rho / 2) \ge X_1(d, 3 L, t \rho / 2)$, so Clause (a1) certifies every $B^\nu$ admissible.
4. In `L13533` Prop. 4.4, $\log_2(4 (C^*)^{d_{\max}}) \le (2 + \log_2 C^*) d_{\max} \le \frac{e L h}{16} \le \frac{e q}{8}$, and the class count $(N + 1) 2^{D^N} (q + 1)^{(2 P_0 + 1) D^N} \le q^{c_0}$ contributes $c_0 \log_2 q \le c_0 \sqrt{q} < \frac{e}{2} q$ (using $q \ge 16 \implies \log_2 q \le \sqrt{q}$ from $h \ge 200, L > 1$, together with $q \ge 8 c_0^2 / e^2$ giving $c_0 \sqrt{q} \le \frac{e}{\sqrt{8}} q < \frac{e}{2} q$).

Instantiating $(t, \delta, P_0, D) = (10^{-8}, 10^{-20}, 2 \times 10^{10}, 8 \times 10^{30})$:

- For `L13632` ($L = 44/25, g = 19/22, e = 10^{-6}, K_\Sigma = 191, \Lambda' = 3, N = 5.12 \times 10^{68}$), the LHS of (1) is $8.53437... \times 10^{-8} < 2.5 \times 10^{-7} = e / 4$, giving explicit $h_0^{(9219)}$.
- For `L13583` ($b = 80, L = 87/50, g = 74/87, e = 10^{-6}, K_\Sigma = 143, \Lambda = 5, C^* = 17^{80}, N = 5.12 \times 10^{68}$), the LHS of (1) is $8.112... \times 10^{-8} < 2.5 \times 10^{-7} = e / 4$, giving explicit $h_0^{(9273)}$.
- For `L13533(d)–(e)` ($b = 8, e = 15 \times 10^{-6}, K_\Sigma = 91, \Lambda = 5, C^* = 17^8$, $L \in \{5/3, 133/100, 181/100\}$), the LHS of (1) is $< 9 \times 10^{-8} < 3.75 \times 10^{-6} = e / 4$ at all three horizons, giving explicit $h_0^{(\mathrm{L13533})}$, $C_{\mathrm{half}}^{\mathrm{eff}} = \max(168, 2^{2 h_0^{(\mathrm{L13533})}}, 2^{3 \times 10^9})$ in `L13533(d)`, and $(8/5)^{2 h_0^{(\mathrm{L13533})}}$ in `L13533(e)`.

## 2. Proof of Clause (b) (Flagship Effective `L13632(a)–(f)` and `L13583`)

In `L13632` Step 3, $\beta = 9219/10000$, $\eta = 781/10000$, $\rho_0 = 1 - \frac{44}{25}(1 - \alpha_{\mathrm{up}} p_0) = 0.999972792082... < 1$, and $\beta - \nu = 6.443900816... \times 10^{-5} > 0$. Using $\lceil x \rceil < x + 1$ and $q \le \frac{44}{25} h$, the Step-3 induction LHS is bounded above for every $h \ge 1$ by the smooth majorant
$$M_{9219}(h) := 2^{\beta(3 - (1 - \rho_0) h)} + \frac{44}{25} h\, 2^{\beta(1 - h/10)} + \frac{44}{25} h\, 2^{-\beta h} + 2^{-(\beta - \nu) h}.$$
Every term of $M_{9219}(h)$ is strictly decreasing for all $h \ge 20$ (since $(\beta \cdot 0.1 \ln 2)^{-1} < 15.7 < 20$), and $M_{9219}(150000) < 0.5024 < 1$ with $\lceil \rho_0 h + 2 \rceil < h$ for all $h \ge 150000$. Because $h_0^{(9219)} > 150000$, strong induction on $h \ge 0$ in `L13632` Step 3 holds with $C_0 := 2^{h_0^{(9219)}}$ and $C_{\mathrm{eff}} := 2^{\beta} C_0 = 2^{h_0^{(9219)} + 9219/10000}$, establishing all six clauses `L13632(a)–(f)` effectively (with $c_m^{\mathrm{eff}} = \ln(\frac{27}{8} B_m C_{\mathrm{eff}}^{10000/9219})$ via `L12950` and effective gain $\eta - (1 - H_2(\log_3 2)) = 0.028055...$ over `L980`). The identical smooth-majorant induction gives `L13583` effectively at $C_{\mathrm{eff}}^{(9273)} = 2^{h_0^{(9273)} + 9273/10000}$.

## 3. Proof of Clause (c) (Effective `L13503`, `L13504(a)`, and `L13635(a)–(b)`)

In `L13503` Lemma 7.1 and `L13504` Lemma 6.1, if $w \ne 0$, the vector $z = (x, y) = (D u, P v) \in \mathbb{Z}^2 \setminus \{0\}$ satisfies $x - y = w \ne 0$, $\|z\|_\infty \le D P \le X^C$, and $\prod_{v \in \{\infty, 2, 3\}} \prod_{i=0}^1 |L_{f(v, i)} \cdot z|_v \le 4 X^{-c} \le X^{-c/2} \le \|z\|_\infty^{-c/(2C)}$ for $X \ge 4^{2/c}$, with $R = 3$ forms $e_0, e_1, (1, -1)$ ($h(L) = 0$). By `L13677(a)` at $r = 2$, writing $z = g z'$ with $z' = (x', y') \in \mathbb{Z}^2$ primitive, the large-height branch is impossible, so $\|z'\|_\infty \le \Lambda(2, 3, \{2, 3\}, c/(2C), 0)$. Since $x' \ne y'$, $|x' - y'| \ge 1$ yields
$$\frac{1}{\Lambda(2, 3, \{2, 3\}, c/(2C), 0)} \;\le\; \frac{|x' - y'|}{|x'|} = \frac{|w|}{|x|} \le \frac{|w|}{D} \le X^{-c},$$
contradicting $X \ge (2 \Lambda(2, 3, \{2, 3\}, c/(2C), 0))^{1/c} > \Lambda(2, 3, \{2, 3\}, c/(2C), 0)^{1/c}$. Thus $w = 0$.

- Instantiating $(C, c) = (4, 3/1000)$ ($n_\delta = 2667$) makes every threshold $(X_0, z_0)$ of `L13503(a)–(c)` explicitly computable.
- Instantiating $(C, c) = (4, \theta / 2)$ with $\theta = \min(\eta / 24, 1/100)$ ($n_\delta = \lceil 16 / \theta \rceil$) makes the threshold $Y_0(R, \eta)$ of `L13504(a)` (and `L13504(b)–(c)`) effectively computable (together with the elementary cut-spacing and `L328` steps of `L13504` §§7–9).
- Combining Clause (b) (`C_eff`), `L13617(a)`, `L328` ($\kappa = 133/10$), and effective `L13504(a)` renders `L13635(a)–(b)` ($\omega = 10000/19219 > 13/25$, $\tau = 14219/19219 < 37/50$) effectively computable for every $\varepsilon > 0$ and every witness with explicit residence-onset $X_{\mathrm{res}}$ beyond which $D_0 \le \delta_0(\varepsilon) N$ ($\delta_0(\varepsilon) = \min(1/10, \frac{1}{4(K(\varepsilon/2) + 1)})$).

## 4. Proof of Clause (d) (Upgraded Effective `9219/10000` `L13626(a)–(b)` and `L13628(2a)–(2c)`)

- **Clause (d1):** Substituting Clause (b)'s effective `L13632(b),(d)` with $C_{\mathrm{eff}}$ verbatim into `L13626` §§1–2 gives the explicit constant $P_\infty^{\mathrm{eff}} = \exp\bigl(\frac{C_{\mathrm{eff}} 2^{9219/10000}}{3(1 - 2^{-781/10000})}\bigr)$, yielding the upgraded `9219/10000` tame-count and running-excess bounds for all $r \ge 0$, $W \in \mathbb{R}$, and $N \ge 1$.
- **Clause (d2):** Substituting `L13632`'s parameters ($\beta = 9219/10000$, $\eta = 781/10000$, $L = 44/25$, $\rho_0$, $\nu$) into `L13628` §2 gives the smooth majorant $M_{\mathrm{cyc}}(h) := (\frac{44}{25} h + 1) 2^{\beta(3 - (1 - \rho_0) h)}$, which is strictly decreasing for $h > (\beta(1 - \rho_0) \ln 2)^{-1} \approx 57522$ and satisfies $M_{\mathrm{cyc}}(10^6) < 0.3385 < 1/2$ while $2^{(\nu - \beta) \cdot 10^6} < 10^{-19} < 1/2$. Since $h_1^{\mathrm{cyc}} := \max(h_0^{(9219)}, 10^6) = h_0^{(9219)}$, setting $C_1^{\mathrm{eff}} := 2^{(781/10000) h_0^{(9219)} + 9219/10000}$ establishes `L13628(2a)–(2c)` effectively at exponent `9219/10000`, with flat-cycle decay exponent $\eta^2 / \beta = 609961/92190000 = 0.0066163466... > 1/152$. $\square$
