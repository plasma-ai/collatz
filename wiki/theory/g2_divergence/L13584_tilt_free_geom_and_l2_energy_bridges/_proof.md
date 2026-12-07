---
name: theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_proof
desc: |
  Proof of L13584: exact C = 1 Fejer majorant for Psi(L, M), Cauchy-Schwarz
  L^2-energy bridge and self-contained L980 charging recursion to A(V),
  exact tilt-free Geom(log_2 3) duality identity, remainder bound, and
  stopped-walk splitting propagation, filter energy dissipation and
  paired-cosine majorant, and L1167 dyadic-lift necessity bound.
tags: []
sources: []
created: 2026-12-07T08:47:43Z
updated: 2026-12-07T08:47:43Z
---

# theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_proof

[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|..]]

***

This page proves
[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584]].
Section 2 proves clause (a) using
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
(Terras's bijection, the affine cap, and one-step charging on divergent
orbits). Section 3 proves clause (b) and its sufficient inputs. Section
4 proves clauses (c) and (d), with clause (d) consuming Sections 1 to 3
of
[[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_proof|the proof of L1167]].

## 1. Notation and standing conventions

Let $T(n) = n/2$ for even $n \ge 1$ and $T(n) = (3n + 1)/2$ for odd
$n \ge 1$. For a divergent positive $T$-orbit $(x_t)_{t \ge 0}$
($x_t \to \infty$), define

$$
A(V) = \#\{t \ge 0 : x_t \le V\}, \qquad G_M(V, W) = \{n \in [1, V] \cap \mathbb{Z} : T^M(n) \ge W\}.
$$

Put

$$
\alpha = \log_2 3, \qquad \theta = \frac{1}{\alpha} = \log_3 2 \in (0, 1), \qquad z = \frac{\theta}{1 - \theta} > 1,
$$

$$
h = H_2(\theta) = -\theta\log_2\theta - (1-\theta)\log_2(1-\theta) = 0.9499555271..., \qquad \eta^* = 1 - h = 0.0500444728...
$$

For each integer $M \ge 1$, the parity-vector map
$v_M : \mathbb{Z}/2^M\mathbb{Z} \to \{0,1\}^M$,
$v_M(x) = (T^r(x) \bmod 2)_{0 \le r < M}$, is a bijection (Terras's
bijection; `L980` Lemma 1). Let $O_M(x) = |v_M(x)|$ be its Hamming
weight. Let $\mu_\theta$ be the probability measure on $\mathbb{Z}_2$
whose pushforward under $v_M$ is $\mathrm{Bernoulli}(\theta)^{\otimes M}$
for every $M \ge 1$, that is,

$$
\mu_\theta(x + 2^M \mathbb{Z}_2) = \theta^{O_M(x)} (1-\theta)^{M - O_M(x)}.
$$

For integers $1 \le L \le M$, define the tilted interval mass

$$
\Psi(L, M) = \mu_\theta\{x \in \mathbb{Z}_2 : (x \bmod 2^M) < 2^L\} = \sum_{x=0}^{2^L - 1} \theta^{O_M(x)}(1-\theta)^{M - O_M(x)}.
$$

With $e(t) = e^{2\pi i t}$, define for every integer $l \ge 0$ and every
$u \in \mathbb{Z}$ the level-$l$ Fourier coefficient

$$
m_l(u) = \sum_{x=0}^{2^l - 1} \mu_\theta(x + 2^l\mathbb{Z}_2)\, e\!\left(\frac{u x}{2^l}\right), \qquad m_0(u) = 1.
$$

Let $b_1, b_2, \dots \ge 1$ be i.i.d. $\mathrm{Geom}(\theta)$ random
variables with $\Pr_\theta(b_i = b) = \theta(1-\theta)^{b-1}$ (mean
$1/\theta = \log_2 3$). Set $B_0 = 0$, $B_j = b_1 + \dots + b_j$, and
for $K \ge 1$ define the reversed Syracuse residue modulo $3^K$ by

$$
X_K = \sum_{j=1}^K 3^{j-1} 2^{-B_j} \pmod{3^K},
$$

where $2^{-1}$ denotes the modular inverse of $2$ modulo $3^K$. For
$u \in \mathbb{Z}$, $K \ge 1$, $B \ge K$, and $\tau \in \mathbb{R}$,
define

$$
c_K^{(\theta)}(B; u) = \mathbb{E}_{\theta}\!\left[e\!\left(-\frac{u X_K}{3^K}\right) \mathbf{1}_{B_K = B}\right], \qquad \Phi_K^{(\theta)}(u, \tau) = \mathbb{E}_{\theta}\!\left[e\!\left(-\frac{u X_K}{3^K}\right) e^{i\tau B_K}\right] = \sum_{B=K}^\infty c_K^{(\theta)}(B; u) e^{i\tau B},
$$

and the critically-tilted $L^2$-energy

$$
E_K^{(\theta)}(u) = \sum_{B=K}^\infty \bigl|c_K^{(\theta)}(B; u)\bigr|^2 = \frac{1}{2\pi} \int_0^{2\pi} \bigl|\Phi_K^{(\theta)}(u, \tau)\bigr|^2 \, d\tau.
$$

## 2. Proof of clause (a): Fejer majorant and $L^2$-energy bridge

**Clause (a1) (exact $C = 1$ Fejer majorant).** Put $D = 2^{M-L} \ge 2$
and $t_0 = (2^L - 1)/2^{M+1}$, the midpoint of the arc
$I = [0, (2^L - 1)/2^M] \subset [0, 1)$. For $0 \le r < D$, set

$$
d_r = \cos\!\left(\frac{\pi (r - (D-1)/2)}{D}\right) > 0, \qquad P(t) = \sum_{r=0}^{D-1} d_r \, e\bigl(r(t - t_0)\bigr).
$$

Because $0 \le |r - (D-1)/2| \le (D-1)/2 < D/2$, each $d_r > 0$.
Moreover,

$$
\sum_{r=0}^{D-1} d_r^2 = \frac{1}{2} \sum_{r=0}^{D-1} \left(1 + \cos\!\left(\frac{2\pi r}{D} - \frac{\pi(D-1)}{D}\right)\right) = \frac{D}{2},
$$

because $D \ge 2$ gives $\sum_{r=0}^{D-1} e^{2\pi i r / D} = 0$. For any
$t \in I$, $|t - t_0| \le (2^L - 1)/2^{M+1} < 2^L / 2^{M+1} = 1/(2D)$,
hence

$$
2\pi \bigl|r - (D-1)/2\bigr|\, |t - t_0| < \frac{\pi \bigl|r - (D-1)/2\bigr|}{D} < \frac{\pi}{2}.
$$

Because $\cos$ is strictly decreasing on $[0, \pi/2]$,

$$
\bigl|P(t)\bigr| \ge \operatorname{Re}\!\left(e\!\left(-\frac{D-1}{2}(t - t_0)\right) P(t)\right) = \sum_{r=0}^{D-1} d_r \cos\!\bigl(2\pi (r - (D-1)/2)(t - t_0)\bigr) \ge \sum_{r=0}^{D-1} d_r^2 = \frac{D}{2}.
$$

Define the nonnegative trigonometric polynomial

$$
Q(t) = \frac{|P(t)|^2}{(D/2)^2} = \sum_{k=-(D-1)}^{D-1} q_k \, e(k t).
$$

Then $Q(t) \ge 0$ for all $t \in \mathbb{R}$, and $Q(t) \ge 1$ for all
$t \in I$. Its coefficients are

$$
q_k = \frac{e(-k t_0)}{(D/2)^2} \sum_{\substack{0 \le r, s < D \\ r - s = k}} d_r d_s.
$$

In particular, $q_0 = \frac{1}{(D/2)^2}\sum_{r=0}^{D-1} d_r^2 = \frac{2}{D} = 2 \cdot 2^{L-M}$,
and Cauchy-Schwarz gives

$$
|q_k| \le \frac{1}{(D/2)^2} \sum_{\substack{0 \le r, s < D \\ r - s = k}} d_r d_s \le \frac{1}{(D/2)^2} \sum_{r=0}^{D-1} d_r^2 = \frac{2}{D} = q_0.
$$

Evaluating $Q\bigl((x \bmod 2^M)/2^M\bigr)$ and integrating against
$\mu_\theta$: since $x \bmod 2^M < 2^L$ holds if and only if
$(x \bmod 2^M)/2^M \in I$, we have
$\mathbf{1}_{(x \bmod 2^M) < 2^L} \le Q\bigl((x \bmod 2^M)/2^M\bigr)$,
so

$$
\Psi(L, M) \le q_0 + \sum_{1 \le |k| \le D - 1} q_k \int_{\mathbb{Z}_2} e\!\left(\frac{k(x \bmod 2^M)}{2^M}\right) d\mu_\theta(x).
$$

Because $D - 1 = 2^{M-L} - 1 < 2^M$ (as $L \ge 1$), every
$k \in \{1, \dots, D-1\}$ has a unique representation $k = 2^{M-l} u$
with $u \ge 1$ odd and $1 \le l \le M$. Moreover,

$$
2^{M-l} u = k < 2^{M-L} \iff 0 < u < 2^{l - L},
$$

which forces $l \ge L + 1$ (since $u \ge 1$). For $k = 2^{M-l} u$,
$\frac{k(x \bmod 2^M)}{2^M} \equiv \frac{u(x \bmod 2^l)}{2^l} \pmod 1$,
so the integral equals $m_l(u)$; for $-k$, it equals
$m_l(-u) = \overline{m_l(u)}$. Using $|q_k| \le q_0 = 2 \cdot 2^{L-M}$
and the triangle inequality yields

$$
\Psi(L, M) \le 2 \cdot 2^{L-M}\bigl(1 + 2 S(L, M)\bigr), \qquad S(L, M) = \sum_{l=L+1}^{M} \sum_{\substack{0 < u < 2^{l-L} \\ u\text{ odd}}} |m_l(u)|.
$$

**Clause (a2) (small-frequency $L^2$-energy bridge).** Suppose
$a, \beta \in (0, 1)$, $l_0 \ge 1$, and $C_2 > 0$ satisfy

$$
\sum_{\substack{0 < u < 2^{a l} \\ u\text{ odd}}} |m_l(u)|^2 \le C_2 \, 2^{-\beta l} \qquad \text{for all } l \ge l_0. \tag{$\mathrm{L2}_{a,\beta}$}
$$

Fix $\varepsilon \in (0, \varepsilon_0]$, where
$\varepsilon_0 = \min\bigl(\frac{a}{1-a}, \frac{\beta}{1-\beta}, \frac{1}{2}\bigr) > 0$.
Set $N_0 = \max(4, l_0, \lceil 2/\varepsilon \rceil)$. For any integer
$N \ge N_0$, let $j = \lfloor \varepsilon N \rfloor$, so
$2 \le j \le \varepsilon N \le N/2$. Put $L = N + 1$ and $M = N + j$;
since $j \ge 2$, $1 \le L < M$, so clause (a1) applies with
$D = 2^{j-1} \ge 2$. For each $l \in \{N+2, \dots, N+j\}$, we have
$l \ge N_0 + 2 > l_0$, and since $\varepsilon \le \frac{a}{1-a}$,

$$
(1 - a) l \le (1 - a)(N + j) \le (1 - a)(1 + \varepsilon) N \le N < N + 1 \implies l - N - 1 < a l \implies 2^{l - N - 1} < 2^{a l}.
$$

The inner sum in $S(N+1, N+j)$ has exactly $2^{l - N - 2}$ odd integers
$u \in (0, 2^{l - N - 1})$. By Cauchy-Schwarz and ($\mathrm{L2}_{a,\beta}$),

$$
\sum_{\substack{0 < u < 2^{l - N - 1} \\ u\text{ odd}}} |m_l(u)| \le 2^{\frac{l - N - 2}{2}} \left(\sum_{\substack{0 < u < 2^{a l} \\ u\text{ odd}}} |m_l(u)|^2\right)^{1/2} \le \frac{\sqrt{C_2}}{2} \, 2^{\frac{1}{2}((1-\beta) l - N)}.
$$

Summing over $l = N+2, \dots, N+j$, since $1 - \beta > 0$ and
$(1-\beta)(N+j) - N \le ((1-\beta)(1+\varepsilon) - 1) N \le 0$ (as
$\varepsilon \le \frac{\beta}{1-\beta}$):

$$
S(N+1, N+j) \le \frac{\sqrt{C_2}}{2} \sum_{r=0}^{j-2} 2^{-\frac{1-\beta}{2} r} \cdot 2^{\frac{1}{2}((1-\beta)(N+j) - N)} \le \frac{\sqrt{C_2}}{2\bigl(1 - 2^{-(1-\beta)/2}\bigr)} = S_0.
$$

By clause (a1),

$$
\Psi(N+1, N+j) \le K \, 2^{1 - j}, \qquad K = 2(1 + 2 S_0). \tag{$\mathrm{E}_\theta$}
$$

The deduction from ($\mathrm{E}_\theta$) to $A(V)$ proceeds in three
self-contained steps:

- **Step A (affine upper bound on $G_{N+j}(V, V/3)$).** Let $N \ge N_0$,
  $V \in [2^N, 2^{N+1})$, and $x \in G_{N+j}(V, V/3)$, with
  $O = O_{N+j}(x)$ odd steps among its first $N + j$ steps. By the
  Collatz affine formula (`L980` Lemma 2:
  $T^M(x) = (3^O x + c)/2^M$ with $0 \le c \le 3^O 2^{M-O} - 2^M$ for
  all $M \ge 0$, verified directly by induction on $M$ since an even
  step preserves $O, c$ and doubles $2^M$, while an odd step sends $c$
  to $3c + 2^M \le 3^{O+1} 2^{M-O} - 2^{M+1}$),

$$
T^{N+j}(x) < \frac{3^O (x + 2^{N+j-O})}{2^{N+j}}.
$$

  If $O < j$, then since $x < 2^{N+1}$, $j \le N/2$, and $N \ge 4$,

$$
T^{N+j}(x) < 3^O \bigl(2^{1-j} + 2^{-O}\bigr) = 2 \cdot 3^O 2^{-j} + (3/2)^O < 2 (3/2)^j \le 2 (3/2)^{N/2} < \frac{2^N}{3} \le \frac{V}{3},
$$

  where $6(3/2)^{N/2} < 2^N$ holds for all $N \ge 4$ because
  $(4/\sqrt{6})^4 = 256/36 = 64/9 > 6$ and $4/\sqrt{6} > 1$. Hence
  $O \ge j$, so $x + 2^{N+j-O} < 2^{N+1} + 2^N = 3 \cdot 2^N$, whence

$$
\frac{2^N}{3} \le \frac{V}{3} \le T^{N+j}(x) < \frac{3^{O+1}}{2^j} \implies 3^{O+2} > 2^{N+j} \implies O > \theta(N+j) - 2.
$$

- **Step B (Chernoff tilt to $\Psi$).** Since $z = \theta/(1-\theta) > 1$
  and $O - \theta(N+j) + 2 > 0$, every $x \in G_{N+j}(V, V/3)$ satisfies
  $1 < z^{O - \theta(N+j) + 2}$. Since $1 + z = (1-\theta)^{-1}$, with
  $M = N + j$,

$$
z^O = (1+z)^M \theta^O (1-\theta)^{M-O}, \qquad (1+z) z^{-\theta} = (1-\theta)^{-(1-\theta)} \theta^{-\theta} = 2^{H_2(\theta)} = 2^h.
$$

  Summing over $x \in G_{N+j}(V, V/3) \subset [0, 2^{N+1})$ and applying
  ($\mathrm{E}_\theta$) gives

$$
\#G_{N+j}(V, V/3) \le z^2 2^{h(N+j)} \Psi(N+1, N+j) \le 2 K z^2 \, 2^{h N} \, 2^{(h-1) j} = 2 K z^2 \, 2^{h N} 2^{-\eta^* j}.
$$

  Since $2^N \le V < 2^{N+1}$ ($N > \log_2 V - 1$) and
  $j = \lfloor \varepsilon N \rfloor > \varepsilon N - 1 > \varepsilon \log_2 V - (1 + \varepsilon)$,

$$
\#G_{N+j}(V, V/3) \le B_1 \, V^\sigma, \qquad \sigma = h - \varepsilon \eta^* = 1 - (1 + \varepsilon)\eta^* \in (0, 1), \qquad B_1 = 2 K z^2 \, 2^{(1+\varepsilon)\eta^*}.
$$

- **Step C (one-step charging and induction over $V/3$).** Because
  $(x_t)$ is a divergent positive orbit, its values are pairwise
  distinct and $x_t \ge 3$ for all $t$ (if $x_t \in \{1, 2\}$, the
  orbit enters $1 \leftrightarrow 2$, contradicting divergence), so
  $A(V) = 0$ for $V < 3$ (`L980`). For any $V \ge 3$ and any integer
  $M \ge 0$, every $t$ with $x_t \le V$ has either $x_{t+M} < V/3$
  (injectively charged to $t + M$, at most $A(V/3)$ times) or
  $x_{t+M} \ge V/3$ (giving $x_t \in G_M(V, V/3)$, injective because
  orbit values are distinct). Hence $A(V) \le A(V/3) + \#G_M(V, V/3)$.
  Set $B = \max\bigl(B_1,\, 2^{N_0(1-\sigma)}\bigr)$. For
  $3 \le V < 2^{N_0}$, taking $M = 0$ gives
  $\#G_0(V, V/3) \le V \le 2^{N_0(1-\sigma)} V^\sigma \le B V^\sigma$;
  for $V \ge 2^{N_0}$, Step B gives $\#G_{N+j}(V, V/3) \le B V^\sigma$.
  Iterating $A(V) \le A(V/3) + B V^\sigma$ down until $V/3^r < 3$ gives

$$
A(V) \le B V^\sigma \sum_{r=0}^\infty 3^{-\sigma r} = \frac{B}{1 - 3^{-\sigma}} V^{1 - (1+\varepsilon)\eta^*} \qquad \text{for all } V \ge 1.
$$

**Clause (a3) (pointwise `(D_(a,c))` corollary).** Repeat the proof of
clause (a2) with $N_0 = \max(4, l_0, \lceil 2/\varepsilon \rceil)$ so
$j \ge 2$ and $1 \le L < M$, bounding
$S(N+1, N+j) \le C_0 \sum_{l=N+2}^{N+j} 2^{l - N - 2 - c l} \le \frac{C_0}{4(1 - 2^{c-1})}$
directly when $\varepsilon \le \min\bigl(\frac{a}{1-a}, \frac{c}{1-c}, \frac{1}{2}\bigr)$.
$\blacksquare$

## 3. Proof of clause (b): tilt-free $\mathrm{Geom}(\log_2 3)$ bridge

Assume there exist $C_1 \ge 1$, $\delta \in (0, 1)$, and $\nu \ge 0$
such that for all integers $K \ge 1$ and all odd positive integers $u$
with $3 \nmid u$,

$$
\sqrt{E_K^{(\theta)}(u)} \le C_1 \, u^\nu (1 - \delta)^K. \tag{$\mathrm{E}_\theta(\nu, \delta)$}
$$

Define the explicit positive constants

$$
\gamma_0 = D_{\mathrm{KL}}(\theta/2 \,\|\, \theta) = \frac{\theta}{2}\log_2\frac{1}{2} + \left(1 - \frac{\theta}{2}\right)\log_2\frac{1 - \theta/2}{1 - \theta} = 0.29461276...,
$$

$$
\Omega = \frac{\theta}{3 - 4\theta} = 1.32470069..., \qquad \zeta = -\log_2\!\left(1 - \frac{2\theta}{3}\right) = 0.78741780...,
$$

$$
c_1 = \min\!\left(\gamma_0,\; \frac{\theta}{2}\log_2\frac{1}{1-\delta},\; \zeta\right) \in (0, \gamma_0],
$$

$$
\nu_*(c_1) = \log_3\!\left(\frac{\theta}{2^{-c_1} - (1 - \theta)}\right) > 0, \qquad \nu_{\max} = \max\!\bigl(\nu,\; 1,\; \nu_*(c_1)\bigr),
$$

$$
a = \frac{c_1}{1 + \nu_{\max}} \in \left(0, \frac{3}{20}\right), \qquad C_2 = 1 + 2\pi\Omega + \frac{C_1}{\delta\sqrt{\theta(2-\theta)}}.
$$

Because $c_1 \le \gamma_0 < 0.295$, $\nu_*(c_1) \le \nu_*(\gamma_0) = 0.315289... < 1$,
so $\nu_{\max} = \max(\nu, 1)$ always and $a \le \gamma_0 / 2 < 3/20$.

**Step 1 (exact tilt-free duality identity).** Fix $l \ge 1$ and
$u \in \mathbb{Z}$. For a parity word $v \in \{0,1\}^l$ with Hamming
weight $K = |v| \ge 1$ and ones at positions $0 \le p_1 < \dots < p_K < l$,
let $x_v \in [0, 2^l)$ be the unique residue with $v_l(x_v) = v$, and
$y_v = T^l(x_v)$. By the exact Collatz affine formula,

$$
3^K x_v = 2^l y_v - c_v, \qquad c_v = \sum_{m=1}^K 3^{K-m} 2^{p_m}.
$$

Set $B_j = l - p_{K-j+1}$ for $1 \le j \le K$ (and $B_0 = 0$), so
$b_j = B_j - B_{j-1} \ge 1$ and $B_K = l - p_1 \le l$. This map
$v \mapsto (b_1, \dots, b_K)$ is a bijection between words
$v \in \{0,1\}^l$ of weight $K \ge 1$ and positive integer tuples
$(b_1, \dots, b_K)$ with $B_K \le l$. In these variables,

$$
c_v = \sum_{j=1}^K 3^{j-1} 2^{l - B_j} \implies 2^l y_v \equiv c_v \pmod{3^K} \implies y_v \equiv \sum_{j=1}^K 3^{j-1} 2^{-B_j} = X_K \pmod{3^K}.
$$

Define $w_v = \frac{c_v}{3^K 2^l} = \sum_{m=1}^K 3^{-m} 2^{p_m - l} \ge 0$.
Then $\frac{x_v}{2^l} = \frac{y_v}{3^K} - w_v \equiv \frac{X_K}{3^K} - w_v \pmod 1$.
For the all-zero word $v = 0^l$, $x_{0^l} = 0$ and its $\mu_\theta$-mass
is $(1-\theta)^l$. For any word with $K \ge 1$ and $B_K = B \le l$, its
$\mu_\theta$-mass factors exactly as

$$
\theta^K (1-\theta)^{l - K} = (1-\theta)^{l - B} \cdot \theta^K (1-\theta)^{B - K} = (1-\theta)^{l - B} \, \Pr_\theta(b_1, \dots, b_K).
$$

Hence, with zero exponential tilt penalty,

$$
m_l(u) = (1-\theta)^l + \sum_{K=1}^l \sum_{B=K}^l (1-\theta)^{l-B} \, \mathbb{E}_\theta\!\left[e\!\left(\frac{u X_K}{3^K}\right) e(-u w_v) \, \mathbf{1}_{B_K = B}\right]. \tag{3.1}
$$

**Step 2 (splitting at $K_0 = \lfloor (\theta/2) l \rfloor$ and bounding $3 \nmid u$).**
Fix an odd positive integer $u$ with $3 \nmid u$ and $l \ge 1$. Split
the sum in (3.1) into $K \le K_0$ and $K > K_0$.

- *Small-$K$ tail ($K \le K_0$):* Taking absolute values termwise, the
  contribution of $K = 0$ and $1 \le K \le K_0$ is bounded by
  $\Pr\bigl(\mathrm{Bin}(l, \theta) \le (\theta/2) l\bigr)$. For any
  $t \in (0, 1)$, Markov's inequality gives
  $\Pr\bigl(\mathrm{Bin}(l, \theta) \le (\theta/2) l\bigr) \le t^{-(\theta/2) l} (\theta t + 1 - \theta)^l$.
  Choosing $t = \frac{1-\theta}{2-\theta} \in (0, 1)$ gives
  $\theta t + 1 - \theta = \frac{2(1-\theta)}{2-\theta}$, so

$$
t^{-\theta/2}(\theta t + 1 - \theta) = \left(\frac{1-\theta}{2-\theta}\right)^{-\theta/2} \frac{2(1-\theta)}{2-\theta} = 2^{\theta/2} \left(\frac{1-\theta}{1 - \theta/2}\right)^{1-\theta/2} = 2^{-D_{\mathrm{KL}}(\theta/2 \,\|\, \theta)} = 2^{-\gamma_0}.
$$

  Hence the $K \le K_0$ contribution is at most $2^{-\gamma_0 l}$.

- *Remainder error ($e(-u w_v) \mapsto 1$ for $K > K_0$):* Since
  $|e(-u w_v) - 1| \le 2\pi u w_v$, the replacement error over
  $K > K_0$ is at most $2\pi u \, \omega_l$, where
  $\omega_l = \mathbb{E}_{\mu_\theta}[w_v]$. Writing
  $w_v = \sum_{p=0}^{l-1} \mathbf{1}_{v_p = 1} 3^{-(1 + O_p)} 2^{p-l}$
  with $O_p = \sum_{r=0}^{p-1} v_r \sim \mathrm{Bin}(p, \theta)$
  independent of $v_p$, we have
  $\mathbb{E}[3^{-O_p}] = (1 - 2\theta/3)^p = \lambda^p$. Since
  $2\lambda = 2 - 4\theta/3 > 1$,

$$
\omega_l = \frac{\theta}{3} 2^{-l} \sum_{p=0}^{l-1} (2\lambda)^p = \frac{\theta}{3(2\lambda - 1)}(\lambda^l - 2^{-l}) < \frac{\theta}{3 - 4\theta} \lambda^l = \Omega \, 2^{-\zeta l}.
$$

- *Main sum ($K_0 < K \le l$):* After replacing $e(-u w_v)$ by $1$, the
  remaining sum is
  $\sum_{K=K_0+1}^l \sum_{B=K}^l (1-\theta)^{l-B} \overline{c_K^{(\theta)}(B; u)}$.
  Applying Cauchy-Schwarz to the inner sum over $B$ and using
  $\sum_{j=0}^\infty (1-\theta)^{2j} = \frac{1}{\theta(2-\theta)}$ and
  ($\mathrm{E}_\theta(\nu, \delta)$):

$$
\left|\sum_{K=K_0+1}^l \sum_{B=K}^l (1-\theta)^{l-B} \overline{c_K^{(\theta)}(B; u)}\right| \le \frac{1}{\sqrt{\theta(2-\theta)}} \sum_{K=K_0+1}^l \sqrt{E_K^{(\theta)}(u)} \le \frac{C_1 u^\nu}{\sqrt{\theta(2-\theta)}} \sum_{K=K_0+1}^\infty (1-\delta)^K.
$$

  Since $K_0 + 1 = \lfloor (\theta/2) l \rfloor + 1 > (\theta/2) l$,

$$
\sum_{K=K_0+1}^\infty (1-\delta)^K = \frac{(1-\delta)^{K_0+1}}{\delta} < \frac{(1-\delta)^{(\theta/2) l}}{\delta} = \frac{1}{\delta} 2^{-\left(\frac{\theta}{2}\log_2\frac{1}{1-\delta}\right) l}.
$$

Combining the three bounds with
$c_1 = \min\bigl(\gamma_0, \frac{\theta}{2}\log_2\frac{1}{1-\delta}, \zeta\bigr)$
and $\nu_1 = \max(\nu, 1)$ gives, for all $l \ge 0$ and all odd positive
$u$ with $3 \nmid u$ (checking $l = 0$: $|m_0(u)| = 1 \le C_2 u^{\nu_1}$),

$$
|m_l(u)| \le C_2 \, u^{\nu_1} \, 2^{-c_1 l}. \tag{3.2}
$$

**Step 3 (first-bit splitting and stopped-walk propagation to $u = \pm 3^k u'$).**
By conjugation $m_l(-u) = \overline{m_l(u)}$, take $u = 3^k u' > 0$ with
$k \ge 0$ and $u'$ odd, $3 \nmid u'$. For any $l \ge 1$ and
$w \in \mathbb{Z}$, split the sum defining $m_l(3w)$ into even $x = 2y$
($0 \le y < 2^{l-1}$) and odd $x \in [0, 2^l)$. On even $x$,
$\mu_{\theta,l}(2y) = (1-\theta)\mu_{\theta,l-1}(y)$ and
$3w \cdot 2y / 2^l = 3w y / 2^{l-1}$. On odd $x$, the map
$x \mapsto z = (3x+1)/2 \bmod 2^{l-1}$ is a bijection onto
$\mathbb{Z}/2^{l-1}\mathbb{Z}$ satisfying
$3x \equiv 2z - 1 \pmod{2^l}$ and $\mu_{\theta,l}(x) = \theta \mu_{\theta,l-1}(z)$.
Thus

$$
m_l(3w) = (1-\theta) m_{l-1}(3w) + \theta \, e\!\left(-\frac{w}{2^l}\right) m_{l-1}(w). \tag{3.3}
$$

Let $t_k = \sum_{i=1}^k g_i$ be the sum of $k$ i.i.d. $\mathrm{Geom}(\theta)$
waiting times ($t_0 = 0$). Iterating (3.3) via the triangle inequality
down to either $k$ odd bits ($t_k \le l$) or level $0$ ($t_k > l$),
using $|e(-w/2^j)| = 1$ and $|m_0(\cdot)| = 1$, gives

$$
|m_l(3^k u')| \le \mathbb{E}\!\left[|m_{l - t_k}(u')|\, \mathbf{1}_{t_k \le l}\right] + \Pr(t_k > l).
$$

Put $x = 2^{-c_1}$. Since $c_1 \le \gamma_0 < 0.295$, we have
$x > 2^{-0.295} > 0.815 > 1 - \theta = 0.3690702...$. On $t_k \le l$,
(3.2) gives $|m_{l - t_k}(u')| \le C_2 (u')^{\nu_1} x^{l - t_k}$. On
$t_k > l$, $l - t_k < 0$ and $0 < x < 1$ give
$1 < x^{l - t_k} \le C_2 (u')^{\nu_1} x^{l - t_k}$. Therefore

$$
|m_l(3^k u')| \le C_2 (u')^{\nu_1} x^l \, \mathbb{E}[x^{-t_k}] = C_2 (u')^{\nu_1} 2^{-c_1 l} \left(\frac{\theta}{x - (1-\theta)}\right)^k = C_2 (u')^{\nu_1} (3^k)^{\nu_*(c_1)} 2^{-c_1 l},
$$

where $\mathbb{E}[x^{-g_1}] = \sum_{g \ge 1} \theta(1-\theta)^{g-1} x^{-g} = \frac{\theta}{x - (1-\theta)}$
converges because $(1-\theta)/x < 1$. Because
$\nu_{\max} = \max(\nu_1, \nu_*(c_1)) = \max(\nu, 1)$, we obtain
$(u')^{\nu_1} (3^k)^{\nu_*(c_1)} \le (3^k u')^{\nu_{\max}} = |u|^{\nu_{\max}}$,
establishing $|m_l(u)| \le C_2 |u|^{\nu_{\max}} 2^{-c_1 l}$.

**Step 4 (closing `(D_(a,a))` and $\eta > \eta^*$).** For
$0 < |u| \le 2^{a l}$ with $a = \frac{c_1}{1 + \nu_{\max}}$, Step 3
gives

$$
|m_l(u)| \le C_2 \, 2^{(\nu_{\max} a - c_1) l} = C_2 \, 2^{-a l}.
$$

Since $c_1 \le \gamma_0 < 0.295$ and $\nu_{\max} \ge 1$,
$a < 3/20 < 1/3$, so $\frac{a}{1-a} < 1/2$. Applying clause (a3) with
$\varepsilon = \frac{a}{1-a}$ yields $1 + \varepsilon = \frac{1}{1-a}$
and $A(V) \le D V^{1 - \eta^*/(1 - a)}$ with explicit $D < \infty$.

**Sufficient inputs to ($\mathrm{E}_\theta(\nu, \delta)$).**

1. *Uniform-in-$\tau$ characteristic decay:*
   $E_K^{(\theta)}(u) = \frac{1}{2\pi}\int_0^{2\pi} |\Phi_K^{(\theta)}(u,\tau)|^2\,d\tau \le \sup_\tau |\Phi_K^{(\theta)}(u,\tau)|^2$.
2. *Fixed-height critical-window decay:* Since
   $c_K^{(\theta)}(B; u) = \Pr_\theta(B_K = B) \overline{f_{K,B}(u)}$,
   where
   $f_{K,B}(u) = \binom{B-1}{K-1}^{-1}\sum_{b_1+\dots+b_K=B} e(u X_K / 3^K)$,
   the $\ell^2 \le \ell^1$ inequality gives

$$
\sqrt{E_K^{(\theta)}(u)} \le \sum_{B=K}^\infty \Pr_\theta(B_K = B) |f_{K,B}(u)| \le C_1 u^\nu (1-\delta)^K + \Pr_\theta\!\bigl(|B_K - K/\theta| > \eta_0 K\bigr).
$$

   Since $B_K$ is a sum of $K$ i.i.d. $\mathrm{Geom}(\theta)$ variables
   with finite moment-generating function
   $\mathbb{E}[e^{t b_1}] = \frac{\theta e^t}{1 - (1-\theta)e^t}$ for
   $t < -\ln(1-\theta)$, Cramer's upper bound yields
   $\Pr_\theta(|B_K - K/\theta| > \eta_0 K) \le 2 e^{-c(\eta_0) K}$
   with an explicit $c(\eta_0) > 0$. Setting
   $\delta' = \min(\delta, 1 - e^{-c(\eta_0)}) > 0$ gives
   ($\mathrm{E}_\theta(\nu, \delta')$) with constant $C_1 + 2$.
3. *Paired-cosine majorant decay:* Follows directly from clause (c) and
   item 1.

**Remark (relation to `L1162`).** Under `L1162`,
$|c_K^{\mathrm{Geom}(2)}(B; u)| \le C u^\kappa \rho^K$ with
$\rho = \log_2 3 - 1 = (1-\theta)/\theta$, hence

$$
|c_K^{(\theta)}(B; u)| = \theta^K (1-\theta)^{B-K} \cdot 2^B |c_K^{\mathrm{Geom}(2)}(B; u)| \le C u^\kappa (\theta\rho)^K (1-\theta)^{B-K} 2^B = C u^\kappa \bigl(2(1-\theta)\bigr)^B.
$$

Summing squares over $B \ge K$ (with $2(1-\theta) = 0.73814049... < 1$)
yields
$\sqrt{E_K^{(\theta)}(u)} \le \frac{C}{\sqrt{1 - 4(1-\theta)^2}} u^\kappa (2(1-\theta))^K$,
which is ($\mathrm{E}_\theta(\nu, \delta)$) at $\nu = \kappa$ and
$1 - \delta = 2(1-\theta)$. $\blacksquare$

## 4. Proof of clauses (c) and (d)

**Clause (c), Part 1 (filter energy dissipation).** Fix $K \ge 1$ and
$u \in \mathbb{Z}$. Conditioning on $b_j$ in
$X_j^{(K)} = X_{j-1}^{(K)} + 3^{j-1} 2^{-B_j}$ gives
$c_j(A) = g_j(A) (S_\theta c_{j-1})(A) = g_j(A) d_j(A)$, where
$g_j(A) = e(-u 2^{-A}/3^{K-j+1})$. Since $|g_j(A)| = 1$,
$\|d_j\|_2^2 = \|c_j\|_2^2 = E_j$. On $\ell^2(\mathbb{Z})$, the Fourier
multiplier of $S_\theta$ is
$\widehat{S_\theta}(\omega) = \sum_{b \ge 1} \theta(1-\theta)^{b-1} e^{-i\omega b} = \frac{\theta e^{-i\omega}}{1 - (1-\theta)e^{-i\omega}}$,
so

$$
\bigl|\widehat{S_\theta}(\omega)\bigr|^2 = \frac{\theta^2}{\theta^2 + 4(1-\theta)\sin^2(\omega/2)}, \qquad \frac{1}{\bigl|\widehat{S_\theta}(\omega)\bigr|^2} - 1 = \frac{4(1-\theta)}{\theta^2} \sin^2(\omega/2).
$$

Since $|\widehat{D v}(\omega)|^2 = 4\sin^2(\omega/2) |\widehat{v}(\omega)|^2$,
Parseval's identity yields, for $1 \le j \le K$,

$$
E_{j-1} - E_j = \frac{1}{2\pi}\int_0^{2\pi} \left(\frac{1}{|\widehat{S_\theta}(\omega)|^2} - 1\right) |\widehat{d_j}(\omega)|^2 \, d\omega = \frac{1-\theta}{\theta^2} \|D d_j\|_2^2.
$$

Similarly, for $1 \le j < K$, since $4(1-\theta)\sin^2(\omega/2) \le 4(1-\theta)$,

$$
1 - \bigl|\widehat{S_\theta}(\omega)\bigr|^2 = \frac{4(1-\theta)\sin^2(\omega/2)}{\theta^2 + 4(1-\theta)\sin^2(\omega/2)} \ge \frac{1-\theta}{\theta^2 + 4(1-\theta)} \cdot 4\sin^2(\omega/2) = \frac{1-\theta}{(2-\theta)^2} \cdot 4\sin^2(\omega/2),
$$

so Parseval gives $\|D c_j\|_2^2 \le \frac{(2-\theta)^2}{1-\theta}(E_j - E_{j+1})$.
Now, because $2 \cdot 2^{-(A+1)} \equiv 2^{-A} \pmod{3^{K-j+1}}$,

$$
g_j(A+1)\overline{g_j(A)} = e\!\left(\frac{u(2^{-A} - 2^{-(A+1)})}{3^{K-j+1}}\right) = e\!\left(\frac{u 2^{-(A+1)}}{3^{K-j+1}}\right) = \overline{g_j(A+1)},
$$

so $|g_j(A+1) - g_j(A)| = |1 - g_j(A+1)|$. Writing
$(g_j(A+1) - g_j(A)) d_j(A+1) = D c_j(A) - g_j(A) D d_j(A)$ and
applying Young's inequality $(x + y)^2 \le (1 + \lambda^{-1}) x^2 + (1 + \lambda) y^2$
with $\lambda = \bigl(\frac{2-\theta}{\theta}\bigr)^2$ gives

$$
W_j^+ = \sum_{A \in \mathbb{Z}} \bigl|1 - g_j(A+1)\bigr|^2 |c_j(A+1)|^2 \le \left(1 + \frac{\theta^2}{(2-\theta)^2}\right)\|D c_j\|_2^2 + \left(1 + \frac{(2-\theta)^2}{\theta^2}\right)\|D d_j\|_2^2 \le \frac{(2-\theta)^2 + \theta^2}{1-\theta}(E_{j-1} - E_{j+1}).
$$

At $\theta = 1/2$, $\frac{(2-\theta)^2 + \theta^2}{1-\theta} = 5$
(matching `L1168`); at $\theta = \log_3 2$, the constant is
$6.15716307...$.

**Clause (c), Part 2 (paired-cosine positive majorant).** Put
$J = \lfloor K/2 \rfloor$ and pair consecutive gaps into
$s_j = b_{2j-1} + b_{2j}$ for $1 \le j \le J$. Condition on
$(s_1, \dots, s_J)$ (and on $b_K$ if $K$ is odd). This fixes
$B_{2j} = s_1 + \dots + s_j$ for all $j$ and fixes $B_K$, pulling
$e^{i\tau B_K}$ (and any $b_K$-term when $K$ is odd) outside with
modulus $1$. Conditional on $(s_1, \dots, s_J)$, the pairs
$(b_{2j-1}, b_{2j})$ are mutually independent across $j$. Whenever
$s_j = 3$, the two outcomes $(1, 2)$ and $(2, 1)$ have equal
probability $\theta^2(1-\theta)$ under $\mathrm{Geom}(\theta)$, hence
conditional probability $1/2$ each. Their contributions to
$-u X_K / 3^K$ differ by

$$
-\frac{u \cdot 3^{2j-2}}{3^K} \bigl(2^{-(B_{2j}-2)} - 2^{-(B_{2j}-1)}\bigr) = -\frac{u \cdot 2^{1 - B_{2j}}}{3^{K - 2j + 2}} \equiv -\vartheta_K(j, B_{2j}) \pmod 1.
$$

Averaging over the two outcomes gives modulus
$\bigl|\frac{1 + e(-\vartheta_K(j, B_{2j}))}{2}\bigr| = |\cos(\pi \vartheta_K(j, B_{2j}))|$.
Bounding every $s_j \ne 3$ conditional factor by $1$ and taking
expectation over $(s_1, \dots, s_J)$ yields
$|\Phi_K^{(\theta)}(u, \tau)| \le C_K^{(\theta)}(u)$.

**Clause (d) (compatibility with `L1167` under $\mathrm{Geom}(\theta)$).**
Follow Sections 1 to 3 of
[[theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_proof|the proof of L1167]].
For any fixed $s \in (1, \alpha)$, let $k = \lfloor s K \rfloor$ (for
$K \ge 1$, $1 \le k < K \log_2 3$, so $2^k < 3^K$ is even) and set
$u_K = 3^K - 2^k \in [1, 3^K)$, which is odd, prime to $3$, and
satisfies $u_K \equiv -2^k \pmod{3^K}$. Conditional on $B_K = k$, the
word $(b_1, \dots, b_K)$ is uniform among all positive compositions of
$k$ into $K$ parts, independent of the geometric parameter. By Sections
1 and 2 of `L1167`,

$$
\mathbb{E}\!\left[e\!\left(-\frac{u_K X_K}{3^K}\right) \Big|\, B_K = k\right] \xrightarrow{K \to \infty} \overline{\psi(1/s)}, \qquad \psi(p) = \mathbb{E}_{\mathrm{Geom}(p)}\!\left[e\!\left(-\sum_{i=0}^\infty \frac{2^{B_i}}{3^{i+1}}\right)\right].
$$

By Section 3 of `L1167`, $\psi$ is real analytic on $(1/\alpha, 1]$ and
at $p = 1$ (where $b_i = 1$ almost surely, so $B_i = i$ and
$\sum_{i=0}^\infty 2^i/3^{i+1} = 1$) we have $\psi(1) = e(-1) = 1 \ne 0$,
so there exists a sequence $s_m \uparrow \alpha$ with
$\psi(1/s_m) \ne 0$. For each $s = s_m$, the $\mathrm{Geom}(\theta)$
probability of $B_K = k = \lfloor s K \rfloor$ satisfies

$$
\Pr_\theta(B_K = k) = \binom{k - 1}{K - 1} \theta^K (1 - \theta)^{k - K} = \exp\bigl(-I_\theta(s) K + O(\log K)\bigr),
$$

where
$I_\theta(s) = \log\frac{1}{\theta s} + (s - 1)\log\frac{s - 1}{(1-\theta) s} \ge 0$
satisfies $I_\theta(s) \to 0$ as $s \uparrow \alpha = 1/\theta$. Since
$\sqrt{E_K^{(\theta)}(u_K)} \ge |c_K^{(\theta)}(k; u_K)| = \Pr_\theta(B_K = k)\,\bigl|\mathbb{E}[e(-u_K X_K/3^K) \mid B_K = k]\bigr|$
and $u_K < 3^K$, ($\mathrm{E}_\theta(\nu, \delta)$) gives

$$
\exp\bigl(-I_\theta(s) K + O(\log K)\bigr) \le C_1 \, 3^{\nu K} (1 - \delta)^K
$$

for all large $K$. Taking $\frac{1}{K}\log$, letting $K \to \infty$, and
then letting $s = s_m \uparrow \alpha$ yields
$0 \le \nu \log 3 + \log(1-\delta)$, that is,
$\nu \ge -\log(1-\delta)/\log 3$. Taking $\nu = 0$ excludes any
uniform-in-$\xi$ exponential rate for $\sqrt{E_K^{(\theta)}(\xi)}$ (and
hence for $\sup_{\xi,\tau} |\Phi_K^{(\theta)}(\xi,\tau)|$) under
$\mathrm{Geom}(\theta)$. Because clause (b) imposes no upper bound on
$\nu$ and no lower bound on $\delta > 0$, every pair
$(\delta, \nu) \in (0, 1) \times [0, \infty)$ with
$\nu \ge -\log(1-\delta)/\log 3$ is admissible. $\blacksquare$
