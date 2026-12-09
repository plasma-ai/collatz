---
name: theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_proof
desc: |
  Complete zero-import proof of L13728: prefix-truncated Hoeffding two-sided
  divisibility, arbitrary-cut two-piece exclusion, Fourier-inversion
  random-halves no-go, follower-column mixed-pencil and Blaschke-Hankel
  stationary rigidity (with uniform Bezoutian denominator bound and Piece-2
  positive mate +8/27), interpolated chart minima for moving-slope
  exclusions, and exact sharp 1/120 ten-cut threshold.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:00:00Z
---

# theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_proof

[[theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_index|..]]

***

## Setup

Set $\alpha := \log_2 3 = 1.584962500721...$, $\mu := 2\alpha - 1$,
$q := \frac{2\alpha}{2\alpha - 1}$, and
$C_{\mathrm{chain}} := 2 + \sum_{j \ge 1} 2^{-j}\{-j\alpha\} = 2.507486475969...$
([[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|L13621]]).
At depth $d \ge 8$, put $M := 2^{d - 6}$, $a := \lfloor \alpha d \rfloor - 2$,
$A := 2^a$, $D := 3^d$, $C := D - 2^d$, $\mu_d := D / A$,
$\ell_d := \alpha d - a \in (2, 3)$, $B_t := \sum_{i < t} b_i$,
$L(t) := \sum_{i < t}(\ell_d - b_i) = \ell_d t - B_t$,
$\Lambda_d := L(M)$, $H_0 := \log_2(X_0^{(d)} + 2)$, and
$R_d := \lceil 3 M / (\alpha d) \rceil$. All logarithms in Clauses (b)–(c)
are base $2$ ($\log := \log_2$).

---

## Proof of (a): prefix-truncated exclusions, 2-piece tubes, and random-halves no-go

### Part (a1): sub-interval truncated pricing

Fix $\varepsilon \in (0, 1)$, $r := \lfloor (1 - \varepsilon) W / d \rfloor \le R_d$
(valid because $W \le \frac{3}{\alpha} M$), and $s := \lceil \sqrt{d} \rceil$.
Greedily pick $u + r \le t_1 < \dots < t_n \le v - r$ with
$L(t_{\nu + 1}) - L(t_\nu) \ge s$; trimming $r$ blocks at each endpoint costs
at most $6 r = O(M / d) = o(M)$, giving $n s \ge W - o(M)$. On $T_{\mathrm{sp}}$,
every past/future lag $j \le r$ has span $\delta_j^\pm \le 2\Delta = o(d)$,
so $\Sigma_\delta \le 4 r\Delta$. By
[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]]'s
Hoeffding box-count condition, the $2 r$ shifted carry forms take strictly
fewer than $2^{n s - 1}$ values for large $d$, yielding
$w \in \mathbb{Z}^n \setminus \{0\}$ with $|w_\nu| \le 2^s - 1$ annihilating
all $2 r$ forms. For $Z := \sum_{\nu = 1}^n w_\nu X_{t_\nu}$, strict
$2^s$-spacing gives $Z \ne 0$ and the **truncated** upper bound

$$
0 < |Z| < 2^s X_{t_n} \le 2^s X_v < 2^{s + L(v)}(X_0^{(d)} + 2),
$$

while carry cancellation gives $2^{a r} 3^{d r} \mid Z$. Hence
$H_0 + L(v) > (a + \alpha d) r - s = 2\alpha(1 - \varepsilon) W - o(M)$.
Substituting $L(v) = L(u) + W$ and letting $\varepsilon \downarrow 0$ yields
$H_0 \ge \mu W - L(u) - o(M)$.

### Part (a2): breaching the 50% wild-corruption barrier

Note that all three thresholds $f_* \in \{0.494148..., 0.420204..., 0.469579...\}$
satisfy $f_* < 1/\alpha = 0.63092975...$. Given a prefix $o(d)$-tube $[0, f M)$
of slope $p_1$ with $f > f_*$, choose a fixed shortened prefix length
$f' \in (f_*, \min(f, 1/\alpha))$. On $[0, f' M)$ ($u = 0, L(u) = 0$),
$W' := L(\lfloor f' M \rfloor) = f'(\ell_d - p_1) M + o(M) \le 3 f' M + o(M) < \frac{3}{\alpha} M$
strictly satisfies (a1)'s weight cap $W' \le \frac{3}{\alpha} M$, yielding
$H_0 \ge \mu f'(\ell_d - p_1) M - o(M)$.

1. *All-phase cheap entry ($p_1 = 1/4$):* Since
   $\Lambda_d \le \ell_d M - f p_1 M + o(M) \le \ell_d M - f' p_1 M + o(M)$,
   (a1) on $[0, f' M)$ gives
   $(H_0 - \Lambda_d)/M \ge (\mu f' - 1)\ell_d - (\mu - 1) f'/4 - o(1) > 0$
   at every phase $\ell_d > 2$ because
   $f' > \frac{2}{2\mu - (\mu - 1)/4} = 0.494148204003...$ (and all-depths
   telescoping $u_{d + 1} = H_0^{(d + 1)}/M_{d + 1} < \frac{1}{2}(u_d + \Lambda_d/M_d) \le u_d - c/2 \to -\infty$
   rules out every positive integer realizer without needing $C_{\mathrm{chain}}$).
2. *High phase ($\{\alpha d_m\} \to 1^-$) at $p_1 = 1/4$:* Applying (a1) on
   $[0, f' M)$ gives $H_0 / M \ge 2.75\mu f' - o(1)$ against `L13621`'s
   $H_0 / M \le C_{\mathrm{chain}} + o(1)$, contradicting
   $f' > \frac{C_{\mathrm{chain}}}{2.75\mu} = 0.420204967168...$.
3. *Arbitrary stabilizing prefix density $p_1 \in [0, 1]$:* Earlier plateaus
   subtract $\ge f p_1 - o(1) \ge f' p_1 - o(1)$ from the chain-entry bound,
   giving $H_0/M \le C_{\mathrm{chain}} - f' p_1 + o(1)$ against
   $(3 - p_1)\mu f' - o(1)$, which contradicts because
   $f' > \frac{C_{\mathrm{chain}}}{2\mu + 1} = 0.469579945993... \ge \frac{C_{\mathrm{chain}}}{3\mu - (\mu - 1) p_1}$.

### Part (a3): universal arbitrary-cut two-piece exclusion

Put $W_1 := L(v_m)$ and $W_2 := \Lambda_d - W_1$. If $W_1 > \frac{3}{\alpha} M$,
shrinking $v_m$ to $L(v'_m) = \frac{3}{\alpha} M$ gives
$H_0 \ge \frac{3\mu}{\alpha} M - o(M) = 4.1072107392...\, M - o(M) > C_{\mathrm{chain}} M$.
If $W_2 > \frac{3}{\alpha} M$, shrinking $[v_m, M)$ to weight
$\frac{3}{\alpha} M$ gives $W_1 \le (3 - \frac{3}{\alpha}) M$ and
$H_0 \ge 3 M - o(M) > C_{\mathrm{chain}} M$. Otherwise both
$W_1, W_2 \le \frac{3}{\alpha} M$; since
$W_1 + W_2 = \Lambda_d \ge (2 - o(1)) M$, both satisfy
$W_i \ge (2 - \frac{3}{\alpha} - o(1)) M = (0.10721... - o(1)) M \asymp M$,
so (a1) applies to both pieces, giving $H_0 \ge \mu W_1 - o(M)$ and
$H_0 \ge \mu W_2 - W_1 - o(M)$, whence
$\Lambda_d = W_1 + W_2 \le (q^2 - 1) H_0 + o(M)$. Yet stabilizing global
density $\bar b \in [0, 1]$ gives along $\{\alpha d_m\} \to 1^-$:

$$
\frac{\Lambda_d}{H_0} \ge \frac{3 - \bar b}{C_{\mathrm{chain}} - \bar b} - o(1)
\ge \frac{3}{C_{\mathrm{chain}}} - o(1) = 1.196417220491... - o(1)
> 1.134069342941... = q^2 - 1,
$$

contradiction.

### Part (a4): random-halves probabilistic no-go

For any lag $j \in [r_0/2, r_0)$ and $t \ne u$, $F_{t, j} - F_{u, j}$ is a
signed sum of $2 l$ independent Bernoulli($p_i$) variables
($l := \min(|t - u|, j) \ge 1$, $p_i(1 - p_i) = 3/16$). Its characteristic
function obeys $|\varphi(\theta)| \le \exp(-\frac{3 l}{4}\sin^2(\theta/2))$,
so Fourier inversion on $\mathbb{Z}$ gives
$\mathbb{P}(F_{t, j} - F_{u, j} = k) < \sqrt{\pi/(3 l)} < 2/\sqrt{l}$.
Summing over $|k| \le A d$ ($A := 5 B / c$) and averaging over
$j \in [r_0/2, r_0)$ bounds the expected fraction of near-pairs by
$O(d / \sqrt{r_0})$. Any set $T$ of size $\ge \kappa M / d$ with
$\sum \delta_j^+ \le B M$ has $\delta_j^+ \le A d$ on strictly more than
half the lags (since $B M / (A d) = c M / (5 d) < \frac{1}{2}\lfloor r_0/2 \rfloor$
for large $d$), forcing the word-level averaged near-pair fraction to be
$\ge \frac{1}{2}(\kappa / d)^2$. Markov's inequality bounds the probability
that any such $T$ exists by $O(d^3/\sqrt{r_0}) = o(1)$ with zero union bound
over subsets.

---

## Proof of (b): Blaschke–Hankel stationary rigidity on `(3/4, 1/2, 1/4)`

### Stationary polynomial, mixed-pencil budget, and product balance

On a macroscopic piece $[u, v)$ ($N := v - u \ge \varepsilon M$,
$r := \lceil 6 M / d \rceil$, $n := N - 3 r$) with nominal slope
$\rho = p / q$ and local discrepancy $\Delta = o(d)$, set
$c_t := 2^{B_{u + t} - B_u}$, $\sigma := (\log c_n) / n$
($|\sigma - \rho| = O((1 + \Delta)/R_d)$), and $y_t := c_t X_{u + t}$.
The shift recurrence gives $A y_{t + 1} - D y_t = C c_t$. By `L13619`
collision on the length-$r$ carry forms, $c$ satisfies a primitive integer
linear recurrence $f(S) c = 0$ of minimal degree $s \le r$; dividing out
any nilpotent factor $z^\nu$ yields the stationary polynomial $f_\times$ of
degree $m_\times \le s$. Setting $I := A^s f(\mu_d) \ne 0$,
$U_f(z) := A^{s - 1}(f(z) - f(\mu_d))/(z - \mu_d)$, and
$J_o := \operatorname{oddpart}(|I|)/\gcd(\operatorname{oddpart}(|I|), C)$
gives $I y = -C U_f(S) c$, whence $f$ has a simple real pinned root
$\lambda_*$ exponentially close to $\mu_d$ ($|\lambda_* - \mu_d| \le 2^{-c M}$,
$n(\log|\lambda_*| - \sigma) = W + o(M)$) carried by a unique primitive
irreducible factor $F \mid f_\times$ of degree $m = \Theta(M / d)$.

Form the integer Hankel matrices
$K_t := 2^E c_t^{-1} D_\rho(c_{t + i + j})_{0 \le i, j < s} D_\rho$
($t \in \{0, n\}$, $D_\rho = \operatorname{diag}(2^{-\lfloor \rho i \rfloor})$,
$E = O(1 + \Delta)$), $J(z) := \det(z K_0 - K_n)$, and follower column
$Y_t(i) := 2^E c_t^{-1} 2^{-\lfloor \rho i \rfloor} y_{t + i}$. Because
$I y = -C U_f(S) c$, replacing column $s - 1$ of $z K_0 - K_n$ by
$z Y_0 - Y_n$ gives
$\det((z K_0 - K_n)_{*, 0..s-2}, z Y_0 - Y_n) = -\frac{C A^{s - 1}\operatorname{lc} f}{I} 2^{\lfloor \rho(s - 1) \rfloor} J(z)$.
Hadamard's inequality on $|z| = 1$ against $\log M(J) \ge \log J_o + n T(f)$
where $T(f) := \log\operatorname{oddpart}|\operatorname{lc} f| + \sum_{\lambda, \infty}(\log|\lambda| - \sigma)_+ + \sum_{\lambda, 2}(\sigma - v_2\lambda)_+$
gives $(\alpha - \frac{1}{2}) s d + n T(f) \le H_0 + L(v) + o(M)$ and, with
$\mathcal{R} := T(f) - (\log|\lambda_*| - \sigma)$ and
$s d \ge 2(\log J_o + n\mathcal{R} + W) - o(M)$,

$$
2\alpha n\mathcal{R} + (2\alpha - 1)\log J_o \;\le\; H_0 + L(u) - (2\alpha - 1) W + o(M). \tag{1}
$$

Moreover, splitting the archimedean and $2$-adic product formulas for any
primitive factor $F$ (leading coefficient $l$) at center $\sigma$ gives the
exact observed-center balance

$$
\log\operatorname{oddpart}|F(0)| + \sum_{\lambda, 2}(v_2\lambda - \sigma)_+ + \sum_{\infty, \lambda \ne \lambda_*}(\sigma - \log|\lambda|)_+
= \log\operatorname{oddpart}|l| + (\log|\lambda_*| - \sigma) + \sum_{\infty, \lambda \ne \lambda_*}(\log|\lambda| - \sigma)_+ + \sum_{\lambda, 2}(\sigma - v_2\lambda)_+. \tag{2}
$$

On the equal-thirds `(3/4, 1/2, 1/4)` chain at phase $t = \lim\{\alpha d\}$,
$h_1 = G(t) - 1/2$, $w_i = (2 + t - \rho_i)/3$, $h_{i + 1} = h_i + w_i$,
(1) gives $\mathcal{R} \le U_i + o(1)$ with
$U_i := \frac{3}{2\alpha}[h_i - (2\alpha - 1) w_i]$. At $\{3\alpha\}^+$
($\mu_0 = 27/4$), $U_1 = 0.3260207385...$, $U_2 = 0.7873585466...$,
$U_3 = 1.3275625738...$ — all strictly $< \log_2 3$, eliminating odd prime
factors from $\operatorname{lc} F_i$ and making $F_1, F_2$ monic,
$|\operatorname{lc} F_3| \in \{1, 2\}$, and every $v_2(\lambda) \ge 2/3$ on
Piece 1 (as any Newton slope $p'/q' < 2/3$ charges $\ge 5/12 > U_1$).

### Part (b1): Blaschke compactness, uniform-denominator Hankel rationality, and positive Piece-2 mate

Fix one piece $\rho = p / q$ with pinned factor $F = F_i$ of degree
$m = \Theta(M / d)$, and put $x_j := \lambda_j / 2^\sigma$,
$\beta_j := x_j^q$, $\tau := 2^{q(\sigma - \rho)}$, and
$b_j := \lambda_j^q / 2^p = \tau\beta_j$. By (1)–(2),
$D_+ := \sum(v_2\lambda_j - \sigma)_+$, $D_- := \sum(\sigma - v_2\lambda_j)_+$,
$\sum|\log|x_j||$, and $\log\operatorname{oddpart}|F(0)|$ are all $O(1)$
uniformly in $d$, and the discriminant $\operatorname{Disc}(F) \in \mathbb{Z}\setminus\{0\}$
gives $\prod_{j < k} |x_j - x_k| \ge \exp(-O(m))$.

1. *Blaschke compactness:* Set $V(z) := \prod(1 - \beta_j z)$,
   $U(z) := \prod(1 - z / \beta_j)$, and finite Blaschke product
   $B(z) := \prod_{|\beta_j| > 1} \frac{\beta_j}{|\beta_j|}\frac{1/\beta_j - z}{1 - z/\bar\beta_j}$
   ($B(0) = \prod_{|\beta_j| > 1} |\beta_j|^{-1} \ge c > 0$, $|B| = 1$ on
   $|z| = 1$). Then $A_1(z) := B(z) U(z) / V(z)$ is analytic on $|z| \le 1$,
   bounded uniformly by $\prod|\beta_j|^{-1} = O(1)$, satisfies
   $A_1(0) = B(0) \ge c$, and its zeros in $|z| < 1$ are precisely the
   inward $\beta_j$ ($|\beta_j| < 1$) with multiplicity. Passing to a
   subsequence yields locally uniform limits $A_\infty, B_\infty \in H^\infty(\mathbb{D})$
   with $A_\infty(0) = B_\infty(0) \ge c$.
2. *Change of center for full $\Delta = o(d)$:* Putting
   $w_j := x_j / \max(1, |x_j|)^2$ and $s_0 := 1 - 1/m$, radial Schur
   regularization against $\prod_{j < k} |x_j - x_k| \ge \exp(-O(m))$ yields
   $\sum_{k \ge 1} \frac{s_0^{2 k}}{k}|\sum_j w_j^k|^2 = O(m\log m)$, whence
   $|z V'(z)/V(z)| = O(\sqrt{m\log m})$ on a fixed small disk $|z| \le r_0$.
   Integrating from $\tau z$ to $z / \tau$ gives
   $|\log(V(z/\tau)/V(\tau z))| = O(|\log\tau|\sqrt{m\log m}) = O((1 + \Delta) d/\sqrt{M}) = o(1)$.
   Hence $Q_d(z) := U_d(z)/V_d(z) = \prod(1 - z / b_j)/\prod(1 - b_j z)$
   converges locally uniformly near $0$ to $g := A_\infty / B_\infty$.
3. *Coefficient stabilization and uniform Bezoutian denominator bound:*
   Write $V_d(z) = \sum_{s \ge 0} v_s z^s$ and $U_d(z) = \sum_{r \ge 0} u_r z^r$.
   Because each root $b_j$ appears **at most once** in the elementary
   symmetric polynomial $v_s = (-1)^s e_s(b_1, \dots, b_m)$, every monomial
   $b_{j_1}\cdots b_{j_s}$ has $2$-adic valuation
   $\sum_{\nu = 1}^s(q v_2(\lambda_{j_\nu}) - p) = q\sum_{\nu = 1}^s(v_2(\lambda_{j_\nu}) - \sigma) + q s(\sigma - \rho) \ge -q D_- - q s|\sigma - \rho|$.
   Symmetrically, $v_2(u_r) \ge -q D_+ - q r|\sigma - \rho|$. At odd primes,
   $\operatorname{oddpart}|\operatorname{lc} F| = 1$ puts
   $V_d \in \mathbb{Z}[1/2][z]$, while each root appears at most once in
   $e_r(1/b_1, \dots, 1/b_m)$, so the odd denominator of every $u_r$ divides
   the fixed integer $L_0 := \operatorname{oddpart}|F(0)|^q = O(1)$
   **independently of $r$ and $d$** (passing to a subsequence with constant
   $L_0$). Thus for every fixed degree $j$, the rational Taylor coefficients
   $[z^j] Q_d$ have denominators uniformly bounded in $d$ once $d \ge d_0(j)$
   while converging in $\mathbb{R}$ to $c_j := [z^j] g$, forcing **eventual
   constancy** $[z^j] Q_d = c_j \in \mathbb{Q}$.

   Now fix $n \ge 1$ and form the $n \times n$ Hankel matrix
   $H_n := (c_{i + j})_{0 \le i, j < n}$. For any lower-triangular Toeplitz
   matrix $T_n(B_\infty)$ ($B_\infty(0) \ge c$), $T_n(B_\infty) H_n T_n(B_\infty)^\top$
   is the leading $n \times n$ block of the Bezoutian
   $(x A_\infty(x) B_\infty(y) - y A_\infty(y) B_\infty(x))/(x - y)$; its
   $i$-th row has $\ell^2$-norm bounded via Parseval by
   $\|B_\infty\|_\infty(\sum_{k \ge i}|A_k|^2)^{1/2} + \|A_\infty\|_\infty(\sum_{k > i}|B_k|^2)^{1/2} \to 0$,
   so Hadamard's inequality yields $|\det H_n|^{1/n} \to 0$. On the other
   hand, pick a single large $d$ such that $Q_d$ matches $g$ through degree
   $2 n - 1$ (by stabilization) and $q(2 n)|\sigma - \rho| \le 1$. Because
   $V_d(0) = 1$, $M_n := T_n(V_d) H_n T_n(V_d)^\top$ has
   $\det M_n = \det H_n$, and by the same Bezoutian identity
   $M_n$ is the leading $n \times n$ block of
   $(x U_d(x) V_d(y) - y U_d(y) V_d(x))/(x - y)$. Every entry $(M_n)_{i, j}$
   ($0 \le i, j < n$) is an integer linear combination of products $u_r v_s$
   with $r + s = i + j \le 2 n - 2$, whose $2$-adic valuation is
   $\ge -q(D_+ + D_-) - q(2 n)|\sigma - \rho| \ge -q(D_+ + D_-) - 1$ and
   whose odd denominator divides $L_0$. Setting the **single fixed integer**
   $K_0 := L_0 \cdot 2^{\lceil q(D_+ + D_-) + 1 \rceil}$ (independent of $n$
   and $d$), every entry of $K_0 M_n$ lies in $\mathbb{Z}$, giving
   $K_0^n \det H_n = \det(K_0 M_n) \in \mathbb{Z}$. Since
   $K_0 |\det H_n|^{1/n} \to 0$, we obtain $\det H_n = 0$ for all large $n$,
   hence $g \in \mathbb{Q}(z)$ by Kronecker's criterion.
4. *$2$-adic pole cancellation and unique real mate:* For every $d$,
   $v_2(b_j) \ge -q U_i - o(1)$, so $|[z^j]\,(1/V_d)|_2 \le 2^{(q U_i + o(1)) j}$
   and $|c_j|_2 \le C_2 2^{(q U_i + o(1)) j}$, making the rational function
   $g \in \mathbb{Q}(z)$ analytic (pole-free) on the $2$-adic open disk
   $|z|_2 < 2^{-q U_i}$. At $\{3\alpha\}^+$, $1/\beta_* \to z_0 := 2^p / (27/4)^q$
   satisfies $B_\infty(z_0) = 0$ while
   $v_2(z_0) = p + 2 q \in \{11, 5, 9\} > q U_i \in \{1.308, 1.576, 5.312\}$.
   Thus $g$ has no $2$-adic pole at $z_0$, forcing
   $A_\infty(z_0) = g(z_0) B_\infty(z_0) = 0$. By Hurwitz's theorem
   ($A_\infty(0) \ge c > 0$), $A_1$ has a zero $\beta_j$ in $|z| < 1$
   approaching $z_0$, yielding $|\lambda_-| \to 2^{2\rho_i}/\mu_0$, which is
   unique and real because $\ell - \rho_i > U_i$. Subtracting its inward
   charge from (2) leaves total odd constant charge + dyadic surpluses +
   remaining inward charges $\le U_i + o(1) < \min(\log_2 3, 2 - \rho_i)$,
   forcing power-of-two constant and leading terms and $v_2(\lambda) \le 1$
   ($2/\lambda$ algebraic integrality) on all three pieces; applying the
   additive balance (2) to the entire stationary polynomial $f_\times$
   extends these endpoint properties from $F_i$ to all of $f_\times$.
5. *Unique positive Piece-2 mate:* On Piece 2 ($\rho = 1/2$), set
   $b_j := \lambda_j / \sqrt{2}$ and $t := z / \sqrt{2}$. Under
   $\sqrt{2} \mapsto -\sqrt{2}$, $Q_d(z) \mapsto Q_d(-z)$ preserves
   archimedean compactness while multiplying $\det H_n$ by
   $(-1)^{n(n - 1)} = +1$, so the identical Bezoutian Hankel proof yields
   $\prod(1 - (2/\lambda_j) t)/\prod(1 - \lambda_j t) \to g(t) \in \mathbb{Q}(t) \cap \mathbb{Z}[\![t]\!]$.
   Since $g(t)$ has no $2$-adic pole in $|t|_2 < 1$ and $1 - \lambda_* t \to 0$
   at $t = 4/27$ ($v_2(4/27) = 2 > 0$), the numerator vanishes at $t = 4/27$,
   forcing $\lambda_- \to +8/27$ uniquely.

### Parts (b2)–(b3): reciprocity dichotomy, Mahler `< 5/2`, Piece-3 pole, and global phase

Setting $b_j := \lambda_j^2 / 2^{2\rho}$, $K := \prod_{i, j}(1 - b_i b_j) \in \mathbb{Z}[1/2]$
obeys $v_2(K) \ge -2 m D_2$, while radial Schur regularization
($u_j := b_j / \max(1, |b_j|)^2$, $\prod_{S'}|1 - u_i\overline{u_j}| \le 1$)
bounds $|K| \le 2^{2 m H_\infty + O(m)} |1 - b_* b_-|^2$, giving either
$\lambda_*^2 \lambda_-^2 = 2^{4\rho}$ or
$|1 - \lambda_*^2 \lambda_-^2 / 2^{4\rho}| \ge 2^{-O(m(1 + \Delta))}$.
Exact reciprocity on Piece 1 pairs every root with $\pm\sqrt{8}/\lambda$
(no fixed points for $m > 4$, conjugating $\sqrt{2} \mapsto -\sqrt{2}$
splits signs evenly), forcing $4 \mid m$, $F_1(0) = (-8)^{m/4}$, and
$v_2(\lambda_j) = 3/4$ (else a reflected valuation pair charges
$\ge 1/2 > U_1$); on Piece 3 it rules out $v_2 = -1$ (reflecting to
$3/2 > 1$), forcing monicity of $f_3$. For the limiting fourth-power
quotient $g = c P / Q$ on Piece 1, archimedean inward/outward zero counts
paired with $2$-adic Gauss norms $2^{v_2(P(0))}, 2^{v_2(Q(0))}$ via (2)
give $M(P), M(Q) \le 2^{4 U_1} = 2.469267191369... < 5/2$ (a root at
$-1/2$ would require a nonreal conjugate pair of $F_1$, forcing $(2 z + 1)^2$
of Mahler measure $4 > 5/2$). On Piece 3 with $|\operatorname{lc} f_3| = 2$,
the unique root $\lambda_0 \in \mathbb{Q}_2$ of valuation $-1$ obeys
$(2\lambda_0)^4 \equiv 1 \pmod{16}$, so $1/b_0 \equiv 32 \pmod{512}$ forces
$32 \mid Q(0)$, while $|Q(0)| \le 2^{4 U_3} = 39.677529... < 64$ pins
$|Q(0)| = 32$. Finally, partitioning $t \in [0, 1]$ into $1{,}024$ exact
rational subintervals in [evidence/main.py](evidence/main.py) certifies
$U_i < \min(c_i, 2 + t - \rho_i - 1/6)$ globally (extending the real mate
and $+2/\mu_0$ on Piece 2 to all transcendental $\mu_0$ and jumps
$t = \{j\alpha\}$, $j \ge 3$), and norming the nonzero algebraic integer
$\operatorname{lc}(F_i)\operatorname{lc}(F_j)(\lambda_i - \lambda_j)$
(where $|\lambda_i - \lambda_j| \le 2^{-c M}$) forces
$[\mathbb{Q}(\lambda_i, \lambda_j) : \mathbb{Q}] = \Omega(M)$.

---

## Proof of (c): moving-slope exclusions and sharp `1/120` ten-cut threshold

### Part (c1): interpolated chart minima and prefix testing

Set $\delta := \Delta - 1$, $T := (H_0 + L(u))/M$, $w := (L(v) - L(u))/M$,
$B := (T + w)/3$, and $a_0 := 31699/10000 < 2\alpha$. For a fast rational
limit $r = p / q$ ($P := 1/|\rho_d - p/q|$, $S := \lim P/(q R_d)$,
$u < 1 - S$), linearly interpolating the central $R_d$-chart minimum along
one residue track mod $q$ gives variation
$\le (H P/(u R_d) + 1)(\delta + o(1))$ over length $H P$, crossing a full
turn whenever $S(1 + q\delta) < 1$ and yielding grouped-carry costs
$q\delta$ in the center and $\min(1, q(1 + 2 j)\delta)$ on outer strip $j$
(short searches: $\min(1, e + 2 j\delta)$ with $e = \delta + 1/q$ and
variance cost $1/a_0$). Testing every prefix with earlier ordinary mass $g$
at slope $p / q$ gives $E_c \le a_0 q(T - g)/(a_0 q - 1)$ on both sides of
the transition $E_c = 6(1 - q\delta) S$, yielding

$$
S \;\le\; \frac{\min\{B,\; a_0 q(T - g)/(3(a_0 q - 1))\}}{2(1 - q\delta)}. \tag{3}
$$

Because pooled updates $g_{\mathrm{new}} = (T - g)/(a_0 q - 1)$ are
monotone in all other accumulated masses and in $T - g$, saturating each
pooled label and pruning dominated unpooled options is a valid upper-bound
relaxation. Pure-`Fraction` enumerations in
[evidence/main.py](evidence/main.py) certify:

- 3 pieces, all phases ($\delta = 1/52$): exact score
  $45413547869857/45440096060000 < 19999/20000$;
- 3 pieces, high phase ($\delta = 2/23$): exact score
  $379748297852774/380224744527375 < 1$;
- 6 pieces, high plateau ($\delta = 1/73$): exact upper bound
  $6297461/6300000 < 1$ over $23{,}418$ pruned leaves;
- 7 pieces on a high plateau preceded by $\le 8$ pieces ($\delta = 1/320$,
  $a_1 = 15849/5000$): trial density $z \ge \tau - \sum n_i(\tau - r_i)_+$
  gives $z \ge 848414347/5001468930 > 169/1000$ on the preceding plateau
  ($8$ slots, $\tau = 2/5$), lowering high entrance to
  $H = 251/100 - 169/2000$ and giving $z \ge 75743435441/328036262400 > 23/100$
  ($7$ slots, $\tau = 27/50$); every fast template is dominated by $\ge 7$
  ordinary labels, reducing to exact ordinary $7$-slot capacity
  $2582450058223260987639163989741 / 2595668303858472488813085349808 < 1$.

### Part (c2): moving-to-ordinary transfer and widened 9-cut chains

At $\delta = 1/2500$, partitioning $\ell \in [2, 3]$ into 8 subintervals
and applying the strip bounds across $2 \le q \le 36$, tail $2\delta + 2/37$,
and endpoint $2\delta$ bounds every non-ordinary piece length by
$184167/1919375 < 1/10$ (verified live in [evidence/main.py](evidence/main.py)).
Hence every piece of length $\ge 1/10 - o(1)$ obeys the ordinary pooled
prefix system

$$
a_0 q \sum_{j \le i:\, r_j = r} n_j(\ell - r) \;\le\; H + \sum_{j \le i} n_j(\ell - r_j). \tag{4}
$$

For 9 cuts at $\eta = 13/200$ (no density stabilization), the universal cap
$m_r(2 q - p) \le 14$ gives initial density $> 6/25$; propagating
coordinatewise-maxima multiset caps across 12 preceding right-hand phases
($j = 7$ down to $-4$) yields exact relaxed entrance $1988867/10^6$ at
$\{5\alpha\}^+$ ($\ell \in [2924812, 2924813]/10^6$), leaving 6 surviving
orders; writing $n_i = (1 - \eta)/9 + x_i$ ($0 \le x_i \le 2\eta/9$), two
explicit nonnegative dual vectors certify
$\sum x_i \le 973400796426737/15000000000000000 < 13/200 = \sum x_i$. At
$\eta = 1/10$ with oscillation $\le 1/100$, propagating $z \mapsto \max(z, v - 1/100)$
across jumps $5, 3, 10, 17, 5, 3, 17$ leaves $0$ surviving terminal multisets.

### Part (c3): exact sharp `1/120` threshold for 10 equal moving cuts

For 10 equal cuts ($n_i = 1/10 + o(1)$), step $i$ using slope $r = p / q$
for the $j$-th time requires current credit
$10 H + \sum_{k < i}(\ell - r_k) \ge (2\alpha q j - 1)(\ell - r)$ and adds
gain $\ell - r$.

*Exchange optimality of greedy selection:* At each step, choosing the
**smallest eligible slope** $r^*$ (largest gain $\ell - r^* > 0$) is exact both
for feasibility and for minimizing terminal density $\sum r_i / 10$. Indeed,
given any feasible continuation $(r_1, \dots, r_m)$ from the current state
(with initial pre-step credit $C_0$ and prior multiplicities $m(r)$),
eligibility of $r_1$ at step $1$ forces $r^* \le r_1$ (hence gain
$\ell - r^* \ge \ell - r_1$):

- If $r^*$ appears in $(r_1, \dots, r_m)$, let $k$ be its **first** occurrence.
  If $k = 1$, no change is needed; for $k \ge 2$, **transpose** positions $1$
  and $k$ while leaving all intervening positions $2, \dots, k - 1$ and all
  trailing positions $k + 1, \dots, m$ fixed, giving
  $(r^*, r_2, \dots, r_{k - 1}, r_1, r_{k + 1}, \dots, r_m)$. Step $1$ is
  eligible by definition of $r^*$. At every intervening step $2 \le i \le k - 1$,
  the pre-step credit increases by $(\ell - r^*) - (\ell - r_1) = r_1 - r^* \ge 0$,
  while $r_i \ne r^*$ (as $k$ is the first occurrence of $r^*$), so the
  multiplicity of $r_i$ is unchanged if $r_i \ne r_1$ and drops by $1$ if
  $r_i = r_1$ (lowering its required cost threshold). At step $k$, let
  $p \in \{1, \dots, k - 1\}$ be the last index before $k$ with $r_p = r_1$;
  the transposed step $k$ uses $r_1$ at the exact same multiplicity as step $p$
  in the original sequence, while its pre-step credit exceeds the original
  pre-step credit at step $p$ by $(\ell - r^*) + \sum_{s = 2}^{k - 1}(\ell - r_s) > 0$
  if $p = 1$, and by $(r_1 - r^*) + \sum_{s = p}^{k - 1}(\ell - r_s) > 0$ if
  $p \ge 2$ (as every gain $\ell - r_s > 0$ since $\ell > 2 > 1 \ge r_s$).
  After step $k$, both pre-step credits and all multiplicities match the
  original sequence, so steps $k + 1, \dots, m$ remain feasible and terminal
  density is unchanged.
- If $r^*$ does not appear in $(r_1, \dots, r_m)$, replace $r_1$ by $r^*$.
  Step $1$ is eligible by definition of $r^*$; at every step $i \ge 2$, pre-step
  credit increases by $r_1 - r^* \ge 0$, and the multiplicity of $r_i$ is
  unchanged if $r_i \ne r_1$ and drops by $1$ if $r_i = r_1$, preserving
  feasibility while strictly lowering terminal density.

Induction on $m$ yields optimality of greedy selection. The identical argument
applies when using a lower enclosure $\ell_v > 2$ in the cost threshold and an
upper enclosure $u_v \ge \ell_v$ in the positive gain $u_v - r > 0$.

*Exclusion strictly below $1/120$:* The universal multiplicity bound
$m_r(2 q - p) \le 15$ gives initial density $2033/8400$; two high-phase
greedy passes raise the phase density floor to $47/100$ and then $1/2$.
Under density oscillation **strictly below $1/120$**, the global lower
limit strictly exceeds $b := 59/120$. Outward-bracketed greedy runs at
$\{-4\alpha\}^+, \{-2\alpha\}^+, \{\alpha\}^+$ each enforce density
$\ge 1/2$, while enumerating the admissible multiplicity bag at
$\{2\alpha\}^+$ (using upper exit $G - 2 b + u$) certifies that the least
mean of 10 labels strictly exceeding $b$ is $1033/2100$. Hence at
$\{3\alpha\}^+$ the historical density subtraction is at least

$$
b + \Bigl(\frac{1}{4} + \frac{1}{32} + \frac{1}{128}\Bigr)\Bigl(\frac{1}{2} - b\Bigr) + \frac{1033/2100 - b}{2}
= \frac{265679}{537600},
$$

giving entrance $\le 120989933/67200000$, where outward-bracketed greedy
halts after 5 pieces (all steps verified live in pure `Fraction` arithmetic
in [evidence/main.py](evidence/main.py)).

*Exact equality witness at $1/120$:* Define the phase-dependent schedule
using multiset $(1/5, 1/4, 1/3, 2/5, 1/2, 1/2, 3/5, 2/3, 3/4, 4/5)$
(density $1/2$) on $t \ge 1/2$ and replacing $3/4$ by $2/3$ (density
$59/120$) on $t < 1/2$, with its own historical subtraction
$\sum_{j \ge 1} 2^{-j} z(\{t - j\alpha\})$. Partitioning $[0, 1]$ at
$0, 1/2, 1$ and the first 24 translates $\{j\alpha\}, \{j\alpha + 1/2\}$
yields 50 exact intervals; [evidence/main.py](evidence/main.py) constructs
explicit ordered 10-step schedules and outward-bounded entrance heights on
every one of the 50 intervals, certifying all $500$ affine prefix
inequalities (4) with minimum normalized slack
$4803835365011 / 78643200000000000 > 0$.

### Part (c4): closed-one-bit recurrence divisibility

On any ordinary closed-one-bit piece of reduced slope $p / q$ ($q \ge 2$),
$(S^q - 2^p) c$ vanishes on at least one residue class mod $q$, so that
nonzero decimated sequence is geometric with ratio $2^p$ and $f_\times$
shares a root with $z^q - 2^p$. Any monic integer factor of $z^q - 2^p$ of
degree $k$ has constant-term $2$-adic valuation $k p / q \in \mathbb{Z}$,
forcing $q \mid k$, so $z^q - 2^p$ is irreducible and divides $f_\times$.
Evaluating $A^s f(\mu_d)$ yields $D^q - 2^p A^q \mid I$; this odd divisor
exceeds $D^q / 2$ (as $2^p A^q < D^q / 2$), while
$\gcd(\operatorname{oddpart}|I|, C) \le C < D$, giving
$\log_2 J_o \ge \log_2(D^q / (2 D)) = (q - 1)\alpha d - 1$. $\blacksquare$
