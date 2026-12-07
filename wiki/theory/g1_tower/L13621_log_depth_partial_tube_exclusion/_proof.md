---
name: theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_proof
desc: |
  Proof of L13621: exact Kronecker/Weyl chain-entry limit C_chain along
  depths with {alpha d_m} -> 1^-, self-contained Hoeffding-sharpened
  two-sided divisibility cutting row-sum overhead from 2 r log_2 M_d to
  r log_2 M_d, monotonicity in subset bit density B_T, and certified
  arbitrary-slope and balanced-density thresholds.
tags: []
sources: []
created: 2026-12-07T10:43:42Z
updated: 2026-12-07T11:08:10Z
---

# theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_proof

[[theory/g1_tower/L13621_log_depth_partial_tube_exclusion/_index|..]]

***

## 1. Exact Kronecker/Weyl chain-entry limit $C_{\mathrm{chain}}$

Suppose for contradiction that a positive integer $n$ has parity word
$w = 1^{d_0} 0^{g_0} 1^{d_1} 0^{g_1} \dots$ in the logarithmic-depth
family, where depth $s \ge 6$ is held for $M_s = 2^{s - 6}$ blocks of
length $a_s + b_i$ ($a_s = \lfloor \alpha s \rfloor - 2$,
$\alpha = \log_2 3$). On a single block of depth $s$ with bit
$b_i \in \{0, 1\}$, the hop recurrence is
$2^{a_s + b_i} X_{i+1} = 3^s X_i + 3^s - 2^s$, equivalently
$X_{i+1} + 2 = 2^{\lambda_i}(X_i + 2) - 2^{\lambda_i}(2 - v_s) + 2 < 2^{\lambda_i}(X_i + 2) \le 2^{2 + \{\alpha s\}}(X_i + 2)$
(since $v_s = 1 - (2/3)^s < 1$ and $\lambda_i = 2 + \{\alpha s\} - b_i > 1$,
so $2^{\lambda_i}(2 - v_s) > 2$). Letting $X_0^{(d)}$ be the head
entering the plateau of depth $d$, induction across all earlier blocks
of depths $s = 6, \dots, d - 1$ gives

$$\log_2\!\big(X_0^{(d)} + 2\big) \le \log_2(n + 2) + \sum_{s=6}^{d-1} \big(2 + \{\alpha s\}\big) 2^{s - 6} = \log_2(n + 2) + M_d \sum_{j=1}^{d-6} \big(2 + \{\alpha d - j\alpha\}\big) 2^{-j}.$$

Define

$$C_{\mathrm{chain}} := \sum_{j=1}^\infty \big(2 + \{1 - j\alpha\}\big) 2^{-j} = 2.507486475969\dots$$

(certified with $J = 150$ and rigorous tail bound $\le 3 \cdot 2^{-150}$
in [the evidence script](evidence/main.py)). Because $\alpha = \log_2 3$
is irrational, $1 - j\alpha \notin \mathbb{Z}$ for every integer
$j \ge 1$. Therefore, for every fixed cutoff $J \ge 1$, the finite sum
$\sum_{j=1}^J (2 + \{\theta - j\alpha\}) 2^{-j}$ is continuous as
$\theta \to 1^-$, while the tail $j > J$ is bounded uniformly by
$\sum_{j > J} 3 \cdot 2^{-j} = 3 \cdot 2^{-J}$. Letting $m \to \infty$
along the sequence $d_m \to \infty$ with $\{\alpha d_m\} \to 1^-$ and
then $J \to \infty$ yields

$$\limsup_{m \to \infty} \frac{\log_2(X_0^{(d_m)} + 2)}{M_{d_m}} \le C_{\mathrm{chain}}. \tag{1}$$

---

## 2. Self-contained Hoeffding-sharpened two-sided divisibility on a plateau

Fix a depth $d = d_m$, put $k := M_d = 2^{d - 6}$,
$a := \lfloor \alpha d \rfloor - 2$, $p := 2^a$, $R := 3^d$,
$u := R - 2^d$, $v := u/R$, $\lambda_i := 2 + \{\alpha d\} - b_i \in (1, 3)$,
and $\Lambda_d := \sum_{i=0}^{k-1} \lambda_i$. Telescoping
$X_{i+1} = 2^{\lambda_i}(X_i + v)$ over the plateau gives
$X_k < 2^{\Lambda_d}(X_0^{(d)} + 2)$.

Let $1 \le r \le k/2$ and $s \ge 1$ be integers, and suppose a nonempty
subset $T \subset \{r, \dots, k - r\}$ satisfies
$\pi_j \le P_{t, j} \le \pi_j + \delta_j^-$ ($1 \le j \le r$) and
$\phi_j \le F_{t, j} \le \phi_j + \delta_j^+$ ($0 \le j < r$) for all
$t \in T$, with $\Sigma_\delta := \sum_{j=1}^r \delta_j^- + \sum_{j=0}^{r-1} \delta_j^+$.
Construct $T_{\mathrm{sp}} = \{t_1 < \dots < t_n\} \subset T$ greedily
by $t_1 := \min T$ and
$t_{\nu+1} := \min\{t \in T : \sum_{i=t_\nu}^{t-1} \lambda_i \ge s\}$;
each gap holds strictly less than $s + 3$ of $\sum_{t \in T} \lambda_t$,
so $n(s + 3) > \sum_{t \in T} \lambda_t$ and $n \le k$.

Consider the $2r$ integer linear forms on
$w' = (w'_1, \dots, w'_n) \in \{0, \dots, 2^s - 1\}^n$:

$$L_j^-(w') := \sum_{\nu=1}^n w'_\nu 2^{\pi_j + \delta_j^- - P_{t_\nu, j}} \;\; (1 \le j \le r), \qquad L_j^+(w') := \sum_{\nu=1}^n w'_\nu 2^{F_{t_\nu, j} - \phi_j} \;\; (0 \le j < r).$$

Each coefficient $c_{\ell, \nu}$ of the $\ell$-th form
($1 \le \ell \le 2r$) is an integer in $[1, 2^{\delta_\ell}]$, where
$\sum_{\ell=1}^{2r} \delta_\ell = \Sigma_\delta$. Drawing $w'$ uniformly
at random from $\{0, \dots, 2^s - 1\}^n$, each summand
$Y_\nu = c_{\ell, \nu} w'_\nu$ lies in $[0, 2^{s + \delta_\ell})$ and is
independent across $\nu$. By Hoeffding's inequality with
$\tau_\ell := \sqrt{\frac{1}{2} n \ln(8r)}\, 2^{s + \delta_\ell}$,

$$\mathbb{P}\!\left(\big|L_\ell(w') - \mathbb{E}[L_\ell]\big| > \tau_\ell\right) \le 2 \exp\!\left(-\frac{2\tau_\ell^2}{n \cdot 2^{2(s + \delta_\ell)}}\right) = \frac{1}{4r}.$$

Summing over $\ell = 1, \dots, 2r$ shows that at least $2^{n s - 1}$
vectors $w'$ lie simultaneously inside
$\prod_{\ell=1}^{2r} [\mathbb{E}[L_\ell] - \tau_\ell,\, \mathbb{E}[L_\ell] + \tau_\ell]$.
Each coordinate interval contains at most $2\tau_\ell + 1$ integers;
since $(2 - \sqrt{2})\sqrt{n \ln(8r)}\, 2^{s + \delta_\ell} \ge (2 - \sqrt{2})\sqrt{\ln 8}\cdot 2 > 1.689 > 1$,
we have $2\tau_\ell + 1 < 2\sqrt{n \ln(8r)}\, 2^{s + \delta_\ell}$.
Hence the box holds strictly fewer than
$(4 n \ln(8r))^r 2^{2 r s + \Sigma_\delta}$ integer $2r$-tuples.

Therefore, whenever

$$n s > \Sigma_\delta + 2 r s + r \log_2 n + r \log_2(4 \ln(8r)) + 1, \tag{2}$$

two distinct vectors $w', w'' \in \{0, \dots, 2^s - 1\}^n$ share all
$2r$ form values. Setting $w := w' - w'' \in \mathbb{Z}^n \setminus \{0\}$
($|w_\nu| \le 2^s - 1$) and $Z := \sum_{\nu=1}^n w_\nu X_{t_\nu}$,
strict $2^s$-spacing gives $0 < |Z| < 2^s X_k < 2^{s + \Lambda_d}(X_0^{(d)} + 2)$,
while summing the $r$-step past and future expansions of $X_{t_\nu}$
cancels all toll terms and forces $2^{a r} 3^{d r} \mid Z$. Hence

$$\log_2\!\big(X_0^{(d)} + 2\big) + \Lambda_d > (a + \alpha d) r - s. \tag{3}$$

---

## 3. Parameter selection and contradiction for clauses (a) and (b)

Choose $\eta_0 \in (0, 1/4)$ sufficiently small depending only on the
strict margin in clause (a) or (b), and at each depth $d = d_m$ set

$$r_d := \left\lceil \frac{\Lambda_d + (C_{\mathrm{chain}} + \eta_0) M_d}{a + \alpha d} \right\rceil, \qquad s_d := \lceil \sqrt{d} \rceil.$$

Since $\Lambda_d < 3 M_d$, $C_{\mathrm{chain}} + \eta_0 < 2.76$, and
$a + \alpha d = 2\alpha d - O(1)$, we have
$1 \le r_d \le \lceil 3 M_d / (\alpha d) \rceil = R_d \le M_d / 2$ for
all sufficiently large $m$. Thus $T_d \subset \{r_d, \dots, M_d - r_d\}$
and the tube inequalities hold for every $j \le r_d$.

On $T_d$, each row $j$ lies in $[\rho_d j - \Delta_d, \rho_d j + \Delta_d]$
and thus has integer span $\delta_j^\pm \le 2 \Delta_d$, so
$\Sigma_\delta \le 4 r_d \Delta_d$. Since $n_d \le M_d = 2^{d - 6}$ and
$r_d \le M_d$, we have $\log_2 n_d \le d - 6$ and
$2 s_d + \log_2(4 \ln(8 r_d)) = O(\sqrt{d})$. Therefore the right-hand
side of (2) satisfies

$$\mathrm{RHS}_{(2)} \le r_d \big(4 \Delta_d + d + O(\sqrt{d})\big).$$

On the other hand, greedy $\Lambda$-spacing on $T_d$ gives
$n_d s_d \ge \frac{s_d}{s_d + 3} \sum_{t \in T_d} \lambda_t = (1 - O(d^{-1/2})) \sum_{t \in T_d} \lambda_t$.
Put $\theta_d := \{\alpha d\} \to 1^-$,
$\delta_d := |T_d| / M_d \ge \delta - o(1)$, and
$B_T := \frac{1}{M_d} \sum_{t \in T_d} b_t \in [0, \delta_d]$. Then

$$\frac{1}{M_d} \sum_{t \in T_d} \lambda_t = \delta_d(2 + \theta_d) - B_T, \qquad \frac{\Lambda_d}{M_d} = (2 + \theta_d) - \frac{1}{M_d} \sum_{i=0}^{M_d - 1} b_i \le (2 + \theta_d) - B_T.$$

Since $0 \le \delta_d(2 + \theta_d) - B_T \le (2 + \theta_d) - B_T + C_{\mathrm{chain}} + \eta_0$,
the function $B_T \mapsto \frac{\delta_d(2 + \theta_d) - B_T}{(2 + \theta_d) - B_T + C_{\mathrm{chain}} + \eta_0}$
is non-increasing in $B_T$.

- **Under clause (a):** Evaluating at the worst case $B_T = \delta_d$
  gives
  $$\liminf_{m \to \infty} \frac{\sum_{t \in T_d} \lambda_t}{\Lambda_d + (C_{\mathrm{chain}} + \eta_0) M_d} \ge \frac{2 \delta}{3 - \delta + C_{\mathrm{chain}} + \eta_0}.$$
- **Under clause (b):** Evaluating at $B_T \le (\frac{1}{2} + o(1)) \delta_d$
  gives
  $$\liminf_{m \to \infty} \frac{\sum_{t \in T_d} \lambda_t}{\Lambda_d + (C_{\mathrm{chain}} + \eta_0) M_d} \ge \frac{5\delta / 2}{3 - \delta/2 + C_{\mathrm{chain}} + \eta_0}.$$

Since $r_d (a + \alpha d) = (\Lambda_d + (C_{\mathrm{chain}} + \eta_0) M_d)(1 + o(1))$
and $a + \alpha d = 2\alpha d - O(1)$, for our sufficiently small
$\eta_0 > 0$ the hypothesis of clause (a) or (b) guarantees

$$\frac{n_d s_d}{\mathrm{RHS}_{(2)}} \ge \frac{2\alpha}{4 \Delta^* + 1} \cdot \frac{\sum_{t \in T_d} \lambda_t}{\Lambda_d + (C_{\mathrm{chain}} + \eta_0) M_d} - o(1) > 1$$

for all sufficiently large $m$. Hence (2) holds, and (3) forces

$$\log_2\!\big(X_0^{(d)} + 2\big) + \Lambda_d > (a + \alpha d) r_d - s_d \ge \Lambda_d + (C_{\mathrm{chain}} + \eta_0) M_d - s_d,$$

so $\log_2(X_0^{(d)} + 2) > (C_{\mathrm{chain}} + \eta_0 / 2) M_d$ for
all large $m$, contradicting (1). Certified 133-bit `flint.arb`
evaluation of $C_{\mathrm{chain}}$ and all four numerical threshold
enclosures in [the evidence script](evidence/main.py) completes the
proof. $\blacksquare$
