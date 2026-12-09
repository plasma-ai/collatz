---
name: theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_proof
desc: |
  Complete elementary proof of L13718: self-contained linear all-odd-q
  seed bound (> 0.2074 N for even m' >= 88, N' >= 2^999), dual-use
  quadratic Pade recursion giving unrestricted log_2 H > 0.21921 N,
  degree-16 ten-contact Hasse-derivative Pade construction and Hensel
  discriminant density bound giving log_2 H > 0.30005 N outside
  < 2^(-0.0003 h) projective classes, and exact 3-adic odd-step halving
  giving log_2 H > 0.3025 N for v_3(q) >= floor(3 N / 25).
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_proof

[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|..]]

***

## Standing notation and grid encoding

Set $\alpha := \log_2 3 = 1.58496250...$, $\delta := \alpha - 1 = 0.58496250...$,
and $z := 2/3$. For a reduced positive odd-denominator rational $a/q$
($\gcd(a, q) = 1$, $q \ge 1$ odd), put $P := a + q$ and $H := \max(a, q)$
(so $q < P \le 2 H$). Consider an $N$-step shortcut orbit with $E$ even
steps at positions $0 \le p_0 < p_1 < \dots < p_{E-1} < N$ aligned to a
grid of $m$ cells of stride $h := N / m$: there exist integers
$0 \le \ell_i \le m$ such that $|p_i - \lfloor h \ell_i \rfloor| \le R$.
Under the main hypothesis of the theorem ($N \ge 2^{1000}$, $100 \mid m$,
$m \ge 100$, $h \ge 2^{20}(E + \log_2 N + 8)$, $|p_i - h \ell_i| \le h/65536$),
we have $R \le \lfloor h / 65536 \rfloor + 1$ and
$h \ge 2^{20} \cdot 1008 > 10^9 > 2^{29}$.

Put $W_j := z^{\lfloor h j \rfloor}$ and $B_0 := 6^R$. Clearing the local
alignment shifts in the exact $N$-step shortcut entrance identity
$P + q \sum_{i=0}^{E-1} 3^i z^{p_i} \in 2^N \mathbb{Z}_{(2)}$ (from
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
and
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]])
writes

$$V := Z + S(1) \in 2^N \mathbb{Z}_{(2)}, \qquad Z := \frac{B_0 P}{q}, \qquad S(X) = \sum_{j=0}^m s_j W_j X^j,$$

where

$$s_j := \sum_{\ell_i = j} B_0 3^i z^{p_i - \lfloor h j \rfloor} \in \mathbb{Z}_{\ge 0}.$$

Each summand with $u := p_i - \lfloor h j \rfloor$ ($|u| \le R$) is the
positive integer $2^{R + u} 3^{R + i - u} \le 3^{2 R + i}$. Because each
even step $0 \le i < E$ contributes once to the sum over all $j$, the
weighted $\ell^1$ norm $\|S\|_W := \sum_{j=0}^m |s_j|$ satisfies

$$\|S\|_W \;=\; \sum_{j=0}^m s_j \;\le\; \sum_{i=0}^{E-1} 3^{2 R + i} \;=\; \frac{9^R (3^E - 1)}{2}$$

for $E > 0$ (and $S \equiv 0$ if $E = 0$). Writing
$M_S := \max(1, \|S\|_W)$, whenever $R \le h/65536 + 2$ and
$h \ge 2^{20}(E + \log_2 N + 8)$ with $N \ge 2^{999}$ (so $h > 10^9$), we
have $V \ge Z > 1$ and

$$\log_2 M_S \;\le\; 2\alpha R + \alpha E \;\le\; \left(\frac{2\alpha}{65536} + \frac{\alpha}{2^{20}} + \frac{4\alpha}{10^9}\right) h \;<\; 0.00005\, h.$$

For any two polynomials $A(X) = \sum_i a_i W_i X^i$ and
$B(X) = \sum_j b_j W_j X^j$ written in the weighted basis $\{W_j X^j\}$,
set $\|A\|_W := \sum_i |a_i|$. Since
$\lfloor h i \rfloor + \lfloor h j \rfloor \in \{\lfloor h(i + j) \rfloor - 1, \lfloor h(i + j) \rfloor\}$,
the carry factor $W_i W_j / W_{i + j} \in \{1, 3/2\}$, whence
$\|A B\|_W \le \frac{3}{2}\|A\|_W \|B\|_W$.

---

## Seed lemma: unrestricted linear finite-grid floor `> 0.2074 N`

**Lemma (unrestricted all-odd-$q$ linear floor).** *Suppose an $N'$-step
shortcut orbit of a reduced positive odd-denominator rational $a/q$
($\gcd(a, q) = 1$, $q \ge 1$ odd, including $3 \mid q$) satisfies
$N' \ge 2^{999}$, $m' \ge 88$ even,
$h' := N' / m' \ge 2^{20}(E' + \log_2 N' + 8)$, and
$|p'_i - \lfloor h' \ell'_i \rfloor| \le R' \le \lfloor h'/65536 \rfloor + 2$
for integers $0 \le \ell'_i \le m'$. Then*

$$\log_2 H(a/q) \;>\; \frac{1037}{5000} N' \;=\; 0.2074\, N'.$$

*Proof.* Set $W_j := z^{\lfloor h' j \rfloor}$, $B_0 := 6^{R'}$, and
$S(X) = \sum_{j=0}^{m'} s_j W_j X^j$ as above, so
$B_0 P + q S(1) \in 2^{N'} \mathbb{Z}_{(2)}$. Put

$$J \;:=\; \max\bigl\{4,\; B_0,\; 1 + 3(m' + 1)\max(1, \|S\|_W)\bigr\}.$$

Since $m' < N'$, $\log_2(m' + 1) \le h'/2^{20}$, $R' \le h'/65536 + 2$,
and $h' > 10^9$, we have
$\log_2 J / h' \le 2\alpha/65536 + (\alpha + 1)/2^{20} + 10/10^9 < 0.000051 < 1/13000$.
Set

$$D_0 := \left\lfloor \frac{12501 m'}{25000} \right\rfloor, \qquad b_0 := D_0 + 1, \qquad r_0 := m' - b_0, \qquad t_0 := \left\lceil \frac{r_0}{b_0 - r_0} \right\rceil, \qquad K_0 := J^{t_0}.$$

Since $b_0 > 12501 m'/25000$ and $m'$ is even, the even integer
$b_0 - r_0 = 2 b_0 - m'$ satisfies $b_0 - r_0 \ge 2$, while
$r_0 / (b_0 - r_0) < 12499/2$ gives $t_0 \le 6250$, and $r_0 < m'/2$ gives
$t_0 \le \lceil (m'/2 - 1)/2 \rceil \le m'/4$, so
$(t_0 + 1)/m' \le 1/4 + 1/m' < 1/4 + 2/88$.

For each integer vector $c \in \{0, \dots, K_0\}^{b_0}$, form
$A(X) := 2 \sum_{j=0}^{D_0} c_j W_j X^j$. Every coefficient of
$S(X) A(X)$ at index $i \in \{D_0 + 1, \dots, m' - 1\}$, divided by $W_i$,
is a nonnegative integer (as $2 W_{i - j} W_j / W_i \in \{2, 3\}$) bounded
by $3 b_0 \|S\|_W K_0 \le (J - 1) K_0$, hence takes at most $J K_0$ values.
Because $(K_0 + 1)^{b_0} > K_0^{b_0} = J^{t_0(b_0 - r_0) + t_0 r_0} \ge J^{r_0 + t_0 r_0} = (J K_0)^{r_0}$,
the pigeonhole principle yields a nonzero difference
$c \in [-K_0, K_0]^{b_0} \setminus \{0\}$ such that
$S(X) A(X) \equiv B(X) \pmod{X^{m'}}$ with $B := (S A)_{\le D_0}$, whose
weighted integer coefficients satisfy $|b_i| \le J K_0$.

Let $v \in \{0, \dots, D_0\}$ be the smallest index with $c_v \ne 0$, and
set $A'(1) := W_v^{-1} A(1)$ and $B'(1) := W_v^{-1} B(1)$. Since
$W_{i + j} / W_i \le \frac{3}{2} z^{h' j}$ for $j \ge 1$ and
$\log_2(3 J K_0) / h' \le 6251/13000 + o(1) < 0.481 < \delta$ with
$h' > 10^9$, the tail satisfies
$\frac{3 J K_0 z^{h'}}{1 - z^{h'}} < 1$. Hence:

- $A'(1) = 2 c_v + \sum_{j = v + 1}^{D_0} 2 c_j (W_j / W_v)$ has the exact
  same sign as $c_v$ (since $|2 c_v| \ge 2$ and its tail has magnitude $< 1$)
  and satisfies $|A'(1)| \le 2 K_0 + 1 \le 3 K_0$.
- Either $B \equiv 0$ (which includes $S \equiv 0$ and the case $v + u_0 > D_0$),
  so $B'(1) = 0$; or $B \not\equiv 0$, in which case letting $u_0$ be the
  smallest index with $s_{u_0} > 0$, the leading weighted coefficient of $B$
  at index $v + u_0 \le D_0$ is
  $b_{v + u_0} = 2(W_{u_0} W_v / W_{v + u_0}) s_{u_0} c_v$, an integer of
  magnitude $\ge 2$ having the exact same sign as $c_v$. Factoring out
  $W_{v + u_0} / W_v \in (0, 1]$ shows that $B'(1)$ also has the same sign
  as $c_v$ and $|B'(1)| \le J K_0 + 1 \le 2 J K_0$.

Because $B_0 P > 0$ and $q > 0$, the quantity
$D_q := B_0 P A'(1) + q B'(1)$ is a sum of two terms of matching sign with
the first nonzero, so $D_q \ne 0$ unconditionally (even when $3 \mid q$),
and using $B_0 \le J$ and $q < P \le 2 H$ gives
$|D_q| \le 3 K_0 B_0 P + 2 J K_0 q < 6 J K_0 P \le 12 J K_0 H$.

Rewriting $D_q = W_v^{-1}\bigl((B_0 P + q S(1)) A(1) - q(S A - B)(1)\bigr)$:
the first term lies in $2^{N'} \mathbb{Z}_{(2)}$ because
$W_v^{-1} A(1) \in \mathbb{Z}_{(2)}$, while every degree $i \ge m'$ term in
$W_v^{-1}(S A - B)(1)$ carries a factor $2 W_{i - j} W_j / W_v$ of $2$-adic
valuation $1 + \lfloor h'(i - j) \rfloor + \lfloor h' j \rfloor - \lfloor h' v \rfloor \ge \lfloor h' i \rfloor - \lfloor h' v \rfloor \ge N' - \lfloor h' v \rfloor$.
Multiplying $D_q$ by $3^{\lfloor h' D_0 \rfloor - \lfloor h' v \rfloor}$
clears all denominators, producing a nonzero integer divisible by
$2^{N' - \lfloor h' v \rfloor}$. Therefore

$$2^{N' - \lfloor h' v \rfloor} \;\le\; 3^{\lfloor h' D_0 \rfloor - \lfloor h' v \rfloor} \cdot 12 J K_0 H \;\Longrightarrow\; 2^{N'} \;\le\; (2/3)^{\lfloor h' v \rfloor} 3^{\lfloor h' D_0 \rfloor} \cdot 12 J K_0 H \;\le\; 3^{h' D_0} \cdot 12 J K_0 H.$$

Taking $\log_2$ and dividing by $N' = m' h'$ with $\alpha < 317/200$,
$D_0 / m' \le 12501/25000$, $(t_0 + 1)/m' \le 1/4 + 2/88$,
$\log_2 J / h' < 1/13000$, and $\log_2 12 < 5$ gives

$$\frac{\log_2 H}{N'} \;\ge\; 1 - \frac{317}{200}\cdot\frac{12501}{25000} - \frac{1/4 + 2/88}{13000} - \frac{5}{2^{999}} \;>\; \frac{1037}{5000} \;=\; 0.2074.$$

$\square$

---

## Proof of (a): unrestricted all-odd-$q$ slope `> 0.21921 N`

Fix the constants

$$K := 0.55 < \delta, \qquad b := 1.584963 > \alpha > 1.584960 =: a_0, \qquad d_0 := 0.584960 < \delta,$$

$$\lambda := 1 + \frac{0.00012}{K}, \qquad C := (K + 0.003)\left(1 + \frac{b}{d_0}\right).$$

Suppose an incumbent unrestricted lower bound $\log_2 H > X N$ holds for
every orbit satisfying the main grid hypotheses ($N \ge 2^{1000}$,
$100 \mid m$, $m \ge 100$), with $X \in [0.2074, 0.22)$ — starting from
$X_0 = 0.2074$ supplied by the Seed Lemma above. Define the integer cutoffs

$$\ell := \left\lfloor \frac{m X - C}{b} \right\rfloor, \qquad t := \lfloor \lambda(m - \ell - 1) - 2\ell - 2 \rfloor + 1, \qquad D := t + \ell.$$

Because $C < 2.052$, $X \in [0.2074, 0.22)$, and $m \ge 100$, we have
$0.11 m < \ell < 0.14 m$, $t > 0.54 m \ge 54$, and
$D = t + \ell \le \lambda m - (\lambda + 1)\ell - \lambda - 1 < 0.79 m < m$,
so $1 \le \ell < t < D < m$.

Put $U := \lfloor 2^{K h} \rfloor$. For every choice of integer digits
$u_j \in \{0, \dots, U\}$ ($0 \le j \le D$) and $v_j \in \{0, \dots, U\}$
($t \le j \le D$), form the polynomials of uniform $X$-degree at most $D$:

$$P_2(X) := 4 \sum_{j=0}^D u_j W_j X^j, \qquad L(X) := 4 \sum_{j=t}^D v_j W_j X^j,$$

$$P_1(X) := L(X) - \bigl(2 P_2(X) S(X)\bigr)_{< t}, \qquad P_0(X) := -\bigl(P_1(X) S(X) + P_2(X) S(X)^2\bigr)_{\le D},$$

and $F(X, Y) := P_0(X) + P_1(X) Y + P_2(X) Y^2$. Here $(Q)_{< t}$ and
$(Q)_{\le D}$ denote truncation of $Q(X)$ to powers $X^j$ with $j < t$ and
$j \le D$ respectively. Put $G_0(X) := F(X, S(X))$ and
$G_1(X) := \partial_Y F(X, S(X)) = P_1(X) + 2 P_2(X) S(X)$. By
construction:

1. $\deg_X P_0, \deg_X P_1, \deg_X P_2 \le D$.
2. $G_1(X) = L(X) + (2 P_2(X) S(X))_{\ge t}$, so $\operatorname{ord}_X G_1 \ge t$ automatically.
3. $\operatorname{ord}_X G_0 \ge D + 1$ automatically.
4. Because each single product $W_a W_b / W_{a + b} \in \{1, 3/2\}$
   introduces at most a denominator $2$ and each triple product at most
   $4$, the factor $4$ in $P_2$ and $L$ ensures that every weighted
   coefficient of $P_2, L, P_1, P_0, G_1, G_0$ is an integer.

Using $\|P_2\|_W \le 4(D + 1) U$, $\|L\|_W \le 4(\ell + 1) U$, and
$\|A B\|_W \le \frac{3}{2}\|A\|_W \|B\|_W$, we obtain
$\|P_1\|_W \le \|L\|_W + 3 \|P_2\|_W M_S \le 16(D + 1) U M_S$ and

$$\|P_1 S + P_2 S^2\|_W \;\le\; \frac{3}{2}\|P_1\|_W M_S + \frac{9}{4}\|P_2\|_W M_S^2 \;\le\; 33(D + 1) U M_S^2.$$

In particular, each of the $m - \ell - 1$ high-degree integer rows
$j \in \{D + 1, \dots, m + t - 1\}$ of $G_0(X)$ lies in an integer
interval of length at most $33(D + 1) U M_S^2$, hence takes at most
$1 + 33(D + 1) U M_S^2 < 34(m + 1) M_S^2 \cdot 2^{K h}$ values. Because
$\log_2 M_S < 0.00005 h$ and $\log_2(34(m + 1)) \le 6 + \log_2 N \le h / 2^{19}$,
each such row takes strictly fewer than $2^{(K + 0.00012) h}$ integer values.
There are $(D + 1) + (\ell + 1) = t + 2\ell + 2$ free integer digits, each
with $U + 1 > 2^{K h}$ choices, and by definition of $t$,

$$(t + 2\ell + 2) K \;>\; \lambda K (m - \ell - 1) \;=\; (K + 0.00012)(m - \ell - 1).$$

By the pigeonhole principle, two distinct choices of $(u, v)$ agree on
all $m - \ell - 1$ high rows $D + 1 \le j < m + t$. Subtracting them
yields a pair $(P_2, L) \ne (0, 0)$ with integer digits
$|u_j|, |v_j| \le U \le 2^{K h}$ (satisfying the same weighted norm bounds)
such that $\operatorname{ord}_X G_0 \ge m + t$ and
$\operatorname{ord}_X G_1 \ge t$.

Now assume for contradiction that $H \le 2^{Y N}$. Expanding
$F(1, -Z) = F(1, S(1) - V)$ around $S(1)$ gives the exact identity

$$F(1, -Z) \;=\; G_0(1) - V G_1(1) + V^2 P_2(1).$$

Because $v_2(V) \ge N$, $t < m$, $P_2(1) \in \mathbb{Z}_{(2)}$, and every
weighted coefficient of $G_0$ (at indices $j \ge m + t$) and $G_1$ (at
indices $j \ge t$) is an integer, we have
$v_2(G_0(1)) \ge \lfloor h(m + t) \rfloor = N + \lfloor h t \rfloor$,
$v_2(V G_1(1)) \ge N + \lfloor h t \rfloor$, and
$v_2(V^2 P_2(1)) \ge 2 N > N + \lfloor h t \rfloor$. Thus
$v_2(F(1, -Z)) \ge N + \lfloor h t \rfloor$. On the other hand, setting
$C_D := 3^{\lfloor h D \rfloor}$ clears every denominator in
$C_D q^2 F(1, -Z) \in \mathbb{Z}$. Using $q < P \le 2 H$ and the weighted
norm bounds above,

$$|q^2 F(1, -Z)| \;\le\; q^2 \|P_0\|_W + q B_0 P \|P_1\|_W + B_0^2 P^2 \|P_2\|_W \;\le\; 212(D + 1) M_S^2 B_0^2 \cdot 2^{K h} H^2.$$

Since $\log_2(212(D + 1) M_S^2 B_0^2) / h < 0.00019 < 0.002 - 1/h$, we
obtain $|C_D q^2 F(1, -Z)| < 3^{h D} H^2 2^{(K + 0.002) h - 1}$. Whenever

$$2 Y \;<\; 1 + \frac{t}{m} - \frac{b(t + \ell)}{m} - \frac{K + 0.002}{m},$$

the integer $C_D q^2 F(1, -Z)$ has magnitude strictly below
$2^{h(m + t) - 1} \le 2^{N + \lfloor h t \rfloor}$ while being divisible by
$2^{N + \lfloor h t \rfloor}$, forcing $F(1, -Z) = 0$.

We eliminate both possibilities for $P_2$:

- **Case 1: $P_2 \equiv 0$.** Then $L \not\equiv 0$, $P_1 = L$, $G_1 = L$,
  and $F(1, -Z) = 0$ becomes $V L(1) = G_0(1)$. Let $j_0 \in \{t, \dots, D\}$
  be the smallest index with $v_{j_0} \ne 0$. Since $K = 0.55 < \delta$ and
  $h > 10^9$, the real tail bound
  $4 \cdot 2^{K h} \cdot \frac{3}{2} z^h / (1 - z^h) < 1$ gives
  $|L(1)| \ge 3 W_{j_0} \ge 3 W_D$, so $|V L(1)| > 3 W_D$ (as $V > 1$).
  Meanwhile $G_0 = (L S)_{\ge m + t}$ obeys
  $|G_0(1)| \le \|L S\|_W W_{m + t} < 2^{(K + 0.001) h} \cdot \frac{3}{2} \cdot 2^{-\delta h(m - \ell)} W_D < W_D$
  (as $m - \ell > 85$), contradicting $V L(1) = G_0(1)$.

- **Case 2: $P_2 \not\equiv 0$.** Let $j_0 \in \{0, \dots, D\}$ be the
  **smallest** index with $u_{j_0} \ne 0$. Put $x := N^{-1} \log_2 Z > 0$
  and $y := N^{-1} \log_2 q \ge 0$.
  1. *Real first-digit dominance (upper bound on $x$):* As in Case 1,
     $|P_2(1)| \ge 3 W_{j_0}$, while
     $|G_1(1)| \le 16(D + 1) M_S 2^{K h} W_t < 2^{(K + 0.001) h} W_t$ and
     $|G_0(1)| \le 33(D + 1) M_S^2 2^{K h} W_{m + t} < 2^{(K + 0.001) h} W_t$.
     From $V^2 P_2(1) = V G_1(1) - G_0(1)$ and $V \ge Z > 1$,
     $$Z \;\le\; V \;\le\; \frac{|G_1(1)| + |G_0(1)| / V}{|P_2(1)|} \;<\; 2^{(K + 0.001) h} \frac{W_t}{W_{j_0}} \;<\; \frac{3}{2}\cdot 2^{(K + 0.001) h + \delta h(j_0 - t)},$$
     where we used $\lfloor h t \rfloor - \lfloor h j_0 \rfloor > h(t - j_0) - 1$
     (valid for every $j_0 \in \{0, \dots, D\}$, both $j_0 < t$ and $j_0 \ge t$).
     Thus
     $$x \;\le\; \delta \frac{j_0 - t}{m} + \frac{K + 0.003}{m}.$$
  2. *Odd reduced-denominator divisibility (upper bound on $y$, valid even when $3 \mid q$):*
     Since $\gcd(a, q) = 1$ implies $\gcd(P, q) = 1$, writing
     $q' := q / \gcd(q, B_0)$ puts $-Z = -(B_0 P / \gcd(q, B_0)) / q'$ in
     lowest terms with $q'$ **odd**. Because $-Z$ is a rational root of the
     integer quadratic $C_D P_2(1) Y^2 + C_D P_1(1) Y + C_D P_0(1) = 0$,
     the Rational Root Theorem gives $q' \mid C_D P_2(1)$. Every term
     $j \ge j_0$ of
     $C_D P_2(1) = 4 \sum_{j = j_0}^D u_j 2^{\lfloor h j \rfloor} 3^{\lfloor h D \rfloor - \lfloor h j \rfloor}$
     is divisible by $2^{\lfloor h j_0 \rfloor}$, and $P_2(1) \ne 0$, so
     $N_2 := C_D P_2(1) / 2^{\lfloor h j_0 \rfloor}$ is a nonzero integer.
     Because $q'$ is odd, $q' \mid N_2$, whence
     $$q' \;\le\; |N_2| \;=\; 3^{\lfloor h D \rfloor - \lfloor h j_0 \rfloor} W_{j_0}^{-1} |P_2(1)| \;\le\; 3^{h(D - j_0) + 1} \cdot 5 \cdot 2^{K h}.$$
     Restoring $q = \gcd(q, B_0) q' \le B_0 |N_2|$ with
     $\log_2(15 B_0) / h < 0.00005 < 0.003$ yields
     $$y \;\le\; \alpha \frac{D - j_0}{m} + \frac{K + 0.003}{m}.$$
  3. *Eliminating $j_0$:* Multiplying the $x$-bound by $\alpha / \delta > 1$
     and adding the $y$-bound cancels $j_0$ identically (using $D - t = \ell$,
     $x > 0$, $H < P \le q Z$, $\alpha < b$, $\delta > d_0$):
     $$\frac{\log_2 H}{N} \;<\; x + y \;<\; \frac{\alpha}{\delta} x + y \;\le\; \frac{\alpha \ell}{m} + \frac{K + 0.003}{m}\left(1 + \frac{\alpha}{\delta}\right) \;<\; \frac{b \ell + C}{m} \;\le\; X,$$
     contradicting the incumbent lower bound $\log_2 H > X N$.

Therefore $\log_2 H > Y N$ whenever the specialization inequality holds.
Setting $c_1 := (b - 1)(\lambda + 2) - b > 0$ and substituting
$t \le \lambda m - (\lambda + 2)\ell - (\lambda + 1)$ (weighted by
$1 - b < 0$) and $\ell > (X / b) m - (1 + C / b)$ (weighted by $c_1 > 0$)
gives

$$1 + \frac{t}{m} - \frac{b(t + \ell)}{m} - \frac{K + 0.002}{m} \;>\; 1 - (b - 1)\lambda + \frac{c_1}{b} X + \frac{(b - 1)(\lambda + 1) - K - 0.002 - c_1(1 + C / b)}{m}.$$

Exact rational arithmetic confirms that the numerator of the $1 / m$ term
exceeds $0.22 > 0$, so verifying the $m = \infty$ inequality validates all
$m \ge 100$ simultaneously. Iterating the update map from the Seed Lemma
base $X_0 = 0.2074$ through the cascade
$0.2074 \to 0.2185 \to 0.21917 \to 0.21921$ (checked in
[evidence/main.py](evidence/main.py)) establishes $\log_2 H > 0.21921 N$
for every odd $q \ge 1$. On finer grids with $m \to \infty$ and
$E + R + \log_2 N = o(h)$, taking $\lambda \to 1$ and $1 / m \to 0$ drives
the update map to $X \mapsto (1 - \delta + (2\delta - 1) X / \alpha) / 2$,
whose unique fixed point is
$\alpha(2 - \alpha) / 3 = 0.21927295758335045129...$.

---

## Proof of (b): degree-16 projective floor `> 0.30005 N`

Take degree $d = 16$, $T = 10$ contacts, integer cutoff
$D := 3.28 m \in \mathbb{Z}$ (since $100 \mid m$), and digit parameter
$\kappa := 0.0472$. Define $17$ independent columns

$$P_r(X) := 2^{16} \sum_{j=0}^D u_{r j} W_j X^j \qquad (0 \le r \le 16), \qquad 0 \le u_{r j} \le \lfloor 2^{\kappa h} \rfloor,$$

where the factor $2^{16}$ clears all weighted-product carries in the
Hasse derivatives of $F(X, Y) := \sum_{r=0}^{16} P_r(X) Y^r$. Impose
vanishing to order $(10 - i) m$ at $X = 0$ on the $i$-th Hasse
derivative $D_Y^{(i)} F(X, S(X)) = \sum_{r=i}^{16} \binom{r}{i} P_r(X) S(X)^{r - i}$
for each $0 \le i < 10$.

At any fixed output index $n$, fixing the indices of $S(X)^{r - i}$ fixes
the single index $j$ of $P_r(X)$ uniquely (with $|u_{r j}| \le 2^{\kappa h}$),
so the convolution enters through the $\ell^1$ norm $\|S\|_W \le M_S$
established in Standing Notation, with at most $r - i$ carry factors of
$3/2$. Thus every weighted coefficient row of order $i$ is a nonnegative
integer bounded by
$2^{16} \cdot 2^{\kappa h} \sum_{r=i}^{16} \binom{r}{i} (\frac{3}{2} M_S)^{r - i}$,
hence takes strictly fewer than
$2^{(\kappa + (16 - i) \cdot 0.00005 + 0.0000001) h}$ values (since
$\log_2 M_S < 0.00005 h$ and $h > 10^9$). Exact rational arithmetic
verifies

$$17 \cdot 3.28 \kappa \;>\; \sum_{i=0}^9 (10 - i)\bigl(\kappa + (16 - i)\cdot 0.00005 + 0.0000001\bigr),$$

so the pigeonhole principle yields a nonzero difference polynomial $F$
with integer digits $|u_{r j}| \le 2^{\kappa h}$ not all zero.

By Taylor expansion around $Y = S(1)$ using $v_2(V) \ge N$, every term
with $i < 10$ inherits order $(10 - i) N$ from $D_Y^{(i)} F(1, S(1))$
and $i N$ from $V^i$, while terms with $i \ge 10$ inherit $i N \ge 10 N$
directly from $V^i$; hence $v_2(F(1, -Z)) \ge 10 N$. Clearing
denominators via $3^{\lfloor h D \rfloor} q^{16} F(1, -Z)$ produces an
integer of magnitude at most $3^{h D} H^{16} 2^{0.048 h}$ (absorbing
$17 \cdot 2^{33}$, $B_0^{16}$, and digit height). Since

$$\frac{10 - 3.28 b - 0.048 / 100}{16} \;>\; 0.30005,$$

the assumption $H \le 2^{0.30005 N}$ forces $F(1, -Z) = 0$.

Let $J \in \{0, \dots, D\}$ be the largest $X$-index for which some
$u_{r J} \ne 0$. Multiplying $F(1, -Z) = 0$ by
$3^{\lfloor h J \rfloor} q^{16}$ makes every term with $j < J$
divisible by $3^{\lfloor h J \rfloor - \lfloor h (J - 1) \rfloor}$,
which is a multiple of $3^k$ where $k := \lfloor h \rfloor$. Removing
the invertible factor $2^{16 + \lfloor h J \rfloor}$ modulo $3^k$
leaves

$$\sum_{r=0}^{16} \bigl(u_{r J} (-B_0)^r\bigr) P^r q^{16 - r} \;\equiv\; 0 \pmod{3^k}.$$

Since $|u_{r J} (-B_0)^r| \le 2^{\kappa h} 6^{16 R} \le 2^{0.04785 h}$
and not all $u_{r J}$ vanish, $[P : q] = [a + q : q]$ lies in the
projective exceptional set $\mathcal{E}_h \subset \mathbf{P}^1(\mathbb{Z} / 3^k \mathbb{Z})$.

### Density bound for $\mathcal{E}_h$

Cover $\mathbf{P}^1(\mathbb{Z} / 3^k \mathbb{Z})$ by its two affine
charts. In either chart, a nonzero binary form of degree $16$ and
coefficient height $\le H_0 := 2^{g h}$ ($g := 0.04785$) restricts to
a nonzero univariate integer polynomial $G(x)$ of degree $\le 16$ and
height $\le H_0$. Dividing out its integer content removes at most
$g h / \alpha$ powers of $3$. Factoring the primitive part into
irreducibles over $\mathbb{Z}$, some primitive irreducible factor $f$
of degree $e \in \{1, \dots, 16\}$ must satisfy

$$v_3(f(x)) \;\ge\; n_e := \frac{e}{16}\left(k - \frac{g h}{\alpha}\right).$$

Evaluating $f$ at $e + 1$ integers in $[0, 32]$ where $G$ is nonzero
and applying Lagrange interpolation bounds the height of $f$ by
$H(f) \le 17^2 \cdot 32^{16} \cdot 33^{16} H_0 < 2^{180} H_0$. For
$e \ge 2$, the nonzero discriminant $\Delta := \operatorname{disc}(f)$
satisfies $|\Delta| \le 2^{180} H(f)^{2 e - 2}$ (using
$2 (2 e - 2)! e^e < 2^{180}$ for $e \le 16$). Translating $X \mapsto X + x$
gives
$\Delta \equiv f'(x)^2 \operatorname{disc}((f(X + x) - f(x)) / X) \pmod{f(x)}$.
Because $n_e > v_3(\Delta)$ for every $e \in \{2, \dots, 16\}$ at
$h > 10^9$, we get $2 v_3(f'(x)) \le v_3(\Delta)$, so Hensel lifting
yields at most $e$ roots in $\mathbb{Z}_3$, each confining $x$ to a
ball of $3$-adic radius $3^{-n_e + v_3(\Delta) / 2}$. For $e = 1$, a
primitive linear polynomial having a root modulo $3$ has a unit leading
coefficient (or switches to the other affine chart), giving the same
bound with $\Delta = 1$.

Counting at most $2^{(e + 1)(g h + 182)}$ primitive polynomials of
degree $e$, the per-degree exponent saving in the density bound is at
least

$$\frac{a_0}{16} - \left(2 + \frac{1}{16}\right) g \;>\; 0.000369.$$

Summing over $1 \le e \le 16$ across both affine charts gives

$$\frac{|\mathcal{E}_h|}{|\mathbf{P}^1(\mathbb{Z} / 3^k \mathbb{Z})|} \;\le\; 2 \sum_{e=1}^{16} e \, 2^{-0.000369 e h + 400 e + 100} \;<\; 2^{-0.0003 h}.$$

On fine grids ($E + R + \log_2 N = o(h)$) with general degree $d$ and
$T \le d$ contacts, taking cutoff just above
$\frac{T (T + 1)}{2 (d + 1)} m$ and sufficiently small positive digit
budget $\kappa = \kappa(d, T)$ gives generic slope
$\frac{1}{d}\bigl(T - \frac{\alpha T (T + 1)}{2 (d + 1)}\bigr)$ outside
an exponentially small ternary projective set: indeed, any primitive
univariate polynomial of degree $\le d$ with $v_3(f(x)) \ge n$ has roots
in at most $d$ residue classes modulo $3^{\lceil n/d \rceil}$ (otherwise
Lagrange interpolation at $d + 1$ representatives divisible by
$3^{\lceil n/d \rceil}$ would force every coefficient divisible by $3$),
which beats the polynomial count once $\kappa(d, T)$ is small enough.
Optimizing at $T = \lfloor (d + 1) / \alpha \rfloor$ gives the limit
$1 / (2\alpha) = 0.31546487678572871854...$ as $d \to \infty$.

---

## Proof of (c): zero-exception `3`-adic subfamily

Assume $v_3(q) \ge t := \lfloor 3 N / 25 \rfloor$. Track the reduced
fraction $a_j / q_j = T^j(a / q)$ while $3 \mid q_j$:

- At an even step ($2 \mid a_j$), $a_{j+1} / q_{j+1} = (a_j / 2) / q_j$
  preserves $v_3(q_j)$ and strictly decreases $a_j + q_j$.
- At an odd step ($2 \nmid a_j$, $3 \nmid a_j$), writing $q_j = 3 q'$
  gives $T(a_j / q_j) = \frac{3 a_j + 3 q'}{2 \cdot 3 q'} = \frac{a_j + q'}{2 q'}$.
  Because $a_j$ and $q'$ are both odd, $(a_j + q') / 2$ is a positive
  integer. Moreover $\gcd((a_j + q') / 2, q') \mid \gcd(a_j, q') = 1$,
  so $(a_j + q') / 2$ over $q'$ is already in lowest terms! Thus
  $q_{j + 1} = q' = q_j / 3$ drops $v_3(q_j)$ by exactly $1$, and the
  reduced numerator-plus-denominator satisfies
  $a_{j + 1} + q_{j + 1} = \frac{a_j + q'}{2} + q' = \frac{a_j + 3 q'}{2} = \frac{a_j + q_j}{2}$.

Because $v_3(q_0) \ge t$ and $v_3(q_j)$ drops by $1$ at an odd step and
by $0$ at an even step, we have $v_3(q_j) \ge 1$ (so $3 \mid q_j$) at
every step $0 \le j < t$. Among the first $t$ steps, at most $E$ are even,
so at least $t - E$ are odd steps, each halving $a_j + q_j$. Hence the
entrance height $H_t := \max(a_t, q_t)$ at step $t$ satisfies

$$H_t \;\le\; a_t + q_t \;\le\; (a + q) \cdot 2^{-(t - E)} \;\le\; 2 H \cdot 2^{-t + E}.$$

Shifting the grid origin by the exact integer $3 m / 25 = 12 m / 100$
(valid since $100 \mid m$) leaves an even number of cells
$m' := 22 m / 25 = 0.88 m \ge 88$, suffix length
$N' := N - t = \lceil 0.88 N \rceil \ge 2^{999}$, and stride
$h' := N' / m' \ge h$ with $0 \le h' - h < 1 / m'$. For every even step
$p_i \ge t$ in the suffix, its original grid index satisfies
$h \ell_i \ge p_i - h / 65536 > (3 m / 25) h - 1 - h / 65536$, so
$\ell'_i := \ell_i - 3 m / 25 \in \{0, \dots, m'\}$. Its shifted position
$p'_i := p_i - t$ obeys
$p'_i - h' \ell'_i = (p_i - h \ell_i) + (0.12 m h - t) - (h' - h)\ell'_i$,
where $0.12 m h - t \in [0, 1)$ and $-(h' - h)\ell'_i \in (-1, 0]$, so
$|p'_i - \lfloor h' \ell'_i \rfloor| \le \lfloor h'/65536 \rfloor + 2$.
Applying the Seed Lemma proved above to the length-$N'$ suffix yields
$\log_2 H_t > 0.2074 N'$, whence

$$\log_2 H \;>\; 0.2074 (N - t) + t - E - 1 \;=\; 0.2074 N + 0.7926 t - E - 1 \;>\; 0.3025 N,$$

with no ternary residue exceptions. $\blacksquare$
