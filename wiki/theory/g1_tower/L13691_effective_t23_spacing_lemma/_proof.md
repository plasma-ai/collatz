---
name: theory/g1_tower/L13691_effective_t23_spacing_lemma/_proof
desc: |
  Complete proof of L13691: positivity and uniform height bounds, inner pure
  {2, 3}-unit congruence descent preserving 3^e | (W / g_J) != 0, and outer
  place-3 substitution with two-way hyperplane branching yielding explicit
  d_sp(c) with zero rad(m) dependence.
tags: []
sources: []
created: 2026-12-08T06:51:05Z
updated: 2026-12-08T06:51:05Z
---

# theory/g1_tower/L13691_effective_t23_spacing_lemma/_proof

[[theory/g1_tower/L13691_effective_t23_spacing_lemma/_index|..]]

***

This page proves [[theory/g1_tower/L13691_effective_t23_spacing_lemma/_index|L13691]] conditionally on `L13653`, closing the deferred Spacing Lemma of [[theory/g1_tower/L13682_radical_mantissa_hop_floor_and_height_cutoff/_index|L13682]] Remark 1.4. Throughout, $\alpha := \log_2 3 = 1.5849625007\dots$, and $B_{\mathrm{Sub}}(r, R, 1, n)$ denotes the `L13653` `singleBound` threshold (visually distinct from the coefficient ceiling $B$).

## 1. Arithmetic Reduction and Proof of Clause (a)

In the change-of-depth plateau setup ($e := d + 1$, $M = 2^{d - 6}$, $L = \lceil 2 M / d \rceil$, $D = 3^e$, $C = 3^e - 2^e$, $a = \lfloor \alpha e \rfloor - 2$, so $3^e / 8 < 2^a \le 3^e / 4$), suppose two distinct weights $h$ and $h + k$ ($1 \le k \le c e$) pass the plateau test for the same target head $Y$ with integers $X_1, X_2$ and $R_1, R_2 \in [1, 2)$ satisfying
$$2^{a P + h} Y = D^P X_1 + C D^{P - 1} R_1, \qquad 2^{a P + h + k} Y = D^P X_2 + C D^{P - 1} R_2, \qquad X_2 \equiv 2^k X_1 \pmod C.$$
Subtracting $2^k$ times the first equation from the second and dividing by $D^P$ gives $X_2 - 2^k X_1 = C m$ with $m := (2^k R_1 - R_2)/D \in \mathbb{Z}$. Since $1 \le R_1, R_2 < 2$ and $k \ge 1$, $0 < 2^k R_1 - R_2 < 2^{k + 1}$, so $1 \le m < 2^{k + 1} / 3^e \le 2^{c e + 1} / 3^e$ (forcing $k \ge \lfloor \alpha e \rfloor = a + 2$).

Set $t := \lfloor c / \alpha \rfloor + 3 \ge 3$, so $(t + 1)\alpha - c > 3\alpha = 4.754887\dots > 4.5$. Provided $L \ge t$, each $X_j$ ($j \in \{1, 2\}$) has $t$ true blocks of depth $e$ immediately preceding it. Writing $g_{j, i} \in [0, i]$ for the number of letters $1$ among the last $i$ of those $t$ blocks ($1 \le i \le t$), the $t$-block composition law divided by $C \cdot 2^{s(w_j)}$ (coprime to $3$) yields in $\mathbb{Z}_{(3)}$
$$\frac{X_j}{C} - \sum_{i=1}^t x_{j, i} \;\equiv\; 0 \pmod{3^{t e}}, \qquad x_{j, i} := 3^{(i - 1) e} 2^{-a i - g_{j, i}},$$
and hence $m + \sum_{i=1}^t 2^k x_{1, i} - \sum_{i=1}^t x_{2, i} \equiv 0 \pmod{3^{t e}}$. Putting $S := a t + \max(g_{1, t}, g_{2, t}) \in [a t, (a + 1) t]$ and multiplying by $2^S$ gives the exact integer congruence
$$z_0 + \sum_{j = 1}^{2 t} z_j \;\equiv\; 0 \pmod{3^{t e}}, \tag{1}$$
with $z_0 := 2^S m > 0$, $z_i := 3^{(i - 1) e} 2^{k + S - a i - g_{1, i}} > 0$, and $z_{t + i} := -3^{(i - 1) e} 2^{S - a i - g_{2, i}} < 0$ ($1 \le i \le t$).

### Positivity for $e \ge 2t + 2$

Since $2^a > 3^e / 8$ and $g_{2, i} \ge 0$,
$$0 \;<\; \sum_{i=1}^t x_{2, i} \;\le\; \sum_{i=1}^t \frac{3^{(i - 1) e}}{(3^e / 8)^i} \;=\; \frac{8(8^t - 1)}{7 \cdot 3^e} \;<\; \frac{8^{t + 1}}{7 \cdot 3^{2 t + 2}} \;=\; \frac{1}{7}\left(\frac{8}{9}\right)^{t + 1} \;<\; \frac{1}{7} \;<\; 1 \;\le\; m.$$
Hence $z_0 + \sum_{j = 1}^{2 t} z_j = 2^S(m + \sum_{i=1}^t 2^k x_{1, i} - \sum_{i=1}^t x_{2, i}) > \frac{6}{7} 2^S > 0$ is strictly nonzero.

### Uniform projective-height bound

For every nonempty $J \subseteq \{1, \dots, 2t\}$ with $g_J := \gcd_{j \in J} |z_j|$ (a pure $\{2, 3\}$-unit):

1. $v_3(g_J) = \min_{j \in J} v_3(z_j) \le (t - 1) e$, and $v_3(z_j / g_J) \le (t - 1) e$ for all $j \in J$.
2. Since $v_2(z_j) \in [S - a t - t,\; k + S - a]$ and $a \le \alpha e - 2$, every $j \in J$ obeys
   $$v_2(z_j / g_J) \;\le\; k + (t - 1) a + t \;\le\; c e + (t - 1)(\alpha e - 2) + t \;=\; (c + (t - 1)\alpha) e + (2 - t) \;<\; (c + (t - 1)\alpha) e,$$
   whence $\log_2 |z_j / g_J| = v_2(z_j / g_J) + \alpha v_3(z_j / g_J) \le (c + 2\alpha(t - 1)) e = M(c, t)\, e$.
3. For every nonempty $I \subseteq \{1, \dots, 2t\}$, $g := \gcd(z_0, (z_j)_{j \in I})$ is still a pure $\{2, 3\}$-unit with $v_3(g) \le (t - 1) e$ and $v_2(g) \ge S - a t - t$, and
   $$|z_0 / g| \;\le\; 2^{(a + 1) t} m \;<\; 2^{(\alpha e - 1) t} \cdot \frac{2^{c e + 1}}{3^e} \;=\; 2^{(c + \alpha(t - 1)) e + (1 - t)} \;<\; 2^{M(c, t) e}.$$

Thus both $u = (z_j / g_J)_{j \in J}$ and $x = (z_0 / g, (z_j / g)_{j \in I})$ obey $\log_2 H(u), \log_2 H(x) \le M(c, t)\, e$.

## 2. Proof of Clause (b) (Inner Pure $\{2, 3\}$-Unit Congruence Descent)

By construction, $e_{\mathrm{pure}}(s, B)$ is nondecreasing in $s \ge 1$ and $B \ge 1$. Induct on $s \ge 1$.

- **Base $s = 1$:** $J = \{j_0\}$, $g_J = |z_{j_0}|$, $W / g_J = \pm b_{j_0} \ne 0$. Since $v_3(g_J) \le (t - 1) e$ and $3^{t e} \mid W$, we have $3^e \mid b_{j_0}$, so $3^e \le |b_{j_0}| \le B$, giving $e \le (\ln B) / \ln 3 = e_{\mathrm{pure}}(1, B)$.
- **Step $s \ge 2$:** If $|J| \le s - 1$, induction gives $e \le e_{\mathrm{pure}}(s - 1, B) \le e_{\mathrm{pure}}(s, B)$. Assume $|J| = s$. Put $g_J := \gcd_{j \in J} |z_j|$ (a pure $\{2, 3\}$-unit with $v_3(g_J) \le (t - 1) e$) and primitive $u := (z_j / g_J)_{j \in J} \in (\mathbb{Z} \setminus \{0\})^s$, $H(u) := \|u\|_\infty$. Then $W' := W / g_J = \sum_{j \in J} b_j u_j$ is a nonzero integer with $3^e \mid W'$.
  - **Subcase (a) ($\ln H(u) \le B_{\mathrm{Sub}}(s, s + 1, 1, n_{\mathrm{pure}})(1 + \ln B + \ln 6)$):** From $3^e \le |W'| \le s B H(u)$, taking logarithms gives $e \le e_{\mathrm{pure}}(s, B)$.
  - **Subcase (b) ($\ln H(u) > B_{\mathrm{Sub}}(s, s + 1, 1, n_{\mathrm{pure}})(1 + \ln B + \ln 6)$):** Apply `L13653` at $r = s$, $R = s + 1$, $L_0 = e_0, \dots, L_{s-1} = e_{s-1}$, $L_s = (b_j)_{j \in J}$ ($h(L) \le \ln B$, $L_s(u) = W'$), $T = \{2, 3\}$, $n = n_{\mathrm{pure}}$, using the identity frame at $\infty$ and $2$, and replacing $e_{i_3}$ (chosen via primitivity with $|u_{i_3}|_3 = 1$) by $L_s$ at $v = 3$ (determinant $\pm b_{i_3} \ne 0$). Because every $u_j$ is a pure $\{2, 3\}$-unit ($|u_j|_\infty |u_j|_2 |u_j|_3 = 1$) and $\|u\|_2 = \|u\|_3 = 1$,
    $$\Lambda(u) \;=\; \frac{|W'|_3}{H(u)^s} \;\le\; \frac{3^{-e}}{H(u)^s}.$$
    By Clause (a), $\ln H(u) \le M(c, t)\, e \ln 2 = \frac{M(c, t)}{\alpha}(e \ln 3) < (n_{\mathrm{pure}} + 1) e \ln 3$, so $3^{-e} < H(u)^{-1 / (n_{\mathrm{pure}} + 1)}$ and $\Lambda(u) < H(u)^{-(s + 1/(n_{\mathrm{pure}} + 1))}$. Hence `L13653` returns a primitive $y = (y_j)_{j \in J} \in \mathbb{Z}^s \setminus \{0\}$ with $\sum_{j \in J} y_j z_j = 0$ and $\|y\|_\infty \le Y_s(B)$. Picking $l \in J$ with $y_l \ne 0$ and eliminating $z_l$ gives
    $$y_l W = \sum_{j \in J \setminus \{l\}} (y_l b_j - b_l y_j) z_j \ne 0, \qquad 3^{t e} \mid y_l W.$$
    Dropping vanishing coefficients leaves a nonempty $J' \subseteq J \setminus \{l\}$ ($1 \le |J'| \le s - 1$) with $|b'_j| \le 2 B Y_s(B)$, so induction gives $e \le e_{\mathrm{pure}}(s - 1, 2 B Y_s(B)) \le e_{\mathrm{pure}}(s, B)$.

## 3. Proof of Clause (c) (Outer Place-3 Substitution & Complete Spacing Lemma)

For $d \ge d_{\mathrm{sp}}(c)$, since $d \ge 20 + 2 \lceil \log_2 t \rceil$ and $t \ge 3$, we have $L = \lceil 2^{d - 5} / d \rceil \ge t$, and $e = d + 1 > d_{\mathrm{sp}}(c) \ge e_{\mathrm{out}}(0, 1) \ge 2 t + 2$, so (1) and positivity hold. We prove by induction on $s \in \{0, 1, \dots, 2t\}$ that whenever $I \subseteq \{1, \dots, 2t\}$ with $|I| \le s$ and nonzero integers $a_0, (a_j)_{j \in I}$ with $|a_0|, |a_j| \le A$ satisfy
$$a_0 z_0 + \sum_{j \in I} a_j z_j \;\equiv\; 0 \pmod{3^{t e}}, \tag{2}$$
necessarily $e \le e_{\mathrm{out}}(s, A)$. Applying this to (1) at $s = 2t, A = 1$ forces $e \le e_{\mathrm{out}}(2t, 1) \le d_{\mathrm{sp}}(c)$, contradicting $e = d + 1 > d_{\mathrm{sp}}(c)$.

- **Base $s = 0$ ($I = \emptyset$):** (2) reads $a_0 2^S m \equiv 0 \pmod{3^{t e}}$, so $3^{t e} \mid a_0 m$. Thus $3^{t e} \le |a_0| m < A \cdot 2^{c e + 1} / 3^e$, yielding $3^{(t + 1) e} < 2 A \cdot 2^{c e}$, i.e., $e < \frac{\log_2(2 A)}{(t + 1)\alpha - c} \le e_{\mathrm{out}}(0, A)$.
- **Step $s \ge 1$ ($r := s + 1$):** If $|I| \le s - 1$, induction gives $e \le e_{\mathrm{out}}(s - 1, A) \le e_{\mathrm{out}}(s, A)$. Assume $|I| = s$.
  - **Check 0 ($a_0 z_0 + \sum_{j \in I} a_j z_j = 0$):** Substituting $a_0 z_0 = -\sum_{j \in I} a_j z_j$ into $a_0$ times (1) yields $W := \sum_{j=1}^{2t} (a_0 - a_j \mathbf{1}_{j \in I}) z_j = a_0 (z_0 + \sum_{j=1}^{2t} z_j) \ne 0$ (by Clause (a)) with $3^{t e} \mid W$ and $|b_j| \le 2 A$. Clause (b) gives $e \le e_{\mathrm{pure}}(2t, 2 A) \le e_{\mathrm{out}}(s, A)$.
  - **Nonzero congruence ($S_{\mathrm{cong}} := a_0 z_0 + \sum_{j \in I} a_j z_j \ne 0$):** Put $g := \gcd(z_0, (z_j)_{j \in I})$ (pure $\{2, 3\}$-unit with $v_3(g) \le (t - 1) e$) and primitive $x := (z_0 / g, (z_j / g)_{j \in I}) \in \mathbb{Z}^r$. Then $S' := S_{\mathrm{cong}} / g$ is a nonzero integer with $3^e \mid S'$.
    - **Subcase (a) ($\ln H(x) \le B_{\mathrm{Sub}}(r, r + 1, 1, n_{\mathrm{out}})(1 + \ln A + \ln 6)$):** $3^e \le |S'| \le r A H(x)$ gives $e \le e_{\mathrm{out}}(s, A)$.
    - **Subcase (b) ($\ln H(x) > B_{\mathrm{Sub}}(r, r + 1, 1, n_{\mathrm{out}})(1 + \ln A + \ln 6)$):** Apply `L13653` at $r = s + 1, R = r + 1$, $L_0 = e_0, \dots, L_s = e_s$, $L_r = (a_0, (a_j)_{j \in I})$ ($h(L) \le \ln A$), $T = \{2, 3\}$ (ZERO $\operatorname{rad}(m)$ dependence!), $n = n_{\mathrm{out}}$, using identity frames at $\infty$ and $2$, and replacing $e_0$ by $L_r$ at $v = 3$ (determinant $\pm a_0 \ne 0$). By scale invariance and $g |g|_2 |g|_3 = 1$, computing on $z$ gives $|z_j|_\infty |z_j|_2 |z_j|_3 = 1$ for $j \in I$ and $|z_0|_\infty |z_0|_2 |L_r(z)|_3 \le (2^S m)(2^{-S} |m|_2) 3^{-t e} \le m \cdot 3^{-t e}$, so
      $$\Lambda(x) \;\le\; \frac{m \cdot 3^{-t e}}{H(x)^r} \;<\; \frac{2 \cdot 2^{-((t + 1)\alpha - c) e}}{H(x)^r}.$$
      Since $(t + 1)\alpha - c > 4.5$ and $e \ge 2t + 2 \ge 8$, $((t + 1)\alpha - c) e - 1 > 4 e$. With $\log_2 H(x) \le M(c, t)\, e$ and $n_{\mathrm{out}} + 1 > M(c, t) / 4$, we get $2 \cdot 2^{-((t + 1)\alpha - c) e} < 2^{-4 e} \le H(x)^{-4 / M(c, t)} < H(x)^{-1 / (n_{\mathrm{out}} + 1)}$. Thus `L13653` returns a primitive $y = (y_0, (y_j)_{j \in I}) \in \mathbb{Z}^r \setminus \{0\}$ with $y_0 z_0 + \sum_{j \in I} y_j z_j = 0$ and $\|y\|_\infty \le Y_r(A)$.
      - **Branch (b1) ($y_0 = 0$):** Pick $j^* \in I$ with $y_{j^*} \ne 0$. Eliminating $z_{j^*}$ from (2) gives $(y_{j^*} a_0) z_0 + \sum_{j \in I \setminus \{j^*\}} (y_{j^*} a_j - a_{j^*} y_j) z_j \equiv 0 \pmod{3^{t e}}$ with $y_{j^*} a_0 \ne 0$, $|I'| \le s - 1$, and coefficients $\le 2 A Y_r(A)$. Induction gives $e \le e_{\mathrm{out}}(s - 1, 2 A Y_r(A)) \le e_{\mathrm{out}}(s, A)$.
      - **Branch (b2) ($y_0 \ne 0$):** Substituting $y_0 z_0 = -\sum_{j \in I} y_j z_j$ into $y_0$ times (1) yields $W := \sum_{j=1}^{2t} (y_0 - y_j \mathbf{1}_{j \in I}) z_j = y_0 (z_0 + \sum_{j=1}^{2t} z_j) \ne 0$ with $3^{t e} \mid W$ and coefficients $\le 2 Y_r(A)$. Clause (b) gives $e \le e_{\mathrm{pure}}(2t, 2 Y_r(A)) \le e_{\mathrm{out}}(s, A)$. $\square$
