---
name: theory/g2_divergence/L13625_padic_order_one_mahler_two_block/_proof
desc: |
  Proof of L13625: irrationality of f(z) over Q(z), self-contained
  Parseval proof of transcendence over Q(z) without external theorems,
  auxiliary polynomial construction E(z) with exact 2-adic leading
  valuation vs Archimedean height bound (requiring no parity hypothesis on
  P(0) or Q(0)), and explicit specialization to Cantor languages,
  even-base digit-sum parities, Paperfolding, Period-Doubling, Fredholm,
  and balanced-pair L1206.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g2_divergence/L13625_padic_order_one_mahler_two_block/_proof

[[theory/g2_divergence/L13625_padic_order_one_mahler_two_block/_index|..]]

***

## Proof of (a): zero-import $2$-adic order-1 $k$-Mahler irrationality

### Step 1: $f(z) \notin \mathbb{Q}(z)$

Suppose $f(z) = U(z)/V(z)$ for polynomials $U, V \in \mathbb{Z}[z]$.
After cancelling common powers of $z$, write
$V(z) = \sum_{j=0}^D v_j z^j$ with $v_0 \ne 0$. Then for every
$n > \deg U$, $\sum_{j=0}^D v_j a_{n - j} = 0$, so $a_n$ is uniquely
determined by the $D$-tuple $(a_{n - D}, \dots, a_{n - 1}) \in \{0, 1\}^D$.
By the pigeonhole principle on $\{0, 1\}^D$, two such $D$-tuples repeat
and $c$ is eventually periodic, contradicting the hypothesis.

### Step 2: $f(z)$ is transcendental over $\mathbb{Q}(z)$ (Parseval proof)

Suppose for contradiction that $f(z)$ is algebraic of minimal degree
$d \ge 2$ over $\mathbb{Q}(z)$, with monic minimal polynomial
$M(z, Y) = Y^d + c_{d - 1}(z) Y^{d - 1} + \dots + c_0(z) \in \mathbb{Q}(z)[Y]$.
Set $a(z) := P(z)/Q(z) \in \mathbb{Q}(z)^\times$ and
$b(z) := -T(z)/Q(z) \in \mathbb{Q}(z)$, so
$f(z^k) = a(z) f(z) + b(z)$ in $\mathbb{Q}(\!(z)\!)$.

Because $M(z^k, f(z^k)) = 0$, the monic degree-$d$ polynomial
$a(z)^{-d} M(z^k, a(z) Y + b(z)) \in \mathbb{Q}(z)[Y]$ vanishes at
$Y = f(z)$ and hence equals $M(z, Y)$ identically. Comparing $Y^{d - 1}$
coefficients gives
$c_{d - 1}(z) = (d\, b(z) + c_{d - 1}(z^k))/a(z)$. Therefore
$\tilde{f}(z) := f(z) + \frac{1}{d} c_{d - 1}(z) \in \mathbb{Q}(\!(z)\!)$
satisfies the homogeneous relation

$$\tilde{f}(z^k) = a(z)\, \tilde{f}(z).$$

Its monic minimal polynomial
$\widetilde{M}(z, Y) = M(z, Y - \frac{1}{d} c_{d - 1}(z)) = Y^d + \tilde{c}_{d - 2}(z) Y^{d - 2} + \dots + \tilde{c}_0(z)$
is irreducible of degree $d \ge 2$, so $\tilde{c}_0(z) \in \mathbb{Q}(z)^\times$.
Again $\widetilde{M}(z, Y) = a(z)^{-d} \widetilde{M}(z^k, a(z) Y)$, so
comparing constant terms gives $\tilde{c}_0(z^k) = a(z)^d \tilde{c}_0(z)$.

Define $g(z) := \tilde{f}(z)^d / \tilde{c}_0(z) \in \mathbb{Q}(\!(z)\!)$.
Then $g(z^k) = g(z)$, and $g(z)$ is algebraic over $\mathbb{Q}(z)$. Its
monic minimal polynomial
$R(z, Y) = Y^s + \sum_{i < s} r_i(z) Y^i \in \mathbb{Q}(z)[Y]$ obeys
$R(z^k, Y) = R(z, Y)$, so $r_i(z^k) = r_i(z)$ for every $i$. Writing any
$r_i = u/v$ in lowest terms, $u(z^k)$ and $v(z^k)$ remain coprime (any
common complex root $\zeta$ gives a common root $\zeta^k$ of $u, v$), so
$\max(\deg u(z^k), \deg v(z^k)) = k \max(\deg u, \deg v)$, forcing
$\deg u = \deg v = 0$. Hence $R(Y) \in \mathbb{Q}[Y]$ has constant
coefficients. Factoring $R(Y)$ over $\mathbb{C}$ inside the integral
domain $\mathbb{C}(\!(z)\!)$ forces $g(z) = C \in \mathbb{Q}^\times$ to
be constant.

Thus $\tilde{f}(z)^d = C \tilde{c}_0(z) = U_0(z)/V_0(z)$ and
$\frac{1}{d} c_{d - 1}(z) = U_1(z)/V_1(z)$ for polynomials
$U_0, V_0, U_1, V_1 \in \mathbb{Z}[z]$ with $V_0, V_1 \not\equiv 0$. Set

$$H(z) := V_0(z) V_1(z) \tilde{f}(z) = V_0(z) V_1(z) f(z) + V_0(z) U_1(z) = \sum_{n=0}^\infty h_n z^n \in \mathbb{Z}[\![z]\!].$$

Then $H(z)^d = U_0(z) V_0(z)^{d - 1} V_1(z)^d =: W(z) \in \mathbb{Z}[z]$
is a polynomial. Because $a_n \in \{0, 1\}$, both $f(z)$ and $H(z)$ are
holomorphic on the open unit disk $|z| < 1$ and satisfy $H(z)^d = W(z)$
there. By Parseval's identity, for every $r \in (0, 1)$,

$$\sum_{n=0}^\infty h_n^2 r^{2n} = \frac{1}{2\pi} \int_0^{2\pi} |H(r e^{i\theta})|^2\, d\theta = \frac{1}{2\pi} \int_0^{2\pi} |W(r e^{i\theta})|^{2/d}\, d\theta \le \max_{|z| \le 1} |W(z)|^{2/d} =: K < \infty.$$

For every $N \ge 0$, letting $r \to 1^-$ gives
$\sum_{n=0}^N h_n^2 \le K$, hence $\sum_{n=0}^\infty h_n^2 \le K < \infty$.
Since $h_n \in \mathbb{Z}$, $h_n = 0$ for all sufficiently large $n$, so
$H(z) \in \mathbb{Z}[z]$ is a polynomial and
$f(z) = (H(z) - V_0(z) U_1(z))/(V_0(z) V_1(z)) \in \mathbb{Q}(z)$,
contradicting Step 1.

### Step 3: auxiliary series and $2$-adic valuation versus height

Put $d_0 := \max(\deg P, \deg Q, \deg T) \ge 0$, and fix integers

$$D := \left\lceil \frac{O \log_2 3}{L}\left(1 + \frac{d_0}{k - 1}\right) \right\rceil + 1 \ge 1, \qquad m := D.$$

Consider $E(z) := \sum_{j=0}^m A_j(z) f(z)^j$ with polynomials
$A_j(z) \in \mathbb{Q}[z]$ of degree at most $D$ ($(m + 1)(D + 1)$
unknowns). Vanishing of the first $R := (m + 1)(D + 1) - 1$ Taylor
coefficients of $E(z)$ gives $R$ homogeneous linear equations in $R + 1$
unknowns over $\mathbb{Q}$, which has a nonzero solution; clearing
denominators yields $A_0, \dots, A_m \in \mathbb{Z}[z]$ (not all zero,
$\deg A_j \le D$) with $E(z) \in z^R \mathbb{Z}[\![z]\!]$. By Step 2,
$E(z) \not\equiv 0$, so

$$E(z) = \sum_{n=r}^\infty c_n z^n \in \mathbb{Z}[\![z]\!], \qquad c_r \in \mathbb{Z} \setminus \{0\}, \qquad r \ge R = (m + 1)(D + 1) - 1 > m D.$$

Now suppose for contradiction that $\gamma_0 := f_2(q) = u_0 / v_0 \in \mathbb{Q}$
($u_0, v_0 \in \mathbb{Z}$, $v_0 \ge 1$). For each $h \ge 0$, define
$P_h := 3^{O d_0 k^h} P(q^{k^h}) \in \mathbb{Z}$,
$Q_h := 3^{O d_0 k^h} Q(q^{k^h}) \in \mathbb{Z} \setminus \{0\}$ (by
$Q(q^{k^h}) \ne 0$), and $T_h := 3^{O d_0 k^h} T(q^{k^h}) \in \mathbb{Z}$,
and define integers inductively by

$$u_{h+1} := P_h u_h - T_h v_h \in \mathbb{Z}, \qquad v_{h+1} := Q_h v_h \in \mathbb{Z} \setminus \{0\}, \qquad \gamma_h := \frac{u_h}{v_h} \in \mathbb{Q}.$$

Since $P(z) f(z) = Q(z) f(z^k) + T(z)$ holds in $\mathbb{Z}[\![z]\!]$
and evaluation at $q^{k^h} \in 2\mathbb{Z}_2$ is a continuous ring
homomorphism $\mathbb{Z}[\![z]\!] \to \mathbb{Z}_2$, induction on $h$
shows $\gamma_h = f_2(q^{k^h})$ in $\mathbb{Q}_2$ for all $h \ge 0$.

- **Exact $2$-adic valuation:** For all $h$ with $L k^h > v_2(c_r)$, the
  leading term $c_r (q^{k^h})^r$ of
  $E_h := \sum_{j=0}^m A_j(q^{k^h}) \gamma_h^j = E(q^{k^h})$ has
  strictly smallest $2$-adic valuation
  ($v_2(c_r) + L r k^h < L(r + 1) k^h \le v_2(c_n (q^{k^h})^n)$ for all
  $n \ge r + 1$). Therefore $E_h \ne 0$ and
  $v_2(E_h) = v_2(c_r) + L r k^h$. Setting
  $$M_h := 3^{O D k^h} v_h^m E_h = \sum_{j=0}^m \bigl(3^{O D k^h} A_j(q^{k^h})\bigr) u_h^j v_h^{m - j} \in \mathbb{Z} \setminus \{0\},$$
  we have $v_2(v_h) \ge 0$ (as $v_h \in \mathbb{Z} \setminus \{0\}$;
  no parity condition on $P(0)$ or $Q(0)$ is needed), so
  $v_2(M_h) \ge v_2(E_h) = v_2(c_r) + L r k^h$.
- **Archimedean upper bound:** Because $0 < q^{k^h} < 1$, the real
  values $|P(q^{k^h})|, |Q(q^{k^h})|, |T(q^{k^h})|$ are bounded by
  constants $C_P, C_Q, C_T$, and $|A_j(q^{k^h})| \le C_A$. Putting
  $C_0 := \max(1, C_P + C_T, C_Q) \ge 1$, induction on $h$ via
  $\sum_{t=0}^{h-1} k^t < k^h / (k - 1)$ yields
  $\max(|u_h|, |v_h|) \le \max(|u_0|, |v_0|) C_0^h 3^{O d_0 k^h / (k - 1)}$,
  hence
  $$|M_h| \le (m + 1) C_A \max(|u_0|, |v_0|)^m C_0^{m h} \cdot 3^{O\left(D + \frac{d_0 m}{k - 1}\right) k^h}.$$
- **Contradiction:** From $2^{v_2(c_r) + L r k^h} \le 2^{v_2(M_h)} \le |M_h|$,
  taking base-2 logarithms, dividing by $k^h$, and letting $h \to \infty$
  (using $h / k^h \to 0$) yields
  $$L m D < L r \le O(\log_2 3)\left(D + \frac{d_0 m}{k - 1}\right).$$
  With $m = D$, this gives
  $D < \frac{O \log_2 3}{L}(1 + \frac{d_0}{k - 1})$, contradicting the
  choice of $D$. Thus $f_2(q) \notin \mathbb{Q}$.

---

## Proof of (b): specialization to `L9960`, `L9400`, and balanced-pair `L1206`

### Self-contained fixed-point $2$-adic series reduction

For any expanding two-block pair $B_a(x) = (3^{O_a} x + C_a)/2^{L_a}$
with $r_a = 2^{L_a}/3^{O_a} \in (0, 1)$ and fixed points
$x^*_a = -C_a / (3^{O_a} - 2^{L_a})$ ($x^*_0 \ne x^*_1$), iterating
$x_{n} - x^*_0 = r_{a_n}(x_{n + 1} - x^*_0) - a_n (1 - r_1)(x^*_0 - x^*_1)$
from $x_0 = x(c)$ in $\mathbb{Q}_2$ yields (since $r_0^{n - S_n} r_1^{S_n} \to 0$
in $\mathbb{Q}_2$, where $S_n = \sum_{i < n} a_i$)

$$x(c) = x^*_0 - (1 - r_1)(x^*_0 - x^*_1) \sum_{n=0}^\infty a_n\, r_0^{n - S_n} r_1^{S_n}. \tag{1}$$

- **Equal-slope pairs (`L9960` with $q = 8/9$, `L9400` with $q = 128/243$):**
  Here $r_0 = r_1 = q$, so (1) simplifies to
  $x(c) = x^*_0 - (1 - q)(x^*_0 - x^*_1) f_2(q)$, giving
  $x(c) \notin \mathbb{Q} \iff f_2(q) \notin \mathbb{Q}$.
- **Balanced-pair `L1206` ($a_{2m} + a_{2m + 1} = 1$ for all $m \ge 0$):**
  Here $S_{2m} = m$ and $S_{2m + 1} = m + a_{2m}$; whenever
  $a_{2m + 1} = 1$, $a_{2m} = 0$ and so $S_{2m + 1} = m$. Setting
  $q_{\mathrm{bal}} := r_0 r_1 = 2^{37}/3^{24}$, (1) collapses to
  $$\sum_{n=0}^\infty a_n r_0^{n - S_n} r_1^{S_n} = \sum_{m=0}^\infty a_{2m} q_{\mathrm{bal}}^m + r_0 \sum_{m=0}^\infty (1 - a_{2m}) q_{\mathrm{bal}}^m = \frac{r_0}{1 - q_{\mathrm{bal}}} + (1 - r_0)\sum_{m=0}^\infty a_{2m} q_{\mathrm{bal}}^m,$$
  so clause (a) at $q_{\mathrm{bal}} = 2^{37}/3^{24}$ gives
  $x(c) \notin \mathbb{Q}$.

### Verification of the named families

1. **Base-$k$ missing-digit / Cantor fractal languages ($k \ge 2$,
   $0 \in A \subsetneq \{0, \dots, k - 1\}$, $|A| \ge 2$):**
   $f_A(z) = (\sum_{a \in A} z^a) f_A(z^k)$ ($P = 1$,
   $Q(z) = \sum_{a \in A} z^a$, $T = 0$), with $Q(q^{k^t}) \ge 1 > 0$.
   Picking $d \notin A$ and $a \in A \setminus \{0\}$, $c_A$ has
   infinitely many $1$s (at $a k^m$) and zero-runs of length
   $k^m \to \infty$ (on $[d k^m, (d + 1) k^m)$), so it is not eventually
   periodic.
2. **Even-base digit-sum parity ($a_n = s_k(n) \bmod 2$, $k \ge 2$ even):**
   Put $Q_0(z) := \sum_{r=0}^{k-1} (-1)^r z^r = (1 - z^k)/(1 + z) > 0$
   on $(0, 1)$. Then $g(z) := \frac{1}{1 - z} - 2 f(z) = \sum (-1)^{s_k(n)} z^n$
   obeys $g(z) = Q_0(z) g(z^k)$, yielding
   $2 f(z) - 2 Q_0(z) f(z^k) = \frac{1}{1 - z} - \frac{Q_0(z)}{1 - z^k} = \frac{1}{1 - z} - \frac{1}{1 + z} = \frac{2z}{1 - z^2}$,
   i.e. $(1 - z^2) f(z) = (1 - z^2) Q_0(z) f(z^k) + z$ with
   $Q(q^{k^t}) > 0$. For non-periodicity of $u_n = (-1)^{s_k(n)}$: if
   $u_{n + P} = u_n$ for $n \ge N_0$ ($P = k^a q$, $k \nmid q$),
   $u_{k m} = u_m$ reduces to eventual period $q$, and picking
   $k^m > \max(N_0, j + q)$ gives
   $u_{j + q} = -u_{k^m + j + q} = -u_{k^m + j} = u_j$ (purely
   periodic). Letting $q \ge 1$ be the minimal pure period forces
   $k \nmid q$, so $q = k t + r$ ($1 \le r \le k - 1$); then
   $u_{j + t} = (-1)^r u_j$ (from $u_{k j} = u_{k j + q}$) and
   $u_{j + t + 1} = (-1)^{k - r} u_j$ (from $u_{k j + k - r} = u_{k(j + t + 1)}$).
   Because $k$ is even, $(-1)^{k - r} = (-1)^r$, forcing
   $u_{m + 1} = u_m$ for all $m \ge t$, contradicted at
   $m = k(t + 1)$ where $u_{m + 1} = -u_m$.
3. **Regular Paperfolding ($p_{4n} = 1, p_{4n+2} = 0, p_{2n+1} = p_n$):**
   $(1 - z^4) f(z) = z(1 - z^4) f(z^2) + 1$, $Q(q^{2^t}) > 0$. By
   induction $p_{2^r(2m + 1) - 1} = p_{2m} = 1 - (m \bmod 2)$; if
   periodic with period $P = 2^r u$ ($u$ odd) past $N_0$, taking
   $n = 2^r(4m + 1) - 1 \ge N_0$ gives $p_n = 1$ while
   $p_{n + 2P} = p_{2^r(2(2m + u) + 1) - 1} = p_{4m + 2u} = 0$,
   contradiction.
4. **Period-Doubling ($d_{2n} = 1, d_{2n+1} = 1 - d_n$, i.e.
   $d_n = (v_2(n + 1) + 1) \bmod 2$):**
   $(1 - z) f(z) = -z(1 - z) f(z^2) + 1$, $Q(q^{2^t}) < 0$. If periodic
   with period $P = 2^r u$ ($u$ odd) past $N_0$, taking
   $n = 2^{r + 1} m - 1 \ge N_0$ ($m$ odd) gives $v_2(n + 1) = r + 1$
   versus $v_2(n + P + 1) = r$, so $d_n \ne d_{n + P}$, contradiction.
5. **Fredholm ($a_n = 1 \iff n = k^m$):** $f(z) = f(z^k) + z$ with
   $Q = 1$, non-periodic since gaps $k^{m + 1} - k^m \to \infty$.

All functional equations, `L1206` balanced-pair Thue-Morse collapse,
and explicit auxiliary series $E(q^{k^h})$ valuations are verified in
exact integer/rational arithmetic in
[the evidence script](evidence/main.py). $\blacksquare$
