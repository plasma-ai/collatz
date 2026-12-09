---
name: theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/_proof
desc: |
  Complete proof of L13737: explicit J = 2^70 positive-headroom (V2)
  clearance cycle with 4 < m_i < 256, m_i == 1 (mod 256), and clearances
  116 or 118; verbatim f_81^(q) and L13622(b)(ii) extension to q^(-1) N;
  2-line P1-B negative-mass ceiling; exhaustive min C_1(64) = 34,098,946,047
  and Z_1^(5)(64) < 2^(-154); and V^15 (U - (x + 1) V) obstruction to L13718(b).
tags: []
sources: []
created: 2026-12-09T02:30:00Z
updated: 2026-12-09T02:30:00Z
---

# theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/_proof

[[theory/g1_tower/L13737_positive_headroom_clearance_cycle_and_p1b_ceiling/_index|..]]

***

## Proof of (a1): Positive-headroom `(V2)` clearance cycle

Set $J := 2^{70}$, $b := 64\log_2(3/2) = 37.437600046153995...$, and
$S := \lceil b J \rceil + 1$. Because $b$ is irrational, $b J \notin \mathbb{Z}$,
so $\delta := S - b J \in (1, 2)$ and $S / J = b + \delta / J \in (37, 38)$.
For every integer $i \in \mathbb{Z}$, define

$$
g_i := \left\lfloor \frac{(i + 1) S}{J} \right\rfloor - \left\lfloor \frac{i S}{J} \right\rfloor.
$$

Then $g_{i + J} = g_i$ for all $i \in \mathbb{Z}$, $g_i \in \{37, 38\}$ (since
$S/J \in (37, 38)$), and $\sum_{i=0}^{J-1} g_i = S$. Consider the periodic
parity word of period $N_{\mathrm{per}} := 64 J + S$ repeating the $J$ blocks
$1^{64} 0^{g_i}$ ($0 \le i < J$).

**1. Anchor-bank recurrence and exact bounds $4 < 10 < m_i < 256$.**
At anchor $i$, write $x_i + 1 = 2^{64} m_i$. Following $64$ odd shortcut steps
gives $x_{e_i} = 3^{64} m_i - 1$, and following $g_i$ even steps gives
$x_{i+1} = (3^{64} m_i - 1)/2^{g_i}$, i.e.,

$$
2^{64 + g_i} m_{i+1} = 3^{64} m_i + 2^{g_i} - 1,
\qquad
m_{i+1} = \lambda_i m_i + c_i,
$$

where $\lambda_i := 3^{64} / 2^{64 + g_i} = 2^{b - g_i}$ and
$c_i := 2^{-64}(1 - 2^{-g_i})$. The period multiplier is
$\Lambda := \prod_{r=0}^{J-1} \lambda_r = 2^{b J - S} = 2^{-\delta} \in (1/4, 1/2)$,
so $1 - \Lambda \in (1/2, 3/4)$ and the periodic linear system has the unique
positive rational solution

$$
m_i = \frac{1}{1 - \Lambda} \sum_{t=0}^{J-1} c_{i - 1 - t} \Pi(i, t),
\qquad
\Pi(i, t) := \prod_{r=1}^{t} \lambda_{i - r} = 2^{b t - G(i, t)},
$$

where $G(i, t) := \sum_{r=1}^{t} g_{i - r} = \lfloor i S / J \rfloor - \lfloor (i - t) S / J \rfloor$
(exact for all $i \in \mathbb{Z}$ and $0 \le t \le J - 1$ by the global floor
formula for $g_k$). Since $\lfloor u \rfloor - \lfloor v \rfloor \in (u - v - 1,\, u - v + 1)$
for all real $u, v$, we have $t S / J - 1 < G(i, t) < t S / J + 1$. Substituting
$b = S / J - \delta / J$ yields

$$
b t - G(i, t) = \left(\frac{t S}{J} - G(i, t)\right) - \frac{\delta t}{J}.
$$

Because $0 \le t \le J - 1$ and $\delta \in (1, 2)$, the upper bound is
$b t - G(i, t) < 1 - 0 = 1$ ($\Pi(i, t) < 2$), and the lower bound is
$b t - G(i, t) > -1 - \delta > -3$ ($\Pi(i, t) > 1/8$). Using
$c_k \in (2^{-64}(1 - 2^{-37}),\, 2^{-64})$, $1 - \Lambda \in (1/2, 3/4)$, and
$J = 2^{70}$, summing over $0 \le t < J$ gives for every $0 \le i < J$:

$$
m_i > \frac{4}{3} \cdot 2^{70} \cdot 2^{-64}(1 - 2^{-37}) \cdot \frac{1}{8}
= \frac{32}{3}(1 - 2^{-37}) > 10 > 4,
\qquad
m_i < 2 \cdot 2^{70} \cdot 2^{-64} \cdot 2 = 256.
$$

**2. Odd numerator, common odd denominator coprime to $6$, and nonintegrality.**
Put $a_k := 64 + g_k \ge 101$. Unrolling $2^{a_k} m_{k+1} = 3^{64} m_k + (2^{g_k} - 1)$
for $J$ steps by induction gives

$$
\bigl(2^{64 J + S} - 3^{64 J}\bigr) m_i
= N_i
:= \sum_{t=0}^{J-1} 3^{64 t} 2^{\sum_{u=t+2}^{J} a_{i - u}} \bigl(2^{g_{i - 1 - t}} - 1\bigr).
$$

The denominator $Q := 2^{64 J + S} - 3^{64 J}$ is positive (as $\Lambda < 1/2$),
odd, and congruent to $2^{64 J + S} \not\equiv 0 \pmod 3$, so $\gcd(Q, 6) = 1$.
In $N_i$, every term $0 \le t \le J - 2$ carries a positive power of $2$
($\ge 2^{101}$), while the $t = J - 1$ term is $3^{64(J-1)}(2^{g_i} - 1)$, which
is odd. Hence $N_i$ is odd, so in lowest terms $m_i = p_i / q_i$ has both
$p_i$ and $q_i$ odd with $\gcd(q_i, 6) = 1$. Moreover, each shortcut step
$x \mapsto (3x + 1)/2$ or $x/2$ preserves or divides the lowest-terms odd
denominator; by periodicity around the full cycle, every phase has the exact
same odd denominator $q \mid Q$ with $\gcd(q, 6) = 1$.

Reducing $2^{64 + g_i} m_{i+1} = 3^{64} m_i + 2^{g_i} - 1$ modulo $256$ in
$\mathbb{Z}_{(2)}$ (using $64 + g_i > g_i \ge 37 \ge 8$) yields
$3^{64} m_i \equiv 1 \pmod{256}$. Because $(\mathbb{Z}/256\mathbb{Z})^\times \cong \mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/64\mathbb{Z}$
has exponent $64$, we have $3^{64} \equiv 1 \pmod{256}$, whence
$m_i \equiv 1 \pmod{256}$ in $\mathbb{Z}_{(2)}$. Since no integer in $(4, 256)$
is congruent to $1 \pmod{256}$, $m_i \notin \mathbb{Z}$ (so $q > 1$), and
every anchor $x_i = 2^{64} m_i - 1$ is a nonintegral positive rational.

**3. Exact parity word, positive headroom, `(V2)`, and clearances $116$ or $118$.**
Because $m_i \in \mathbb{Z}_{(2)}^\times$, at odd phase $0 \le j < 64$ of block
$i$ we have $x_{i, j} = 2^{64 - j} 3^j m_i - 1$ (odd numerator), with
$v_2(x_{i, j} + 1) = 64 - j$ and bank $(x_{i, j} + 1)/2^{64 - j} = 3^j m_i \ge m_i > 10 > 1$,
so $H(x_{i, j}) = \log_2(3^j m_i) > 3 > 0$ and `(V2)` holds strictly. At the
exit $j = 64$, the bank recurrence gives
$x_{e_i} = 3^{64} m_i - 1 = 2^{g_i}(2^{64} m_{i+1} - 1) = 2^{g_i} x_{i+1}$,
where $x_{i+1}$ has odd numerator; hence $v_2(x_{e_i}) = g_i$ exactly, and
for every even phase $0 \le r < g_i$ we have $x_{e_i + r} = 2^{g_i - r} x_{i+1}$
(even numerator, so $v_2(x_{e_i + r} + 1) = 0$), with
$x_{e_i + r} + 1 > 2(2^{64} \cdot 10 - 1) > 2^{68} > 1 = 2^{v_2(x_{e_i + r} + 1)}$
(strict positive headroom and strict `(V2)`). Thus the orbit executes the exact
prescribed parity word $(1^{64} 0^{g_0} \dots 1^{64} 0^{g_{J-1}})^\infty$.

Along block $i$ ($c_i \le t < c_{i+1}$), $B_t = 3 a_t - 2 t$ drops by $5$ at
each odd step ($a_{c_i + j} = 64 - j$) and is $-2 t$ on even steps, while
$B_{c_{i+1}} - B_{c_i} = 3(64 - 64) - 2(64 + g_i) < 0$. Hence $B_{c_i}$ is
strictly decreasing in $i$ and strictly exceeds $B_t$ on $(c_i, c_{i+1})$, so
every $c_i$ is a pd anchor of depth $64$. After exit $e_i = c_i + 64$,
$3 a_{e_i + t} - 2 t$ is negative for $1 \le t < g_i$, attains
$3 \cdot 64 - 2 g_i \in \{116, 118\}$ at $t = g_i$ ($c_{i+1}$), and is strictly
smaller for all $t > g_i$ (as $B_{e_i + t} < B_{c_{i+1}}$). Thus every hop has
exact clearance $Q_i = 192 - 2 g_i \in \{116, 118\}$ forever.

---

## Proof of (a2): Verbatim extension of `L13622(b)(ii)` to $q^{-1}\mathbb{N}$

Fix any odd integer $q \ge 1$ with $3 \nmid q$. On numerators $n \ge 1$
representing $x = n/q \in q^{-1}\mathbb{N}$, the shortcut map acts as
$T_q(n) = n/2$ ($n$ even) and $(3 n + q)/2$ ($n$ odd), with
$v_2(n/q + 1) = v_2(n + q)$ since $q$ is odd.

1. **Twisted mod-$81$ Lyapunov vector.** The inverse preimages of $z \ge 1$
   under $T_q$ are $2 z$ (weight $1$) and, when $2 z \equiv q \pmod 3$,
   $(2 z - q)/3 \ge 1$ (weight $3$). Since $\gcd(q, 3) = 1$, $q$ is invertible
   modulo $81$; define $f_{81}^{(q)}(z) := f_{81}(q^{-1} z \bmod 81) \in [1, 3000]$
   using the 81-entry vector $f_{81}$ of
   [[theory/g1_tower/L13622_lyapunov_clearance_density_and_drift/_index|L13622(a)]].
   Putting $\tilde{z} := q^{-1} z \bmod 81$, we have
   $q^{-1}(2 z) \equiv 2 \tilde{z} \pmod{81}$,
   $2 z \equiv q \pmod 3 \iff \tilde{z} \equiv 2 \pmod 3$, and as
   $j \in \{0, 1, 2\}$ varies, $q^{-1}((2 z - q)/3 + 27 j) \bmod 81$ permutes
   the exact three-element set $\{((2 \tilde{z} - 1)/3 + 27 j') \bmod 81 : j' \in \{0, 1, 2\}\}$.
   Hence `L13622(a)`'s 81 integer inequalities transfer verbatim to $f_{81}^{(q)}$,
   certifying $W_t^{(q)}(z) \le 3000 (3001/1000)^t$ for all $z \ge 1$ and $t \ge 0$.
2. **Shifted numerator dynamics $U_j := n_j + q$.** On odd steps
   $U_{j+1} = \frac{3}{2} U_j$; on even steps ($n_j \ge 2 \implies U_j > q$),
   $U_{j+1} = \frac{1}{2}(U_j + q) = \frac{1}{2} U_j (1 + q/U_j) < U_j < \frac{3}{2} U_j$.
   On $\{1 \le n \le X : 3 v_2(U_t) - 2 t \ge u\}$ with
   $d := \lceil (2 t + u)/3 \rceil$, $2^d \mid U_t$ implies
   $U_t \ge 2^d \ge 2^{2 t / 3}$, so backwards induction gives
   $U_j \ge (2/3)^{t - j} 2^{2 t / 3}$ for all $0 \le j < t$. Summing yields
   $\sum_{j=0}^{t-1} q/U_j \le q \cdot 2^{-2 t / 3} \sum_{m=1}^{t} (3/2)^m < 3 q (3/2^{5/3})^t \le 3 q$
   (since $3^3 < 2^5$), whence $U_t \le e^{3 q} (X + q) 3^o 2^{-t}$ and
   $\#\{1 \le n \le X : 3 v_2(T^t(n/q) + 1) - 2 t \ge u\} \le 3000 e^{3 q} (X + q)(t + 1) 2^{-u/3 - \eta_{81} t}$
   with the identical exponent $\eta_{81} = 5/3 - \log_2(3001/1000) > 812/10000$.
3. **Parity bijection, exit-value bound, and three-case balance.** Since $q$ is
   odd, induction on $b \ge 0$ gives $T_q^b(n + 2^b) = T_q^b(n) + 3^{o_b(n)}$
   with identical first $b$ parities, so $n \bmod 2^b \mapsto (T_q^j(n) \bmod 2)_{0 \le j < b}$
   is a bijection from $\mathbb{Z}/2^b\mathbb{Z}$ onto $\{0, 1\}^b$. Along any
   word $w \in \{0, 1\}^b$ with $o$ ones and $2^b \le X$, unrolling $U_j$ gives
   $U_b = 2^{-b}(3^o U_0 + q \sum_{j : w_j = 0} 2^j 3^{o([j+1, b))}) < (q + 1)(X + 1) 3^o 2^{-b}$,
   and $n \mapsto T_q^b(n)$ is injective on fixed $w$. The combinatorial piece
   counts $a(r) \le K_0 2^{\lambda r}$ ($\lambda = 6002/10000$) and
   $E(r) \le K_1 2^{\gamma r}$ ($\gamma = 8556/10000$) of `L13622(b)` depend
   only on parity words and are independent of $q$. Running the exact
   three-case balance of `L13622(b)(ii)` at $B = \lfloor \theta \log_2 X \rfloor$
   ($\theta = 9769/10000$, $c_1 = 593/10000$, $c_2 = 9169/10000$) changes only
   the Case-3 prefactor by the fixed factor $(q + 1) e^{3 q}$, establishing the
   uniform $O_q(X^{9769/10000})$ bound for every prefix-determined weight
   $W \in [0, 1]$.

Applying this to the common odd denominator $q$ ($\gcd(q, 6) = 1$) of the
cycle in (a1), all $J$ anchor phases $x_i \in q^{-1}\mathbb{N}$ lie in
$\bigcap_{k \ge 1} C_k^{(q)}(64)$, giving $Z_\infty^{(s, q)}(64) > 0$ for every
$s > 1$. With the rational signed mass $B_{k, 64}^{(s, q)}(Y)$ summing over all
$0 < x \le Y$ in $q^{-1}\mathbb{N}$ (so subunit persistent anchors are not
cut off), the lower limit $\liminf_{k \to \infty} B_{k, 64}^{(s, q)}(Y_k) \ge (1 - p_{64}) Z_\infty^{(s, q)}(64) > 0$
follows from the identical two-line argument proved in (b1) below.

---

## Proof of (b): `P1-B` negative-mass ceiling, exact $\min C_1(64)$, and `L13718(b)` obstruction

**1. Part (b1): Two-line `P1-B` negative-mass ceiling and persistent lower limit.**
For any $x \in C_{k-1}(u)$ ($k \ge 2$), the $(k - 1)$-st hop has clearance
$3 d_{k-1}(x) - 2 G_{k-2} \ge u \implies 3 d_{k-1}(x) \ge u + 2 \implies 5 d_{k-1}(x) + 1 > u$,
so $0 \le p_{5 d_{k-1}(x) + 1} < p_u < 1$ and hence
$0 \le \pi_{d_{k-1}(x)}(u) = (p_u - p_{5 d_{k-1}(x) + 1})/(1 - p_{5 d_{k-1}(x) + 1}) \le p_u$.
Splitting $C_{k-1}(u) = C_k(u) \sqcup F_{k-1}(u)$ yields
$B_{k, u}^{(s)}(Y_k) = B_{\mathrm{pos}}(k, Y_k) - B_{\mathrm{neg}}(k, Y_k)$ with

$$
B_{\mathrm{pos}}(k, Y_k) \ge (1 - p_u) \sum_{\substack{1 \le x \le Y_k \\ x \in C_k(u)}} (x + 1)^{-s},
\qquad
B_{\mathrm{neg}}(k, Y_k) \le p_u \sum_{\substack{1 \le x \le Y_k \\ x \in F_{k-1}(u)}} (x + 1)^{-s}
\le p_u \bigl(Z_{k-1}^{(s)}(u) - Z_k^{(s)}(u)\bigr) \le p_u Z_{k-1}^{(s)}(u).
$$

Assuming $Z_j^{(s)}(u) \le p_u Z_{j-1}^{(s)}(u) + R^{-j}$ for $2 \le j \le k - 1$
and unrolling with $\rho = p_u R < 1$ gives

$$
Z_{k-1}^{(s)}(u)
\le p_u^{k-2} Z_1^{(s)}(u) + \sum_{j=2}^{k-1} p_u^{k - 1 - j} R^{-j}
= p_u^{k-2} Z_1^{(s)}(u) + R^{-(k-1)} \sum_{m=0}^{k-3} \rho^m
< p_u^{k-2} Z_1^{(s)}(u) + \frac{R^{-(k-1)}}{1 - \rho}.
$$

Multiplying by $p_u$ (using $p_u R^{-(k-1)} = \rho R^{-k}$) gives
$B_{\mathrm{neg}}(k, Y_k) \le \frac{\rho}{1 - \rho} R^{-k} + p_u^{k-1} Z_1^{(s)}(u)$.
When $Z_1^{(s)}(u) \le R^{-1}$, the $j = 1$ term folds into the same geometric
sum $\sum_{m=0}^{k-2} \rho^m < (1 - \rho)^{-1}$, yielding strictly
$B_{\mathrm{neg}}(k, Y_k) < \frac{\rho}{1 - \rho} R^{-k}$. At $u = 64$,
`L13622(d)` (re-certified to 256 bits in [the evidence script](evidence/main.py))
gives $10^{15} p_{64} \in [397364298, 397364299]$, so at $R = 2$ we have
$2\rho/(1 - \rho) = 0.000001589458... < 0.00016\%$ (and at $R = 4$,
$2\rho/(1 - \rho) = 0.000003178919... < 0.00032\%$). Finally, since
$C_1(u) \supseteq C_2(u) \supseteq \dots$ and $s > 1$, monotone convergence
gives $Z_k^{(s)}(u) \downarrow Z_\infty^{(s)}(u)$ (whether on $\mathbb{N}$ or
on $q^{-1}\mathbb{N}$); hence $p_u(Z_{k-1}^{(s)} - Z_k^{(s)}) \to 0$ while
$\sum_{x \le Y_k,\, x \in \bigcap_m C_m(u)} (x + 1)^{-s} \to Z_\infty^{(s)}(u)$
as $Y_k \to \infty$, where the sum runs over $1 \le x \le Y_k$ on
$\mathbb{N}$ and over all $0 < x \le Y_k$ on $q^{-1}\mathbb{N}$ (matching the
rational signed mass $B_{k, u}^{(s, q)}$ of (a2)), proving
$\liminf_{k \to \infty} B_{k, u}^{(s)}(Y_k) \ge (1 - p_u) Z_\infty^{(s)}(u)$.

**2. Part (b2): Exact $\min C_1(64) = 34{,}098{,}946{,}047$ and $Z_1^{(5)}(64) < 2^{-154}$.**
If an odd positive integer $x$ belongs to $C_1(64)$, then $c_0 = 0$ is pd and
has first-hop clearance $Q_0 \ge 64$. Because $B_s = 3 a_s - 2 s$ decreases
strictly during the initial odd run $0 \le s < d_0$ and satisfies
$\max_{s \ge d_0} B_s = D_3(x_{e_0}) - 2 d_0$ (where
$D_3(z) := \max_{t \ge 0}(3 a_t(z) - 2 t)$ and $x_{e_0} = T^{d_0}(x)$ is even),
membership $x \in C_1(64)$ is equivalent to $64 \le D_3(x_{e_0}) \le 5 d_0$. In
particular $5 d_0 \ge 64 \implies d_0 \ge 13$, so $x = 2^{13} m - 1$ for some
integer $m \ge 1$.

Exhaustive exact integer verification over all $1 \le m \le 2^{22}$ (covering
all $x + 1 \le 2^{35}$, executed live in [the evidence script](evidence/main.py)
via `assets/min_c1_64.c` with explicit 128-bit overflow guards and exact tail
memoization from $D_3(1) = 3, D_3(2) = 1$) confirms that every trajectory
reaches $1$ with zero overflow and that the unique element of
$C_1(64) \cap [1, 2^{35}]$ is

$$
x_* := 34{,}098{,}946{,}047 = 2^{13} \cdot 4{,}162{,}469 - 1,
$$

with $d_0 = 13$, $g_0 = 1$, $d_1 = 22$, $Q_0 = 3 \cdot 22 - 2 \cdot 1 = 64 \le 5 \cdot 13$,
and exact next clearance $Q_1 = 7 < 64$ (so $C_2(64) \cap [1, 2^{35}] = \emptyset$).
Therefore, applying the integral test
$\sum_{m = M + 1}^{\infty} m^{-5} < \int_M^\infty t^{-5}\,dt = \frac{1}{4} M^{-4}$
at $M = 2^{22}$ yields

$$
Z_1^{(5)}(64)
\le (x_* + 1)^{-5} + \sum_{m = 2^{22} + 1}^{\infty} (2^{13} m)^{-5}
< 2^{-174} + 2^{-65} \cdot \frac{1}{4 \cdot 2^{88}}
= 2^{-174} + 2^{-155} < 2^{-154}
$$

(using $(34{,}098{,}946{,}048)^5 > 2^{174}$). Because $C_k(64) \subseteq C_1(64)$,
we obtain $Z_k^{(5)}(64) \le Z_1^{(5)}(64) < 2^{-154} \le 2^{-k - 1}$ for all
$1 \le k \le 153$ unconditionally.

**3. Part (b3): Exact algebraic obstruction to `L13718(b)` small-start fusion.**
In
[[theory/g2_divergence/L13718_dual_use_rational_slope_and_degree_sixteen_projective_floors/_index|L13718(b)]],
for a positive integer start $a = x, q = 1$, the projective point is
$[a + q : q] = [x + 1 : 1] \in \mathbf{P}^1(\mathbb{Z}/3^{\lfloor h \rfloor}\mathbb{Z})$,
and $\mathcal{E}_h$ consists of all projective classes on which some nonzero
homogeneous binary form of degree $16$ with integer coefficients of magnitude
at most $2^{0.04785 h}$ vanishes modulo $3^{\lfloor h \rfloor}$. For any
positive integer $x$, the polynomial

$$
F_x(U, V) := V^{15}\bigl(U - (x + 1) V\bigr) = U V^{15} - (x + 1) V^{16}
$$

is a nonzero homogeneous degree-$16$ integer form whose maximum coefficient
magnitude is $x + 1$ and which satisfies $F_x(x + 1, 1) = 0$ in $\mathbb{Z}$
(hence modulo $3^{\lfloor h \rfloor}$). Therefore every integer $x$ with
$x + 1 \le 2^{0.04785 h}$ belongs to $\mathcal{E}_h$. Under `L13718`'s grid
hypothesis ($m \ge 100$, $100 \mid m$, $h = N/m \ge 2^{20}(E + \log_2 N + 8)$),
a $(k - 1)$-hop chain ($k \ge 2$) has at least $E \ge k - 1$ even steps (one at
each exit), forcing $h \ge 2^{20}(k + 7)$ and
$0.04785 h \ge 0.04785 \cdot 2^{20}(k + 7) > 50174(k + 7)$; furthermore,
$E/N \le 1/(100 \cdot 2^{20}) < 10^{-8}$, whereas any $(1^{22} 0)^r$ word has
even density $1/23 > 0.04347$, violating `L13718`'s grid sparsity hypothesis.
$\blacksquare$
