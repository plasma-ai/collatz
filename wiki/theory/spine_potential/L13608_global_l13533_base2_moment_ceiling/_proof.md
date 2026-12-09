---
name: theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_proof
desc: |
  Self-contained proof of L13608: inline parity-word bijection,
  two-branch Base-2 moment lower bound and exact three-piece kink
  formula, horizon-independent fixed-point duality, and 256-bit arb
  certification of beta >= 9229/10000.
tags: []
sources: []
created: 2026-12-07T09:42:30Z
updated: 2026-12-09T08:21:53Z
---

# theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_proof

[[theory/spine_potential/L13608_global_l13533_base2_moment_ceiling/_index|..]]

***

Let $\alpha := \log_2 3$, $\theta := 1/\alpha$,
$H_2(p) := -p \log_2 p - (1 - p) \log_2(1 - p)$ (with
$H_2(0) = H_2(1) = 0$), $c(p) := \max(1, \alpha p)$, and
$\omega(p) := \min(1, 2\alpha p)$. Fix any block length $b \ge 1$, any
finite order set $\mathcal{K} \subset (1, \infty)$ (with $1$ and
$\infty$ adjoined), any finite tilt menu $\mathcal{Z} \subset \mathbb{R}_{>0}$,
and any horizon $L > 1$ (budget $g_L := 2(1 - 1/L)$).

## Proof of (a) (Unconditional Two-Branch Base-2 Lower Bound)

Put $\Gamma(d) := \sum_{x \bmod 2^b} z^{a_b(x) + a_b(x + d)} \ge 0$.
We first verify by induction on $b \ge 1$ that the $b$-step parity-word
map $x \mapsto w_b(x)$ is a bijection $\mathbb{Z}/2^b\mathbb{Z} \to \{0, 1\}^b$:
for $b = 1$, $w_1(x) = x \bmod 2$ is bijective; for $b \ge 2$, writing
$x = 2 v + \varepsilon$ ($\varepsilon \in \{0, 1\}$,
$v \bmod 2^{b-1}$), the first bit is $\varepsilon$ and the remaining
$b - 1$ bits are $w_{b-1}(T(x))$, where $T(2 v) = v$ and
$T(2 v + 1) = 3 v + 2$ are both bijections on $\mathbb{Z}/2^{b-1}\mathbb{Z}$.
(This parity-vector residue bijection is [[../library/terras_1976_stopping_time_problem/theorem_1_2|Terras (1976), Theorem 1.2 with Corollary 1.3]], also [[../library/everett_1977_iteration/_index|Everett (1977), Theorem 1]], derived directly here; attribution only, nothing is consumed from either paper.)
Hence $\sum_{x \bmod 2^b} z^{a_b(x)} = (1 + z)^b$ and
$\sum_{x \bmod 2^b} z^{2 a_b(x)} = (1 + z^2)^b$.

By Jensen's inequality (since $k > 1$),

$$A_{k, b}(z) = \sum_{d \bmod 2^b} \Gamma(d)^k \ge 2^{b(1 - k)}\left(\sum_{d \bmod 2^b} \Gamma(d)\right)^k = 2^{b(1 - k)} \left(\sum_{x \bmod 2^b} z^{a_b(x)}\right)^{2k} = 2^{b(1 - k)} (1 + z)^{2 k b}.$$

Retaining only $d = 0$ gives $A_{k, b}(z) \ge \Gamma(0)^k = (1 + z^2)^{k b}$.
Taking $\log_2$ and dividing by $2 k b$ gives

$$F_{k, b}(z) \ge \max\!\left(\log_2(1 + z) - \frac{k - 1}{2 k},\;\; \frac{1}{2}\log_2(1 + z^2)\right). \tag{1}$$

Put $u := 1 - 1/k \in (0, 1)$ and
$S^{(2,\mathrm{lb})}(p; u) := \inf_{z > 0}[\max(\log_2(1 + z) - u/2, \frac{1}{2}\log_2(1 + z^2)) - p \log_2 z]$.
From (1),
$S_k(p) \ge \min((1 - u/2) H_2(p), S^{(2,\mathrm{lb})}(p; u))$.
Because $\inf_{z > 0}(\log_2(1 + z) - p\log_2 z) = H_2(p)$ (attained at
$z_f = p/(1 - p)$ for $p \in (0, 1)$) and
$\inf_{z > 0}(\frac{1}{2}\log_2(1 + z^2) - p\log_2 z) = \frac{1}{2} H_2(p)$
(substituting $w = z^2$), we obtain
$S^{(2,\mathrm{lb})}(p; u) \ge \max(\frac{1}{2} H_2(p), H_2(p) - u/2)$.
Since $0 \le H_2(p) \le 1$ and $u \in (0, 1)$, we also have
$(1 - u/2) H_2(p) \ge \max(\frac{1}{2} H_2(p), H_2(p) - u/2)$.

For the explicit three-piece formula on $p \in [1/2, 1)$: set
$t := \log_2 z \in \mathbb{R}$,
$f_1(t) := \log_2(1 + 2^t) - u/2 - p t$, and
$f_2(t) := \frac{1}{2}\log_2(1 + 2^{2t}) - p t$. Both $f_1$ and $f_2$
are strictly convex on $\mathbb{R}$ with unique global minimizers
$t_f = \log_2 z_f \ge 0$ ($z_f := p/(1 - p)$, value $H_2(p) - u/2$)
and $t_d = \log_2 z_d = t_f / 2 \in [0, t_f]$ ($z_d := \sqrt{z_f}$,
value $\frac{1}{2} H_2(p)$). Now

$$f_1(t) \ge f_2(t) \iff \frac{(1 + z)^2}{1 + z^2} \ge 2^u \iff \frac{2 z}{1 + z^2} \ge 2^u - 1.$$

Since $2^u - 1 \in (0, 1)$, $f_1 \ge f_2$ holds on
$[1/z_k(u), z_k(u)]$, where
$z_k(u) := \frac{1 + \sqrt{1 - (2^u - 1)^2}}{2^u - 1} > 1$ is the
larger root of $(2^u - 1) z^2 - 2 z + (2^u - 1) = 0$, and $f_2 \ge f_1$
holds outside. Define
$u_{\mathrm{flat}}(p) := \log_2\bigl(1 + \frac{2 p(1 - p)}{p^2 + (1 - p)^2}\bigr)$
and $u_{\mathrm{diag}}(p) := \log_2\bigl(1 + 2\sqrt{p(1 - p)}\bigr)$
(so $0 < u_{\mathrm{flat}}(p) \le u_{\mathrm{diag}}(p) \le 1$). Then
$z_f \le z_k(u) \iff u \le u_{\mathrm{flat}}(p)$ and
$z_k(u) \le z_d \iff u \ge u_{\mathrm{diag}}(p)$. Putting
$f(t) := \max(f_1(t), f_2(t))$:

- If $u \le u_{\mathrm{flat}}(p)$ ($z_f \le z_k(u)$):
  $f(t_f) = f_1(t_f) = \min f_1 \le \min f$, so $\min f = H_2(p) - u/2$.
- If $u \ge u_{\mathrm{diag}}(p)$ ($z_k(u) \le z_d$):
  $f(t_d) = f_2(t_d) = \min f_2 \le \min f$, so $\min f = \frac{1}{2} H_2(p)$.
- If $u_{\mathrm{flat}}(p) < u < u_{\mathrm{diag}}(p)$ ($z_d < z_k(u) < z_f$):
  put $t_k := \log_2 z_k(u) \in (t_d, t_f)$. On $(-\infty, t_k]$,
  $f \ge f_1$ and $f_1$ decreases strictly to $f_1(t_k) = f(t_k)$; on
  $[t_k, \infty)$, $f \ge f_2$ and $f_2$ increases strictly from
  $f_2(t_k) = f(t_k)$. Hence
  $\min f = \frac{1}{2}\log_2(1 + z_k(u)^2) - p \log_2 z_k(u)$.

For every fixed $z > 0$, $u \mapsto \max(\log_2(1 + z) - u/2, \frac{1}{2}\log_2(1 + z^2)) - p\log_2 z$
is nonincreasing in $u$, so its infimum $S^{(2,\mathrm{lb})}(p; u)$ and
hence $\widetilde{S}(p; u) := \min((1 - u/2) H_2(p), S^{(2,\mathrm{lb})}(p; u))$
are nonincreasing on $(0, 1)$, equalling $H_2(p) - u/2$ on
$(0, u_{\mathrm{flat}}(p)]$ and $\frac{1}{2} H_2(p)$ on
$[u_{\mathrm{diag}}(p), 1)$.

## Proof of (b) (Horizon-Independent Fixed-Point Duality)

Let $\pi = \{(m_i, p_i)\}$ have $\operatorname{mean}(\pi) \ge \theta$,
and let $\lambda \ge 0$, $L > 1$, and $p_0 \in [0, \theta]$. Then
$R_L(p_0) \ge R_L(\theta) \ge V_{g_L}(\pi)$. For any feasible
allocation $\gamma_{i k} \ge 0$ with $\sum_k \gamma_{i k} = 1$ and
$\sum_{i, k} m_i \gamma_{i k} W_k(p_i) \le g_L = 2(1 - 1/L)$, weak
duality at Lagrange multiplier $\lambda \ge 0$ yields

$$L \sum_{i, k} m_i \gamma_{i k} V_k(p_i) \ge L \left(\sum_{i, k} m_i \gamma_{i k} \bigl(V_k(p_i) + \lambda W_k(p_i)\bigr) - \lambda g_L\right) \ge L\left(\sum_i m_i \psi_\lambda(p_i) - 2 \lambda\left(1 - \frac{1}{L}\right)\right) = 2 \lambda + L\left(\sum_i m_i \psi_\lambda(p_i) - 2 \lambda\right).$$

Taking the infimum over feasible $\gamma$ proves clause (b).

## Proof of (c) (Global Base-2 Ceilings)

**Part (c.1) (closed-form flat ceiling).** For any
$p \in [1/(2\alpha), 1]$ we have $\omega(p) = 1$, $V_k(p) = S_k(p)$,
and $W_k(p) = c(p) u$ where $u = 1 - 1/k \in [0, 1]$. By clause (a),
$S_k(p) \ge \max(\frac{1}{2} H_2(p), H_2(p) - u/2)$ for every
$k \in \{1\} \cup \mathcal{K} \cup \{\infty\}$:

- if $u \le H_2(p)$,
  $S_k(p) + \lambda c(p) u \ge H_2(p) + (\lambda c(p) - 1/2) u \ge H_2(p)\min(1, \frac{1}{2} + \lambda c(p))$;
- if $u \ge H_2(p)$,
  $S_k(p) + \lambda c(p) u \ge \frac{1}{2} H_2(p) + \lambda c(p) H_2(p) = H_2(p)(\frac{1}{2} + \lambda c(p))$.

Thus $\psi_\lambda(p) \ge H_2(p)\min(1, \frac{1}{2} + \lambda c(p))$.
For $p_1 \in [1/(2\alpha), \theta)$ and $p_2 \in (\theta, 1)$ we have
$c(p_1) = 1 < \alpha p_2 = c(p_2)$, $H_2(p_1) \le 1$, $H_2(p_2) < 1$,
$m_2 > 0$, and $p_2 < 1$, so the denominator of $\lambda^*$ satisfies

$$2 - m_1 H_2(p_1) - m_2 \alpha p_2 H_2(p_2) > 2 - (m_1 + m_2 \alpha p_2) > 2 - (m_1 + m_2)\alpha = 2 - \alpha > 0.$$

Whenever $\lambda^* \alpha p_2 \le 1/2$, both
$\lambda^* c(p_1) < \lambda^* c(p_2) \le 1/2$, so

$$m_1 \psi_{\lambda^*}(p_1) + m_2 \psi_{\lambda^*}(p_2) \ge m_1 H_2(p_1)\!\left(\frac{1}{2} + \lambda^*\right) + m_2 H_2(p_2)\!\left(\frac{1}{2} + \alpha p_2 \lambda^*\right) = 2 \lambda^*.$$

Clause (b) therefore gives $L R_L(p_0) \ge 2 \lambda^*$ for all
$L > 1$ and $p_0 \le \theta$. At $p_1 = 23/40$ and $p_2 = 679/1000$,
256-bit `flint.arb` certifies $2\alpha p_1 > 1$, $p_1 < \theta < p_2$,
$\lambda^* \alpha p_2 = 0.49613399\dots < 1/2$, and
$2 \lambda^* = 0.92201973946191\dots > 922019/1000000$.

**Part (c.2) (certified tilt-kink ceiling).** Fix $p_1 = 289/500$,
$p_2 = 337/500$ ($2\alpha p_1 > 1$, $p_1 < \theta < p_2$, $c(p_1) = 1$,
$c(p_2) = \alpha p_2$), $m_1 = (p_2 - \theta)/(p_2 - p_1)$,
$m_2 = (\theta - p_1)/(p_2 - p_1)$, and $\lambda_0 = 46145/100000$. By
clause (a), for $p \in \{p_1, p_2\}$ and every
$k \in \{1\} \cup \mathcal{K} \cup \{\infty\}$,
$V_k(p) + \lambda_0 W_k(p) \ge \widetilde{S}(p; u) + \lambda_0 c(p) u$.
Choose explicit rational brackets $[a_r, b_r] \subset (0, 1)$ strictly
containing $[u_{\mathrm{flat}}(p), u_{\mathrm{diag}}(p)]$, namely
$[965/1000, 992/1000]$ for $p_1$ and $[835/1000, 955/1000]$ for $p_2$:

- on $[0, a_r]$, $\widetilde{S}(p; u) + \lambda_0 c(p) u = H_2(p) + (\lambda_0 c(p) - 1/2) u$
  is affine, attaining its minimum at an endpoint $\{0, a_r\}$;
- on $[b_r, 1]$, $\widetilde{S}(p; u) + \lambda_0 c(p) u = \frac{1}{2} H_2(p) + \lambda_0 c(p) u$
  is strictly increasing, attaining its minimum at $b_r$;
- on $[a_r, b_r]$, partitioning into $N = 4000$ equal subintervals
  $[u_j, u_{j+1}]$ and using that $\widetilde{S}(p; \cdot)$ is
  nonincreasing while $u \mapsto \lambda_0 c(p) u$ is nondecreasing
  gives
  $\inf_{u \in [u_j, u_{j+1}]}[\widetilde{S}(p; u) + \lambda_0 c(p) u] \ge \widetilde{S}(p; u_{j+1}) + \lambda_0 c(p) u_j$.

Strictly decidable 256-bit `flint.arb` evaluation with sound interval
minima certifies $\psi_{\lambda_0}(p_1) \ge 0.9450666709\dots$,
$\psi_{\lambda_0}(p_2) \ge 0.9048737534\dots$, and
$m_1 \psi_{\lambda_0}(p_1) + m_2 \psi_{\lambda_0}(p_2) - 2 \lambda_0 \ge 6.24159 \times 10^{-6} > 0$.
Applying clause (b) yields $L R_L(p_0) \ge 2 \lambda_0 = 9229/10000$
for all $L > 1$ and $p_0 \le \theta$. $\square$
