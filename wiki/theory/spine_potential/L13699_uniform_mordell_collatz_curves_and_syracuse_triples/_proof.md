---
name: theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/_proof
desc: |
  Proof of L13699: affine root separation, genus-5 4-square complete
  intersection and degree-8 plane model, plateau-parity word-sum, genus-2
  5-square-product curves, superelliptic (r, s)-power classification, and
  L13656 simultaneous exponent-and-height ceiling on 2-step Syracuse triples.
tags: []
sources: []
created: 2026-12-08T06:00:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/_proof

[[theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/_index|..]]

***

This page proves
[[theory/spine_potential/L13699_uniform_mordell_collatz_curves_and_syracuse_triples/_index|L13699]],
conditional on the provisional statements-only imports
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13673_uniform_mordell_count_sharp/_index|L13673]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13672_uniform_mordell_count/_index|L13672]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13649_effective_mordell_sharp/_index|L13649]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13648_effective_mordell/_index|L13648]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13661_mordell_plane_curves/_index|L13661]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13665_sharp_mordell_conjecture/_index|L13665]],
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13646_effective_faltings/_index|L13646]],
and
[[theory/spine_potential/alpoge_2026_diophantine_statements/L13656_four_term_equation/_index|L13656]].

## 1. Preliminaries: affine root separation and carry ceiling

For any field $F$ of characteristic $0$, shift $d \in F^\times$, and parity
word $w \in \{0, 1\}^n$, induction on length $m \ge 0$ gives
$0 \le \rho(w') \le 3^m - 2^m < 3^m$ with equality on $w' = 1^m$. By the
subword carry identity
$\rho_{t_j}(w) = 3^{o_{t_j} - o_{t_i}} \rho_{t_i}(w) + 2^{t_i} \rho(w[t_i : t_j))$,
the roots $r_t = -d\rho_t(w)/3^{o_t}$ of $L_t(x) = \alpha_t x + \beta_t$
satisfy $r_{t_i} - r_{t_j} = d \cdot 2^{t_i}\rho(w[t_i : t_j)) / 3^{o_{t_j}}$,
nonzero iff $o_{t_i} < o_{t_j}$. Fixing $t_0 < t_i$, we have
$L_{t_i}(x) = \lambda_i L_{t_0}(x) + \mu_i$ with
$\lambda_i = 3^{o_{t_i} - o_{t_0}} / 2^{t_i - t_0} \neq 0$,
$\mu_i = d\rho(w[t_0 : t_i)) / 2^{t_i - t_0}$, and
$\mu_i / \lambda_i = \alpha_{t_0}(r_{t_0} - r_{t_i})$. Hence
$0, \mu_1/\lambda_1, \dots, \mu_k/\lambda_k$ are pairwise distinct iff
$o_{t_0} < o_{t_1} < \dots < o_{t_k}$.

## 2. Proof of Clause (a) (4-square and 5-square-product Collatz curves)

### 2.1 Smoothness, geometric integrality, and exact genus $g = 5$

For $C_{w; \mathbf{t}} : Q_i = Y_i^2 - \lambda_i Y_0^2 - \mu_i Z^2 = 0$
($i = 1, 2, 3$) in $\mathbb{P}^4_F$, the $3 \times 5$ Jacobian matrix is

$$
J = 2\begin{pmatrix} -\lambda_1 Y_0 & Y_1 & 0 & 0 & -\mu_1 Z \\ -\lambda_2 Y_0 & 0 & Y_2 & 0 & -\mu_2 Z \\ -\lambda_3 Y_0 & 0 & 0 & Y_3 & -\mu_3 Z \end{pmatrix}.
$$

At any $P \in C_{w; \mathbf{t}}(\overline{F})$, $(Y_0, Z) \neq (0, 0)$
(otherwise $Y_1 = Y_2 = Y_3 = 0$). If $Y_1 Y_2 Y_3 \neq 0$, columns
$(2, 3, 4)$ have rank $3$. If exactly one $Y_i = 0$ (say $Y_1 = 0$), then
$\lambda_1 Y_0^2 + \mu_1 Z^2 = 0$ forces $Y_0, Z \neq 0$, so columns
$(1, 3, 4)$ have determinant $-8\lambda_1 Y_0 Y_2 Y_3 \neq 0$. Two $Y_i$
cannot vanish simultaneously, as $\lambda_i \mu_j - \lambda_j \mu_i \neq 0$
for $i \neq j$. Thus $C_{w; \mathbf{t}}$ is a smooth complete intersection of
dimension $1$ and degree $2^3 = 8$ in $\mathbb{P}^4_F$. From the Koszul
resolution $0 \to \mathcal{O}(-6) \to \mathcal{O}(-4)^{\oplus 3} \to \mathcal{O}(-2)^{\oplus 3} \to \mathcal{O} \to \mathcal{O}_C \to 0$,
$H^0(C_{\overline{F}}, \mathcal{O}_C) = \overline{F}$ (geometrically
integral) and $g(C) = \dim H^4(\mathbb{P}^4, \mathcal{O}(-6)) = \dim H^0(\mathbb{P}^4, \mathcal{O}(1)) = 5$
(confirmed by adjunction $\omega_C \cong \mathcal{O}_C(1)$ and
Riemann–Hurwitz on the degree-$16$ cover $x : C \to \mathbb{P}^1$ ramified
at $5$ points with $8$ points of index $2$ over each).

### 2.2 Uniform `L13673` count, plateau-parity word-sum, and degree-$8$ plane model

Each $x \in S_4^{\neq 0}(w; \mathbf{t}; F)$ lifts to $16$ distinct points
$[\pm y_0 : \pm y_1 : \pm y_2 : \pm y_3 : 1] \in C_{w; \mathbf{t}}(F)$
(and each root $r_{t_i} \in S_4$ lifts to $8$ points), with disjoint fibers.
Applying `L13673.Count` at $g = 5$ gives
$|C_{w; \mathbf{t}}(F)| \le \operatorname{ack}(11, D + 10)$ and
$|S_4^{\neq 0}(w; \mathbf{t}; \mathbb{Q})| \le \lfloor \operatorname{ack}(11, 11)/16 \rfloor$.
Along $w \in \{0, 1\}^n$ with $K$ odd steps, each odd-count plateau
$P_j = \{t : o_t = j\}$ ($m_j = |P_j|$) satisfies $L_{t + 1}(x) = L_t(x)/2$,
so $L_{t + 2}(x) = L_t(x)/4$ preserves square classes while $L_{t + 1}(x)$
shifts by $2 \notin (\mathbb{Q}^\times)^2$. Hence each plateau contributes
$\min(2, m_j) \in \{1, 2\}$ square-parity classes over $\mathbb{Q}$, and
summing over $0 \le j_0 < j_1 < j_2 < j_3 \le K$ yields the exact
plateau-parity ceiling
$(\sum \prod_{r = 0}^3 \min(2, m_{j_r})) \lfloor \operatorname{ack}(11, 11)/16 \rfloor \le \min(\binom{n + 1}{4}, 16\binom{K + 1}{4})\lfloor \operatorname{ack}(11, 11)/16 \rfloor \le \binom{K + 1}{4}\operatorname{ack}(11, 11)$.
(Both $x = 1$ on $w = (1, 0, 1, 0, 1, 0)$ and $x = 2$ on the odd-offset
indices $(1, 3, 5, 7)$ of $w = (0, 1, 0, 1, 0, 1, 0)$ realize $K = 3$, and
$x = 4489 = 67^2$ gives a nontrivial positive integer 4-square Collatz hit.)

Over $\overline{\mathbb{Q}}(y_0)$, the quadratics $f_i(y_0) = \lambda_i y_0^2 + \mu_i$
($i = 1, 2, 3$) have pairwise disjoint simple roots, so Kummer theory gives
$\mathrm{Gal}(\overline{\mathbb{Q}}(C_{w; \mathbf{t}})/\overline{\mathbb{Q}}(y_0)) \cong (\mathbb{Z}/2)^3$,
and $u = \sqrt{f_1} + \sqrt{f_2} + \sqrt{f_3}$ has $8$ distinct conjugates
with minimal polynomial
$G(y_0, u) = ((u^2 - \sum f_i)^2 - 4\sum_{i < j} f_i f_j)^2 - 64 f_1 f_2 f_3 u^2$,
irreducible in $\overline{\mathbb{Q}}[y_0, u]$ by Gauss's Lemma. Clearing
denominators by $D_0^4$ ($D_0 = d_{\mathrm{den}} 2^{t_3 - t_0}$,
$M_0 = e^{h(d)} 3^{t_3 - t_0}$) yields $\widetilde{G} \in \mathbb{Z}[y_0, u]$
of total degree $8$ and $L^1$ norm
$\|\widetilde{G}\|_1 \le ((7^2 + 48)^2 + 512) M_0^4 = 9921 M_0^4$. Applying
`L13649.AllDegrees.Mordell` (with `L13648.PlaneGenus`) at $\delta = 8$ gives
the linear-in-$(n + h(d))$ height bound on $y_0$ and $x$. Clause (a2) follows
identically from $H_{w; \mathbf{t}}$ having genus $g = 2$, degree-$2$ cover
$x : H_{w; \mathbf{t}} \to \mathbb{P}^1$, `L13673.Count`, and
`L13649.Special.Superelliptic` (since `SuperellipticCondition 2 5` holds at
$a = 3$).

## 3. Proof of Clause (b) (superelliptic $(r, s)$-power transitions)

Since $\alpha_n \beta_n \neq 0$, $P(u) = \alpha_n u^r + \beta_n$ has $r$
simple roots in $\overline{\mathbb{Q}}$, so $v^s - P(u)$ is Eisenstein at
any root $(u - \gamma)$ and hence irreducible in $\overline{\mathbb{Q}}[u, v]$.
On the degree-$s$ Kummer cover $u : \widetilde{C}_{r, s; w} \to \mathbb{P}^1$,
each of the $r$ finite roots is totally ramified (contributing $r(s - 1)$)
and $u = \infty$ has $h = \gcd(r, s)$ points of ramification index $s/h$
(contributing $s - h$). Riemann–Hurwitz yields
$2g - 2 = -2s + r(s - 1) + (s - h)$, so
$g(r, s) = \frac{(r - 1)(s - 1) - (h - 1)}{2} \ge 2$ iff
$(r, s) \notin \{(2, 2), (2, 3), (3, 2), (2, 4), (4, 2), (3, 3)\}$. Applying
`L13673.Count`, `L13649` (`Special.SmoothPlane` for $r = s \ge 4$,
`Special.Superelliptic` when $r \in \{a s, a s - 1\}$ or
$s \in \{a r, a r - 1\}$, and `AllDegrees.Mordell` for all remaining pairs),
`L13648.Plane`, `L13661`, `L13665.ExplicitInequalities`, and `L13646` (as a
genus-$\ge 2$ curve contains no translate of a positive-dimensional abelian
subvariety of its Jacobian) yields every bound in Clause (b). For the affine-coordinate height comparison, `L13649.Special` strictly beats
`L13648.Plane`/`L13661` on the `SmoothPlane` and `SuperellipticCondition`
subfamilies, and `L13649.AllDegrees.Mordell` beats `L13648.Plane`/`L13661`
asymptotically as field degree $D \to \infty$ (polylogarithmic vs. exponential
in $D$); by contrast, `L13646` bounds Jacobian/Abel–Jacobi heights rather than
affine coordinate heights $h(u), h(v)$ directly (for instance, at $w = (1)$,
$(r, s) = (5, 7)$, and $d = -T^{35}$, scaling $(u, v) = (T^7 U, T^5 V)$ maps
$(T^7, T^5)$ to $(1, 1)$ on the fixed curve $2 V^7 - 3 U^5 = -1$, keeping the
Abel–Jacobi point fixed while $h(u) = 7 \log T$ grows arbitrarily), so
`L13649` and `L13646` are not ranked against each other without a separate
chart-to-affine height comparison. On non-`Special` pairs at fixed small $D$ —
for instance $(r, s) = (5, 7)$ over $\mathbb{Q}$
($D = 1, \delta = 7, H = 100$) — `L13648.Plane` and `L13661` give
$h \le (15 \cdot 7)^{2 \cdot 10^9}(1 + H) + (15 \cdot 7)^{4 \cdot 10^{16}}$
($\log_{10} \approx 8.085 \times 10^{16}$), beating
`L13649.AllDegrees.Mordell`'s $7^{2^{420}}(H + 1)$
($\log_{10} \approx 2.288 \times 10^{126}$) by $\sim 110$ orders of magnitude
in the exponent.

## 4. Proof of Clause (c) (2-step Syracuse $N$-th power triples via `L13656`)

- **Case $a = 1, b \ge 1$:** Forming $3(2 x_1 - 3 x_0 - 1) + (2^b x_2 - 3 x_1 - 1) = 0$
  gives $-9 u_0^N + 3 u_1^N + 2^b u_2^N - 4 \cdot 1^N = 0$ with
  $c = (-9, 3, 2^b, -4)$, support $\{2, 3\}$ ($\operatorname{count}(c) = \log 6$),
  and exact $\operatorname{logHeight}_{\mathbb{Q}}(c^{-1}) = \log 18$ ($b = 1$)
  or $b \log 2 + \log 3$ ($b \ge 2$). Checking all $6$ `OffLines` pairs:
  (1) $-9 x_0 + 3 x_1 = 0 \implies x_0 = 1/3$ ($v_3 = -1$);
  (2) $-9 x_0 + 2^b x_2 = 0 \implies x_1 = 4/3$ ($v_3 = -1$);
  (3) $-9 x_0 - 4 = 0 \implies x_0 = -4/9$ ($v_2 = 2$);
  (4) $3 x_1 + 2^b x_2 = 0 \implies x_1 = -1/6$ ($v_2 = -1$);
  (5) $3 x_1 - 4 = 0 \implies x_1 = 4/3$ ($v_3 = -1$);
  (6) $2^b x_2 - 4 = 0 \implies x_0 = 1/3$ ($v_3 = -1$).
  Every pair forces a valuation in $\{\pm 1, 2\}$, impossible for $N$-th
  powers in $\mathbb{Q}^\times$ ($N \ge 7$). Thus `L13656.OffLines` gives
  $\max_j h(x_j) \le M_1(b)$. Checking $x_j \in \{\pm 1\}$ shows the unique
  height-$0$ solution is $(-1, -1, -1)$ at $(a, b) = (1, 1)$; every other
  rational solution has $\max_j h(u_j) \ge \log 2$, giving $N \le M_1(b)/\log 2$.
- **Case $a \ge 2, b \ge 1$:** Forming $(2^a x_1 - 3 x_0 - 1) + (2^b x_2 - 3 x_1 - 1) = 0$
  gives $-3 u_0^N + (2^a - 3) u_1^N + 2^b u_2^N - 2 \cdot 1^N = 0$ with
  $c = (-3, 2^a - 3, 2^b, -2)$, support $\{2, 3\} \cup \{p \mid 2^a - 3\}$,
  $\operatorname{count}(c) = \log 6 + \log\operatorname{rad}(2^a - 3)$, and
  $\operatorname{logHeight}_{\mathbb{Q}}(c^{-1}) \le (a + b)\log 2 + \log 3$.
  All $6$ `OffLines` pairs force $x_1 = 1/3$ ($v_3 = -1$),
  $x_1 = 2/(2^a - 3)$ ($v_2 = 1$), or $x_0 = -2/3$ ($v_2 = 1$), impossible
  for $N \ge 7$. The unique height-$0$ solution is $(1, 1, 1)$ at $(2, 2)$;
  every other rational solution satisfies $N \le M_2(a, b)/\log 2$.
- **Number-field extension:** Over a degree-$D$ field $F$,
  $\operatorname{logHeight}_F(c^{-1}) = D \cdot \operatorname{logHeight}_{\mathbb{Q}}(c^{-1})$
  and $\operatorname{count}_F(c) = \sum_{p \in S_{\mathbb{Q}}} (\sum_{\mathfrak{p} \mid p} f(\mathfrak{p} \mid p))\log p \le D \cdot \operatorname{count}_{\mathbb{Q}}(c)$
  (equality when unramified, e.g., $\mathbb{Q}(\sqrt{5})$ and
  $\mathbb{Q}(\sqrt{73})$). Avoiding the pair-cancellation lines is guaranteed
  whenever $N \nmid e(\mathfrak{p} \mid p)$ for $p \in \{2, 3\}$ and
  $N \nmid 2 e(\mathfrak{p} \mid 2)$ (whereas ramified $\mathbb{Q}(3^{1/7})$
  at $a = 1, b = 2, N = 7$ admits $(1/3, 1, 1)$ on $-9 x_0 + 3 x_1 = 0$).
  Dividing `L13656.OffLines` by $D$ gives the stated absolute-height bound. $\square$
