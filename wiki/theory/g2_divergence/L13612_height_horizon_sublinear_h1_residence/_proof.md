---
name: theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_proof
desc: |
  Complete proof of L13612: overlapping-segment shift-invariance horizon
  extension of the height hypothesis, block-density flatness, and the
  b = 16 dual reduction for a_0 in {2/5, 109/250, 89/200}.
tags: []
sources: []
created: 2026-12-07T10:15:00Z
updated: 2026-12-07T10:15:00Z
---

# theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_proof

[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|..]]

***

## 1. Proof of clause (a): horizon extension by shift invariance

If $L \le 4/3$, then $q_i = \lfloor L B_i \rfloor \le L_{0,i} = B_i + \lfloor B_i/3 \rfloor$
for every $B_i$, so every $u \in [b_i, b_i + N_i - L_{0,i})$ satisfies
$\max_{0 \le k \le q_i} |\log_2 x_{u+k} - \log_2 x_u| \le \max_{0 \le k \le L_{0,i}} |\log_2 x_{u+k} - \log_2 x_u|$,
and the at most $L_{0,i} - q_i = O(B_i) = o(N_i)$ trailing indices in
$[b_i + N_i - L_{0,i}, b_i + N_i - q_i)$ contribute at most
$(L_{0,i} - q_i)/(N_i - q_i) \to 0$.

Now assume $L > 4/3$, so $q_i > L_{0,i}$ for all sufficiently large $B_i$.
Set $M_i := \lceil q_i / L_{0,i} \rceil \ge 2$, and note
$M_i \le M_{\max} := \lceil 3 L / 4 \rceil + 1$ for all large $B_i$ (as
$q_i / L_{0,i} \to 3 L / 4$). Cover $[0, q_i]$ by $M_i$ overlapping segments
$[t_m, t_m + L_{0,i}]$ ($0 \le m < M_i$) with $t_m := m L_{0,i}$ for
$0 \le m \le M_i - 2$ and $t_{M_i - 1} := q_i - L_{0,i}$. Because
$(M_i - 2) L_{0,i} < q_i - L_{0,i} \le (M_i - 1) L_{0,i}$, the endpoints
satisfy $0 = t_0 < \dots < t_{M_i - 2} < q_i - L_{0,i} = t_{M_i - 1}$ and
$0 < t_m - t_{m - 1} \le L_{0,i}$ for every $1 \le m < M_i$. By the triangle
inequality, for every $u \in [b_i, b_i + N_i - q_i)$,

$$
\max_{0 \le k \le q_i} |\log_2 x_{u+k} - \log_2 x_u|
\le \sum_{m=0}^{M_i - 1} \max_{0 \le j \le L_{0,i}}
|\log_2 x_{u + t_m + j} - \log_2 x_{u + t_m}|.
$$

Because $0 \le t_m \le q_i - L_{0,i}$ for every $m$, every shifted start
$u' = u + t_m$ lies inside $[b_i, b_i + N_i - L_{0,i})$. By the union bound,
shift invariance, and $M_i \le M_{\max}$,

$$
\mathbb{P}_u\!\left(\max_{0 \le k \le q_i}
|\log_2 x_{u+k} - \log_2 x_u| > \varepsilon B_i\right)
\le M_{\max} \cdot \frac{N_i - L_{0,i}}{N_i - q_i}\,
\mathbb{P}_{u'}\!\left(\max_{0 \le j \le L_{0,i}}
|\log_2 x_{u'+j} - \log_2 x_{u'}| > \frac{\varepsilon}{M_{\max}} B_i\right)
\to 0,
$$

since $M_{\max}$ is fixed and $(N_i - L_{0,i})/(N_i - q_i) = 1 + O(B_i/N_i) \to 1$. $\square$

## 2. Proof of clause (b): height-hypothesis arbitrary-sublinear-run exponents

Keep the notation $\Delta, H, S_k, V_k, W_k, \psi_l, V_g, \Lambda, \eta$ of
`L13611` `_proof.md` Section 3 with $b = 16$,
$\mathcal{K}_{\mathrm{fin}} = \{2, 3, 4, 5, 6, 8, 10, 12, 16, 24\}$, and the
40-tilt rational menu $\mathcal{Z}$. For each certified tuple
$(a_0, L, \sigma^*, \Gamma_{\max})$ — namely
$(2/5, 46/25, 5603/10000)$, $(109/250, 7/4, 4996/10000)$, and
$(89/200, 7/4, 4835/10000)$ — the continuous 133-bit `flint.arb` 1D
certificate in `evidence/main.py` establishes: for every
$l \in [0, 1/g_L]$ there exists $\gamma(l) \in [0, \Gamma_{\max}]$ (constant
on each piece of a finite exact dyadic cover of $[0, 1/g_L]$) such that for
all $a \in [0, p_0]$,

$$
\psi_l(a, p_0) + \gamma(l)(a - a_0) - l g_L \le \frac{\sigma^*}{L}.
\tag{2.1}
$$

Fix arbitrary small $e \in (0, 1)$, $\delta_0 \in (0, 1)$, and
$\tau_0 \in (0, 1/10)$ (so $p_0 - \tau_0 > \frac{1}{2\alpha}$, whence
$\omega(p) = 1$ for all $p \in [p_0 - \tau_0, p_0 + \tau_0]$). Let
$D, N, P_0, r_0$ be the constants of `L13611` clause (b) for
$(b = 16, \mathcal{K}, \mathcal{Z}, L, e)$. Every level-$l$ block ($l \le N$)
has length $n_B \ge \lfloor q_i / D^N \rfloor \ge \frac{L}{2 D^N} B_i$ for
large $B_i$. Choose $\varepsilon_h := \frac{L \tau_0}{6 D^N} > 0$.

Pass to a subsequence attaining $\sigma = \limsup (\log_2 N_i)/B_i > 0$, put
$U_i := [b_i, b_i + N_i - q_i)$, and set
$U_i^{\mathrm{flat}} := \{u \in U_i : \max_{0 \le k \le q_i} |\log_2 x_{u+k} - \log_2 x_u| \le \varepsilon_h B_i\}$.
By clause (a), $|U_i^{\mathrm{flat}}| / |U_i| = 1 - o(1)$. Since
$a^{(r_0)}(x_u) \in [0, 1]$ has mean $\ge a_0 - o(1)$ over $U_i$ (`L13611`
`_proof.md` Section 4 Step 1) and $|U_i \setminus U_i^{\mathrm{flat}}| = o(|U_i|)$,
its mean over $U_i^{\mathrm{flat}}$ is still $\ge a_0 - o(1)$. By reverse
Markov on $U_i^{\mathrm{flat}}$, the subset
$U_i^+ := \{u \in U_i^{\mathrm{flat}} : a^{(r_0)}(x_u) \ge a_0 - \delta_0\}$
satisfies $|U_i^+| \ge \frac{\delta_0}{2(1 + \delta_0)} |U_i^{\mathrm{flat}}| = \Omega_{\delta_0}(N_i)$.

For any $u \in U_i^+$ and any block $B = [t_1, t_2)$ of length $n_B$ in its
profile $\pi(x_u)$, multiplying $T$ along the $n_B$ distinct positive
integers $x_{u + t_1}, \dots, x_{u + t_2 - 1}$ gives

$$
|\alpha n_B p_B - n_B|
\le |\log_2 x_{u + t_2} - \log_2 x_{u + t_1}| + \frac{1 + \ln(q_i + 1)}{3\ln 2}
\le 2\varepsilon_h B_i + O(\log B_i)
\le 3\varepsilon_h B_i
$$

for all sufficiently large $B_i$, so
$|p_B - p_0| \le \frac{3\varepsilon_h B_i}{\alpha n_B} \le \frac{6 D^N \varepsilon_h}{\alpha L} = \frac{\tau_0}{\alpha} < \tau_0$.

Now bound $\psi_l(a_B, p_B)$ uniformly for $(a_B, p_B) \in \Delta$ with
$|p_B - p_0| \le \tau_0$. Put $\tilde{a}_B := \min(a_B, p_0) \in [0, p_0]$;
then $|\tilde{a}_B - a_B| \le \tau_0$, $|p_B - p_0| \le \tau_0$, and
$\omega(p_B) = \omega(p_0) = 1$. By the uniform continuity bound of `L13611`
`_proof.md` Section 3 Step 1 and $|W_k(p_B) - W_k(p_0)| \le |c(p_B) - 1| \le \alpha\tau_0$,
for every $l \in [0, 1/g_L]$,

$$
\psi_l(a_B, p_B) \le \psi_l(\tilde{a}_B, p_0) + 3\eta(2\tau_0) +
\left(3\Lambda + \frac{\alpha}{g_L}\right)\tau_0.
$$

Combining with (2.1) and $a_B - a_0 \le (\tilde{a}_B - a_0) + \tau_0$ yields

$$
\psi_l(a_B, p_B) + \gamma(l)(a_B - a_0) - l g_L
\le \frac{\sigma^*}{L} + E(\tau_0),
\qquad
E(\tau_0) := 3\eta(2\tau_0) +
\left(3\Lambda + \frac{\alpha}{g_L} + \Gamma_{\max}\right)\tau_0.
$$

Averaging over the blocks of $\pi(x_u)$ (where
$\sum_B \frac{n_B}{q_i} a_B = a^{(r_0)}(x_u) \ge a_0 - \delta_0$) and
applying `L13611` duality (2.1) gives
$V_{g_L}(\pi(x_u)) \le \frac{\sigma^*}{L} + E(\tau_0) + \Gamma_{\max}\delta_0$.
Applying `L13611` clause (b) to the distinct integers
$\{x_u : u \in U_i^+\} \subset [0, 2^{B_i})$ yields

$$
\Omega_{\delta_0}(N_i) \le |U_i^+|
\le 2^{B_i(\sigma^* + L E(\tau_0) + L\Gamma_{\max}\delta_0 + L e)}.
$$

Taking $\frac{1}{B_i}\log_2$, sending $i \to \infty$, and then sending
$\tau_0 \to 0$, $\delta_0 \to 0$, and $e \to 0$ (with $\Gamma_{\max}, L, \Lambda$
fixed) proves $\sigma \le \sigma^*$. $\square$
