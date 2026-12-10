---
name: theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_proof
desc: |
  Complete proof of L13747: two-hop pair composition and exact 2-adic
  convergence to xi_b, exact cancellation of b in Phi = -xi_b - xi_(bar b)
  into four Tschakaloff series at Q = 81/64, verification of every
  Vaananen-Wallisser (1989) Satz parameter including non-commensurability and
  exponent < 16, and derivation of the uniform quadratic height floor.
tags: []
sources: []
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_proof

[[theory/g1_tower/L13747_uniform_complementary_pair_height_floor_satz/_index|..]]

***

Clause `(a)` is completely self-contained given the ordinary all-even-gap bank
hop identity (also recorded in
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577 (D)]]). Clause
`(b)` consumes
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989), Satz (pp. 200–201)]]
at $(p, \ell, \sigma, \varepsilon) = (2, 4, 0, 1/4)$, whose library read status
is *claims checked; proof not read*.

## Proof of Clause (a): Two-hop composition, $2$-adic entrance, and four-point decomposition

### Step 1. Single-hop and two-hop pair composition

Under the shortcut map $T$, an odd anchor state $x$ of odd-run depth $d \ge 1$
has bank $m := (x + 1)/2^d$ odd. After $d$ odd steps, $T^d(x) = 3^d m - 1$;
after an all-even gap of exact length $g \ge 1$ ($v_2(3^d m - 1) = g$), the
next anchor state $x' = (3^d m - 1)/2^g$ has depth $d' \ge 1$ and odd bank
$m' = (x' + 1)/2^{d'}$, yielding the exact bank hop identity

$$
2^{g + d'} m' = 3^d m + (2^g - 1).
$$

Now fix $b = (b_j)_{j \ge 0} \in \{0, 1\}^{\mathbb{N}_0}$. On tape $b$, anchor
$i$ has depth $d_i = 20 + i$. At pair $j \ge 0$, write $d := d_{2 j} = 20 + 2 j$
and $a := d/2 = 10 + j$; the two consecutive hops of pair $j$ take depth $d$
with gap $g_1 := a + b_j$ to depth $d + 1$, and then depth $d + 1$ with gap
$g_2 := a + 1 - b_j$ to depth $d + 2$:

$$
2^{g_1 + d + 1} m_{2 j + 1} = 3^d m_{2 j} + (2^{g_1} - 1),
\qquad
2^{g_2 + d + 2} m_{2 j + 2} = 3^{d + 1} m_{2 j + 1} + (2^{g_2} - 1).
$$

Multiplying the second equation by $2^{g_1 + d + 1}$ and substituting the
first eliminates $m_{2 j + 1}$:

- the odd dilation factor is $3^{d + (d + 1)} = 3^{2 d + 1}$;
- the $2$-adic shift exponent is $(g_1 + d + 1) + (g_2 + d + 2) = (2 a + 1) + 2 d + 3 = 3 d + 4$ (independent of $b_j$, since $2 a = d$);
- the pair toll is

$$
F_{b_j} := 3^{d + 1}(2^{a + b_j} - 1) + 2^{a + b_j + d + 1}(2^{a + 1 - b_j} - 1)
= 2^{2 a + d + 2} - 3^{d + 1} + 2^{a + b_j}(3^{d + 1} - 2^{d + 1}).
$$

Thus the pair step reads $2^{3 d + 4} m_{2 j + 2} = 3^{2 d + 1} m_{2 j} + F_{b_j}$.
Because $a = 10 + j \ge 10$ and $d \ge 20$, $2^{2 a + d + 2}$ and
$2^{a + b_j}(3^{d + 1} - 2^{d + 1})$ are even while $3^{d + 1}$ is odd, so
$F_{b_j}$ is odd for both $b_j \in \{0, 1\}$.

### Step 2. Accumulated exponents, $2$-adic entrance $\xi_b$, and exact congruence

Summing the pair shift increments $3(20 + 2 r) + 4 = 6 r + 64$ and odd-count
increments $2(20 + 2 r) + 1 = 4 r + 41$ over $0 \le r < j$ gives

$$
K_j := \sum_{r = 0}^{j - 1} (6 r + 64) = 3 j^2 + 61 j,
\qquad
P_j := \sum_{r = 0}^{j - 1} (4 r + 41) = 2 j^2 + 39 j.
$$

Iterating the pair relation backward across $0 \le j < n$ expresses the initial
bank $M = m_0$ in terms of the terminal bank $m_{\mathrm{end}} = m_{2 n}$ as

$$
M = \frac{2^{K_n} m_{\mathrm{end}}}{3^{P_n}} - \sum_{j = 0}^{n - 1} \frac{2^{K_j} F_{b_j}}{3^{P_{j + 1}}}.
$$

Since $3^{P_{j + 1}}$ is a unit in $\mathbb{Z}_2$, $F_{b_j}$ is odd, and
$K_j = 3 j^2 + 61 j \to +\infty$, the negative infinite series

$$
\xi_b := -\sum_{j = 0}^\infty \frac{2^{K_j} F_{b_j}}{3^{P_{j + 1}}}
$$

converges in $\mathbb{Z}_2$ to a unique $2$-adic integer. Its $j = 0$ term has
$K_0 = 0$ and odd numerator $F_{b_0}$, while every $j \ge 1$ term has
$K_j \ge 64 > 0$, so $\xi_b \in \mathbb{Z}_2^\times$ is odd. Applying the exact
same backward series from any hop index $k \ge 0$ produces an odd $2$-adic bank
$\xi_b^{(k)} \in \mathbb{Z}_2^\times$ whose first single-hop toll $2^{g_k} - 1$
is odd while all subsequent terms carry positive powers of $2$, confirming that
every intermediate and terminal bank of the infinite $2$-adic trajectory is
odd. In particular, at $k = 2 n$, both $m_{\mathrm{end}}$ (supplied odd) and
the infinite terminal bank $\xi_b^{(2 n)}$ are odd, so
$m_{\mathrm{end}} - \xi_b^{(2 n)} \in 2 \mathbb{Z}_2$, whence

$$
M - \xi_b = \frac{2^{K_n}}{3^{P_n}}\bigl(m_{\mathrm{end}} - \xi_b^{(2 n)}\bigr)
\implies v_2(M - \xi_b) \ge K_n + 1 = 3 n^2 + 61 n + 1.
$$

(Note that merely truncating the infinite series at $j < n$ without imposing
odd terminal parity yields only $K_n$ bits; oddness of both terminal banks
supplies the extra bit $K_n + 1$.)

### Step 3. Exact cancellation of $b$ in $\Phi = -\xi_b - \xi_{\bar{b}}$ and signed remainder $\Psi_b$

For either choice $b_j \in \{0, 1\}$, we have $\{b_j, 1 - b_j\} = \{0, 1\}$, so
$2^{a + b_j} + 2^{a + 1 - b_j} = 3 \cdot 2^a$. Summing the pair tolls for $b$
and $\bar{b}$ cancels $b_j$ completely:

$$
F_{b_j} + F_{1 - b_j}
= 2^{2 a + d + 3} - 2 \cdot 3^{d + 1} + 3 \cdot 2^a (3^{d + 1} - 2^{d + 1})
= 3^{d + 1}(3 \cdot 2^a - 2) + (2^{2 a + d + 3} - 3 \cdot 2^{a + d + 1}).
$$

Dividing by $3^{P_{j + 1}}$ and noting $P_{j + 1} - (d + 1) = P_j + d$ (as
$P_{j + 1} - P_j = 2 d + 1$), the $j$-th summand of
$\Phi := -\xi_b - \xi_{\bar{b}}$ splits into four monomials:

$$
\frac{2^{K_j}(F_{b_j} + F_{1 - b_j})}{3^{P_{j + 1}}}
= \frac{3 \cdot 2^{K_j + a}}{3^{P_j + d}} - \frac{2 \cdot 2^{K_j}}{3^{P_j + d}} + \frac{2^{K_j + 2 a + d + 3}}{3^{P_{j + 1}}} - \frac{3 \cdot 2^{K_j + a + d + 1}}{3^{P_{j + 1}}}.
$$

Set $Q := 3^4 / 2^6 = 81/64$, so $Q^{-\binom{j}{2}} = 2^{6 \binom{j}{2}} / 3^{4 \binom{j}{2}}$.
Using $K_j = 6 \binom{j}{2} + 64 j$, $P_j = 4 \binom{j}{2} + 41 j$,
$a = j + 10$, and $d = 2 j + 20$, the four exponent pairs expand linearly in
$j$ after factoring out $Q^{-\binom{j}{2}}$:

- Term 1: $K_j + a = 6 \binom{j}{2} + 65 j + 10$, $P_j + d = 4 \binom{j}{2} + 43 j + 20$, giving $c_1 = 3 \cdot 2^{10} / 3^{20}$, $z_1 = 2^{65} / 3^{43}$.
- Term 2: $K_j = 6 \binom{j}{2} + 64 j$, $P_j + d = 4 \binom{j}{2} + 43 j + 20$, giving $c_2 = -2 / 3^{20}$, $z_2 = 2^{64} / 3^{43}$.
- Term 3: $K_j + 2 a + d + 3 = 6 \binom{j}{2} + 68 j + 43$, $P_{j + 1} = 4 \binom{j}{2} + 45 j + 41$, giving $c_3 = 2^{43} / 3^{41}$, $z_3 = 2^{68} / 3^{45}$.
- Term 4: $K_j + a + d + 1 = 6 \binom{j}{2} + 67 j + 31$, $P_{j + 1} = 4 \binom{j}{2} + 45 j + 41$, giving $c_4 = -3 \cdot 2^{31} / 3^{41}$, $z_4 = 2^{67} / 3^{45}$.

Hence $\Phi = \sum_{\ell = 1}^4 c_\ell T_Q(z_\ell)$, independent of $b$.
Subtracting instead of adding gives
$F_{b_j} - F_{1 - b_j} = (2 b_j - 1)(F_1 - F_0) = (2 b_j - 1) 2^a (3^{d + 1} - 2^{d + 1})$,
so dividing by $3^{P_{j + 1}}$ gives
$\Psi_b := -\xi_b + \xi_{\bar{b}} = (2^{10}/3^{20}) T_{Q, b}(z_1) - (2^{31}/3^{41}) T_{Q, b}(z_4)$
and $-2 \xi_b = \Phi + \Psi_b$.

## Proof of Clause (b): Väänänen–Wallisser Satz instantiation and uniform height floor

### Step 1. Exact check of every Satz hypothesis

In the notation of
[[../library/vaananen_wallisser_1989_tschakaloff_independence/satz|Väänänen–Wallisser (1989), Satz (pp. 200–201)]],
take $p = 2$, $\ell = 4$, $\sigma = 0$, $\varepsilon = 1/4$, and
$q = r/s = 81/64$, so $(r, s) = (81, 64)$, $\gcd(r, s) = 1$, $|r| = 81 > 1$,
$s = 64 \ge 1$, ordinary rational height $h = h(q) = \max(|r|, s) = 81 = 3^4$,
$\delta(2) = 1$, and $|s|_2 = |2^6|_2 = 2^{-6}$.

For $f(x) = \sum_{j \ge 0} q^{-\binom{j + 1}{2}} x^j$, since
$\binom{j + 1}{2} - j = \binom{j}{2}$, we have $f(q z) = T_Q(z)$ term by
term. Thus $\Phi = \sum_{u = 1}^4 c_u f(\alpha_u)$ at the four nonzero
rational arguments $\alpha_u := q z_u$:

$$
\alpha_1 = \frac{2^{59}}{3^{39}}, \qquad
\alpha_2 = \frac{2^{58}}{3^{39}}, \qquad
\alpha_3 = \frac{2^{62}}{3^{41}}, \qquad
\alpha_4 = \frac{2^{61}}{3^{41}}.
$$

We verify $\alpha_u / \alpha_v \ne q^m$ for all $1 \le u < v \le 4$ and every
$m \in \mathbb{Z}$ (including $m = 0$ and negative $m$):

- Because $v_3(q) = 4$, any power $q^m$ has $v_3(q^m) = 4 m \equiv 0 \pmod 4$.
- Across the two pairs $\{1, 2\}$ ($v_3 = -39$) and $\{3, 4\}$ ($v_3 = -41$),
  every ratio $\alpha_u / \alpha_v$ has $v_3(\alpha_u / \alpha_v) = \pm 2 \not\equiv 0 \pmod 4$,
  impossible for $q^m$.
- Within $\{1, 2\}$ or $\{3, 4\}$, $v_3(\alpha_u / \alpha_v) = 0$ forces $m = 0$,
  hence $q^m = 1$, whereas $\alpha_1 / \alpha_2 = \alpha_3 / \alpha_4 = 2 \ne 1$.

Moreover, $v_2(q) = -6$, so the $j$-th term of $f(\alpha_u)$ has $2$-adic
valuation $6 \binom{j + 1}{2} + j v_2(\alpha_u) \to +\infty$, confirming
$2$-adic convergence of all four values $f(\alpha_u) \in \mathbb{Q}_2$, and
the constant slot is $f(0) = 1$.

### Step 2. Window inequality $\gamma < \Gamma(4, 0)$ and exponent bound $< 16$

The Satz window parameter at $p = 2, h = 81, |s|_2 = 2^{-6}$ is

$$
\gamma := \delta(2) + \frac{\ln |s|_2}{\ln h} = 1 - \frac{6 \ln 2}{4 \ln 3} = 1 - \frac{6}{4 \log_2 3}.
$$

From $3^4 = 81 > 64 = 2^6$ we have $\log_2 3 > 3/2$, so $\gamma > 0$. From
$3^{17} = 129{,}140{,}163 < 134{,}217{,}728 = 2^{27}$ we have
$\log_2 3 < 27/17$, hence $6 / (4 \log_2 3) > 17/18$ and $\gamma < 1/18$.

At $(\ell, \sigma) = (4, 0)$, the Satz window ceiling and exponent are

$$
\Gamma(4, 0) = \frac{9 - \sqrt{65}}{8},
\qquad
\theta(4, 0, \gamma) = \frac{7 + \sqrt{65}}{2 - \gamma(9 + \sqrt{65})}.
$$

Using $65 < (81/10)^2 = 6561/100$, we have $\sqrt{65} < 81/10$, hence:

- $\Gamma(4, 0) > (9 - 81/10)/8 = 9/80 > 1/18 > \gamma > 0$, verifying
  condition (2) of the Satz strictly;
- $2 - \gamma(9 + \sqrt{65}) > 2 - \frac{1}{18} \cdot \frac{171}{10} = 2 - \frac{19}{20} = \frac{21}{20} > 0$;
- $\theta(4, 0, \gamma) < \frac{151/10}{21/20} = \frac{302}{21}$;
- at $\varepsilon = 1/4$, the measure exponent obeys

$$
\kappa := \delta(2) + \theta(4, 0, \gamma) + \frac{1}{4} < \frac{5}{4} + \frac{302}{21} = \frac{1313}{84} < 16.
$$

### Step 3. Linear form, mutual irrationality, and uniform height floor

By the Satz at $(p, \ell, \sigma, \varepsilon) = (2, 4, 0, 1/4)$, there exists
an effectively computable constant $\Lambda > 0$ depending ONLY on
$(q, 2, \alpha_1, \dots, \alpha_4, 4, 0, 1/4)$ (hence completely independent of
$b$, $n$, $M$, and $\widetilde{M}$) such that every nonzero integer linear form
$L = h_0 f(0) + \sum_{u = 1}^4 h_u f(\alpha_u)$ satisfies
$|L|_2 > \Lambda H^{-\kappa}$ where $H := \max(|h_0|, |h_1|, \dots, |h_4|) \ge 1$.

In particular, $1, f(\alpha_1), \dots, f(\alpha_4)$ are $\mathbb{Q}$-linearly
independent in $\mathbb{Q}_2$. Because $c_1, c_2, c_3, c_4$ are all nonzero
rationals, $\Phi = \sum_{u = 1}^4 c_u f(\alpha_u)$ is irrational in
$\mathbb{Q}_2$. If both $\xi_b$ and $\xi_{\bar{b}}$ were rational, their sum
$-\Phi$ would be rational, a contradiction; thus at most one member of any
complementary pair $(b, \bar{b})$ admits a rational compatible infinite initial
bank in $\mathbb{Z}_2$.

Now let $M, \widetilde{M} \ge 1$ be positive odd integer initial banks
following the first $2 n$ ordinary hops of $b$ and $\bar{b}$ respectively (with
odd terminal banks). Clearing denominators by $3^{41}$ (a $2$-adic unit; every
$3^{41} c_u \in \mathbb{Z} \setminus \{0\}$), form the nonzero integer linear
combination

$$
L := 3^{41}(M + \widetilde{M} + \Phi)
= 3^{41}(M + \widetilde{M}) f(0) + \sum_{u = 1}^4 (3^{41} c_u) f(\alpha_u).
$$

Its coefficient height satisfies
$1 \le 3^{41} \le H \le c_0 (M + \widetilde{M} + 1) \le 3 c_0 \max(M, \widetilde{M})$,
where $c_0 := \max\bigl(3^{41}, \max_{1 \le u \le 4} |3^{41} c_u|\bigr) = 3^{41}$
(since $\max_u |3^{41} c_u| = 2^{43} < 3^{41}$). By Clause `(a)`,
$v_2(M - \xi_b) \ge K_n + 1$ and $v_2(\widetilde{M} - \xi_{\bar{b}}) \ge K_n + 1$,
and since $3^{41}$ is odd,

$$
|L|_2 = |M + \widetilde{M} - \xi_b - \xi_{\bar{b}}|_2
\le \max\bigl(|M - \xi_b|_2, |\widetilde{M} - \xi_{\bar{b}}|_2\bigr)
\le 2^{-K_n - 1}.
$$

Combining this with the Satz lower bound and $H \ge 1, \kappa < 16$ gives

$$
2^{-K_n - 1} \ge |L|_2 > \Lambda H^{-\kappa} \ge \Lambda H^{-16}
\ge \Lambda \bigl(3 c_0 \max(M, \widetilde{M})\bigr)^{-16}.
$$

Taking base-$2$ logarithms and dividing by $16$ yields

$$
\max(\log_2 M, \log_2 \widetilde{M})
> \frac{K_n + 1}{16} - \frac{\log_2(\Lambda^{-1})}{16} - \log_2(3 c_0)
= \frac{3 n^2 + 61 n}{16} - C_*,
$$

where $C_* := \max\bigl(0,\; \log_2(3 c_0) + \frac{\log_2(\Lambda^{-1}) - 1}{16}\bigr)$
is an effective absolute constant independent of $b$, $n$, $M$, and
$\widetilde{M}$.
