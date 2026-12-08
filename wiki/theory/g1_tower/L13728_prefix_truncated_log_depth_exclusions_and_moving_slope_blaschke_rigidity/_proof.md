---
name: theory/g1_tower/L13728_prefix_truncated_log_depth_exclusions_and_moving_slope_blaschke_rigidity/_proof
desc: |
  Complete zero-import proof of L13728: prefix-truncated Hoeffding two-sided
  divisibility, arbitrary-cut two-piece exclusion, Fourier-inversion
  random-halves no-go, Blaschke-Hankel stationary rigidity and Piece-2
  positive mate +8/27, interpolated chart minima for moving-slope
  exclusions, and exact sharp 1/120 ten-cut threshold.
tags: []
sources: []
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T15:59:32Z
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
$\ell_d := \alpha d - a \in (2, 3)$, $L(t) := \sum_{i < t}(\ell_d - b_i)$,
$\Lambda_d := L(M)$, $H_0 := \log_2(X_0^{(d)} + 2)$, and
$R_d := \lceil 3 M / (\alpha d) \rceil$.

---

## Proof of (a): prefix-truncated exclusions, 2-piece tubes, and random-halves no-go

### Part (a1): sub-interval truncated pricing

Fix $\varepsilon \in (0, 1)$, $r := \lfloor (1 - \varepsilon) W / d \rfloor \le R_d$,
and $s := \lceil \sqrt{d} \rceil$. Greedily pick
$u + r \le t_1 < \dots < t_n \le v - r$ with
$L(t_{\nu+1}) - L(t_\nu) \ge s$; trimming $r$ blocks at each endpoint costs
at most $6 r = O(M / d) = o(M)$, giving $n s \ge W - o(M)$. On $T_{\mathrm{sp}}$,
every past/future lag $j \le r$ has span $\delta_j^\pm \le 2\Delta = o(d)$,
so $\Sigma_\delta \le 4 r\Delta$. By
[[theory/g1_tower/L13619_discrepancy_two_sided_divisibility_engine/_index|L13619]]'s
Hoeffding box-count condition, the $2 r$ shifted carry forms take strictly
fewer than $2^{n s - 1}$ values for large $d$, yielding
$w \in \mathbb{Z}^n \setminus \{0\}$ with $|w_\nu| \le 2^s - 1$ annihilating
all $2 r$ forms. For $Z := \sum_{\nu=1}^n w_\nu X_{t_\nu}$, strict
$2^s$-spacing gives $Z \ne 0$ and the **truncated** upper bound

$$
0 < |Z| < 2^s X_{t_n} \le 2^s X_v < 2^{s + L(v)}(X_0^{(d)} + 2),
$$

while carry cancellation gives $2^{a r} 3^{d r} \mid Z$. Hence
$H_0 + L(v) > (a + \alpha d) r - s = 2\alpha(1 - \varepsilon) W - o(M)$.
Substituting $L(v) = L(u) + W$ and letting $\varepsilon \downarrow 0$ yields
$H_0 \ge \mu W - L(u) - o(M)$.

### Part (a2): breaching the 50% wild-corruption barrier

For a prefix $o(d)$-tube $[0, f M)$ ($u = 0, L(u) = 0$) of slope $p_1$:

1. *All-phase cheap entry ($p_1 = 1/4$):* Since
   $\Lambda_d \le \ell_d M - f p_1 M + o(M)$ and
   $W = f(\ell_d - p_1) M - o(M)$, (a1) gives
   $(H_0 - \Lambda_d)/M \ge (\mu f - 1)\ell_d - (\mu - 1) f p_1 - o(1)$.
   Because $\ell_d > 2$, this is strictly positive at every phase whenever
   $f > \frac{2}{2\mu - (\mu - 1)/4} = 0.494148204003...$ (and all-depths
   telescoping $u_{d+1} = H_0^{(d+1)}/M_{d+1} < \frac{1}{2}(u_d + \Lambda_d/M_d) \le u_d - c/2 \to -\infty$
   rules out every positive integer realizer without even needing $C_{\mathrm{chain}}$).
2. *High phase ($\{\alpha d_m\} \to 1^-$) at $p_1 = 1/4$:* Here
   $H_0 / M \ge 2.75\mu f - o(1)$ against `L13621`'s
   $H_0 / M \le C_{\mathrm{chain}} + o(1)$, yielding exclusion for
   $f > \frac{C_{\mathrm{chain}}}{2.75\mu} = 0.420204967168...$.
3. *Arbitrary stabilizing prefix density $p_1 \in [0, 1]$:* Earlier plateaus
   subtract $\ge f p_1 - o(1)$ from the chain-entry bound, giving
   $H_0/M \le C_{\mathrm{chain}} - f p_1 + o(1)$ against
   $(3 - p_1)\mu f - o(1)$, which contradicts whenever
   $f > \frac{C_{\mathrm{chain}}}{3\mu - (\mu - 1) p_1} \le \frac{C_{\mathrm{chain}}}{2\mu + 1} = 0.469579945993...$.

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

### Part (b1): Blaschke compactness, Hankel rationality, and positive Piece-2 mate

At $\{3\alpha\}^+$ ($\mu_0 = 27/4$), the residual ceilings satisfy
$U_1 < 0.327$, $U_2 < 0.788$, $U_3 < 1.328$ (all $< \log_2 3$). On piece
$\rho = p/q$, set $x_i := \lambda_i / 2^\sigma$, $\beta_i := x_i^q$,
$b_i := \lambda_i^q / 2^p = \tau\beta_i$, $V(z) := \prod(1 - \beta_i z)$,
$U(z) := \prod(1 - z/\beta_i)$, and form the finite Blaschke product
$B(z) := \prod_{|\beta_i| > 1} \frac{\beta_i}{|\beta_i|}\frac{1/\beta_i - z}{1 - z/\bar\beta_i}$.
Then $A_1(z) := B(z) U(z)/V(z)$ is bounded on $|z| \le 1$ with
$A_1(0) = B(0) \ge c > 0$, yielding $H^\infty(\mathbb{D})$ limits
$A_\infty, B_\infty$ with $g := A_\infty/B_\infty$. Discriminant-based
radial power-sum bounds control $|\log(V(z/\tau)/V(\tau z))| = o(1)$ for
$\Delta = o(d)$, so $Q_d(z) := \prod(1 - z/b_i)/\prod(1 - b_i z) \to g$.

Toeplitz multiplication by $T_n(B_\infty)$ + Parseval/Hadamard gives
$|\det H_n|^{1/n} \to 0$ while $T_n(V_d)$ keeps $K^n \det H_n \in \mathbb{Z}$,
forcing $\det H_n = 0$ for all large $n$ and hence $g \in \mathbb{Q}(z)$.
Because $v_2(z_0) = p + 2 q \in \{11, 5, 9\}$ strictly exceeds
$q U_i \in \{1.308, 1.576, 5.312\}$, $g$ has no $2$-adic pole at
$z_0 = 2^p / (27/4)^q$; since $B_\infty(z_0) = 0$, Hurwitz's theorem forces
a root approaching $2^{2\rho_i}/\mu_0$, which is unique and real because
$\ell - \rho_i > U_i$. Subtracting its inward charge from the two-place
product balance on $f_\times$ forces power-of-two endpoints and $2/\lambda$
integrality on all three pieces. On Piece 2, applying the identical Hankel
argument to $t := z/\sqrt{2}$ yields $g(t) \in \mathbb{Q}(t) \cap \mathbb{Z}[\![t]\!]$;
since $1 - \lambda_* t \to 0$ at $t = 4/27$ ($v_2(4/27) = 2 > 0$), the
numerator must vanish at $t = 4/27$, forcing $\lambda_- \to +8/27$ uniquely.

### Parts (b2)–(b3): reciprocity dichotomy, Mahler `< 5/2`, Piece-3 pole, and global phase

Setting $b_i := \lambda_i^2 / 2^{2\rho}$, the symmetric product
$K := \prod_{i, j}(1 - b_i b_j) \in \mathbb{Z}[1/2]$ obeys
$v_2(K) \ge -2 m D_2$, while radial Schur regularization
($u_i := b_i / \max(1, |b_i|)^2$, $\prod_{S'} |1 - u_i\overline{u_j}| \le 1$)
bounds $|K| \le 2^{2 m H_\infty + O(m)} |1 - b_* b_-|^2$, giving either
$\lambda_*^2 \lambda_-^2 = 2^{4\rho}$ or
$|1 - \lambda_*^2 \lambda_-^2 / 2^{4\rho}| \ge 2^{-O(m(1 + \Delta))}$.
Exact reciprocity on Piece 1 pairs every root with $\pm\sqrt{8}/\lambda$
(no fixed points for $m > 4$, conjugating $\sqrt{2} \mapsto -\sqrt{2}$
splits signs evenly), forcing $4 \mid m$, $F_1(0) = (-8)^{m/4}$, and
$v_2(\lambda_i) = 3/4$ (else a reflected valuation pair charges $\ge 1/2 > U_1$);
on Piece 3 it rules out $v_2 = -1$ (which reflects to $3/2 > 1$), forcing
monicity of $f_3$. Two-place product balance on Piece 1 gives
$M(P), M(Q) \le 2^{4 U_1} = 2.469267191369... < 5/2$ (a root at $-1/2$ would
come from a nonreal conjugate pair and force $(2 z + 1)^2$ of Mahler measure
$4 > 5/2$). On Piece 3 with $|\operatorname{lc} f_3| = 2$, the unique root
$\lambda_0 \in \mathbb{Q}_2$ of valuation $-1$ obeys
$(2\lambda_0)^4 \equiv 1 \pmod{16}$, so $1/b_0 \equiv 32 \pmod{512}$ forces
$32 \mid Q(0)$, while $|Q(0)| \le 2^{4 U_3} = 39.677529... < 64$ pins
$|Q(0)| = 32$. Finally, partitioning $t \in [0, 1]$ into 1,024 subintervals
certifies $U_i < \min(c_i, 2 + t - \rho_i - 1/6)$ globally, and norming the
nonzero algebraic integer $\operatorname{lc}(F_i)\operatorname{lc}(F_j)(\lambda_i - \lambda_j)$
(where $|\lambda_i - \lambda_j| \le 2^{-c M}$) forces
$[\mathbb{Q}(\lambda_i, \lambda_j) : \mathbb{Q}] = \Omega(M)$.

---

## Proof of (c): moving-slope exclusions and sharp `1/120` ten-cut threshold

Linearly interpolating central $R$-chart minima along one residue track mod
$q$ halves the central grouped-carry cost to $q\delta$ ($\delta := \Delta - 1$)
with outer strip cost $\min(1, q(1 + 2 j)\delta)$, and testing every prefix
with earlier ordinary mass $g$ at slope $p/q$ yields the monotone relaxation
$S \le \min(B, a_0 q(T - g)/(3(a_0 q - 1))) / (2(1 - q\delta))$. Exact
rational `Fraction` enumerations certify all four moving-slope exclusions
(`53/52`: `45413547869857/45440096060000 < 19999/20000`; `25/23`:
`379748297852774/380224744527375 < 1`; `74/73`: `6297461/6300000 < 1` over
`23,418` pruned leaves; `321/320`: two-plateau 7-slot capacity `< 1`).

At $\Delta \le 1 + 1/2500$, splitting $\ell \in [2, 3]$ into 8 subintervals
bounds every non-ordinary piece length by `184167/1919375 < 1/10`, forcing
every piece of length $\ge 1/10 - o(1)$ into the ordinary pooled prefix
system $a_0 q \sum_{j \le i,\, r_j = r} n_j(\ell - r) \le H + \sum_{j \le i} n_j(\ell - r_j)$.
For 9 pieces, 12-phase coordinatewise-maxima propagation leaves 6 surviving
orders at $\{5\alpha\}^+$ refuted by an explicit nonnegative LP dual
(`973400796426737/15000000000000000 < 13/200`), while $\eta = 1/10$ with
oscillation $\le 1/100$ empties the multiset DP across jumps
$5, 3, 10, 17, 5, 3, 17$. For 10 equal pieces, exchange optimality shows
choosing the smallest eligible slope at each step is exact; under oscillation
$< 1/120$ ($\liminf z > 59/120$), greedy runs at $\{-4\alpha\}^+, \{-2\alpha\}^+, \{\alpha\}^+, \{2\alpha\}^+$
force entrance $\le 120989933/67200000$ at $\{3\alpha\}^+$, where greedy
halts after 5 pieces. Conversely, at oscillation $= 1/120$, the explicit
schedule using multiset $(1/5, 1/4, 1/3, 2/5, 1/2, 1/2, 3/5, 2/3, 3/4, 4/5)$
on $t \ge 1/2$ and replacing $3/4$ by $2/3$ on $t < 1/2$ satisfies all $500$
pooled prefix inequalities across the $50$ exact phase intervals with minimum
normalized slack $4803835365011 / 78643200000000000 > 0$. Finally, on any
ordinary closed-one-bit piece of slope $p/q$ ($q \ge 2$), $(S^q - 2^p) c$
vanishes on a residue class mod $q$, so the irreducible polynomial
$z^q - 2^p$ divides $f_\times$, giving $D^q - 2^p A^q \mid I$ and
$\log_2 J_o \ge \log_2(D^q / (2 D)) = (q - 1)\alpha d - 1$. $\blacksquare$
