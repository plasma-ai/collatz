---
name: theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_proof
desc: |
  Self-contained proof of L13606: two-block cone-clause bounds with
  Delta_U control for v < 1, exact 2^(A+s)-preserving reduction,
  inlined Mahler-Padé lifts, and Case 1 / Subcase 2a / Subcase 2b
  universal certification across all r >= r_min.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_proof

[[theory/g2_divergence/L13606_aperiodic_automatic_two_block_cone_clause/_index|..]]

***

Keep $q = 2/3$, $\alpha = \log_2 3$, $\delta = \alpha - 1$, certified
rational brackets $\alpha_- = 1054/665 < \alpha < 485/306 = \alpha_+$
and $\delta_- = 389/665 < \delta < 179/306 = \delta_+$, and parameters
$0 < w \le 1/10$, $d, d', M \ge 100$ with $M \le 5 d' \le w d$,
$\beta = w d \le d/10$, $P = d M \ge 500{,}000$, and
$B' = \beta + \lceil \log_2(M + 2) \rceil + 2$.

## 1. Lifted Padé Pairs (Self-Contained Summary)

In both parts (a) and (b), a non-rational integer formal power series
$F(x) = \sum_{m \ge 0} f_m x^m \notin \mathbb{Q}(x)$ ($f_m \in \{a_0, a_1\}$,
$a_0 \ne a_1$) satisfying $D(x) F(x) = N(x) + E(x) F(x^b)$ ($b \ge 2$,
$2 \nmid D(0)$, $E(x) = x^{e_0} \tilde{E}(x)$, $2 \nmid \tilde{E}(0)$)
admits integer polynomial pairs $(P^{(k)}, A^{(k)})$ ($k \ge k_{\min}$)
with degree $\le D_k$, vanishing order $P^{(k)} - F A^{(k)} = O(x^{O_k})$,
and Wronskian $W_k(x) := P^{(k)} A^{(k+1)} - P^{(k+1)} A^{(k)}$
nonvanishing at every $v = 2^{k+t} / 3^k \in \mathbb{Q}_{>0} \setminus \{1\}$:

- **Explicit Part (a) families ($k_{\min} = 0$, $u := x^{2^k}$,
  $D_k = D_c 2^k - 1$, $O_k = O_c 2^k - \varepsilon_o$, $\|A^{(k)}\|_1 = 2$):**
  1. *Thue–Morse ($a_0 = 1, a_1 = -1, m_1 = 1, D_c = 3, O_c = 6, \varepsilon_o = 0$):*
     $F_k(x) = \prod_{i=0}^{k-1}(1 - x^{2^i})$,
     $P^{(k)} = F_k(x)(1 - 2 u^2)$, $A^{(k)} = 1 + u$,
     $\|P^{(k)}\|_1 = 3 \cdot 2^k$,
     $W_k(x) = -2 x^{6 \cdot 2^k} F_k(x) \ne 0$ at $v \in \mathbb{Q}_{>0} \setminus \{1\}$.
  2. *Period-Doubling ($a_0 = 1, a_1 = -1, m_1 = 1, D_c = 6, O_c = 12, \varepsilon_o = 1$):*
     $Q_k(x) = \sum_{j=0}^{k-1} (-1)^j x^{2^j - 1}\frac{1 - x^{2^k}}{1 - x^{2^{j+1}}}$
     ($\|Q_k\|_1 = 2^k - 1$),
     $P^{(k)} = (-1)^k x^{2^k - 1}(1 - u)(2 u^4 + 2 u^3 + 1) + Q_k(x)(1 + u)$,
     $A^{(k)} = 1 - u^2$, $\|P^{(k)}\|_1 \le 2^{k+1} + 4$,
     $W_k(x) = -2 (-1)^k x^{12 \cdot 2^k - 1}(1 - x^{2^{k+1}}) \ne 0$.
  3. *Regular Paperfolding ($a_0 = 1, a_1 = -1, m_1 = 2, D_c = 6, O_c = 10, \varepsilon_o = 1$):*
     $R_k(x) = \sum_{j=0}^{k-1} x^{2^j - 1}\frac{1 - x^{2^{k+1}}}{1 + x^{2^{j+1}}}$
     ($\|R_k\|_1 = 2^{k+1} - 2$),
     $P^{(k)} = x^{2^k - 1}(1 - u^2)(2 u^3 + u + 1) + R_k(x)(1 + u^2)$,
     $A^{(k)} = 1 - u^4$, $\|P^{(k)}\|_1 \le 4 \cdot 2^k + 2$,
     $W_k(x) = -2 x^{10 \cdot 2^k - 1}(1 - x^{2^{k+1}})(1 - x^{4 \cdot 2^k}) \ne 0$.

- **General Part (b) families:** With $r_* = \max(\deg D, \deg E)$,
  $\rho = \frac{r_*}{b - 1} + \frac{\max(0, \deg N - r_*)}{b}$, and
  $d_0 = \max(1, \lfloor (\alpha_+ \rho - \frac{e_0}{b-1})/(2 - \alpha_+) \rfloor + 1)$,
  a nonzero primitive Padé pair $(P_0, A_0)$ of degree $d' \le d_0 - r$
  and order $O \ge 2 d_0 + 1 - r$ ($A_0(0) \ne 0$) satisfies
  $O_* := O + \frac{e_0}{b-1} > \alpha_+(d' + \rho) =: \alpha_+ D_*$.
  Its Wronskian seed
  $\Delta(u) = (D P_0 - N A_0) A_0(u^b) - E P_0(u^b) A_0 \not\equiv 0$
  (else $G = P_0/A_0 - F \not\equiv 0$ obeys $O = e_0 + b O \ge 2 O$).
  Iterating $\mathcal{D}_{k+1} = \mathcal{D}_k D(x^{b^k})$,
  $\mathcal{E}_{k+1} = \mathcal{E}_k E(x^{b^k})$,
  $\mathcal{Q}_{k+1} = \mathcal{Q}_k D(x^{b^k}) + \mathcal{E}_k N(x^{b^k})$
  and setting $P^{(k)} = \mathcal{E}_k P_0(x^{b^k}) + \mathcal{Q}_k A_0(x^{b^k})$,
  $A^{(k)} = \mathcal{D}_k A_0(x^{b^k})$ gives
  $O_k = O_* b^k - \frac{e_0}{b-1}$, $D_k = \lfloor D_* b^k \rfloor$,
  $\|A^{(k)}\|_1, \|P^{(k)}\|_1 = O_F(k L_*^k)$, and
  $W_k(x) = \mathcal{D}_k(x) \mathcal{E}_k(x) \Delta(x^{b^k})$, which is
  nonzero at every $v = 2^{k+t}/3^k$ for $k \ge k_{\min}(F) := \lfloor \log_b \max(1, v_2(\tilde{\Delta}(0))) \rfloor + 1$
  by the Rational Root Theorem ($2 \nmid D(0), 2 \nmid \tilde{E}(0)$).

## 2. Basic Cone-Clause Bounds and $\Delta_U$ Control

Every term of $S$ has weight $\ge A + s$, so $2^{\min(P', A+s)} \mid Z$.
If $A + s \ge P'$ then $z \ge P'$ and all inequalities hold trivially;
assume $A + s \le z < P'$ (hence $A \le z$). Each column has value
$< 2^{\beta + 1} Z$ and $S$ has at most $M + 1$ columns, so
$Z + S(q^d, 2^{d'}) < (M + 2) 2^{\beta + 1} Z \le 2^{B'} Z$ and every
block $0 \le m \le r - 2$ satisfies
$0 < U_{w_m} v^m < (M + 1) 2^{\beta + 1} Z < 2^{B' - 1} Z$ (since
$2^{B'} \ge 4(M + 2) 2^\beta$). Clearing $3^{A + r k}$ from the
congruence gives

$$P' \le z + B' + \alpha(A + r k). \tag{1}$$

At $m = 0$ ($w_0 = 0$) and $m = m_1 \le r - 2$ ($w_{m_1} = 1$), we have
$0 < U_0 < 2^{B' - 1} Z$ and $0 < U_1 v^{m_1} < 2^{B' - 1} Z$. If
$v \ge 1$, then $U_1 \le U_1 v^{m_1} < 2^{B' - 1} Z$. If $v < 1$, we
have both $U_1 < v^{-m_1} 2^{B' - 1} Z = 2^{m_1(\delta k - t)} 2^{B' - 1} Z$
and a direct column bound on $\mathcal{B}_1$: every term
$(l, u') \in \mathcal{B}_1$ has $d l \ge A$, $d' u' < s + t$, and
$c \le 2^\beta$ (inherited from block $m_1$), with strictly increasing
$u'$ inside each column and at most $M + 1$ columns. Summing
$(1 - 2^{-d'})^{-1} < 2$ per column and using
$d' u' - \delta d l < s + t - \delta A \le (A + s) + t \le z + t$
yields $U_1 < (M + 1) 2^{\beta + 1} 2^t Z < 2^t 2^{B' - 1} Z$. Combining
both regimes,

$$0 < U_1 < 2^{\Delta_U} 2^{B' - 1} Z, \qquad \Delta_U := \begin{cases} 0 & \text{if } v \ge 1, \\ \min\bigl(t,\; m_1(\delta k - t)\bigr) & \text{if } v < 1, \end{cases}$$

where for $v < 1$ we have $0 \le \Delta_U \le t$ and
$\Delta_U \le \frac{m_1}{m_1 + 1} \delta k$ (achieved at
$t = \frac{m_1}{m_1 + 1} \delta k$).

Pick any term $(a_0, u_0) \in \mathcal{B}_{w_{r-2}}$ ($a_0 \in [a, a + f]$,
$u_0 \ge u$). Its shift $(a_0 + (r - 2) f, u_0 + (r - 2) q')$ lies in
block $r - 2$. By hypothesis $d a_0 + (r - 2) k \le P'$, so

$$(r - 2) k \le P' - A. \tag{2}$$

By the cone bound on this term,
$(r - 2) t \le s + (r - 2) t \le \delta A + \delta(r - 1) k + z$.
Adding $(r - 2) k$ gives $(r - 2)(k + t) \le z + \delta A + ((r - 2)\alpha + \delta) k$,
so uniformly for both $v \ge 1$ and $v < 1$:

$$\max(\alpha k,\; k + t) \le \frac{z + \delta A}{r - 2} + \left(\alpha + \frac{\delta}{r - 2}\right) k. \tag{3}$$

## 3. Exact $2^{A + s}$-Preserving Reduction and Master Inequality

Put $r' := r - 1$ and $W := A + s + r'(k + t)$. Because block $r - 1$
has weights $\ge W$,
$Z + \sum_{m=0}^{r'-1} U_{w_m} v^m \in 2^{\min(P', W)} \mathbb{Z}_{(2)}$.
Since every term of $\mathcal{B}_0, \mathcal{B}_1$ has weight
$\ge A + s$ and first exponent $\le a + f$, the quantities
$\widehat{U}_0 := 2^{-(A+s)} 3^{A+k} U_0$ and
$\widehat{U}_1 := 2^{-(A+s)} 3^{A+k} U_1$ are distinct positive
integers. Writing $\Delta_a \widehat{U}_{w_m} = \widehat{C}_0 + \widehat{C}_1 f_m$
($\Delta_a = a_1 - a_0$, $\widehat{C}_0 = a_1 \widehat{U}_0 - a_0 \widehat{U}_1$,
$\widehat{C}_1 = \widehat{U}_1 - \widehat{U}_0 \ne 0$) and multiplying
by $\Delta_a 3^{A + k}(3^k - 2^{k+t})$ gives

$$q_R F_{<r'}(v) - p_R \in 2^{\min(P', W)} \mathbb{Z}_{(2)}, \tag{4}$$

with nonzero integer
$q_R := 2^{A+s} \widehat{C}_1(3^k - 2^{k+t}) = 3^{A+k}(U_1 - U_0)(3^k - 2^{k+t})$
satisfying $2^{A+s} \mid q_R$, and
$p_R := -3^{A+k}(\Delta_a(3^k - 2^{k+t}) Z + 3^k(a_1 U_0 - a_0 U_1))$.
(In the $\{\pm 1\}$-convention of Part (a), negating cancels $-1$ and
gives $|q_R| < \frac{1}{2} 2^{\Delta_U} 3^{A+k} \max(3^k, 2^{k+t}) 2^{B'} Z$
and $|p_R| < 2 \cdot 2^{\Delta_U} 3^{A+k} \max(3^k, 2^{k+t}) 2^{B'} Z$
since $2 + 2^{\Delta_U} 2^{B'} < 2 \cdot 2^{\Delta_U} 2^{B'}$ for
$B' \ge 9$; in Part (b),
$|q_R| < 2^{\Delta_U} 3^{A+k} \max(3^k, 2^{k+t}) 2^{B' - 1} Z$ and
$|p_R| < (|\Delta_a| + |a_0| + |a_1|) 2^{\Delta_U} 3^{A+k} \max(3^k, 2^{k+t}) 2^{B'} Z$.)

Choose the largest $k_0 \ge k_{\min}$ with $O_{k_0 + 1} \le r - 1$.
Since $W_{k_0}(v) \ne 0$ and $q_R \ne 0$, fix $j \in \{k_0, k_0 + 1\}$
with $I_j := 3^{k D_j}(q_R P^{(j)}(v) - p_R A^{(j)}(v)) \in \mathbb{Z} \setminus \{0\}$.
Since $O_j \le r'$ and $2^{A+s} \mid q_R$,
$q_R(P^{(j)}(v) - F_{<r'}(v) A^{(j)}(v)) \in 2^{A + s + O_j(k+t)} \mathbb{Z}_{(2)}$.
Combined with (4), $2^{\min(P', A + s + O_j(k+t))} \mid I_j$.
Comparing against
$|I_j| \le \max(3^k, 2^{k+t})^{D_j}(|q_R|\|P^{(j)}\|_1 + |p_R|\|A^{(j)}\|_1)$
and taking $\log_2$ yields

$$\min\bigl(P',\; A + s + O_j(k + t)\bigr) < z + B' + \alpha(A + k) + (D_j + 1)\max(\alpha k,\; k + t) + \Delta_U + \Lambda_j, \tag{5}$$

where $\Lambda_j := \log_2(\frac{1}{2}\|P^{(j)}\|_1 + 2\|A^{(j)}\|_1)$
in Part (a) and
$\Lambda_j := \log_2(\|P^{(j)}\|_1 + (|\Delta_a| + |a_0| + |a_1|)\|A^{(j)}\|_1)$
in Part (b). In Part (a), $\|A^{(j)}\|_1 = 2$ and
$2^j \le (r - 1 + \varepsilon_o)/O_c$ give
$\frac{1}{2}\|P^{(j)}\|_1 + 2\|A^{(j)}\|_1 \le \frac{r - 1}{4} + 4$
(TM), $\frac{r}{12} + 6$ (PD), $\frac{r}{5} + 5$ (PF), all strictly
less than $r/4 + 6$ (and $< M + 2$ whenever $r \le M + 2, M \ge 100$),
so $\Lambda_j < \Lambda(r) = \log_2(r/4 + 6)$.

## 4. Closing Case 1 and Case 2

**Case 1 ($A + s + O_j(k + t) < P'$).** Subtracting $A + s$ from (5)
gives

$$O_j(k + t) - (D_j + 1)\max(\alpha k, k + t) - \alpha k - \Delta_U < z + \delta A + B' + \Lambda_j.$$

- If $v \ge 1$ ($k + t \ge \alpha k$): $\Delta_U = 0$ and the left side
  is $(O_j - D_j - 1)(k + t) - \alpha k \ge (O_j - D_j - 2)\alpha k \ge \mu_j^+ k$,
  where $\mu_j^+ := (O_j - D_j - 2)\alpha_-$.
- If $v < 1$ ($k + t < \alpha k$): $\Delta_U \le t$ and $O_j \ge 1$, so
  $(O_j - 1) t \ge 0$ and the left side is
  $\ge O_j k - \alpha(D_j + 2) k \ge (O_j - \alpha_+(D_j + 2)) k =: \mu_j k$.

Whenever $\mu > 0$ ($\mu = \mu_j^+$ for $v \ge 1$, $\mu = \mu_j$ for
all $v$), substituting $k < (z + \delta A + B' + \Lambda_j)/\mu$ into
(1) gives

$$P' < \left(1 + \frac{\alpha_+ r}{\mu}\right)(z + B' + \Lambda_j) + \alpha_+\left(1 + \frac{\delta_+ r}{\mu}\right) A,$$

giving $c_{0,\mathrm{C1}} = 1 + \frac{\alpha_+ r}{\mu}$ ($A = 0$) and
$c_{1,\mathrm{C1}} = 1 + \alpha_+ + \frac{\alpha_+^2 r}{\mu}$
(arbitrary $A \le z$, using $1 + \delta_+ = \alpha_+$), with error
coefficient $c_{0,\mathrm{C1}}$.

**Case 2 ($A + s + O_j(k + t) \ge P'$).**

- *Subcase 2a ($v \ge 1$):* Here $\Delta_U = 0$. Substituting (3) and
  (2) ($k \le (P' - A)/(r - 2)$) into (5) yields

  $$P' < z + B' + \alpha A + \frac{D_j + 1}{r - 2}(z + \delta A) + \gamma_2(P' - A) + \Lambda_j, \qquad \gamma_2 := \frac{\alpha + (D_j + 1)\left(\alpha + \frac{\delta}{r - 2}\right)}{r - 2}.$$

  Put $\gamma_2^+ := \frac{\alpha_+ + (D_j + 1)(\alpha_+ + \frac{\delta_+}{r - 2})}{r - 2} > \gamma_2$.
  When $\gamma_2^+ < 1$, we have $\frac{D_j + 2}{r - 2} < \frac{1}{\alpha_+} < 1$,
  so the $A$-coefficient
  $\alpha(1 - \frac{D_j + 2}{r - 2}) + \frac{D_j + 1}{r - 2}\delta(1 - \frac{1}{r - 2})$
  is positive, while for $A \le z$ the total $z$-coefficient is
  $1 + \alpha - \frac{\alpha}{r - 2} - \frac{D_j + 1}{(r - 2)^2}\delta < 1 + \alpha_+$.
  Dividing by $1 - \gamma_2 > 1 - \gamma_2^+$ yields
  $c_{0,\mathrm{C2}} := \frac{1 + (D_j + 1)/(r - 2)}{1 - \gamma_2^+}$
  and $c_{1,\mathrm{C2}} := \frac{1 + \alpha_+}{1 - \gamma_2^+}$.

- *Subcase 2b ($v < 1$):* Here $\max(\alpha k, k + t) = \alpha k$ and
  $\Delta_U \le \frac{m_1}{m_1 + 1}\delta k$. Substituting into (5) and
  using (2) yields

  $$P' < z + B' + \alpha A + \gamma_{2,<}(P' - A) + \Lambda_j, \qquad \gamma_{2,<} := \frac{\alpha(D_j + 2) + \frac{m_1}{m_1 + 1}\delta}{r - 2}.$$

  Put $\gamma_{2,<}^+ := \frac{\alpha_+(D_j + 2) + \frac{m_1}{m_1 + 1}\delta_+}{r - 2} > \gamma_{2,<}$.
  When $\gamma_{2,<}^+ < 1$, the $A$-coefficient $\alpha - \gamma_{2,<} > \delta > 0$
  and the $z$-numerator is $1 + \alpha - \gamma_{2,<} < 1 + \alpha_+$,
  giving $c_{0,\mathrm{C2},<} := \frac{1}{1 - \gamma_{2,<}^+}$ and
  $c_{1,\mathrm{C2},<} := \frac{1 + \alpha_+}{1 - \gamma_{2,<}^+}$.

## 5. Universal Certification for Parts (a) and (b)

**Part (a).** For every integer $r \in [r_{\min}, 2000]$ and
$j \in \{k_0, k_0 + 1\}$, exact rational arithmetic verifies
$\gamma_2^+ < 1$, $\mu_j^+ > 0$ (and $\gamma_{2,<}^+ < 1$, $\mu_j > 0$
for $r \ge r_{\min}^{\mathrm{all}}$) and computes the exact maxima over
Case 1 and Case 2. For all $r \ge 2001$,
$D_j + 1 = D_c 2^j \le \frac{D_c}{O_c}(r - 1 + \varepsilon_o) \le \frac{D_c}{O_c} r$
and $2^j \ge 2^{k_0} \ge \frac{r}{4 O_c}$, so
$\gamma_2^+(r) \le \frac{\alpha_+ + (D_c/O_c) r (\alpha_+ + \delta_+/(r - 2))}{r - 2}$
and
$\gamma_{2,<}^+(r) \le \frac{\alpha_+((D_c/O_c) r + 1) + \frac{m_1}{m_1 + 1}\delta_+}{r - 2}$
are strictly decreasing for $r \ge 2001$, while $\mu_j^+/r$ and
$\mu_j/r$ are strictly bounded below by their $r = 2001$ tail
expressions. Combining the finite check $r \in [r_{\min}, 2000]$ with
the $r = 2001$ tail bound certifies all six $(c_0, c_1)$ pairs for
every $r \ge r_{\min}$. At standard modulus $P' = P = d M \ge 500{,}000$
($M \ge 100, d \ge 5000, \beta \le d/10$),
$\frac{B' + \log_2(M + 2)}{P} \le \frac{1}{10 M} + \frac{2\lceil \log_2(M + 2) \rceil + 2}{5000 M} \le \frac{129}{125000} = 0.001032$,
certifying $z/P > (1 - \frac{129}{125000} c_0)/c_1$ (arbitrary $A, s$)
and $> (1 - \frac{129}{125000} c_0)/c_0$ ($A = s = 0$) in every row of
the table.

**Part (b).** Since $O_* > \alpha_+ D_*$, we have
$\frac{D_*}{O_*} \alpha_+ < 1$. Because
$D_j \le D_* b^j \le \frac{D_*}{O_*}(r - 1 + \frac{e_0}{b-1})$ and
$b^j \ge b^{k_0} > (r - 1)/(b^2 O_*)$, as $r \to \infty$ we have
$\gamma_2^+, \gamma_{2,<}^+ \le \frac{D_*}{O_*} \alpha_+ + O_F(1/r) < 1$
and $\mu_j / r \ge \frac{O_* - \alpha_+ D_*}{b^2 O_*} - O_F(1/r) > 0$.
Hence there exists $r_0(F) \ge \max(m_1 + 2, O_{k_{\min} + 1} + 1)$
above which Case 1 and Case 2 hold uniformly with $\Lambda_F(r) = O_F(\log r)$,
giving the additive-$B'$ bounds and hence $z \ge P/(2 c_1(F))$ for all
$M \ge M_1(F)$ at standard modulus $P' = d M$. $\square$
