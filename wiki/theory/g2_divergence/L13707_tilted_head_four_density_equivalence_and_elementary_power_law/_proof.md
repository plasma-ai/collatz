---
name: theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof
desc: |
  Complete proof of L13707: log-free four-density equivalence via Vandehey-free
  entropy-route s02/s04/s08/s14.1-14.3 and elementary two-parent routing,
  self-contained Selberg elementary PNT, odd-prime Pade good-cut elimination at
  K = 37/8 with exact 4-D cell certificate, binary/ternary cubic
  pair-correlation energy H_3(f) yielding D(B) <<_d B^(-0.056032), and
  k_*-fold Eisenstein multiset uniqueness plus occupied-sum binomial entropy
  for permanent-root escape.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-10T20:15:39Z
---

# theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|..]]

***

## Setup

Let $T(x) = x/2$ ($x$ even) and $T(x) = (m x + d)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$, $F(x) := \min_{j \ge 0} T^j(x)$,
$E_B := \{x \ge 1 : F(x) > B\}$, $I_h := [2^{h-1}, 2^h) \cap \mathbb{N}$, and
$D(B) := \sup_{X \ge 1} X^{-1}\#(E_B \cap [1, X])$. Put
$\alpha := \log_2 3$, $p := 1/\alpha$, and $p_m := \log_m 2$. For
$0 < c \le 1/16$, let $\mathcal{R}_c := \{z \ge 1 \text{ odd} : T^j(z) \ge 2^{-c j} z \text{ for all } j \ge 0\}$,
$S_c(B; Y) := \sum_{z \le Y,\, z \in \mathcal{R}_c,\, 3 \nmid z,\, F(z) > B} 1/z$,
and $S_c(B) := S_c(B; \infty)$.

---

## Proof of (a): log-free four-density equivalence

Fix $(m, d) \in \{(3, 1), (3, -1), (3, 5)\}$ and $0 < c \le 1/16$. For any odd
$n \ge 1$, let $j_0 = j_0(n) \ge 0$ be the **first** index minimizing
$2^{c j} T^j(n)$ over $j \ge 0$ (a finite search since $2^{c j} > n$ forces
$2^{c j} T^j(n) > n$), and assign $n \mapsto z := T^{j_0}(n)$. Because a
halving multiplies $2^{c j} T^j(n)$ by $2^{c - 1} < 1$, $z$ is always odd, and
minimization gives

$$
T^{j_0 - t}(n) > 2^{c t} z \quad (1 \le t \le j_0),
\qquad T^j(z) \ge 2^{-c j} z \quad (j \ge 0), \tag{1a}
$$

so $z \in \mathcal{R}_c$ and $F(n) = F(z)$ identically. Moreover, $T$ preserves
fertility ($3 \nmid x \implies 3 \nmid T(x)$ since $3 \nmid d$).

### Upper bound per fertile head

Suppose $z \in \mathcal{R}_c$ with $3 \nmid z$. Read an incoming odd trajectory
ending at $z$ backwards on odd vertices with positive halving gaps
$g_1, \dots, g_N \ge 1$, and put $A_l := \sum_{r=1}^l g_r \ge l$,
$w_l := 3^l 2^{-A_l}$, $Y_l := \frac{1}{3}\sum_{r=1}^l w_r$, and
$x_l := (z - d Y_l)/w_l$ ($x_0 = z$, $x_{r-1} = (3 x_r + d)/2^{g_r}$).
By (1a), $x_l > 2^{c A_l} z \ge 2^{c l} z$, and the exact product identity gives
$\frac{z}{w_l x_l} = \prod_{r=1}^l (1 + \frac{d}{3 x_r})$. For $d \in \{1, 5\}$
this product is $> 1$; for $d = -1$, using $-\ln(1 - u) \le \frac{3}{2} u$ on
$[0, 1/3]$ (valid since $x_r \ge 1$) gives
$\prod_{r=1}^l (1 - \frac{1}{3 x_r})^{-1} \le \exp(\sum_{r \ge 1} \frac{1}{2 \cdot 2^{c r}}) = \exp(\frac{1}{2(2^c - 1)}) =: K_c$.
Thus for all $d \in \{1, -1, 5\}$,

$$
w_l \le K_c 2^{-c l}, \qquad 0 \le Y_l \le M_c := \frac{K_c}{3(2^c - 1)}, \tag{1b}
$$

independent of $z$. If $z \le 2 |d| M_c$, the trivial shell bound
$|I_H| \le 2^H \le (2 |d| M_c)(2^H/z)$ already gives $O_{d, c}(2^H/z)$.
Assume $z > 2 |d| M_c$. Then $x_N \in I_H$ forces
$w_N \in [z/2^{H+1}, 3 z/2^H]$ and
$A_N \in J_N := [\alpha N + H - \log_2 z - 2,\, \alpha N + H - \log_2 z + 1]$
(width $3$), so it suffices to bound the total weight $\sum w_N$ of valid
incoming words ending in $I_H$ by $O_{d, c}(1)$.

Two elementary bounds drive the telescoping:

1. *Fixed-prefix packing:* At fixed prefix length $S$ and total valuation $a$
   (common weight $w = 3^S 2^{-a}$), distinct valid prefixes yield distinct odd
   sources $x_S = (z - d Y_S)/w$ inside an interval of length $\le |d| M_c / w$,
   so for every $f \ge 0$ modulo $3^v$,
   $\sum w f(x_S) \le (3^v w + |d| M_c)\operatorname{av}(f)$.
2. *Positive-drift renewal:* For i.i.d. geometric gaps $\Pr(g = e) = 2^{-e}$
   ($e \ge 1$), write $L_m = \sum_{r=1}^m g_r$ and $W_m = L_m - \alpha m$.
   Stopping at the first hit $\tau$ of $[c_0, c_0 + 3]$ and applying strong
   Markov gives $\sum_{m \ge 0} \Pr(W_m \in [c_0, c_0 + 3]) \le \sum_{k \ge 0} \Pr(L_k \le \alpha k + 3)$.
   By Markov's inequality with $\lambda = 3/4$,
   $\mathbb{E}[\lambda^{g_1}] = \lambda/(2 - \lambda) = 3/5$, and
   $\rho := (4/3)^\alpha (3/5) = 0.946617\dots < 19/20$, so the renewal sum is
   at most $U := (4/3)^3 / (1 - \rho) < 45$ uniformly in $c_0 \in \mathbb{R}$.

From the Vandehey-free entropy-route sections
[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
and
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
Sections 14.1–14.2 (equations (74)–(76); using
[[theory/g0_cycles/L118_joint_local_blindness/_index|L118]] and
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]), the joint
density $R_v^{t, s}(x) := 3^v \Pr(d Y_t \equiv x \bmod 3^v,\, L_t = s)$
($v \le t$) satisfies
$\sum_s \|R_v^{v, s} - \operatorname{Lift} R_k^{v, s}\|_1 = O_D(k^{-D})$ for
every $D > 0$ uniformly in $v \ge k \ge 1$, and convolves with $\pi_{t - v}$
for $t > v$ (multiplication by $d \in (\mathbb{Z}/3^v\mathbb{Z})^\times$
permutes residues bijectively and preserves all $L^1$ norms identically for
$d \in \{1, -1, 5\}$). Choose $S_0 = S_0(c)$ large (independent of $z$), set
$b_i := \lfloor c S_i / (8\alpha) \rfloor$, $S_{i+1} := S_i + b_i$, and
$Q_i := b_i + b_{i+1}$ so $b_i \ge 1$, $Q_i \le S_i$, and
$3^{Q_i} K_c 2^{-c S_i} \le 1$. At checkpoint $S_i$, advancing $b_i$ gaps and
dropping past restrictions bounds the telescope increment by the transfer of
$|R_v^{t, s - a} - \operatorname{Lift} R_{b_i}^{t, s - a}|$ ($t = N - S_i$,
$v = \min(Q_i, t)$). For $a \le 16 S_i$, packing (1) and renewal (2) bound
$t \ge Q_i$ by $O_D(U S_i b_i^{-D})$ and $b_i \le t < Q_i$ by
$O_D(S_i Q_i b_i^{-D})$. For $a > 16 S_i$, $R_v^{t, s} \le 3^v \pi_t(s)$,
renewal (2), and exponential Markov ($\mathbb{E}[(4/3)^g] = 2$) cost at most
$2 U \cdot 3^{S_i + Q_i} \Pr(L_{S_i} > 16 S_i) \le 2 U [18 (3/4)^{16}]^{S_i}$.
Taking $D = 4$ makes the sum over $i \ge 0$ converge to $O_{d, c}(1)$, and
words with $N < S_0$ plus the base level cost $O(U 3^{S_0 + b_0})$ (the word
sum at fixed $H$ is finite since $A_N \le H/c$). Dividing by
$w_N \ge z / 2^{H+1}$ proves that every fertile head $z \in \mathcal{R}_c$
receives $O_{d, c}(2^H / z)$ odd starts in $I_H$.

### Lower bound per fertile head via Vandehey-free two-parent routing

Fix $z \in \mathcal{R}_c$ with $3 \nmid z$ and $F(z) > B$. By the Vandehey-free
sections
[[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]]
and
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
Section 14.3 (equation (83) only — Section 14.4 / Theorem 9.1 / Vandehey are
not used), there exists a single fixed unit cylinder $y \bmod 3^{q_0}$
($q_0 = 3{,}561{,}250$) on every lift $r \bmod 3^n$ of which, for all
sufficiently large $n$ and $|s - 2 n| \le 2\sqrt{n}$, the selected valid
$n$-gap words of total valuation $s$ have normalized weight
$\gg \pi_n(s) \gg n^{-1/2}$. In `s08`, every complete checkpoint
$S_j \ge p_0 := 3{,}176{,}250$ satisfies $A_{S_j} \ge \frac{49}{25} S_j$
($\max_j V_j / S_j < 1/25$), and every later prefix $i$ lies within $0.26 S_j$
of its preceding checkpoint ($\max_j (\delta_j + \delta_{j+1})/S_j < 0.26$);
since each gap is $\ge 1$, every prefix $i \ge p_0$ obeys
$A_i / i \ge (1.96 + 0.26)/1.26 > 1.76$, whence $(1 - c) A_i - \alpha i > 0$
(as $15/16 \cdot 1.76 = 1.65 > \alpha$), while $(1 - c) A_i - \alpha i > -p_0$
for $i < p_0$. Hence all real prefix offsets $Y_i$ of selected words are
bounded by one absolute constant $M > 0$.

Route backwards from $z$ into the cylinder $d y \bmod 3^{q_0}$ by two
elementary steps:

1. Among six consecutive sufficiently large exponents $e_1$ (with
   $(2^{e_1} z - d)/3 > 2^{c e_1} z$), $\operatorname{ord}_9(2) = 6$ and
   $3 \nmid z d$ yield exactly two fertile odd parents
   $u = (2^{e_1} z - d)/3$ ($3 \nmid u$). At most one lies on a pure cycle
   through $z$; pick a nonperiodic $u$.
2. Because $2$ generates $(\mathbb{Z}/3^{q_0+1}\mathbb{Z})^\times$ and
   $3 \nmid u d$, choose $e_2 \ge 1$ solving
   $2^{e_2} u \equiv d(1 + 3 y) \pmod{3^{q_0+1}}$, so
   $t_0 := (2^{e_2} u - d)/3$ is odd, nonperiodic, and obeys
   $t_0 \equiv d y \pmod{3^{q_0}}$. Adding a fixed multiple of
   $\phi(3^{q_0+1}) = 2 \cdot 3^{q_0}$ ensures
   $t_0 > 8 |d| M$, $t_0 - |d| M > 2^{p_0 + 1} z\, 2^{c(e_1 + e_2)}$, and
   $t_0 \ll_{d, c} z$ uniformly in $z$.

For any `s08`/`s14`(83) selected $n$-gap word valid at the lift
$r_n := d^{-1} t_0 \pmod{3^n}$ of $y \bmod 3^{q_0}$, every odd inverse prefix
$x_i = (t_0 - d Y_i) 2^{A_i} / 3^i$ ($0 \le i \le n$) is a positive odd integer
satisfying $x_i > (t_0 - |d| M) 2^{c A_i - p_0} > 2 z\, 2^{c(e_1 + e_2 + A_i)}$
(and every intermediate halving $2^r x_{i-1}$ increases the ratio to
$2^{c(e_1 + e_2 + A_{i-1} + r)} z$ by $2^{(1-c)r} \ge 1$). Combined with
$z \in \mathcal{R}_c$, this guarantees that every step before $z$ stays
strictly above $z \ge F(z) > B$, so $F(x_n) = F(z) > B$ and $z$ is the exact
first $c$-tilted minimizer of $x_n$.

Set $V := H - \log_2 t_0$, $n_* := V/(2 - \alpha)$, and
$s := \lfloor V + \alpha n \rfloor$ for $n \in [n_*, n_* + \sqrt{n_*}]$. For
$2^H / z \ge K'_{d, c}$, $|s - 2 n| \le 2\sqrt{n}$. Because the maximum
circular gap of $\{k\alpha \bmod 1 : 0 \le k \le 6\}$ is
$2\alpha - 3 = 0.169925\dots < 1/4$, at least one in every seven consecutive
integers $n$ satisfies $\{V + \alpha n\} \in [1/4, 1/2]$, placing
$x_n = (t_0 - d Y_n) 2^s / 3^n \in ((7/8) 2^{-1/2}, (9/8) 2^{-1/4}) \cdot 2^H \subset I_H$.
Distinct depths $n$ produce distinct starts $x_n$ because $t_0$ is nonperiodic.
Summing $\gg \sqrt{n_*}$ depths each contributing
$\gg 2^s 3^{-n} / \sqrt{n_*} \gg 2^H / (t_0 \sqrt{n_*})$ starts yields
$\gg_{d, c} 2^H / z$ distinct odd starts in $I_H \cap E_B$ assigned to $z$.

### Assembly of the two-sided inequality and four-density equivalence

Summing the lower bound over distinct fertile heads $z \in \mathcal{R}_c$ with
$F(z) > B$ and $z \le X / K$ (using $H = \lfloor \log_2 X \rfloor$ and
$K = 4 K'_{d, c}$) yields $\#(E_B \cap [1, X])/X \ge C_1 S_c(B; X/K)$.
For the upper bound, strip initial powers of $2$ from each $x \in E_B \cap [1, X]$
to obtain an odd $m = x / 2^r \in E_B \cap [1, X / 2^r]$. If $3 \nmid m$, its
assigned head $z$ is fertile with $F(z) = F(m) > B$ and $z \le m \le X$. If
$3 \mid m$, its first odd successor $w = (3 m + d)/2^e$ ($e \ge 1$) is fertile
with $F(w) \ge F(m) > B$ and $w \le (3 X + |d|)/2^e \le 4 X / 2^{e - 1}$ (and
$m \mapsto w$ is injective at fixed $e$), so its assigned head $z$ is fertile
with $F(z) = F(w) > B$ and $z \le 4 X$. Summing the per-head upper bound over
dyadic shells, $r \ge 0$, and $e \ge 1$ proves
$\#(E_B \cap [1, X])/X \le C_2 S_c(B; 4 X)$ for all $B, X \ge 1$.

Letting $X \to \infty$ gives
$C_1 S_c(B) \le \underline{d}(B) \le \overline{d}(B) \le D(B) \le C_2 S_c(B)$,
and partial summation gives
$\underline{d}(B) \le \underline{e}_{\log}(B) \le \overline{e}_{\log}(B) \le \overline{d}(B)$,
establishing all five $\asymp_{d, c}$ comparisons uniformly in $B \ge 1$.
Finally, because every $z$ in $S_c(B)$ satisfies $z \ge F(z) > B$, dyadic
summation over $I_h$ ($2^h > B$) turns
$\#\{z \in I_h : z \in \mathcal{R}_c,\; 3 \nmid z\} \ll_d 2^{(1 - \eta) h}$
into $S_c(B) \ll_d B^{-\eta}$, hence $D(B) \ll_d B^{-\eta}$.

---

## Proof of (b): elementary power law from an effective zero-external-paper shell count

Set $c := 2^{-50}$, $K := 37/8$, $t := \lfloor h/K \rfloor$, $q := h + t$,
$s := t - 2$, and $\epsilon := 10^{-5}$. Discard heads with
$a_{2 t} > 2 p t + 0.18 t$ (Chernoff under Bernoulli-$p$, saving
$\ge 0.18^2 t / (4 p (1 - p) \ln 2) - O(c h) > 0.030 t$) or
$a_h > p h + 0.041 t$ (direct Bernoulli-$p$ weighting, saving
$0.041 t \log_2(p/(1 - p)) - O(1) > 0.030 t$).

### Step 1: self-contained effective elementary prime estimate

From Chebyshev $\psi(x) \ll x$ (write $e^{-t} \psi(e^t) \le C_{\mathrm{Ch}}$),
$V(t) = \sum_{n \le e^t} \Lambda(n)/n = t + O(1)$, and Selberg's symmetry
identity $\Omega = \Lambda\log + \Lambda * \Lambda = \mu * (\log^2)$
($\sum_{n \le x} \Omega(n) = 2 x\log x + O(x)$), the error
$\rho(t) := e^{-t}\psi(e^t) - 1$ satisfies $|\int_0^t \rho(u)\, du| \le H_{\mathrm{int}}$
(for an effective constant $H_{\mathrm{int}} > 0$),
$t\rho(t) + \int_0^t \rho(t - u)\, dV(u) = O(1)$, and iterated
$t^2 |\rho(t)| \le \int_0^t |\rho(t - u)|\, dW(u) + O(t)$ with
$W([u, u + d]) = 2 u d + d^2 + O(1 + d)$. Because $\rho$ jumps only upward and
satisfies $\rho(t + u) \ge \rho(t) - C_{\mathrm{Ch}} u$, every interval
$[a, a + 3 L_0]$ ($L_0 > 16 H_{\mathrm{int}}/\varepsilon + 1$) contains a
subinterval of length $d = \min(1/2, \varepsilon/(16 C_{\mathrm{Ch}}))$ where
$|\rho| \le \varepsilon/2$, contracting any eventual upper bound
$M \ge \varepsilon$ by $\ge d\varepsilon/(384 L_0)$ per iteration. Removing
higher prime powers ($O(\sqrt{x} \log^2 x)$) and converting by $1/\ln 2$ gives,
effectively for large $x$,

$$
1.44268\, x < \sum_{r \le x,\; r \text{ prime}} \log_2 r < 1.44271\, x. \tag{1}
$$

### Step 2: elementary Padé good cut at $K = 37/8$ with odd-prime divisor

Call cut $i \in [t, h - t]$ *bad* if
$3^{a_{i + t}} u_i \equiv w_i \pmod{2^{q - i}}$ with
$0 < |w_i| \le 2^{(1 - \epsilon) t}$ and $|u_i| \le 2^{h - i + 1}$. If every
cut were bad, consecutive cross-products would vanish for large $t$, producing
a constant reduced fraction $N / D = w_i / (3^{a_{i+t}} u_i)$ with
$D = 3^V L = N + 2^k M$, $3 \nmid L$, $1 \le L \le 2^{t + 1}$,
$V = 2\ell + j$ ($0 \le j \le 1$), and $3^j L\cdot 9^\ell \equiv N \pmod{2^k}$.
Writing $Y = t^{-1}\log_2 |N|$, $B = t^{-1}\log_2 L$, $\kappa = k/t$, the early
and terminal caps yield (up to $O(1/t)$):
$0 \le Y, B \le 1$, $K - 1 + Y \le \kappa \le K$, and
$[p(K - 1 + Y) - O(K c)]/2 \le \ell/t \le \frac{p}{2}\min(\kappa + 1.32 - B,\, K + 1.07 - B)$.

For integers $0 < u < \ell$ and $n > 0$, the exact Padé pair

$$
P(x) = \sum_{i=0}^u (-1)^i \binom{\ell + n}{i}\binom{u + n - i}{n} x^i, \qquad
Q(x) = \sum_{i=0}^n (-1)^i \binom{u - \ell}{i}\binom{u + n - i}{u} x^i
$$

obeys $(1 - x)^\ell Q(x) - P(x) = c_{u, n} x^{u + n + 1} + O(x^{u + n + 2})$
($c_{u, n} \ne 0$, nonzero determinant at $x = -8$ for consecutive orders
$n, n + 1$), Cauchy bounds
$|P(-8)| \le 20^u (29/20)^{\ell + n} (20/21)^{\ell - u}$ and
$|Q(-8)| \le 16^n \max((17/16)^{\ell + n}, (15/16)^{\ell + n} (16/7)^{\ell - u})$,
and by $(1 + x)^r \equiv 1 + x^r \pmod{r}$ in $\mathbb{F}_r[\![x]\!]$ every odd
prime $r$ with $\lfloor u/r \rfloor = i$, $\lfloor n/r \rfloor = j'$,
$\lfloor (u + n)/r \rfloor = s' = i + j' + 1$,
$\lfloor (\ell + n)/r \rfloor = b' > s'$, and $\ell - u \le (b' - s') r$
divides every coefficient of both $P$ and $Q$.

**Exact 4-D cell certificate:** Parametrize the domain on mesh $G = 1024$
($D_* = 1000 G^2$, $P_* = 10^5$, $K_* = 4625$) by $(y, r, b, f)$ with
$y, r \ge 0$, $y + r \le G$, $b, f \in [0, G]$ (three initial triangles
splitting along the upper-face kink $y + r = 768$). At each vertex set
$k = (K_* - 1000) G^2 + (y + r)(D_*/G)$,
$\mathrm{lo} = 315 ((K_* - 1000) G // 1000 + y)$,
$\mathrm{hi} = 316 \min((K_* + 320) G // 1000 + y + r - b,\, (K_* + 1070) G // 1000 - b) + 316$,
$\ell = (G - f)\mathrm{lo} + f\mathrm{hi}$, $T = (k - D_*/10000)//3$,
$u = (376385 T + 70777 \ell + 111659 (Y - B))//10^6$, $n = T - u$, compute
$C$ from the six upward-rounded $\lfloor P_* \log_2 x \rfloor + 1$
coefficients `(432193, 53606, -7038, 8747, -9310, 119265)` for
`x = (20, 29/20, 20/21, 17/16, 15/16, 16/7)`, and evaluate the prime-band
savings $g = 144268 Z - 144271 A$ over $0 \le i \le 10$,
$i \le j' \le i + 3$, $s' = i + j' + 1$, $s' + 1 \le b' \le 2 s' + 1$.
Convexity of $C$ and $A$ and concavity of $Z$ over each 12-vertex cell justify
linear interpolation from vertices. Exact integer subdivision (`1,874` distinct
vertices, `873` accepted cells across depths `0..8` with counts
`(0, 42, 92, 55, 134, 148, 181, 173, 48)`, minimum accepted margin
$\lfloor \text{margin}/D_* \rfloor = 5 > 1$, verified live in `evidence/main.py`)
certifies that after dividing by the odd-prime product,
$|3^j L P(-8) - N Q(-8)| < 2^{3(u + n)}$ for both orders $n, n + 1$, while
$2^{3(u + n + 1)}$ divides both by Padé order, forcing both to vanish and
contradicting the nonzero determinant. Hence a good cut $i$ always exists.

### Step 3: binary/ternary cubic pair-correlation energy $H_3(f)$

Define $H_3(f) := \sum_v (\sum_x f(x) f(x + v))^3 = \sum_{v, w} P_f(v, w)^2$
where $P_f(v, w) := \sum_x f(x) f(x + v) f(x + w)$. Three-factor Hölder and
Cauchy–Schwarz on $\langle P_{g_r}, P_{h_r} \rangle$ yield submultiplicativity
across concatenations. At $z_0 := 1697/1000$, exact depth-12 binary integer
convolution ($n = 4096$, $f_x = 1697^{a_{12}(x)} 1000^{12 - a_{12}(x)}$;
$H_3(f) \bmod 2^{64} = \texttt{7901d800145eaa01}$, verified live in
`evidence/main.py`) gives $H_3(f)^{1/6} \ll 2^{-1.994 b / 6}$. On the
reversed-gap Markov recurrence $X_a = 2^{-g}(1 + 3 X_{a - 1}) \bmod 3^a$ with
geometric gap law $\Pr(g = j) = (1 - y) y^{j - 1}$, $y := 37/100$, the exact
zero-float depth-8 Base-3 $\ell^3$-norm operator certificate (archived in
`evidence/util/base3_cubic_cert.c`, returning $\Lambda := 48372880 / 10^8$)
proves $\|\Gamma_{a, 0}\|_3 \ll \Lambda^a$ and hence
$H_3(f)^{1/6} \ll [y(1 + z_0)]^{-b} [(z_0 y / (1 - y))\sqrt{\Lambda}]^a$.

Define the three exact scalar constants

$$
v := \log_2\!\left(\frac{z_0 y}{1 - y}\right) + \frac{1}{2}\log_2 \Lambda,
\qquad C_0 := -\log_2\!\bigl(y(1 + z_0)\bigr) + p v,
\qquad E_0 := \log_2(1 + z_0) - p\log_2 z_0.
$$

Then $v + \alpha/3 < 0$ (so the two positive excesses $\delta_1, \delta_2$ pay
for both bipartite difference-pair degrees $D_1, D_2$) and $C_0 > -1.994/6$.
Splitting the middle block at its maximizing excess suffix combines binary
prefix and ternary suffix inside one integer $H_3$ bound; Hölder $(3, 3/2)$
and directed 32-term rational `atanh` logs with $p_L = 63092975/10^8 < p$
(yielding $10^{12}$-scaled upper-bound floors
$(-528704823041,\, -330528299253,\, 949964598940)$ for $v, C_0, E_0$, verified
live in `evidence/main.py`) prove the density saving

$$
1 - E_0 + \frac{-2 C_0 - 2 E_0 / 3 - 10^{-5}}{37/8}
\ge \frac{56032561249}{10^{12}} > 0.056032.
$$

Transferring via Clause (a) gives $D(B) \ll_d B^{-0.056032}$.

---

## Proof of (c): all-shell permanent-root escape

Put $p_m := \log_m 2$. By monotonicity in $C$, it suffices to treat $C$ close
to each claimed threshold from below (in particular $C > m$), so
$\delta := \log_m(C / m) \in (0, \min(p_m, 1 - p_m))$. Confined starts over
$b_1 := \lceil \log_2(C z) \rceil + 1$ steps have isolated two-count layers,
bounding confined states and any confined cycle period by $l = O(\sqrt{z})$
with reduced odd density $b_0 = A / Q$ ($|b_0 - p_m| \ll 1/z$, $Q \to \infty$).
Select one vertex per rank $r_0 + n$ ($0 \le n \le N = \lfloor \varepsilon Q \rfloor$).
Any equal $k_*$-fold sum of selected vertices obeys the terminating carry rule
$2^s \mid v + U_j$, $v_{\mathrm{next}} = m^e(v + U_j)/2^s$ ($|U_j| \le k_*$)
across ambiguity layers in an arc of width $W = \delta + \varepsilon + o(1)$.

- *Part (c1) ($m = 3$, $k_* = 4$, $C < 9/2$):* Here $W < 1 - b_0 < 2 D$
  ($D = 2 b_0 - 1$), so gap $1$ cannot occur and gap $2$ cannot repeat.
  From $v = 0$, only gap $2$ launches a nonzero carry
  ($U = \pm 4 \implies v_{\mathrm{next}} = \pm 3$), which the next gap
  ($s \ge 3$) must cancel ($3 + 4 < 8$). Every nonzero transfer is a pair
  $(4 a, -3 a)$, yielding Laurent divisor $4 X^{2 A - Q} - 3$ (irreducible
  by Eisenstein at $3$); evaluating at $t = (3/4)^{1/(2 A - Q)} \in (0, 1)$
  forces $4$-fold multiset uniqueness for $N < 2 A - Q$.
- *Part (c2) ($m = 5$, $k_* = 14$, $C < 5^{31}/2^{69}$):* Put
  $D := 1 - 2 b_0$ and $L := 7 b_0 - 3$. Since $2^{137} > 5^{59}$ and
  $2^{65} < 5^{28}$, $9 L < D < 19 L / 2$ for large $z$, and the threshold on
  $C$ is $\delta < 3 D - 9 L = 2 D + (D - 9 L)$. By monotonicity, enlarge the
  ambiguity arc width to $W = 2 D + S$ with $0 < S < D - 9 L < L/2$. On
  $[0, W]$, the exact first-return partition is
  $[0, D + S] \to (2, 1, +D)$, $[D + L, W] \to (5, 2, -(D + L))$,
  $(D + S, D + L) \to (7, 3, -L)$. Every gap-2 launch either cancels
  immediately at gap $5$ or $7$ or launches two consecutive gap-2 steps from
  $x \in [0, S]$ into gap $5$ with $|v| = 25$, cycling `(gap-2, gap-5)` until
  landing at $(x + D) \bmod L \in (S, L)$, where gap $2$ followed by gap $7$
  kills $|v' + U'| \le 45 + 14 = 59 < 128$. Telescoping at
  $t^{Q - 2 A} = 4/5$ (Eisenstein at $5$) forces $14$-fold multiset uniqueness.

Drawing $k_*$ vertices independently gives
$H(Z) \ge k_* \log_2(N + 1) - \log_2(k_*!)$. For the sum $Z \le k_* C z$,
set the sum modulus $b := \lceil \log_2((m - 1) k_* C z) \rceil + 1$ so that
$(m - 1) Z \bmod 2^b$ determines $Z$ uniquely. Telescoping
$(m - 1)\mathbf{1}_{w_i = 1} m^{-a_{i+1}} = m^{-a_i} - m^{-a_{i+1}}$ determines
$(m - 1) Z \bmod 2^b$ from at most $(W + o(1)) b$ ambiguous layers, each
distributed as $\mathrm{Bin}(k_*, t_j)$ with $H(\mathrm{Bin}(4, t)) \le 33/16$
and $H(\mathrm{Bin}(14, t)) < 3$ (via $U[-1/2, 1/2]$ smoothing and the
Gaussian bound $\frac{1}{2}\log_2(2\pi e \cdot 43/12) < 3$). Subadditivity
forces $k_* \log_2 Q \le (W + o(1))\log_2 z \cdot \{33/16,\, 3\}$,
contradicting
[[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014, Thm 1)]]
($5.1163051 < 41/8$, $(41/8)(3/8)(33/16) = 4059/1024 < 4$) for $m = 3$,
and Luchin–Salikhov–Zolotukhina (2019, Thm 1) ($15.5640221 < 16$,
$16(2/7) 3 < 14$) for $m = 5$. $\blacksquare$
