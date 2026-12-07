---
name: theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_proof
desc: |
  Self-contained proof of L13598: decoupling S = Theta - 2 F, non-commuting
  h-fold iteration bijection, Q-adic valuation separation proving infinite
  Q(Q, z)-dimension of the {T_1, T_2}-orbits of S and F, and Thue-Morse
  aperiodicity ruling out any linear Q^2-difference equation for S or F.
tags: []
sources: []
created: 2026-12-07T09:15:13Z
updated: 2026-12-07T09:33:28Z
---

# theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_proof

[[theory/g2_divergence/L13598_wtm_mahler_and_q2_difference_obstruction/_index|..]]

***

Let $e_n := s_2(n) \bmod 2 \in \{0, 1\}$ denote the parity of the binary
digit sum of $n \ge 0$, and put $u_n := (-1)^{e_n} \in \{-1, +1\}$, so
that $u_{2m} = u_m$ and $u_{2m+1} = -u_m$ for all $m \ge 0$. In
$\mathbb{Z}[\![Q, z]\!]$, write
$$\Theta(Q, z) = \sum_{n=0}^\infty Q^{n^2} z^n, \qquad F(Q, z) = \sum_{n=0}^\infty e_n Q^{n^2} z^n, \qquad S(Q, z) = \Theta(Q, z) - 2 F(Q, z) = \sum_{n=0}^\infty u_n Q^{n^2} z^n.$$

Put $T_1(Q, z) := (Q^4, z^2)$ and $T_2(Q, z) := (Q^4, Q^4 z^2)$.

## Proof of clause (a) (decoupling and $h$-fold non-commuting iteration)

1. **Decoupling and run-series identity.** Splitting $S(Q, z)$ into even
   and odd indices $n = 2m$ and $n = 2m + 1$ and using $u_{2m} = u_m$
   and $u_{2m+1} = -u_m$ gives
   $$S(Q, z) = \sum_{m=0}^\infty u_m Q^{4m^2} z^{2m} - \sum_{m=0}^\infty u_m Q^{4m^2 + 4m + 1} z^{2m+1} = S(Q^4, z^2) - Q z\, S(Q^4, Q^4 z^2).$$

   Substituting $F = (\Theta - S)/2$ into
   $\Psi = \frac{1}{2}(\Theta(Q, 4 q^{2d}) - 1) + q^d \Theta(Q, 4 q^{2d+2}) + q^d (q - 1) F(Q, 4 q^{2d+2})$
   yields
   $$\Psi = \frac{1}{2}\bigl(\Theta(Q, 4 q^{2d}) - 1\bigr) + \frac{q + 1}{2} q^d \Theta(Q, 4 q^{2d+2}) - \frac{q - 1}{2} q^d S(Q, 4 q^{2d+2}).$$

2. **$h$-fold iteration and bijection on $\{T_1, T_2\}^h$.** For any
   integer $h \ge 1$, every $n \ge 0$ writes uniquely as
   $n = 2^h m + r$ with $m \ge 0$ and $0 \le r < 2^h$. Because the
   binary representations of $2^h m$ and $r$ have disjoint bit positions,
   $e_{2^h m + r} \equiv e_m + e_r \pmod 2$, so
   $u_{2^h m + r} = u_r u_m$. Combined with
   $n^2 = 4^h m^2 + 2^{h+1} r m + r^2$, summing over $r$ and $m$ gives
   $$S(Q, z) = \sum_{r=0}^{2^h - 1} (-1)^{e_r} Q^{r^2} z^r \sum_{m=0}^\infty (-1)^{e_m} Q^{4^h m^2 + 2^{h+1} r m} z^{2^h m} = \sum_{r=0}^{2^h - 1} (-1)^{e_r} Q^{r^2} z^r\, S\!\left(Q^{4^h},\, Q^{2^{h+1} r} z^{2^h}\right).$$

   Write $T_{1 + \varepsilon}(Q, z) = (Q^4, Q^{4\varepsilon} z^2)$ for
   $\varepsilon \in \{0, 1\}$. We verify by induction on $h \ge 1$ that
   for every $(\varepsilon_1, \dots, \varepsilon_h) \in \{0, 1\}^h$,
   $$(T_{1 + \varepsilon_h} \circ \cdots \circ T_{1 + \varepsilon_1})(Q, z) = \bigl(Q^{4^h},\, Q^{2^{h+1} r} z^{2^h}\bigr), \qquad r := \sum_{i=1}^h \varepsilon_i 2^{i - 1} \in \{0, \dots, 2^h - 1\}.$$

   For $h = 1$, $T_{1+\varepsilon_1}(Q, z) = (Q^4, Q^{4\varepsilon_1} z^2)$
   has $2^{1+1} \varepsilon_1 = 4 \varepsilon_1$. Given the formula at
   $h - 1$ with $r' = \sum_{i=1}^{h-1} \varepsilon_i 2^{i - 1}$,
   applying $T_{1 + \varepsilon_h}$ sends $(Q^{4^{h-1}}, Q^{2^h r'} z^{2^{h-1}})$
   to
   $$\left(\bigl(Q^{4^{h-1}}\bigr)^4,\; \bigl(Q^{4^{h-1}}\bigr)^{4\varepsilon_h} \bigl(Q^{2^h r'} z^{2^{h-1}}\bigr)^2\right) = \bigl(Q^{4^h},\; Q^{2^{h+1}(2^{h-1}\varepsilon_h + r')} z^{2^h}\bigr),$$
   closing the induction. Since binary expansion bijects $\{0, 1\}^h$
   onto $\{0, \dots, 2^h - 1\}$, all $2^h$ compositions are pairwise
   distinct; in particular, at $h = 2$,
   $T_1 \circ T_2(Q, z) = (Q^{16}, Q^8 z^4) \ne (Q^{16}, Q^{16} z^4) = T_2 \circ T_1(Q, z)$.

## Proof of clause (b) (infinite-dimensional Mahler orbit)

Fix an integer $h \ge 1$ and put
$f_{h,r}(Q, z) := S(Q^{4^h}, Q^{2^{h+1} r} z^{2^h})$ for
$0 \le r < 2^h$. Suppose there is a nontrivial relation
$$\sum_{r=0}^{2^h - 1} P_r(Q, z) f_{h,r}(Q, z) = 0$$
over $\mathbb{Q}(Q, z)$. Clearing denominators, we may assume
$P_r(Q, z) \in \mathbb{Q}[Q, z]$ are not all zero. Because each
$f_{h,r}(Q, z)$ is a formal power series in $w := z^{2^h}$ with
coefficients in $\mathbb{Q}[\![Q]\!]$, decomposing
$P_r(Q, z) = \sum_{a=0}^{2^h - 1} z^a A_{r,a}(Q, z^{2^h})$ with
$A_{r,a} \in \mathbb{Q}[Q, w]$ splits the relation by residue class of
the $z$-exponent modulo $2^h$. Pick $a \in \{0, \dots, 2^h - 1\}$ so
that not all $A_{r,a}$ vanish; then
$$\sum_{r=0}^{2^h - 1} A_{r,a}(Q, w) \sum_{m=0}^\infty u_m Q^{4^h m^2 + 2^{h+1} r m} w^m = 0.$$

Write $A_{r,a}(Q, w) = \sum_{j=0}^D c_{r,j}(Q) w^j$ with
$c_{r,j}(Q) \in \mathbb{Q}[Q]$. For every integer $N > D$, extracting
the coefficient of $w^N$ gives the identity in $\mathbb{Q}[Q]$:
$$\sum_{r=0}^{2^h - 1} \sum_{j=0}^D c_{r,j}(Q) u_{N - j} Q^{4^h (N - j)^2 + 2^{h+1} r (N - j)} = 0.$$

Expanding the exponent of $Q$ in the $(r, j)$ term gives
$$4^h (N - j)^2 + 2^{h+1} r (N - j) = 4^h N^2 - 2^{h+1}(2^h j - r) N + (4^h j^2 - 2^{h+1} r j).$$

Because $0 \le r < 2^h$, the integer map $(r, j) \mapsto 2^h j - r$ is
injective: reducing $-(2^h j - r)$ modulo $2^h$ recovers $r$ uniquely,
and then $j = ((2^h j - r) + r)/2^h$. Let $(r^*, j^*)$ be the unique
pair with $c_{r^*, j^*}(Q) \ne 0$ maximizing $2^h j - r$. For every
other pair $(r, j)$ with $c_{r, j}(Q) \ne 0$, we have
$2^h j^* - r^* \ge (2^h j - r) + 1$, so the $Q$-adic valuation of the
$(r^*, j^*)$ summand lies strictly below that of every other nonzero
summand by at least $2^{h+1} N - O(1)$ as $N \to \infty$. Since
$u_{N - j^*} \in \{-1, +1\}$ is nonzero, the lowest-degree $Q$-monomial
of the $(r^*, j^*)$ summand cannot cancel for sufficiently large $N$,
forcing $c_{r^*, j^*} = 0$, a contradiction.

Thus $\{f_{h,r} : 0 \le r < 2^h\}$ is linearly independent over
$\mathbb{Q}(Q, z)$ for every $h \ge 1$, so the $\mathbb{Q}(Q, z)$-span
of the $\{T_1, T_2\}$-orbit of $S(Q, z)$ is infinite-dimensional.

To deduce infinite-dimensionality for the $\{T_1, T_2\}$-orbit of
$F(Q, z)$, split $F(Q, z)$ into even and odd indices using
$e_{2m} = e_m$ and $e_{2m+1} = 1 - e_m$:
$$F(Q, z) = F(Q^4, z^2) + Q z\bigl(\Theta(Q^4, Q^4 z^2) - F(Q^4, Q^4 z^2)\bigr).$$

Substituting $\Theta - F = S + F$ yields
$$Q z\,(S \circ T_2) = F - (F \circ T_1) - Q z\,(F \circ T_2),$$
so $S \circ T_2 \in \operatorname{span}_{\mathbb{Q}(Q, z)}\{F,\, F \circ T_1,\, F \circ T_2\}$.
For any $h \ge 2$ and any length-$(h - 1)$ composition
$w \in \{T_1, T_2\}^{h - 1}$, precomposing by $w$ gives
$$S \circ T_2 \circ w \in \operatorname{span}_{\mathbb{Q}(Q, z)}\{F \circ w,\, F \circ T_1 \circ w,\, F \circ T_2 \circ w\},$$
because the monomial factor $Q z$ maps under $w$ to a nonzero monomial
in $\mathbb{Q}(Q, z)$. As $w$ ranges over $\{T_1, T_2\}^{h - 1}$, the
$2^{h - 1}$ elements $S \circ T_2 \circ w$ are distinct members of
$\{f_{h,r} : 0 \le r < 2^h\}$ (corresponding to the $2^{h - 1}$ values
of $r$ with top bit $\varepsilon_h = 1$) and are therefore linearly
independent over $\mathbb{Q}(Q, z)$. Since $h \ge 2$ is arbitrary, the
$\{T_1, T_2\}$-orbit of $F(Q, z)$ also spans an infinite-dimensional
vector space over $\mathbb{Q}(Q, z)$.

## Proof of clause (c) (nonexistence of linear $Q^2$-difference equations)

1. **Aperiodicity of $u_n = (-1)^{e_n}$.** Suppose for contradiction
   that $u_{n + P} = u_n$ for all $n \ge N_0$ with $P = 2^a q$,
   $a \ge 0$, and $q \ge 1$ odd. Applying $u_{2m} = u_m$ $a$ times
   gives $u_{n + q} = u_n$ for all $n \ge N_0$. For any $j \ge 0$,
   choose $m$ so large that $2^m > \max(N_0, j + q)$; then the binary
   expansion of $2^m + j$ adds a single leading $1$-bit above $j$, and
   likewise for $2^m + j + q$, so
   $u_{j + q} = -u_{2^m + j + q} = -u_{2^m + j} = u_j$. Thus $u$ is
   purely $q$-periodic. Writing $q = 2t + 1$ ($t \ge 0$) gives, for
   every $j \ge 0$,
   $$u_j = u_{2j} = u_{2j + q} = u_{2(j + t) + 1} = -u_{j + t}.$$

   Applying this twice gives $u_{j + 2t} = u_j$ for all $j \ge 0$, and
   then for every $i \ge 0$,
   $u_{i + t} = u_{2(i + t)} = u_{2i + 2t} = u_{2i} = u_i$,
   contradicting $u_{i + t} = -u_i$.

2. **Nonexistence for $S(Q, z)$.** Suppose
   $\sum_{j=0}^D A_j(Q, z) S(Q, Q^{2j} z) = B(Q, z)$ with
   $A_j, B \in \mathbb{Q}(Q, z)$ and not all $A_j$ zero. Clearing
   denominators, assume $A_j, B \in \mathbb{Q}[Q, z]$ with not all
   $A_j = 0$, and write $A_j(Q, z) = \sum_{k=0}^K c_{j,k}(Q) z^k$ with
   $c_{j,k} \in \mathbb{Q}[Q]$. For every integer
   $N > \max(K, \deg_z B)$, extracting the coefficient of $z^N$ yields
   $$\sum_{j=0}^D \sum_{k=0}^K c_{j,k}(Q) u_{N - k} Q^{(N - k)^2 + 2j(N - k)} = \sum_{j=0}^D \sum_{k=0}^K c_{j,k}(Q) u_{N - k} Q^{N^2 + 2(j - k) N + k^2 - 2jk} = 0.$$

   Put
   $d_{\min} := \min\{j - k : c_{j,k} \ne 0\}$ and
   $C_0 := \min\{v_Q(c_{j,k}) + k^2 - 2jk : j - k = d_{\min},\, c_{j,k} \ne 0\}$,
   where $v_Q(c) \ge 0$ is the lowest degree of $Q$ appearing in $c$.
   Let $S_0 \ne \emptyset$ be the set of indices $k$ attaining $C_0$
   with $j = k + d_{\min}$, and for each $k \in S_0$ let
   $\gamma_k \in \mathbb{Q}^\times$ be the coefficient of
   $Q^{v_Q(c_{k + d_{\min}, k})}$ in $c_{k + d_{\min}, k}(Q)$. For all
   sufficiently large $N \ge N_1$, every nonzero term with
   $j - k > d_{\min}$ has $Q$-adic valuation at least
   $N^2 + 2(d_{\min} + 1) N - O(1) > N^2 + 2 d_{\min} N + C_0$, while
   every term with $j - k = d_{\min}$ and $k \notin S_0$ has $Q$-adic
   valuation at least $N^2 + 2 d_{\min} N + C_0 + 1$. Extracting the
   coefficient of $Q^{N^2 + 2 d_{\min} N + C_0}$ therefore yields
   $$\sum_{k \in S_0} \gamma_k u_{N - k} = 0 \qquad (\forall N \ge N_1).$$

   If $|S_0| = 1$, say $S_0 = \{k_0\}$, then $\gamma_{k_0} u_{N - k_0} = 0$,
   impossible since $\gamma_{k_0} \ne 0$ and $u_n \in \{-1, +1\}$. If
   $|S_0| \ge 2$, set $k_{\min} := \min S_0$ and
   $L := \max S_0 - k_{\min} \ge 1$. Dividing by $\gamma_{k_{\min}}$
   expresses $u_{N - k_{\min}}$ uniquely as a fixed linear combination
   of $(u_{N - k_{\min} - L}, \dots, u_{N - k_{\min} - 1}) \in \{-1, +1\}^L$
   for every $N \ge N_1$. By the pigeonhole principle on the finite set
   $\{-1, +1\}^L$, some $L$-tuple repeats, making $u$ eventually
   periodic, contradicting step 1.

3. **Nonexistence for $F(Q, z)$.** Write
   $(\sigma H)(Q, z) := H(Q, Q^2 z)$ on $\mathbb{Q}(Q, z)[\![Q, z]\!]$.
   Notice that
   $$Q z\, \Theta(Q, Q^2 z) = \sum_{n=0}^\infty Q^{n^2 + 2n + 1} z^{n + 1} = \sum_{m=1}^\infty Q^{m^2} z^m = \Theta(Q, z) - 1,$$
   so $(Q z \sigma - 1)\Theta = -1$ and
   $\sigma\Theta = (Q z)^{-1}(\Theta - 1)$. By induction on $j \ge 0$,
   each $\sigma^j \Theta$ equals
   $\alpha_j(Q, z)\Theta + \beta_j(Q, z)$ for explicit rational
   functions $\alpha_j, \beta_j \in \mathbb{Q}(Q, z)$.

   Now suppose $\sum_{j=0}^D A_j(Q, z) (\sigma^j F)(Q, z) = B(Q, z)$
   with $A_j, B \in \mathbb{Q}(Q, z)$ and $A_D \not\equiv 0$ (reducing
   $D$ to the highest nonzero index). Substituting $F = (\Theta - S)/2$
   and expanding each $\sigma^j \Theta = \alpha_j \Theta + \beta_j$
   gives
   $$\sum_{j=0}^D A_j(Q, z) (\sigma^j S)(Q, z) = R(Q, z)\Theta(Q, z) + \widetilde{B}(Q, z)$$
   for some $R, \widetilde{B} \in \mathbb{Q}(Q, z)$. If $R \equiv 0$,
   this directly contradicts step 2. If $R \not\equiv 0$, divide both
   sides by $R(Q, z)$ and apply the operator $Q z \sigma - 1$: because
   $(Q z \sigma - 1)\Theta = -1$, the $\Theta$ term cancels completely,
   yielding a linear $Q^2$-difference equation of order $D + 1$ for
   $S(Q, z)$ over $\mathbb{Q}(Q, z)$ whose top ($\sigma^{D+1} S$)
   coefficient is
   $$Q z\, \frac{A_D(Q, Q^2 z)}{R(Q, Q^2 z)} \not\equiv 0,$$
   again contradicting step 2. $\square$
