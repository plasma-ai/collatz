---
name: theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/_proof
desc: |
  Complete zero-import proof of L13724: terminating finite search for
  effective general substitution slopes, Two-Place Nonvanishing Lemma
  and universal two-state slope >= 1/(2 log_2 3), double-contact cubic
  Pade for Rudin-Shapiro and Baum-Sweet, all-difference Paperfolding
  via (3^|m| + 2^|m|) divisibility, Leech/Fibonacci/Tribonacci slopes,
  stretched-exponential transcendence and knife-edge floor(exp(4 sqrt(j)))
  irrationality, adaptive cube-filter obstruction, and 2^20-depth
  lattice certificates.
tags: []
sources: []
created: 2026-12-08T14:55:00Z
updated: 2026-12-08T14:55:00Z
---

# theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/_proof

[[theory/g2_divergence/L13724_explicit_substitution_height_slopes_and_stretched_exponential_floors/_index|..]]

***

## Standing notation

Put $z := 2/3$, $\alpha := \log_2 3$, $\delta := \alpha - 1$, and
$H := \max(|a_0|, q)$ for a reduced odd-denominator rational $a_0 / q$.
A tile of $m$ true gaps with physical length $D_i$ carries tile sum
$U_i := \sum_{\ell < m} 3^\ell z^{p_\ell}$ and multiplier
$G_i := 3^m z^{D_i}$.

---

## Proof of (a): effective general and universal two-state slopes

### Part (i): effective general substitution slope

For each $n = 4, 5, \dots$, enumerate all integer polynomials
$F \in \mathbb{Z}[G_1, \dots, G_k, U_1, \dots, U_k, C]$ of total
degree $\le 2 n$ and max coefficient $\le n$, all words
$(a_0, \dots, a_{n - 1}) \in \{1, \dots, k\}^n$, weights
$\lambda_i \in [1, L]$ on grid step $1/(1024 n^2)$, and assignments
sending each $F$ either to `zero` or to
$(v_2(F), v_I(F)) \in [-1/n, 32 n (L + 1)]^2$ on grid step $1/(64 n)$
satisfying approximate valuation, sum/product,
$v_2(F) + (\alpha_- - 1) v_I(F) \le \alpha_+(w(F) + L \deg_U F) + 1/n$,
and prefix-valuation conditions for $B_i = C + \sum_{j < i} U_{a_j} \prod_{l < j} G_{a_l}$.

If arbitrarily large $n$ were feasible, compactness and diagonal
extraction would yield a prime ideal $\mathfrak{p}$ with
$\mathfrak{p} \cap \mathbb{Z} = (0)$ and two valuations $v_2, v_I$ on
$E = \operatorname{Frac}(\mathbb{Z}[G, U, C]/\mathfrak{p})$ agreeing
on $K = K_0(G_1, \dots, G_k)$ (yielding a common completion
$\widehat{K}$) with $v_2(F) + \delta v_I(F) \le \alpha(w(F) + L \deg_U F)$.
The prefix limit $\mathcal{F} \in \widehat{K} \otimes_K V_1$ vanishes
at $v_2$ but not at $v_I$, giving $r_2(h) + r_I(h - 1) \le r(h)$.
Siegel-lemma box counting on lattice monomials $t^{\mathbf{b}}$ over
$K_0$ gives $r_2(h) \ge r(h)/\alpha$ and $r_I(h) \ge \delta r(h)/\alpha$.
By Dickson's lemma, $r(h), r_2(h), r_I(h)$ are eventually rational
polynomials in $h$, squeezing $\lim r_2(h)/r(h) = 1/\alpha \notin \mathbb{Q}$,
contradiction. Hence the least infeasible level $n(k, L) < \infty$ is
computable. For any primitive substitution, Boolean incidence-matrix
powers stabilize by $p \le 2^{k^2}$, giving
$\max_i m_i / \min_i m_i \le B^{2^{k^2}} = L$ ($L = 1$ if uniform).
Evaluating at actual tiles of depth $j$ chosen maximally with
$n \max_i m_i \le e$ forces
$\liminf_{d, e \to \infty} (\log_2 H)/N \ge (100 B L n(k, L)^3)^{-1}$.

### Part (ii): Two-Place Nonvanishing Lemma and universal two-state bound

*Two-Place Nonvanishing Lemma.* Let $D \to \infty$ and $X, Y \in \mathbb{Q}$
satisfy $v_2(X) = D + o(D)$, $\log_2 |X| = -\delta D + o(D)$,
$\log_2 \operatorname{den}(X) \le \alpha D + o(D)$, $v_2(Y) \ge c D$,
$|1/Y| \le 2^{o(D)}$, and $\log_2 H(Y) \le K D$. Suppose
$F_D(X, Y) = 0$ for a nonzero polynomial of bounded bidegree and
coefficient bit heights $o(D)$. Pass to a primitive irreducible factor
$P(t, y) \in \mathbb{Z}[t, y]$ (Kronecker substitution + Cauchy/Vieta
keeps bit height $o(D)$). Homogenizing in $y$ to degree $n \ge 1$ and
factoring $\tilde{P}(0, U, V) = U^k H(U, V)$ ($H(0, 1) \ne 0$,
$l = n - k$), the $2$-adic place rules out $k = 0$ and the real place
rules out $k = n$, so $1 \le k, l \le n - 1$.

For any fixed $L \ge 1$, Hensel lifting modulo $t^L$ produces monic
factors $G_L(t, U, V)$ (degree $k$ in $y$) and $H_L(t, U, V)$ (degree
$l$ in $1/y$) of bit height $o(D)$ with
$\tilde{P} \equiv G_L H_L \pmod{t^L}$, forcing
$v_2(G_L(X, Y, 1)) \ge L D - o(D)$ and
$|H_L(X, 1, 1/Y)| \le 2^{-\delta L D + o(D)}$. For chosen $s$, build a
nonzero $Q$ of $t$-degree $\le s$ and chart degree $\le n - 1$
vanishing modulo the selected factor and $t^L$ whenever
$n(s + 1) > k L$ (resp. $l L$). By irreducibility of $P$,
$\operatorname{Res}(P, Q) \in \mathbb{Q}[t]$ is nonzero of bit height
$o(D)$, so $Q(X, Y) \ne 0$ (resp. $Q(X, 1/Y) \ne 0$). Clearing
denominators yields a nonzero integer with $v_2 \ge L D - o(D)$ and
size $\le 2^{(\alpha s + (n - 1) K) D + o(D)}$ at $2$, or size
$\le 2^{(\alpha s + (n - 1) K - \delta L) D + o(D)}$ at $\infty$.
Because $2^n \ne 3^k$, strictly one of $n/k > \alpha$ or
$\delta n/l > \alpha$ holds; taking $s$ large contradicts integrality.

*Universal two-state uniform bound.* At depth $j$ ($m = B^j$,
$D = d m$), reference-tile telescoping over $T \in [M, B M]$ tiles
gives $C_0 + A f(X) = (1 - G_r)(C + U_{\mathrm{pre}}) + U_r \prod G_{a_i}$
($f(0) = 0$). If $A = 0$, slope $1$ follows immediately; otherwise put
$Y = -C_0 / A$. For fixed $b \ge r \ge 1$ and
$s_0 = \lfloor \frac{r(r + 1) T}{2(b + 1)} \rfloor$, imposing
$F^{[i]}(t, f(t)) \equiv 0 \pmod{t^{(r - i) T}}$ ($0 \le i < r$) gives
a nonzero bidegree-$(s_0, b)$ polynomial $F$ of bit height $o(D)$ with
$F(X, Y) \ne 0$ by the Two-Place Nonvanishing Lemma. Expanding
$A^b F(X, Y)$ around $f(X)$ gives
$v_2(q^b A^b F(X, Y)) \ge r T D - o(D)$, size $\le H^b 2^{o(D)}$, and
$3$-clearing cost $(s_0 + 2 b) D + o(D)$, yielding slope
$\ge r/b - \alpha r(r + 1)/(2 b(b + 1))$. Taking $b = \lfloor \alpha r \rfloor$
and $r \to \infty$ gives $\liminf (\log_2 H)/N \ge 1/(2\alpha) = 0.315464876785... > 3/10$.

---

## Proof of (b): explicit named substitution slopes

- **Rudin–Shapiro and Baum–Sweet:** Using the 2-channel representation
  $S(t) = A f(t) + B g(t)$, take $h = 17$ and a cubic $F(t, Y)$
  homogeneous of degree $h$ in $(A, B, Y)$ with $F(0, Y) = A^{h - 3} Y^3$,
  $F(t, S(t)) \equiv 0 \pmod{t^{2 T}}$, and
  $F_Y(t, S(t)) \equiv 0 \pmod{t^T}$. Incremental least-degree kernel
  certificates over $\mathbb{F}_4$ ($F_Y = P_1 + P_3 Y^2$) across
  $T \in [1, 1799]$ lift to nonzero parameter minors for all large $j$
  with Cramer height $o(D)$. Real dominance of $A^{h - 3} C_0^3 \ne 0$
  and $3$-clearing cost $(1 - 1/\bar{g})(s + 34) D + o(D)$ yield
  $3\log_2 H \ge [2 T - \alpha(1 - 1/\bar{g})(s + 34)] D - o(D)$,
  certifying $\ge 20019/90200 = 0.221940133037...$ in the joint limit
  and $\ge 1/4 + 249920/(12000 \cdot 15 \cdot 1800) = 0.250771358024... > 1/4$
  for fixed gaps $\ge 8$ with $\bar{g} \le 15$.
- **All-difference Paperfolding:** Splitting into blocks of length
  $R = 2^j \ge 4$ leaves two positive block sums $A, B$ and multiplier
  $\eta = z^m$ ($m = r_1 - r_0 \ne 0$). A quadratic degree-$6$ Padé
  $F(t, Y)$ with $F(0, Y) = A^4 Y^2$ certifies slope $> 1/6$ over
  $225 \le n < 450$ at $\eta \equiv -1 \pmod 5$ (covering all odd $m$).
  Hadamard's bound gives $|M(-1)| \le (900\sqrt{3143})^{3143} < 3^{40000}$;
  vanishing $M(z^m) = 0$ would force $(3^{|m|} + 2^{|m|}) \mid M(-1)$,
  ruling out all $|m| > 40000$, while mod-$p$ rank certificates across
  $p \in \{7, 11, 13, 17, 23, 29, 37\}$ cover all remaining even
  $m \in [-40000, 40000]$.
- **Leech, Fibonacci, and Tribonacci:** For Leech, degree-$5$
  homogeneous Padé over $\mathbb{F}_5$ on the $13$-closed window
  $T \in [430, 5590]$ certifies $> 1/10$ (mixed-parity) and $> 3/50$
  (arbitrary). For Fibonacci ($\lambda = \phi$) and Tribonacci
  ($\lambda^3 = \lambda^2 + \lambda + 1$), the prefix-match identity
  $U_j U_{j - 1} \cdots U_0$ yields identical parity factors of length
  $L_j$ at positions $0$ and $t_j$, giving
  $\log_2 H \ge \min(L_j, N - t_j) - \delta t_j - 1$ and hence
  $\liminf (\log_2 H)/N \ge (u - \delta)/(u - \delta + \alpha\lambda)$
  ($u = 1/(\lambda - 1)$), certifying $0.287156163619... > 7/25$ and
  $0.172223903080... > 1/6$.

---

## Proof of (c): stretched exponentials and knife-edge $\theta = 1/2$

### Part (i): sub-half stretched exponentials

On any compact $[u, v] \subset (0, 1)$, $p_j(\theta) = \lfloor e^{j^\theta} \rfloor$
is strictly increasing for $j \ge J_0(u)$. On any subinterval with
constant initial tuple $(p_0, \dots, p_{J_0})$, $\theta_1 < \theta_2$
produces a first differing site $j_* > J_0$ with
$p_{j_*}(\theta_1) < p_{j_*}(\theta_2)$, giving a unique minimum
$2$-adic valuation in $x_2(\theta_1) - x_2(\theta_2) \ne 0$. Hence
$\theta \mapsto x_2(\theta)$ is countable-to-one on $(0, 1)$, proving
co-countable transcendence. Clipping at $M = \lfloor N / r^A \rfloor$
($N = 2^r$) partitions each subinterval into $O(M(\ln M)^{1/u})$
residue classes, each admitting at most one reduced rational with
$H \le 2^{(M - 2)/2}$; fixing $p_j(\theta)$ at $e^{j^\theta} \asymp N$
confines bad $\theta$ to intervals of length
$O(1/(N \ln N \ln\ln N))$, whose total measure $O(r^{1/u - 1 - A}/\ln r)$
is summable for $A > 1/u$, proving the a.e. bound by Borel–Cantelli.
Dovetailed dyadic nesting over all nonzero $P_n \in \mathbb{Z}[X]$ on
$I_0 = [1/4, 1/3]$ constructs a computable transcendental $\theta_*$.

### Part (ii): knife-edge $p_j = \lfloor e^{4\sqrt{j}} \rfloor$

Pick $t = p_j \sim N/8$, $n = N - t \sim 7 N / 8$,
$Z = 3^{-j} z^{-t}(a/q - S_{j - 1})$, and
$S_* = \sum_{t \le p_{j+i} < N} 3^i z^{p_{j+i} - t}$. Then
$v_2(Z + S_*) \ge n$, $q Z \in \mathbb{Z} \setminus \{0\}$ is
divisible by $3^{t - p_{j-1} - 1}$, shell event count is
$E \sim \frac{6\ln 2}{16}\ln N$, and $t - p_{j-1} \sim N / \ln N$.
If $\log_2 H \le (\alpha - \varepsilon) N / \ln N$ (or if $a/q > 0$),
we have $|Z + S_*| \ge 1$. Pigeonholing $M = \lceil (\ln N)^2 \rceil$
in $44^E$ boxes gives $m \le M \cdot 44^E \le N^{1 - c_0}$ since
$6\ln 2 \ln 44 < 16$. A linear Padé row with $s = 53/100$ and
$k = 58/100 < \delta$ satisfies $s k > (1 - s)(k + 2\alpha/44)$ and
$\alpha s + \delta/7 + (8/7)(1/16) < 1$, forcing
$P_0(1) - B_0 Z P_1(1) = 0$ and contradicting real leading-term
dominance $|B_0(Z + S_*) P_1(1)| \ge 2^{-\delta s n - o(n)}$.

---

## Proof of (d): ordinary cubes obstruction and $2^{20}$-depth lattice bounds

### Part (i): adaptive bounded-degree polynomial-filter obstruction

Both formal series $f_+(u, v) = \sum_{m \ge 0} 3^m z^{m^3} v^{m^2} u^m$
and $f_-(w, v) = -\sum_{m \ge 1} 3^{-m} z^{-m^3} v^{m^2} w^m$ are
transcendental over $\mathbb{Q}(v)(u)$ (splitting $f = f_{< n} + R_n$
creates a unique $v$-degree $\ge n^2$ term at $u^{n + h}$). Thus for
fixed bidegree, the columns $u^i f_\pm^j$ have a nonzero finite minor
over $\mathbb{Q}[v]$ staying nonzero at $v = V = z^{3 t}$ for large
$t$, forcing a nonzero coefficient in bounded degree $i$ (height
$o(t^2)$). This gives $v_2(P_t(U, Y_t)) = O(t^2)$ and (since
$t^3 - (t - m)^3 - m$ is nondecreasing) $v_3(P_t(U, Y_t)) = O(t^2)$,
whereas rational $F \ne F_{\mathbb{R}}$ forces
$\log_2 |Y_t| = \delta t^3 + O(t)$ and
$\log_2 |P_t(U, Y_t)| = b \delta t^3 + O(t^2)$.

### Part (ii): exact $2^{20}$-depth lattice certificates

Outward-rounded integer Taylor evaluation isolates all sites below
$2^{20}$ for $j^3$, $\lfloor e^{\sqrt{j}}\rfloor$, and
$\lfloor e^{j^{1/3}}\rfloor$. Tracking an exact basis of
$\Lambda_n = \{(a, b) \in \mathbb{Z}^2 : a - R b \equiv 0 \pmod{2^n}\}$
in $512$-bit blocks (with $|\det| = 2^{512}$ at every block end)
certifies that both linearly independent basis vectors have
$\ell^1$-norm strictly $< 2^{(n + C)/2}$ for every
$1 \le n \le 2^{20}$, ruling out any nonzero $(a, b) \in \Lambda_n$
with $H \le 2^{(n - C)/2}$. Explicit reduced odd-denominator witnesses
at $N = 127464$ ($C = 19$), $N = 548463$ ($C = 21$), and $N = 34122$
($C = 20$) certify that each constant $C$ is minimal on $[1, 2^{20}]$.
$\blacksquare$
