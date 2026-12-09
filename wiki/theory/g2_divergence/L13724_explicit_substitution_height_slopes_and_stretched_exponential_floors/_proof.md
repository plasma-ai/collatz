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
updated: 2026-12-08T22:53:40Z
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

For each integer $n = 4, 5, \dots$, set $\epsilon := 1/n$,
$\alpha_- := \lfloor n^4 \alpha \rfloor / n^4 = (\operatorname{bitlen}(3^{n^4}) - 1) / n^4$,
and $\alpha_+ := \alpha_- + n^{-4}$. List all integer polynomials
$F \in \mathbb{Z}[G_1, \dots, G_k, U_1, \dots, U_k, C]$ of total
degree $\le 2 n$ and max coefficient magnitude $\le n$. For each
nonzero $F$, let $w(F)$ denote the maximum $\boldsymbol{\lambda}$-weight
$\sum_{i=1}^k e_i \lambda_i$ over all $G$-monomials $\prod_i G_i^{e_i}$
appearing in $F$. Search finitely over all words
$(a_0, \dots, a_{n - 1}) \in \{1, \dots, k\}^n$, all rational weights
$\lambda_i \in [1, L]$ on grid step $1/(1024 n^2)$, and all
assignments mapping each listed $F$ either to `zero` or to a rational
pair $(v_2(F), v_I(F)) \in [-1/n, 32 n (L + 1)]^2$ on grid step
$1/(64 n)$ obeying the four explicit finite predicates:
1. $0$ maps to `zero`; every nonzero integer constant is finite with
   both coordinates within $\epsilon$ of $0$; each $G_i$ is finite
   with both coordinates within $\epsilon$ of $\lambda_i$.
2. Whenever $F_1, F_2, F_1 F_2$ are listed: $F_1 F_2$ is `zero` iff a
   factor is `zero`, else coordinates add within $\epsilon$. Whenever
   $F_1, F_2, F_1 + F_2$ are listed: two `zero`s sum to `zero`; adding
   `zero` preserves flag and coordinates within $\epsilon$; if all
   three are finite, each coordinate of $F_1 + F_2$ is at least the
   minimum of the two input coordinates minus $\epsilon$.
3. For every finite listed $F$,
   $v_2(F) + (\alpha_- - 1) v_I(F) \le \alpha_+(w(F) + L \deg_U F) + \epsilon$.
4. For every $1 \le i \le n$, the prefix polynomial
   $B_i := C + \sum_{j < i} U_{a_j} \prod_{l < j} G_{a_l}$ (degree
   $i \le n < 2 n$, coefficients $1 \le n$) is finite with
   $v_2(B_i) \ge \sum_{j < i} \lambda_{a_j} - \epsilon$ and
   $|v_I(B_i)| \le \epsilon$.

If arbitrarily large levels $n$ were feasible, compactness and diagonal
extraction would yield a prime ideal $\mathfrak{p}$ with
$\mathfrak{p} \cap \mathbb{Z} = (0)$ and two real-valued
non-Archimedean valuations $v_2, v_I$ on
$E = \operatorname{Frac}(\mathbb{Z}[G, U, C]/\mathfrak{p})$ agreeing
on $K = K_0(G_1, \dots, G_k)$ (where $K_0$ is generated over
$\mathbb{Q}$ by $C$ and all weight-zero Laurent monomials in $G$, on
which $v_2 = v_I = 0$ by (3)), yielding a single common completion
$\widehat{K}$ and satisfying
$v_2(F) + \delta v_I(F) \le \alpha(w(F) + L \deg_U F)$ for all
$F \notin \mathfrak{p}$. The prefix limit
$\mathcal{F} \in \widehat{K} \otimes_K V_1$ vanishes at $v_2$ but has
$v_I = 0$, giving $r_2(h) + r_I(h - 1) \le r(h)$. Siegel-lemma box
counting on lattice monomials $t^{\mathbf{b}}$ over $K_0$ gives
$r_2(h) \ge r(h)/\alpha$ and $r_I(h) \ge \delta r(h)/\alpha$. By
Dickson's lemma, $r(h), r_2(h), r_I(h)$ are eventually rational
polynomials in $h$, squeezing $\lim r_2(h)/r(h) = 1/\alpha \notin \mathbb{Q}$,
contradiction. Hence the least infeasible level $n(k, L) < \infty$ is
computable. For any primitive substitution, Boolean incidence-matrix
powers stabilize by $p \le 2^{k^2}$, giving
$\max_i m_i / \min_i m_i \le B^{2^{k^2}} = L$ ($L = 1$ if uniform).
Evaluating at actual tiles of depth $j$ chosen maximally with
$n \max_i m_i \le e$ (absorbing rounding $< 0.08/n < 1/n$) forces
$\liminf_{d, e \to \infty} (\log_2 H)/N \ge (100 B L n(k, L)^3)^{-1}$.

### Part (ii): Two-Place Nonvanishing Lemma and universal two-state bound

*Two-Place Nonvanishing Lemma.* Let $D \to \infty$ and fix $c > 0$,
$K < \infty$. Let $X, Y \in \mathbb{Q}$ satisfy
$v_2(X) = D + o(D)$, $\log_2 |X| = -\delta D + o(D)$,
$\log_2 \operatorname{den}(X) \le \alpha D + o(D)$,
$v_2(Y) \ge c D$, $|1/Y| \le 2^{o(D)}$, and $\log_2 H(Y) \le K D$.
Suppose $F_D(X, Y) = 0$ for a nonzero polynomial of bounded bidegree
and coefficient bit heights $o(D)$. Pass to a primitive irreducible
factor $P(t, y) \in \mathbb{Z}[t, y]$ (Kronecker substitution +
Cauchy/Vieta keeps bit height $o(D)$; $P$ cannot depend on $t$ alone
because its least $t$-term has uniquely smallest $2$-valuation at
$X$). Homogenizing in $y$ to degree $n \ge 1$ and factoring
$\tilde{P}(0, U, V) = U^k H(U, V)$ ($H(0, 1) \ne 0$, $l = n - k$), the
$2$-adic place rules out $k = 0$ (since $v_2(X), v_2(Y) \ge \min(1, c) D - o(D)$)
and the real place rules out $k = n$ (in the reciprocal chart
$(1, 1/Y)$), so $1 \le k, l \le n - 1$.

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

*Universal two-state uniform bound.* Fix integers $b \ge r \ge 1$ and
a tile-count parameter $M \ge 5$. For a two-state uniform substitution
of length $B \ge 2$ on states $\{r_0, s_0\}$ (taking initial state
$r_0$ as reference), choose the largest depth $j$ with $M B^j \le e$,
so $m = B^j$, $D = d m$, the number of complete depth-$j$ tiles is
$T \in [M, B M]$, and $N < (T + 1) D + o(D)$. Set $C := (a_0 + q)/q > 1$,
$X := G_{r_0}$, $C_0 := (1 - G_{r_0}) C + U_{r_0}$,
$A := (1 - G_{r_0}) U_{s_0} - (1 - G_{s_0}) U_{r_0}$, and define the
polynomial
$f(t) := \sum_{i < T, \, a_i = s_0} t^i \prod_{l < i} (G_{a_l}/G_{r_0})$.
Since the prefix begins in state $r_0$, $f(0) = 0$; because
$D_{s_0} - D_{r_0} = O(m) = o(D)$, the coefficients of $f(t)$ are
powers of $G_{s_0}/G_{r_0}$ of bit height $o(D)$. Reference-tile
telescoping yields the exact identity

$$R := C_0 + A f(X) = (1 - G_{r_0})(C + U_{\mathrm{pre}}) + U_{r_0} \prod_{i < T} G_{a_i}, \tag{1}$$

with $v_2(R) \ge T D - o(D)$ and $R > 1/2$.

- **Case $A = 0$:** Then $q C_0 = q R$ is a positive rational with
  $v_2(q C_0) \ge T D - o(D)$, $3$-denominator dividing $3^{D + o(D)}$,
  and real size $\le 4 H$, giving $\log_2 H \ge (T - \alpha) D - o(D)$
  and hence slope $\ge (T - \alpha)/(T + 1) \to 1$ as $M \to \infty$.
- **Case $A \ne 0$:** Along any subsequence with bounded $(\log_2 H)/N$,
  set $Y := -C_0 / A$. Then:
  (1) $\log_2 H(Y) \le K D$ for fixed $K$ (since $q C_0, A$ have height
  $\le 2^{O(D)}$);
  (2) $|1/Y| = |A/C_0| = O(1)$ (since $|A| \le 4$ while
  $C_0 = (1 - G_{r_0}) C + U_{r_0} > 1 - o(1)$);
  (3) since $A \ne 0$ satisfies $|A| \le 4$ and has $3$-denominator
  dividing $3^{2 D + o(D)}$, its nonzero numerator has magnitude
  $\le 4 \cdot 3^{2 D + o(D)}$, forcing $v_2(A) \le 2\alpha D + o(D)$.
  From (1), $-Y = -f(X) + R/A$; since $f(0) = 0$ gives
  $v_2(f(X)) \ge D - o(D)$ and $M \ge 5$ gives
  $v_2(R/A) = v_2(R) - v_2(A) \ge (T - 2\alpha) D - o(D) \ge D - o(D)$,
  we obtain $v_2(Y) \ge D - o(D) \ge \frac{1}{2} D$ (so $c = 1/2 > 0$
  holds uniformly).

Setting $s_0 := \lfloor \frac{r(r + 1) T}{2(b + 1)} \rfloor$ and
imposing $F^{[i]}(t, f(t)) \equiv 0 \pmod{t^{(r - i) T}}$
($0 \le i < r$) gives $(s_0 + 1)(b + 1) > r(r + 1) T / 2$ unknowns,
producing a nonzero bidegree-$(s_0, b)$ polynomial $F$ of bit height
$o(D)$ with $F(X, Y) \ne 0$ by the Two-Place Nonvanishing Lemma.
Expanding $A^b F(X, Y)$ around $f(X)$ via $A(Y - f(X)) = -R$ gives
$v_2(q^b A^b F(X, Y)) \ge r T D - o(D)$, size $\le H^b 2^{o(D)}$, and
$3$-clearing cost $(s_0 + 2 b) D + o(D)$. Dividing by
$b N \le b(T + 1) D + o(D)$ gives, for every fixed $(r, b, M)$ with
$M \ge 5$,

$$\liminf_{d, e \to \infty} \frac{\log_2 H}{N} \;\ge\; \frac{r - \alpha\frac{r(r + 1)}{2(b + 1)} - \frac{2\alpha b}{M}}{b(1 + 1/M)}.$$

Sending the tile count $M \to \infty$ **first** (for fixed $r, b$)
eliminates the $2\alpha b / M$ clearing term and yields
$\liminf (\log_2 H)/N \ge r/b - \alpha r(r + 1)/(2 b(b + 1))$; then
setting $b = \lfloor \alpha r \rfloor$ and sending $r \to \infty$
proves $\liminf_{d, e \to \infty} (\log_2 H)/N \ge 1/(2\alpha) = 0.315464876785\dots > 3/10$.

---

## Proof of (b): explicit named substitution slopes

- **Rudin–Shapiro and Baum–Sweet:** Represent RS on $\{0, 1, 2, 3\}$
  by $0 \mapsto 01, 1 \mapsto 02, 2 \mapsto 31, 3 \mapsto 32$ ($r = 0$,
  $X = G_3, A = W_2, B = W_3 - W_2$, state vectors
  $(0,0), (0,\gamma), (1,0), (1,1)$) and BS by
  $0 \mapsto 01, 1 \mapsto 21, 2 \mapsto 13, 3 \mapsto 33$ ($r = 3$,
  $X = G_3, A = W_2, B = W_1$, state vectors $(0,0), (0,1), (1,0), (0,0)$,
  absorbing $W_0$ into $C_0' > 1/2$). Equal gaps $g_0 = g_1$ give slope
  $1$ directly. For $g_0 \ne g_1$, write $S(t) = A f(t) + B g(t)$ and
  take $h = 17$ with a cubic $F(t, Y)$ homogeneous of degree $h$ in
  $(A, B, Y)$, $F(0, Y) = A^{h - 3} Y^3$,
  $F(t, S(t)) \equiv 0 \pmod{t^{2 T}}$, and
  $F_Y(t, S(t)) \equiv 0 \pmod{t^T}$. Exact incremental least-degree
  polynomial-kernel certificates over $\mathbb{F}_4$
  ($F_Y = P_1 + P_3 Y^2$, archived in `evidence/main.py` under
  `rs_check`) across all three multiplier profiles and
  $T \in [1, 1799]$ lift to nonzero parameter minors for all large $j$
  with Cramer height $o(D)$. Real dominance of $A^{h - 3} C_0^3 \ne 0$
  and $3$-clearing cost $(1 - 1/\bar{g})(s + 34) D + o(D)$ yield
  $3\log_2 H \ge [2 T - \alpha(1 - 1/\bar{g})(s + 34)] D - o(D)$,
  certifying $\ge 20019/90200 = 0.221940133037...$ in the joint limit
  and $\ge 1/4 + 249920/(12000 \cdot 15 \cdot 1800) = 0.250771358024\dots > 1/4$
  for fixed gaps $\ge 8$ with $\bar{g} \le 15$.
- **All-difference Paperfolding:** If $m := r_1 - r_0 = 0$, every gap
  has constant length $g$, multiplier $v = 3 z^g$, and prefix sum
  $(1 - v^e)/(1 - v)$, giving slope $1 > 1/6$ directly by clearing
  $(1 - v)(a_0 + q) + q$. For $m \ne 0$, splitting into blocks
  $i R + 1, \dots, (i + 1) R$ ($R = 2^j \ge 4$) leaves two positive
  block sums $A, B$ and multiplier $\eta^{\mathbf{1}_{i\text{ even}} + b(i+1)}$
  with $\eta = z^m$. A quadratic degree-$6$ Padé $F(t, Y)$ with
  $F(0, Y) = A^4 Y^2$ certifies slope $> 1/6$ over $225 \le n < 450$ at
  $\eta \equiv -1 \pmod 5$ (covering all odd $m$; `pf(5, 4)` in
  `evidence/main.py`). Hadamard's bound gives
  $|M(-1)| \le (900\sqrt{3143})^{3143} < 3^{40000}$; vanishing
  $M(z^m) = 0$ would force $(3^{|m|} + 2^{|m|}) \mid M(-1) \ne 0$,
  ruling out all $|m| > 40000$, while the exact mod-$p$ rank
  certificates across $p \in \{7, 11, 13, 17, 23, 29, 37\}$ (archived
  in `evidence/main.py` under `paperfold_check`) cover every remaining
  even $m \in [-40000, 40000]$.
- **Leech, Fibonacci, and Tribonacci:** For Leech
  ($0 \mapsto 0121021201210$ and cyclic translates), the mod-$5$
  multiplier parity patterns are exhausted by `mask in (0, 2, 4, 6)`
  (`mask != 0` iff mixed parity); degree-$5$ homogeneous Padé over
  $\mathbb{F}_5$ on the $13$-closed window $T \in [430, 5590]$
  (archived in `evidence/main.py` under `leech_check`) certifies
  $> 1/10$ (mixed-parity) and $> 3/50$ (arbitrary). For Fibonacci
  ($\lambda = \phi$) and Tribonacci ($\lambda^3 = \lambda^2 + \lambda + 1$),
  the prefix-match identity $U_j U_{j - 1} \cdots U_0$ yields identical
  parity factors of length $L_j$ at positions $0$ and $t_j$, giving
  $\log_2 H \ge \min(L_j, N - t_j) - \delta t_j - 1$ and hence
  $\liminf_{d, e \to \infty} (\log_2 H)/N \ge (u - \delta)/(u - \delta + \alpha\lambda)$
  ($u = 1/(\lambda - 1)$), certifying $0.287156163619\dots > 7/25$ and
  $0.172223903080\dots > 1/6$.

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

Pick the event $t = p_j \sim N/8$ and set $n := N - t \sim 7 N / 8$,
$S_{j - 1} := -1 - \sum_{i < j} 3^i z^{p_i}$,
$Z := 3^{-j} z^{-t}(a/q - S_{j - 1})$, and
$S_* := \sum_{t \le p_{j + i} < N} 3^i z^{p_{j + i} - t}$. Then
$v_2(Z + S_*) \ge n$, $v_2(a/q - S_{j - 1}) = t$, and
$q Z \in \mathbb{Z} \setminus \{0\}$ is divisible by
$3^{t - p_{j - 1} - 1}$ while $|q Z| \ll H (3/2)^t$. Asymptotics of
$p_j = \lfloor e^{4\sqrt{j}} \rfloor$ give shell event count
$E \sim \frac{6\ln 2}{16}\ln N$ and preceding gap
$t - p_{j - 1} \sim N / \ln N$.

- **Signed case ($\log_2 H \le (\alpha - \varepsilon) N / \ln N$):**
  Since $3^{t - p_{j - 1} - 1} \mid q Z \ne 0$, we have
  $|Z| \ge 3^{t - p_{j - 1} - 1} / H \ge 2^{\varepsilon N / (2\ln N)} \gg E 3^E + 1 \ge |S_*| + 1$,
  hence $|Z + S_*| \ge 1$.
- **Positive case ($a/q > 0$):** Here $Z > 0$ and $S_* \ge 1$, so
  $Z + S_* \ge 1$ directly.

Apply simultaneous Dirichlet/torus pigeonholing to
$M := \lceil (\ln N)^2 \rceil$-multiples of the $E$ normalized shell
positions $(p_{j + i} - t)/n$ in $44^E$ boxes of side $1/44$: this
yields an integer grid order $m$ with $M \le m \le M \cdot 44^E$.
Because $6 \ln 2 \ln 44 < 16$, we have $m \le N^{1 - c_0}$ for fixed
$c_0 > 0$, so the grid stride $h := n / m \ge N^{c_0} \gg E + \ln N$.
Putting $W_r := z^{\lfloor h r \rfloor}$ and clearing all grid
displacements $|p_{j + i} - t - \lfloor h r_i \rfloor| \le h/44 + 2$
by the integer multiplier $B_0 := 6^{\lceil h/44 \rceil + 2}$ yields a
gridded polynomial $S(X) = \sum_{r = 0}^m c_r W_r X^r$ with
$S(1) = B_0 S_*$ and integer coefficients of bit length
$\le (2\alpha / 44) h + o(h)$.

Take $s := 53/100$ and $k := 58/100 < \delta$. Choose
$P_1(X) := \sum_{r = 0}^{\lfloor s m \rfloor} a_r W_r X^r$ with
integer coefficients $|a_r| \le 2^{\lfloor k h \rfloor}$ and define
$P_0(X) := -[P_1(X) S(X)]_{\le \lfloor s m \rfloor}$. Imposing
$[X^r](P_0 + P_1 S) = 0$ on all high rows
$\lfloor s m \rfloor < r < m - O(1)$ (each row coefficient having bit
length $\le (k + 2\alpha/44) h + o(h)$) succeeds by pigeonhole because
$s k > (1 - s)(k + 2\alpha/44)$, producing a nonzero pair $(P_0, P_1)$
with $v_2((P_0 + P_1 S)(1)) \ge n - O(h)$ and
$|(P_0 + P_1 S)(1)| \le 2^{-\delta n + o(n)}$. Since $k < \delta$, the
earliest nonzero term of $P_1(1)$ dominates its real tail, giving
$|P_1(1)| \ge 2^{-\delta s n - o(n)}$.

Now evaluate $E_0 := q\bigl(P_0(1) - B_0 Z P_1(1)\bigr) = q(P_0 + P_1 S)(1) - q B_0 (Z + S_*) P_1(1)$.
It obeys $v_2(E_0) \ge n - O(h)$, has odd denominator dividing
$3^{s n + o(n)}$, and has real magnitude
$|E_0| \le H 2^{\delta t + o(n)}$. Since $t/n \to 1/7$ and
$N/n \to 8/7$, the strict inequality
$\alpha s + \delta/7 + (8/7)(1/16) < 1$ forces $E_0 = 0$ whenever
$\log_2 H \le (\alpha - \varepsilon) N/\ln N$ (signed) or
$(\log_2 H)/N \le 1/16$ (positive). Yet $E_0 = 0$ implies
$|B_0 (Z + S_*) P_1(1)| = |(P_0 + P_1 S)(1)| \le 2^{-\delta n + o(n)}$,
contradicting $|B_0(Z + S_*) P_1(1)| \ge |P_1(1)| \ge 2^{-\delta s n - o(n)}$
because $s < 1$. This proves irrationality of $x_2$ and both height
bounds.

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
(which has determinant $|\det \Lambda_n| = 2^n$) in $512$-bit blocks
(each block-transition matrix having $|\det| = 2^{512}$ at block end,
archived in `evidence/main.py` under `lattice_2e20`) certifies that
both linearly independent basis vectors of $\Lambda_n$ have
$\ell^1$-norm strictly $< 2^{(n + C)/2}$ for every
$1 \le n \le 2^{20}$. Any nonzero $(a, b) \in \Lambda_n$ with
$H = \max(|a|, |b|) \le 2^{(n - C)/2}$ would have determinant with
each basis vector divisible by $2^n$ and strictly smaller than $2^n$,
hence zero — contradicting linear independence. Explicit reduced
odd-denominator witnesses at $N = 127464$ ($C = 19$), $N = 548463$
($C = 21$), and $N = 34122$ ($C = 20$) satisfy
$H^2 \le 2^{N - (C - 1)}$, certifying that each constant $C$ is
minimal on $[1, 2^{20}]$. $\blacksquare$
