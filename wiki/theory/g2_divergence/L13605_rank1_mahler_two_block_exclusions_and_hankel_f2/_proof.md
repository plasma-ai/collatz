---
name: theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/_proof
desc: |
  Self-contained proof of L13605: Collatz word identities, two-block
  2-adic reduction, universal rank-1 b-Mahler Padé lifting and
  Rational Root Theorem Wronskian nonvanishing, complementing morphism
  corollaries, explicit TM/PD/PF floors, and F_2 Hankel block induction.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-07T10:07:22Z
---

# theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/_proof

[[theory/g2_divergence/L13605_rank1_mahler_two_block_exclusions_and_hankel_f2/_index|..]]

***

Throughout, $T(x) = x/2$ for even $x$ and $T(x) = (3x + 1)/2$ for odd
$x$ on $\mathbb{Z}_{(2)}$, $\alpha = \log_2 3$,
$\alpha_- = 1054/665 < \alpha < 485/306 = \alpha_+$ (from
$2^{1054} < 3^{665}$ and $3^{306} < 2^{485}$), and for
$x_0 = p/s \in \mathbb{Z}_{(2)}$ in lowest terms ($s \ge 1, 2 \nmid s$),
$H(x_0) = \max(|p|, s)$. For $W \in \{0, 1\}^\lambda$ with $o$ ones,
$T_W^{\mathrm{sh}}(z) := T_W(z - 1) + 1 = (3^o z + J_W)/2^\lambda$,
where $J_\varepsilon = 0$, $J_{W \cdot 0} = J_W + 2^{|W|}$, and
$J_{W \cdot 1} = 3 J_W$.

## 1. Proof of (a) (Word Identities and Two-Block Reduction)

**Part (a.1).**
1. By induction on $\lambda$: $J_\varepsilon = 0 = 3^0(2^0 - 1)$. If
   $0 \le J_W \le 3^o(2^{\lambda - o} - 1)$, then
   $J_{W \cdot 1} = 3 J_W \le 3^{o+1}(2^{\lambda - o} - 1)$, and
   $J_{W \cdot 0} = J_W + 2^\lambda \le 3^o(2^{\lambda - o} - 1) + 3^o 2^{\lambda - o} = 3^o(2^{\lambda + 1 - o} - 1)$
   since $2^o \le 3^o$. Equality requires $o = 0$ at every appended
   `0`, i.e. $W = 0^{\lambda - o} 1^o$.
2. By induction on $\lambda$, for $z \in \mathbb{Z}_2$ the first
   $\lambda$ parity bits of $z - 1$ equal $W$ iff
   $T_W^{\mathrm{sh}}(z) \in \mathbb{Z}_2$. Since $2^\lambda - 3^o$ is
   odd and nonzero for $\lambda \ge 1$, the unique rational fixed point
   $z_W^* := J_W / (2^\lambda - 3^o) \in \mathbb{Z}_{(2)}$ has infinite
   parity word $W^\infty$.
3. If $U \ne V \in \{0, 1\}^\lambda$ have $o_U = o_V = o$, then
   $o \notin \{0, \lambda\}$ so $1 \le o \le \lambda - 1$ and
   $\lambda \ge 2$. If $J_U = J_V$, then $z_U^* = z_V^*$, forcing
   $U^\infty = V^\infty$ and $U = V$, contradiction.
4. Composing $T_A^{\mathrm{sh}}$ and $T_B^{\mathrm{sh}}$ gives
   $J_{AB} = 3^{o_B} J_A + 2^{|A|} J_B$ and
   $J_{BA} = 3^{o_A} J_B + 2^{|B|} J_A$. Subtracting yields

   $$J_{AB} - J_{BA} = (3^{o_B} - 2^{|B|}) J_A - (3^{o_A} - 2^{|A|}) J_B = (2^{|A|} - 3^{o_A})(2^{|B|} - 3^{o_B})(z_B^* - z_A^*).$$

   Hence $J_{AB} = J_{BA} \iff z_A^* = z_B^* \iff A^\infty = B^\infty \iff AB = BA$.

**Part (a.2).** Put $z_m := T^{m\lambda}(x_0) + 1 \in \mathbb{Z}_{(2)}$
($0 \le m \le M$) and $v := 2^\lambda / 3^o \in \mathbb{Q}_{>0} \setminus \{1\}$.
At each block $m$, $z_m + J_{W_m}/3^o = v z_{m+1}$. Multiplying by $v^m$
and summing over $0 \le m \le M - 1$ gives

$$z_0 + \sum_{m=0}^{M-1} \frac{J_{W_m}}{3^o} v^m = v^M z_M \in 2^{M\lambda} \mathbb{Z}_{(2)}.$$

Substitute $\Delta_a J_{W_m} = C_0 + C_1 f_m$ and
$\sum_{m=0}^{M-1} v^m = (1 - v^M)/(1 - v)$, multiply through by
$\Delta_a 3^o (1 - v) s = \Delta_a (3^o - 2^\lambda) s$, move the term
$-C_0 s v^M \in 2^{M\lambda} \mathbb{Z}_{(2)}$ to the right, and
multiply by the odd integer $3^o$:

$$q_R F_{<M}(v) - p_R \in 2^{M\lambda} \mathbb{Z}_{(2)}, \tag{1}$$

where $p_R = -3^o(\Delta_a(3^o - 2^\lambda)(p + s) + C_0 s)$ and
$q_R = C_1(3^o - 2^\lambda) s \ne 0$ (since $C_1 = J_V - J_U \ne 0$,
$3^o \ne 2^\lambda$, $s \ge 1$). Specializing $a_0 = +1, a_1 = -1$ and
negating both integers gives
$p_R = -3^o(2(3^o - 2^\lambda)(p + s) + (J_U + J_V) s)$ and
$q_R = (J_U - J_V)(3^o - 2^\lambda) s$.

## 2. Proof of (b) (Universal Rank-1 $b$-Mahler Exclusion)

Let $F(x) = \sum_{m \ge 0} f_m x^m \in \mathbb{Z}[\![x]\!] \setminus \mathbb{Q}(x)$
with $f_m \in \{a_0, a_1\}$ satisfy $D(x) F(x) = N(x) + E(x) F(x^b)$
($b \ge 2$, $2 \nmid D(0)$, $E(x) = x^{e_0} \tilde{E}(x)$,
$2 \nmid \tilde{E}(0)$). Put $r_D := \deg D$, $r_E := \deg E$,
$r_N := \deg N$ ($\deg 0 := -\infty$), $r_* := \max(r_D, r_E)$,
$\rho := \frac{r_*}{b - 1} + \frac{\max(0, r_N - r_*)}{b}$, and

$$d := \max\!\left(1,\; \left\lfloor \frac{\alpha_+ \rho - \frac{e_0}{b - 1}}{2 - \alpha_+} \right\rfloor + 1\right).$$

**Step 1 (Base Padé pair and nonzero Wronskian seed).** Requiring the
coefficients of $u^0, \dots, u^{2d}$ in $P_0(u) - F(u) A_0(u)$ to
vanish gives $2d + 1$ homogeneous linear equations over $\mathbb{Z}$ in
$2d + 2$ unknowns, yielding a nonzero integer solution $(P_0, A_0)$ of
degree $\le d$ with $P_0 - F A_0 = O(u^{2d+1})$. Necessarily
$A_0 \not\equiv 0$ (else $P_0 = O(u^{2d+1})$ forces $P_0 \equiv 0$).
Let $r := \operatorname{ord}_0(A_0) \le d$; then $u^r \mid P_0$.
Dividing both by $u^r$ gives $A_0(0) \ne 0$,
$d' := \max(\deg P_0, \deg A_0) \le d - r$, and finite exact vanishing
order $O := \operatorname{ord}_0(P_0 - F A_0) \ge 2d + 1 - r$ (finite
because $F \notin \mathbb{Q}(u)$). Setting $O_* := O + \frac{e_0}{b - 1}$
and $D_* := d' + \rho$, our choice of $d$ guarantees

$$O_* - \alpha_+ D_* \ge (2 - \alpha_+) d + (\alpha_+ - 1) r + 1 + \frac{e_0}{b - 1} - \alpha_+ \rho > 1 > 0. \tag{2}$$

Define
$\Delta(u) := (D(u) P_0(u) - N(u) A_0(u)) A_0(u^b) - E(u) P_0(u^b) A_0(u) \in \mathbb{Z}[u]$.
If $\Delta \equiv 0$, then $R := P_0 / A_0 \in \mathbb{Q}[\![u]\!]$
satisfies $D(u) R(u) = N(u) + E(u) R(u^b)$, so $G := R - F \not\equiv 0$
satisfies $D(u) G(u) = E(u) G(u^b)$ with $\operatorname{ord}_0(G) = O \ge 1$.
Taking $\operatorname{ord}_0$ gives $O = e_0 + b O \ge 2 O$,
contradiction. Hence $\Delta \not\equiv 0$. Write
$\Delta(u) = u^{r_\Delta} \tilde{\Delta}(u)$ ($\tilde{\Delta}(0) \ne 0$)
and set $k_{\min}(F) := \lfloor \log_b \max(1, v_2(\tilde{\Delta}(0))) \rfloor + 1$.

**Step 2 (Lifted Padé pairs and exact Wronskian).** Define
$\mathcal{D}_0 = \mathcal{E}_0 = 1$, $\mathcal{Q}_0 = 0$, and for
$k \ge 0$ (putting $u := x^{b^k}$):
$\mathcal{D}_{k+1} = \mathcal{D}_k D(u)$,
$\mathcal{E}_{k+1} = \mathcal{E}_k E(u)$,
$\mathcal{Q}_{k+1} = \mathcal{Q}_k D(u) + \mathcal{E}_k N(u)$.
By induction, $\mathcal{D}_k F = \mathcal{Q}_k + \mathcal{E}_k F(x^{b^k})$.
Setting $P^{(k)} := \mathcal{E}_k P_0(u) + \mathcal{Q}_k A_0(u)$ and
$A^{(k)} := \mathcal{D}_k A_0(u)$ gives:

1. $P^{(k)}(x) - F(x) A^{(k)}(x) = \mathcal{E}_k(x)(P_0(u) - F(u) A_0(u))$,
   of exact order $O_k := O_* b^k - \frac{e_0}{b - 1}$.
2. $\max(\deg P^{(k)}, \deg A^{(k)}) \le D_k := \lfloor D_* b^k \rfloor$
   (each summand $j$ of $\mathcal{Q}_k$ has degree
   $\le r_* \frac{b^k - 1}{b - 1} + (r_N - r_*) b^j \le \rho b^k$, and
   $\deg \mathcal{D}_k, \deg \mathcal{E}_k \le \rho b^k$).
3. Putting $L_* := \max(\|D\|_1, \|E\|_1, 1)$,
   $\|A^{(k)}\|_1 \le L_*^k \|A_0\|_1$ and
   $\|P^{(k)}\|_1 \le L_*^k(\|P_0\|_1 + k \|N\|_1 \|A_0\|_1)$.
4. In $W_k(x) := P^{(k)}(x) A^{(k+1)}(x) - P^{(k+1)}(x) A^{(k)}(x)$, the
   $\mathcal{Q}_k$ terms cancel identically, leaving
   $W_k(x) = \mathcal{D}_k(x) \mathcal{E}_k(x) \Delta(x^{b^k})$.

**Step 3 (Wronskian nonvanishing via Rational Root Theorem).** For
$v = 2^\lambda / 3^o$ ($\lambda \ge 2, o \ge 1$), every
$v^{b^i} = 2^{\lambda b^i} / 3^{o b^i}$ is positive with even reduced
numerator. Since $2 \nmid D(0)$ and $2 \nmid \tilde{E}(0)$, the Rational
Root Theorem gives $D(v^{b^i}) \ne 0$ and $\tilde{E}(v^{b^i}) \ne 0$
for all $i \ge 0$, so $\mathcal{D}_k(v) \mathcal{E}_k(v) \ne 0$. Any
root $v^{b^k}$ of $\tilde{\Delta}$ would force
$b^k \le \lambda b^k \le v_2(\tilde{\Delta}(0)) < b^{k_{\min}}$. Thus
$W_k(v) \ne 0$ for every $k \ge k_{\min}(F)$.

**Step 4 (Valuation vs. archimedean bound).** Set
$M_0(F) := O_{k_{\min} + 1}$. For $M \ge M_0(F)$, choose the largest
$k \ge k_{\min}$ with $O_{k+1} \le M$; then $O_{k+2} > M$ forces
$b^k > M / (b^2 O_*)$. Since $W_k(v) \ne 0$ and $q_R \ne 0$, some
$j \in \{k, k + 1\}$ satisfies
$I_j := 3^{o D_j}(q_R P^{(j)}(v) - p_R A^{(j)}(v)) \in \mathbb{Z} \setminus \{0\}$.
Since $O_j \le M$, $P^{(j)}(v) - F_{<M}(v) A^{(j)}(v) \in 2^{O_j \lambda} \mathbb{Z}_{(2)}$.
Combined with (1), $2^{O_j \lambda} \mid I_j$, so

$$2^{O_j \lambda} \le |I_j| \le \max(2^\lambda, 3^o)^{D_j}\bigl(|q_R| \|P^{(j)}\|_1 + |p_R| \|A^{(j)}\|_1\bigr). \tag{3}$$

Taking $\log_2$, using $D_j \le D_* b^j$, $O_j = O_* b^j - \frac{e_0}{b-1}$,
and $b^j \ge b^k > M/(b^2 O_*)$ gives

$$\log_2(|p_R| + |q_R|) + \log_2(\|P^{(j)}\|_1 + \|A^{(j)}\|_1) \ge \frac{O_* - \max(1, \alpha o/\lambda) D_*}{b^2 O_*} N - \frac{e_0}{b - 1} \lambda.$$

By (2), $c(F, o/\lambda) := \frac{O_* - \max(1, \alpha o/\lambda) D_*}{b^2 O_*} \ge c_-(F) := \frac{O_* - \alpha_+ D_*}{b^2 O_*} > 0$
for all $o/\lambda \in [0, 1]$, and
$c(F, o/\lambda) = c_+(F) := \frac{O_* - D_*}{b^2 O_*}$ when
$2^\lambda > 3^o$. Bounding $|p + s| \le 2 H(x_0)$, $s \le H(x_0)$
(giving $\log_2(|p_R| + |q_R|) \le \log_2 H(x_0) + K_0(F, U, V)$) and
$j \le \log_b(2 M / O_*)$ yields the stated linear floor, ruling out any
infinite orbit ending in $\phi_{U,V}(f)$ after any finite prefix.

**Complementing morphisms (Corollary).**
1. If $\sigma(0) = w, \sigma(1) = \overline{w}$ ($w \in \{0, 1\}^b$,
   $w_0 = 0$) has non-periodic fixed point $u = \sigma^\infty(0)$, then
   $f_m := (-1)^{u_m}$ satisfies $F(x) = E_w(x) F(x^b)$ with
   $E_w(x) = \sum_{r=0}^{b-1} (-1)^{w_r} x^r$, $D = 1$, $N = 0$,
   $D(0) = E_w(0) = 1$, and $F \notin \mathbb{Q}(x)$ (a bounded-integer
   power series is rational iff its coefficients are eventually
   periodic). The theorem applies directly to every equal-slope pair
   $(U, V)$, including `L9960` (`{110, 101}`) and `L9400`
   (`{1101110, 1110110}`).
2. If $w$ is balanced ($b/2$ zeros and $b/2$ ones), then for any
   non-commuting words $A, B \in \{0, 1\}^+$,
   $U := \phi_{A,B}(w)$ and $V := \phi_{A,B}(\overline{w})$ have equal
   length $\frac{b}{2}(|A| + |B|)$ and equal odd count
   $\frac{b}{2}(o_A + o_B)$, with $\phi_{A,B}(u) = \phi_{U,V}(u)$.
   Induction on $|A| + |B|$ shows that any relation
   $\phi_{A,B}(y) = \phi_{A,B}(z)$ with $y \ne z$ implies $AB = BA$:
   stripping any common prefix, assume $y$ starts with `0`, $z$ starts
   with `1`, and $|A| \le |B|$; if $|A| = |B|$ then $A = B$, while if
   $|A| < |B|$ then $B = A B'$ and $\phi_{A,B} = \phi_{A,B'} \circ \psi$
   for the injective morphism $\psi(0) = 0, \psi(1) = 01$, giving
   $A B' = B' A$ and $AB = BA$. Applying this to $y = w \ne \overline{w} = z$
   gives $U \ne V$, so part (1) applies to $(U, V)$ — in particular
   excluding Thue–Morse on `L1206` ($\lambda = 37, o = 24$ for
   $U = AB, V = BA$).

## 3. Proof of (c) (Explicit Zero-$O(\cdot)$ Floors for TM, PD, and PF)

Put $u := x^{2^k}$ for each $k \ge 0$. Each sequence admits explicit
cancelled-denominator integer pairs $(P^{(k)}, A^{(k)})$ of degree
$D_k = D_c 2^k - 1$, exact vanishing order $O_k = O_c 2^k - \varepsilon_o$,
$\|A^{(k)}\|_1 = 2$, and exact factorized Wronskian $W_k(x)$
nonvanishing at every $v \in \mathbb{Q}_{>0} \setminus \{1\}$ for all
$k \ge 0$:

- **TM ($D_c = 3, O_c = 6, \varepsilon_o = 0$):** With
  $F_k(x) := \prod_{i=0}^{k-1}(1 - x^{2^i})$, set
  $P^{(k)} := F_k(x)(1 - 2 u^2)$ and $A^{(k)} := 1 + u$. Disjoint
  supports give $D_k = 3 \cdot 2^k - 1$ and $\|P^{(k)}\|_1 = 3 \cdot 2^k$;
  $(1 - 2 u^2) - F_{\mathrm{TM}}(u)(1 + u) = -2 u^6 + O(u^7)$ gives
  $O_k = 6 \cdot 2^k$; and $W_k(x) = -2 x^{6 \cdot 2^k} F_k(x) \ne 0$
  at $v > 0, v \ne 1$.

- **PD ($D_c = 6, O_c = 12, \varepsilon_o = 1$):** Put $Q_0 := 0$ and
  $Q_k(x) := \sum_{m=0}^{2^k - 2} f_m x^m = \sum_{j=0}^{k-1} (-1)^j x^{2^j - 1} \frac{1 - x^{2^k}}{1 - x^{2^{j+1}}}$
  ($\|Q_k\|_1 = 2^k - 1$, satisfying
  $(1 - u) F_{\mathrm{PD}}(x) = Q_k(x) + (-1)^k x^{2^k - 1}(1 - u) F_{\mathrm{PD}}(u)$).
  Set $P^{(k)} := (-1)^k x^{2^k - 1}(1 - u)(2 u^4 + 2 u^3 + 1) + Q_k(x)(1 + u)$
  and $A^{(k)} := 1 - u^2$. Then $D_k = 6 \cdot 2^k - 1$,
  $O_k = 12 \cdot 2^k - 1$, $\|P^{(k)}\|_1 \le 2^{k+1} + 4$, and
  $W_k(x) = -2 (-1)^k x^{12 \cdot 2^k - 1}(1 - x^{2^{k+1}}) \ne 0$ at
  $v \in \mathbb{Q}_{>0} \setminus \{1\}$.

- **PF ($D_c = 6, O_c = 10, \varepsilon_o = 1$):** Put $R_0 := 0$ and
  $R_k(x) := \sum_{j=0}^{k-1} x^{2^j - 1} \frac{1 - x^{2^{k+1}}}{1 + x^{2^{j+1}}}$
  ($\|R_k\|_1 = 2^{k+1} - 2$, satisfying
  $(1 - u^2) F_{\mathrm{PF}}(x) = R_k(x) + x^{2^k - 1}(1 - u^2) F_{\mathrm{PF}}(u)$).
  Set $P^{(k)} := x^{2^k - 1}(1 - u^2)(2 u^3 + u + 1) + R_k(x)(1 + u^2)$
  and $A^{(k)} := 1 - u^4$. Then $D_k = 6 \cdot 2^k - 1$,
  $O_k = 10 \cdot 2^k - 1$, $\|P^{(k)}\|_1 \le 4 \cdot 2^k + 2$, and
  $W_k(x) = -2 x^{10 \cdot 2^k - 1}(1 - x^{2^{k+1}})(1 - x^{4 \cdot 2^k}) \ne 0$
  at $v \in \mathbb{Q}_{>0} \setminus \{1\}$.

For $M \ge O_1$ ($12$ for TM, $23$ for PD, $19$ for PF), let $k \ge 0$
be largest with $O_{k+1} \le M$. Then $4 O_c 2^k > M$ and
$2^{k+1} \le (M + \varepsilon_o)/O_c$. Picking $j \in \{k, k + 1\}$
with $I_j \ne 0$, (3) gives

$$(O_c 2^j - \varepsilon_o)\lambda - (D_c 2^j - 1)\max(\lambda, \alpha o) \le \log_2\bigl(|q_R|\|P^{(j)}\|_1 + |p_R|\|A^{(j)}\|_1\bigr).$$

Since $\varepsilon_o \in \{0, 1\}$ and $\max(\lambda, \alpha o) \ge \lambda$,
the left side strictly exceeds
$\frac{O_c - D_c \max(1, \alpha o/\lambda)}{4 O_c} N$. On the right,
$\|P^{(j)}\|_1 \le L_{\max}(M)$ with $L_{\max}(M) = M/2$ (TM),
$(M + 25)/6$ (PD), $(2 M + 12)/5$ (PF), all exceeding $\|A^{(j)}\|_1 = 2$.
This yields the three explicit floors; substituting $\alpha < \alpha_+$
certifies every stated rational slope.

## 4. Proof of (d) ($\mathbb{F}_2$ Hankel Nonvanishing)

Put $t_m := s_2(m) \bmod 2 \in \mathbb{F}_2$, $f_m = 1 - 2 t_m$, and
$u_m := t_{m+1} + t_m \equiv 1 + v_2(m + 1) \pmod 2$. Subtracting row
$0$ of $H_n^{\mathrm{TM}}$ from rows $i \ge 1$ and factoring $(-2)$
from those $n - 1$ rows gives
$\det(H_n^{\mathrm{TM}})/(-2)^{n-1} = \det(\widetilde{M}_n)$ with
$\widetilde{M}_n[0, j] = 1 - 2 t_j$ and
$\widetilde{M}_n[i, j] = t_{i+j} - t_j$ ($i \ge 1$). Reducing modulo
$2$ yields $\det(H_n^{\mathrm{TM}})/2^{n-1} \equiv \det(M_n) \pmod 2$,
where $M_n \in \mathbb{F}_2^{n \times n}$ has $M_n[0, j] = 1$ and
$M_n[i, j] = t_{i+j} + t_j$ ($i \ge 1$). Base cases:
$M_1 = O_1 = (1)$. Three $\mathbb{F}_2$ identities establish
$\det(M_n) = \det(O_n) = 1$ for all $n \ge 1$ by strong induction:

1. **$\det(M_n) = \det(M_p) \det(O_q)$ ($n \ge 2$, $p = \lceil n/2 \rceil$, $q = \lfloor n/2 \rfloor$):**
   Add column $2c$ to column $2c + 1$ ($0 \le c < q$). Using
   $t_{2k} = t_k$ and $t_{2k+1} = t_k + 1$, row $0$ and even rows $2a$
   give $0$ in column $2c + 1$, while odd row $2b + 1$ gives
   $t_{b+c+1} + t_{b+c} = u_{b+c}$. Reordering into even then odd
   indices produces a block lower-triangular matrix with diagonal
   blocks $M_p$ and $O_q$.

2. **$\det(O_{2m}) = \det(O_m)$ ($m \ge 1$):** Since $u_{2k} = 1$ and
   $u_{2k+1} = 1 + u_k$, partitioning $O_{2m}$ into even and odd
   indices gives $\begin{pmatrix} J_m & J_m + O_m \\ J_m + O_m & J_m \end{pmatrix}$.
   Adding the top $m$ rows to the bottom $m$ rows and the left $m$
   columns to the right $m$ columns gives
   $\begin{pmatrix} J_m & O_m \\ O_m & 0 \end{pmatrix}$, whose
   $\mathbb{F}_2$-determinant is $\det(O_m)^2 = \det(O_m)$.

3. **$\det(O_{2m+1}) = \det(M_{m+1})$ ($m \ge 1$):** Partitioning
   $O_{2m+1}$ into $m + 1$ even and $m$ odd indices gives
   $\begin{pmatrix} J_{m+1,m+1} & J_{m+1,m} + U \\ J_{m,m+1} + U^T & J_{m,m} \end{pmatrix}$
   with $U[\beta, \gamma] = u_{\beta + \gamma}$. Adding the first $m$
   rows to the last $m$ rows and the first $m$ columns to the last $m$
   columns yields $\begin{pmatrix} \mathbf{1}\mathbf{1}^T & U \\ U^T & 0 \end{pmatrix}$.
   Bordering by a leading $1$ row/column gives
   $X := \begin{pmatrix} 1 & \mathbf{1}^T & 0 \\ \mathbf{1} & 0 & U \\ 0 & U^T & 0 \end{pmatrix}$:
   adding $\mathbf{1} \times (\text{row } 0)$ to the middle block shows
   $\det(X) = \det(O_{2m+1})$, while moving row $0$ and column $0$ to
   the ends gives $\begin{pmatrix} 0 & A \\ A^T & E \end{pmatrix}$ with
   square block $A := [U \mid \mathbf{1}_{m+1}]$ and
   $E = \mathrm{diag}(0_m, 1)$, whose $\mathbb{F}_2$-determinant is
   $\det(A)^2 = \det(A)$. In $A^T$, row $m$ is $\mathbf{1}^T$ and row
   $r < m$ is $u_{r+b} = t_{r+b+1} + t_{r+b}$; replacing row $r$ by
   $\sum_{i=0}^r \mathrm{row}_i$ telescopes to $t_{r+1+b} + t_b$,
   giving $M_{m+1}$ up to row permutation. Hence
   $\det(O_{2m+1}) = \det(A) = \det(M_{m+1})$. $\square$
