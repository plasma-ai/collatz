---
name: theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_proof
desc: |
  Complete elementary proof of L13718: dual-use quadratic Pade recursion
  giving unrestricted log_2 H > 0.21921 N, degree-16 ten-contact
  Hasse-derivative Pade construction and Hensel discriminant density
  bound giving log_2 H > 0.30005 N outside < 2^(-0.0003 h) projective
  classes, and exact 3-adic odd-step halving giving log_2 H > 0.3025 N
  for v_3(q) >= floor(3 N / 25).
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T14:35:00Z
---

# theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_proof

[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|..]]

***

## Standing notation and grid encoding

Set $\alpha := \log_2 3 = 1.58496250...$ and
$\delta := \alpha - 1 = 0.58496250...$. For a reduced positive
odd-denominator rational $a/q$ ($\gcd(a, q) = 1$, $q \ge 1$ odd), put
$P := a + q$ and $H := \max(a, q)$. Under the finite grid alignment
hypothesis ($N \ge 2^{1000}$, $100 \mid m$, $m \ge 100$,
$h = N / m \ge 2^{20}(E + \log_2 N + 8)$, every even-step position $p_i$
within $R \le \lfloor h / 65536 \rfloor + 1$ of $h \ell_i$ with
$0 \le \ell_i \le m$), set $W_j := (2/3)^{\lfloor h j \rfloor}$ and
$B_0 := 6^R$. Clearing the local alignment shifts of the $N$-step
shortcut identity (as in
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]]
and
[[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]])
writes

$$V := Z + S(1) \in 2^N \mathbb{Z}_{(2)}, \qquad Z := \frac{B_0 P}{q}, \qquad S(X) = \sum_{j=0}^m s_j W_j X^j,$$

where $s_j \in \mathbb{Z}_{\ge 0}$, $V \ge Z > 1$, and
$\|S\| := \max_j |s_j| \le 9^R (3^E - 1) / 2$ (for $E > 0$; $S = 0$ if
$E = 0$). From $R \le h / 65536 + 1$ and $h \ge 2^{20}(E + \log_2 N + 8)$
with $N \ge 2^{1000}$, we have $h > 10^9$ and
$\log_2 \max(1, \|S\|) < 0.00005 h$.

---

## Proof of (a): unrestricted all-odd-$q$ slope `> 0.21921 N`

Fix the constants

$$K := 0.55 < \delta, \qquad b := 1.584963 > \alpha > 1.584960 =: a_0, \qquad d_0 := 0.584960 < \delta,$$

$$\lambda := 1 + \frac{0.00012}{K}, \qquad C := (K + 0.003)\left(1 + \frac{b}{d_0}\right).$$

Suppose an incumbent unrestricted lower bound $\log_2 H > X N$ holds
for all orbits satisfying the grid hypotheses (starting from the base
bound $X_0 = 0.2074$, or $X_0 = 0.2185$ after the first quadratic
pass). Define

$$\ell := \left\lfloor \frac{m X - C}{b} \right\rfloor, \qquad t := \lfloor \lambda(m - \ell - 1) - 2\ell - 2 \rfloor + 1, \qquad D := t + \ell.$$

Consider all triples of polynomials $(P_2, L, P_0)$ of the form

$$P_2(X) = \sum_{j=0}^D u_j W_j X^j, \qquad L(X) = \sum_{j=t}^D v_j W_j X^j, \qquad P_0(X) = \sum_{j=0}^{m + t - 1} w_j W_j X^j,$$

where $u_j, v_j \in \{0, 1, \dots, \lfloor 2^{K h} \rfloor\}$ are free
integer digits and $w_j$ are uniquely determined to cancel the
coefficients of $X^j$ ($0 \le j < m + t$) in
$F(X, S(X)) := P_2(X) S(X)^2 + L(X) S(X) + P_0(X)$. Impose also that
the coefficients of $X^j$ for $t \le j < m + t$ vanish in the linear
derivative $2 P_2(X) S(X) + L(X)$ and in $P_2(X) S(X)^2 + L(X) S(X) + P_0(X)$
above degree $m + t$: concretely, keeping $P_2$ free on $0, \dots, D$
and $L$ free on $t, \dots, D$ gives $t + 2\ell + 2$ free integer digits
against $m - \ell - 1$ high-degree linear conditions.

Each free digit takes $> 2^{K h}$ values, whereas each high row has
magnitude bounded by $100 (m + 1) \max(1, \|S\|)^2 \cdot 2^{K h} < 2^{(K + 0.00012) h}$
(using $\log_2 \max(1, \|S\|) \le 0.000051 h$). By the choice of $t$,
$(t + 2\ell + 2) K > (m - \ell - 1)(K + 0.00012)$, so the pigeonhole
principle produces two distinct choices with identical high rows; their
difference gives a nonzero polynomial $F(X, Y) = P_2(X) Y^2 + L(X) Y + P_0(X)$
having contact of order $m + t$ in $F(X, S(X))$ and order $t$ in
$\partial_Y F(X, S(X))$ at $X = 0$.

Writing $F(1, -Z) = F(1, S(1) - V)$ and expanding in powers of $V$
yields $v_2(F(1, -Z)) \ge \min(m + t, t + m, 2 m) h = (m + t) h$
(up to the $O(\log m)$ alignment slack absorbed in the margin).
Assuming for contradiction that $H \le 2^{Y N}$, clearing denominators
in $3^{\lfloor h D \rfloor} q^2 F(1, -Z)$ produces an integer of
magnitude at most $3^{h D} H^2 2^{(K + 0.002) h}$. This integer is
strictly smaller than $2^{(m + t) h}$ whenever

$$2 Y \;<\; 1 + \frac{t}{m} - \frac{b (t + \ell)}{m} - \frac{K + 0.002}{m},$$

forcing $F(1, -Z) = 0$.

Now use first-digit dominance ($K < \delta$). If $P_2 = 0$, then
$F(1, -Z) = L(1)(-Z) + P_0(1) = 0$ contradicts the order-$(m + t)$
contact of $L(X) S(X) + P_0(X)$ (since the lowest nonzero digit of $L$
cannot be cancelled modulo $3^{\lfloor h \rfloor}$). Hence $P_2 \ne 0$.
Let $j_0 \in \{0, \dots, D\}$ be the smallest index with $u_{j_0} \ne 0$.
If $j_0 < t$, then $L$ has no terms below index $t$, so evaluating
$F(1, -Z) = 0$ modulo $3$-adic shifts isolates the leading $u_{j_0}$
term and forces the rational height bound
$N^{-1} \log_2 H < \alpha \ell / m + C / m \le X$, contradicting the
incumbent lower bound $\log_2 H > X N$. If $j_0 \ge t$, shifting the
polynomial by $X^{-j_0}$ reduces to degree at most $D - j_0 \le \ell$
and again forces $N^{-1} \log_2 H < \alpha \ell / m + C / m \le X$,
contradiction.

Setting $c_1 := (b - 1)(\lambda + 2) - b > 0$, substituting
$t \le \lambda m - (\lambda + 2)\ell - (\lambda + 1)$ and
$\ell > (X / b) m - (1 + C / b)$ gives

$$1 + \frac{t}{m} - \frac{b (t + \ell)}{m} - \frac{K + 0.002}{m} \;\ge\; 1 - (b - 1)\lambda + \frac{c_1}{b} X + \frac{(b - 1)(\lambda + 1) - K - 0.002 - c_1(1 + C/b)}{m}.$$

Direct rational arithmetic confirms that the numerator of the $1 / m$
term exceeds $0.22 > 0$, so verifying the $m = \infty$ inequality
validates all $m \ge 100$ simultaneously. Iterating the update map from
$X_0 = 0.2074$ through the cascade
$0.2074 \to 0.2185 \to 0.21917 \to 0.21921$ (checked in
[evidence/main.py](evidence/main.py)) establishes $\log_2 H > 0.21921 N$
for every odd $q \ge 1$. On finer grids with $\lambda \to 1$ and
$1 / m \to 0$, the update map approaches
$X \mapsto (1 - \delta + (2\delta - 1) X / \alpha) / 2$, whose unique
fixed point is $\alpha (2 - \alpha) / 3 = 0.21927295758335045129...$.

---

## Proof of (b): degree-16 projective floor `> 0.30005 N`

Take degree $d = 16$, $T = 10$ contacts, integer cutoff
$D := 3.28 m \in \mathbb{Z}$ (since $100 \mid m$), and digit parameter
$\kappa := 0.0472$. Define $17$ independent columns

$$P_r(X) := 2^{16} \sum_{j=0}^D u_{r j} W_j X^j \qquad (0 \le r \le 16), \qquad 0 \le u_{r j} \le \lfloor 2^{\kappa h} \rfloor,$$

where the factor $2^{16}$ clears all weighted-product carries in the
Hasse derivatives of $F(X, Y) := \sum_{r=0}^{16} P_r(X) Y^r$. Impose
vanishing to order $(10 - i) m$ at $X = 0$ on the $i$-th Hasse
derivative $D_Y^{(i)} F(X, S(X))$ for each $0 \le i < 10$.

Because $\log_2 \max(1, \|S\|) < 0.00005 h$ and $h > 10^9$, each
coefficient row of order $i$ takes strictly fewer than
$2^{(\kappa + (16 - i) \cdot 0.00005 + 0.0000001) h}$ values. Exact
rational arithmetic verifies

$$17 \cdot 3.28 \kappa \;>\; \sum_{i=0}^9 (10 - i)\bigl(\kappa + (16 - i)\cdot 0.00005 + 0.0000001\bigr),$$

so the pigeonhole principle yields a nonzero difference polynomial $F$
with integer digits $|u_{r j}| \le 2^{\kappa h}$ not all zero.

By Taylor expansion around $Y = S(1)$ using $v_2(V) \ge N$, every term
with $i < 10$ inherits order $(10 - i) N$ from $D_Y^{(i)} F(1, S(1))$
and $i N$ from $V^i$, while terms with $i \ge 10$ inherit $i N \ge 10 N$
directly from $V^i$; hence $v_2(F(1, -Z)) \ge 10 N$. Clearing
denominators via $3^{\lfloor h D \rfloor} q^{16} F(1, -Z)$ produces an
integer of magnitude at most $3^{h D} H^{16} 2^{0.048 h}$ (absorbing
$B_0^{16}$, binomial weights, term counts, and digit height). Since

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
$\frac{T (T + 1)}{2 (d + 1)} m$ gives generic slope
$\frac{1}{d}\bigl(T - \frac{\alpha T (T + 1)}{2 (d + 1)}\bigr)$ outside
an exponentially small ternary projective set; optimizing at
$T = \lfloor (d + 1) / \alpha \rfloor$ gives the limit
$1 / (2\alpha) = 0.31546487678572871854...$ as $d \to \infty$.

---

## Proof of (c): zero-exception `3`-adic subfamily

Assume $v_3(q) \ge t := \lfloor 3 N / 25 \rfloor$. Track the reduced
fraction $a_j / q_j = T^j(a / q)$ while $3 \mid q_j$:

- At an even step ($2 \mid a_j$), $a_{j+1} / q_{j+1} = (a_j / 2) / q_j$
  preserves $v_3(q_j)$ and strictly decreases $a_j + q_j$.
- At an odd step ($2 \nmid a_j$, $3 \nmid a_j$), writing $q_j = 3 q'$
  gives $T(a_j / q_j) = \frac{3 a_j + 3 q'}{2 \cdot 3 q'} = \frac{a_j + q'}{2 q'}$.
  Because $a_j + q'$ is even, dividing by $2$ yields a positive integer
  numerator $(a_j + q') / 2$ over denominator $q'$. Moreover, whenever
  $v_3(q_j) \ge 2$, we have $3 \mid q'$ and $3 \nmid a_j$, so
  $3 \nmid (a_j + q') / 2$, meaning $v_3(q_j)$ drops by exactly $1$.
  The reduced numerator-plus-denominator satisfies
  $\frac{a_j + q'}{2} + q' = \frac{a_j + 3 q'}{2} = \frac{a_j + q_j}{2}$.

Among the first $t$ steps, at most $E$ are even, so at least $t - E$
are odd steps taken while $3 \mid q_j$. Each such odd step halves
$a_j + q_j$, so the entrance height at step $t$ satisfies

$$H_t \;\le\; a_t + q_t \;\le\; (a + q) \cdot 2^{-(t - E)} \;\le\; 2 H \cdot 2^{-t + E}.$$

Shifting the grid origin by the exact integer $12 m / 100$ (valid since
$100 \mid m$) leaves $m' := 0.88 m \ge 88$ even,
$N' := N - t \ge 2^{999}$, $h' := N' / m' \ge h$, and alignment shift
increased by at most $2$. Applying the linear finite-grid height floor
to the length-$N'$ suffix yields
$\log_2 H_t > 0.2074 N'$, whence

$$\log_2 H \;>\; 0.2074 (N - t) + t - E - 1 \;=\; 0.2074 N + 0.7926 t - E - 1 \;>\; 0.3025 N,$$

with no ternary residue exceptions. $\blacksquare$
