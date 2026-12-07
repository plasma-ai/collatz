---
name: theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_proof
desc: |
  Proof of L13585: exact double-Parseval identity, monotonicity, and
  diagonal mass U (theta/(2 - theta))^K for the two-copy Geom(log_2 3)
  collision excess E_K(U); deduction of L13584 condition (L2_(a,beta))
  from exponential decay of E_K(floor(2^(a' K))); physical-space top-bit
  Parseval remark; and proof of the exceptional-set Fourier bridge
  (EX_(a,c,gamma)) via L13584 and L980.
tags: []
sources: []
created: 2026-12-07T08:47:43Z
updated: 2026-12-07T08:47:43Z
---

# theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_proof

[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|..]]

***

This page proves
[[theory/g2_divergence/L13585_two_copy_collision_and_exceptional_set_bridges/_index|L13585]].
It consumes
[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_index|L13584]]
(clauses (a1)-(a2) and Steps 1-2 of clause (b)) together with
[[theory/g2_divergence/L980_divergent_occupation_exponent/_index|L980]]
(the divergent occupation count $A(V)$, affine cap, and $V/3$ charging
recursion).

## 1. Notation

Retain the notation of Section 1 of
[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_proof|the proof of L13584]]:
$\alpha = \log_2 3$, $\theta = 1/\alpha = \log_3 2$,
$z = \theta/(1 - \theta)$, $h = H_2(\theta) = 0.9499555...$,
$\eta^* = 1 - h = 0.0500444...$, $e(t) = e^{2\pi i t}$,
$m_l(u) = \sum_{x=0}^{2^l-1} \mu_\theta(x + 2^l\mathbb{Z}_2) e(u x / 2^l)$,
and for $K \ge 1$ and i.i.d. $\mathrm{Geom}(\theta)$ gaps
$b_1, \dots, b_K \ge 1$ with $B_j = b_1 + \dots + b_j$ and
$X_K = \sum_{j=1}^K 3^{j-1} 2^{-B_j} \pmod{3^K}$,

$$
c_K^{(\theta)}(B; u) = \mathbb{E}_\theta\!\left[e\!\left(-\frac{u X_K}{3^K}\right)\mathbf{1}_{B_K = B}\right], \qquad E_K^{(\theta)}(u) = \sum_{B=K}^\infty \bigl|c_K^{(\theta)}(B; u)\bigr|^2.
$$

For every integer $U \ge 1$, define the nonnegative Fejer kernel on
$\mathbb{R}/\mathbb{Z}$:

$$
F_U(\xi) = \sum_{|u| < U} \left(1 - \frac{|u|}{U}\right) e(u \xi) = \begin{cases} U & \text{if } \xi \in \mathbb{Z}, \\ \dfrac{1}{U}\!\left(\dfrac{\sin(\pi U \xi)}{\sin(\pi \xi)}\right)^2 & \text{if } \xi \notin \mathbb{Z}. \end{cases}
$$

Let $(b'_1, \dots, b'_K)$ be an independent copy of $(b_1, \dots, b_K)$
with associated $(B'_K, X'_K)$, and define the two-copy
$\mathrm{Geom}(\log_2 3)$ collision excess at bandwidth $U \ge 1$:

$$
\mathcal{E}_K(U) = \mathbb{E}_\theta\!\left[\mathbf{1}_{B_K = B'_K}\, F_U\!\left(\frac{X_K - X'_K}{3^K}\right)\right] - \Pr_\theta(B_K = B'_K).
$$

## 2. Proof of clauses (a) and (b): two-copy collision bridge

**Clause (a) (double-Parseval identity, monotonicity, and diagonal mass).**
Fix $K \ge 1$ and $u \in \mathbb{Z}$. By independence of $(b, b')$ and
absolute summability over $(b, b') \in \mathbb{Z}_{\ge 1}^K \times \mathbb{Z}_{\ge 1}^K$,

$$
E_K^{(\theta)}(u) = \sum_{B=K}^\infty c_K^{(\theta)}(B; u)\,\overline{c_K^{(\theta)}(B; u)} = \sum_{B=K}^\infty \mathbb{E}_\theta\!\left[\mathbf{1}_{B_K = B'_K = B}\, e\!\left(\frac{u(X'_K - X_K)}{3^K}\right)\right] = \mathbb{E}_\theta\!\left[\mathbf{1}_{B_K = B'_K}\, e\!\left(\frac{u(X_K - X'_K)}{3^K}\right)\right],
$$

where the last equality uses the exchange symmetry
$(b, b') \leftrightarrow (b', b)$. In particular
$E_K^{(\theta)}(-u) = E_K^{(\theta)}(u) \ge 0$ and
$E_K^{(\theta)}(0) = \sum_{B \ge K} \Pr_\theta(B_K = B)^2 = \Pr_\theta(B_K = B'_K)$.
Multiplying by $(1 - |u|/U)$ and summing over the finite set $|u| < U$
yields

$$
\sum_{|u| < U} \left(1 - \frac{|u|}{U}\right) E_K^{(\theta)}(u) = \mathbb{E}_\theta\!\left[\mathbf{1}_{B_K = B'_K}\, F_U\!\left(\frac{X_K - X'_K}{3^K}\right)\right].
$$

Subtracting the $u = 0$ term $\Pr_\theta(B_K = B'_K)$ and pairing $u$
with $-u$ gives

$$
\mathcal{E}_K(U) = 2 \sum_{u = 1}^{U - 1} \left(1 - \frac{u}{U}\right) E_K^{(\theta)}(u) \ge 0.
$$

For $1 \le U_1 \le U_2$, every $1 \le u < U_1$ satisfies
$1 - u/U_1 \le 1 - u/U_2$ and $E_K^{(\theta)}(u) \ge 0$, while the
additional terms $U_1 \le u < U_2$ are nonnegative, so
$\mathcal{E}_K(U_1) \le \mathcal{E}_K(U_2)$ (with $\mathcal{E}_K(1) = 0$).
On the diagonal event $\{b = b'\}$, $B_K = B'_K$, $X_K = X'_K$, and
$F_U(0) = U$; by independence across coordinates $1 \le j \le K$,

$$
\Pr_\theta(b = b') = \left(\sum_{m=1}^\infty \theta^2(1-\theta)^{2(m-1)}\right)^K = \left(\frac{\theta^2}{1 - (1-\theta)^2}\right)^K = \left(\frac{\theta}{2 - \theta}\right)^K,
$$

where $\theta/(2 - \theta) = 0.4608454206... = 2^{-1.1176451800...}$.
Thus the diagonal contributes exactly $U (\theta/(2 - \theta))^K$.

**Clause (b) (effective bridge to $\eta > \eta^*$).** Assume there exist
reals $a' > 0$, $\delta > 0$, $C > 0$, and an integer $K_* \ge 1$ such
that for every integer $K \ge K_*$,

$$
\mathcal{E}_K\bigl(\lfloor 2^{a' K} \rfloor\bigr) \le C \, 2^{-\delta K}. \tag{$\mathrm{COL}_{a', \delta}$}
$$

Put

$$
a = \min\!\left(\frac{1}{4},\; \frac{\theta a'}{4}\right) \in \left(0, \frac{1}{4}\right], \qquad \beta = \min\!\left(\frac{1}{3},\; \frac{\delta \theta}{4}\right) \in \left(0, \frac{1}{3}\right], \qquad \varepsilon_0 = \min\!\left(\frac{a}{1 - a},\; \frac{\beta}{1 - \beta}\right) > 0,
$$

and set $l_0 = \max\!\left(\lceil 2 K_* / \theta \rceil,\; \lceil \alpha / a \rceil\right)$.
Let $l \ge l_0$ and put $K_0 = \lfloor (\theta / 2) l \rfloor$. Observe
that Steps 1 and 2 of Section 3 of
[[theory/g2_divergence/L13584_tilt_free_geom_and_l2_energy_bridges/_proof|the proof of L13584]]
(the exact tilt-free duality identity, the small-$K$ tail $K \le K_0$,
the remainder replacement $e(-u w_v) \mapsto 1$, and Cauchy-Schwarz over
$B$) hold for every integer $u \ge 1$ without requiring $3 \nmid u$;
they yield

$$
|m_l(u)| \le 2^{-\gamma_0 l} + 2\pi \Omega\, u\, 2^{-\zeta l} + \frac{1}{\sqrt{\theta(2-\theta)}} \sum_{K = K_0 + 1}^l \sqrt{E_K^{(\theta)}(u)},
$$

where

$$
\gamma_0 = D_{\mathrm{KL}}\!\left(\frac{\theta}{2}\,\middle\|\,\theta\right) = 0.2946127668..., \qquad \zeta = -\log_2\!\left(1 - \frac{2\theta}{3}\right) = 0.7874178016..., \qquad \Omega = \frac{\theta}{3 - 4\theta} = 1.3247006966...
$$

Applying $(A + B + C)^2 \le 3(A^2 + B^2 + C^2)$ and Cauchy-Schwarz
$\bigl(\sum_{K = K_0 + 1}^l \sqrt{E_K^{(\theta)}(u)}\bigr)^2 \le (l - K_0)\sum_{K=K_0+1}^l E_K^{(\theta)}(u) \le l \sum_{K=K_0+1}^l E_K^{(\theta)}(u)$
gives, for every integer $u \ge 1$,

$$
|m_l(u)|^2 \le 3 \cdot 2^{-2\gamma_0 l} + 12\pi^2 \Omega^2 u^2\, 2^{-2\zeta l} + \frac{3 l}{\theta(2-\theta)} \sum_{K = K_0 + 1}^l E_K^{(\theta)}(u).
$$

Now set $U = \lceil 2^{a l + 1} \rceil \ge 2$. Every odd integer $u$
with $0 < u < 2^{a l}$ satisfies $u < U / 2$, hence
$2(1 - u / U) > 1$. Because $E_K^{(\theta)}(u) \ge 0$ for all $u$ and
there are at most $2^{a l}$ odd integers in $(0, 2^{a l})$ (each with
$u^2 < 2^{2 a l}$), summing over all odd $0 < u < 2^{a l}$ and applying
clause (a) gives

$$
\sum_{\substack{0 < u < 2^{a l} \\ u\text{ odd}}} |m_l(u)|^2 \le 3 \cdot 2^{(a - 2\gamma_0) l} + 12\pi^2 \Omega^2 \, 2^{(3 a - 2\zeta) l} + \frac{3 l}{\theta(2-\theta)} \sum_{K = K_0 + 1}^l \mathcal{E}_K(U). \tag{2.1}
$$

For every $K \in \{K_0 + 1, \dots, l\}$ and $l \ge l_0$:

1. $K \ge K_0 + 1 > (\theta / 2) l \ge K_*$, so $K \ge K_*$.
2. Since $a \le \theta a' / 4$, we have
   $a' K > (\theta a' / 2) l \ge 2 a l$. Writing
   $x = 2^{a l} \ge 2^\alpha = 3$ (as $l \ge \alpha / a$), we have
   $2^{a' K} > x^2 \ge 2x + 3 > 2x + 2$ (as $x(x - 2) \ge 3$), hence
   $\lfloor 2^{a' K} \rfloor > 2^{a' K} - 1 > 2x + 1 > \lceil 2x \rceil = U$.

By monotonicity of $\mathcal{E}_K$ (clause (a)) and
($\mathrm{COL}_{a', \delta}$),

$$
\sum_{K = K_0 + 1}^l \mathcal{E}_K(U) \le \sum_{K = K_0 + 1}^l \mathcal{E}_K\bigl(\lfloor 2^{a' K} \rfloor\bigr) \le C \sum_{K = K_0 + 1}^\infty 2^{-\delta K} = \frac{C \, 2^{-\delta(K_0 + 1)}}{1 - 2^{-\delta}} < \frac{C}{1 - 2^{-\delta}}\, 2^{-(\delta \theta / 2) l}.
$$

Using $l \cdot 2^{-r l} \le \frac{1}{e (\ln 2) r}$ for all $l \ge 1$
and $r > 0$ at $r = \delta \theta / 4$, the third term of (2.1) is at
most

$$
\frac{12 C}{e (\ln 2)\, \delta \theta^2 (2 - \theta) (1 - 2^{-\delta})} \, 2^{-(\delta\theta/4) l} \le \frac{12 C}{e (\ln 2)\, \delta \theta^2 (2 - \theta) (1 - 2^{-\delta})} \, 2^{-\beta l}.
$$

For the first two terms of (2.1), since $a \le 1/4$:

$$
2\gamma_0 - a \ge 2\gamma_0 - \frac{1}{4} = 0.33922553... > \frac{1}{3} \ge \beta, \qquad 2\zeta - 3a \ge 2\zeta - \frac{3}{4} = 0.82483560... > \frac{1}{3} \ge \beta.
$$

Therefore (2.1) establishes condition ($\mathrm{L2}_{a, \beta}$) of
`L13584` clause (a2) for all $l \ge l_0$ with the explicit constant

$$
C_2 = 3 + 12\pi^2 \Omega^2 + \frac{12 C}{e (\ln 2)\, \delta \theta^2 (2 - \theta) (1 - 2^{-\delta})}.
$$

Finally, since $a \le 1/4$ implies $\frac{a}{1 - a} \le \frac{1}{3} < \frac{1}{2}$,
`L13584` clause (a2) applies directly with
$\varepsilon_0 = \min\bigl(\frac{a}{1-a}, \frac{\beta}{1-\beta}\bigr)$
and yields an explicit constant $D_\varepsilon < \infty$ such that
$A(V) \le D_\varepsilon V^{1 - (1 + \varepsilon)\eta^*}$ for all
$V \ge 1$ and every $\varepsilon \in (0, \varepsilon_0]$. $\blacksquare$

**Remark (physical-space top-bit $L^2$ variance).** Unfolding
$\sum_{0 < |u| < U} (1 - |u|/U)|m_l(u)|^2$ directly on
$\mathbb{Z}/2^l\mathbb{Z}$ gives the analogous identity

$$
2 \sum_{u = 1}^{U - 1} \left(1 - \frac{u}{U}\right) |m_l(u)|^2 = \mathbb{E}_{x, x' \sim \mu_\theta^{\otimes 2}}\!\left[F_U\!\left(\frac{x - x'}{2^l}\right)\right] - 1,
$$

whose diagonal $\{x = x'\}$ contributes
$U(\theta^2 + (1-\theta)^2)^l = U \cdot 2^{-0.90431803... l}$. Thus
($\mathrm{L2}_{a, \beta}$) is equivalent (up to Fejer smoothing) to
exponentially decaying normalized $L^2$ variance of the top
$\approx a l$ binary digits of a $\mu_\theta$-random $l$-bit residue.

## 3. Proof of clause (c): exceptional-set Fourier bridge

Assume there exist reals $a, c \in (0, 1)$, $\gamma \ge 0$, $C_0 > 0$,
$C_E \ge 0$, and an integer $l_0 \ge 1$ such that for every integer
$l \ge l_0$ there is a subset
$E_l \subset \{u \text{ odd} : 0 < u < 2^{a l}\}$ with

$$
|E_l| \le C_E \, 2^{\gamma l}, \qquad |m_l(u)| \le C_0 \, 2^{-c l} \quad \text{for every odd } u \in (0, 2^{a l}) \setminus E_l. \tag{$\mathrm{EX}_{a, c, \gamma}$}
$$

Put $\varepsilon_1 = \min\!\left(\frac{a}{1 - a},\, c,\, \frac{1}{2}\right) > 0$.
Because $t \mapsto t/(1 + t)$ is increasing on $(0, \infty)$,

$$
\frac{\varepsilon_1}{1 + \varepsilon_1} = \min\!\left(a,\; \frac{c}{1 + c},\; \frac{1}{3}\right),
$$

so the hypothesis $\gamma < \frac{\varepsilon_1}{1 + \varepsilon_1} \eta^*$
gives $\Delta = \varepsilon_1 \eta^* - \gamma(1 + \varepsilon_1) > 0$.

Set $N_0 = \max(4,\, l_0,\, \lceil 2 / \varepsilon_1 \rceil)$. For any
integer $N \ge N_0$ and any $V \in [2^N, 2^{N + 1})$, put
$j = \lfloor \varepsilon_1 N \rfloor$. Then $2 \le j \le N / 2$ (as
$\varepsilon_1 \le 1/2$ and $N \ge 2/\varepsilon_1$), so
$L = N + 1 < N + j = M$. By Steps A and B of `L13584` clause (a2)
(using `L980` Lemmas 2 and 3) together with `L13584` clause (a1),

$$
\#G_{N + j}(V, V/3) \le z^2 2^{h(N + j)} \Psi(N + 1, N + j) \le 4 z^2 2^{h N - \eta^* j} \bigl(1 + 2 S(N + 1, N + j)\bigr),
$$

where
$S(N + 1, N + j) = \sum_{l = N + 2}^{N + j} \sum_{0 < u < 2^{l - N - 1},\, u \text{ odd}} |m_l(u)|$.
For every $l \in \{N + 2, \dots, N + j\}$:

- $l > N \ge l_0$;
- because $l - N - 1 \le j - 1 < j \le \varepsilon_1 N \le \frac{a}{1 - a} N$,
  multiplying by $(1 - a)$ gives $(1 - a)(l - N - 1) < a N < a(N + 1)$,
  and adding $a(l - N - 1)$ to both sides gives $l - N - 1 < a l$, so
  every odd $u$ in the inner sum satisfies
  $0 < u < 2^{l - N - 1} < 2^{a l}$;
- splitting the inner sum at level $l$ into $u \in E_l$ (with the
  trivial bound $|m_l(u)| \le 1$) and $u \notin E_l$ (with
  $|m_l(u)| \le C_0 2^{-c l}$ and at most $2^{l - N - 1}$ odd terms),

$$
\sum_{\substack{0 < u < 2^{l - N - 1} \\ u\text{ odd}}} |m_l(u)| \le |E_l| + C_0\, 2^{l - N - 1 - c l} \le C_E\, 2^{\gamma l} + C_0\, 2^{j - 1 - c N}.
$$

Since $j \le \varepsilon_1 N \le c N$, we have $j - 1 - c N < 0$, so
$2^{j - 1 - c N} < 1$. Summing over the $j - 1 < N$ levels
$l = N + 2, \dots, N + j$ (with
$\gamma l \le \gamma(N + j) \le \gamma(1 + \varepsilon_1) N$) gives

$$
S(N + 1, N + j) \le N\bigl(C_E\, 2^{\gamma(1 + \varepsilon_1) N} + C_0\bigr).
$$

Using $j > \varepsilon_1 N - 1$ (so
$2^{-\eta^* j} < 2^{\eta^*} 2^{-\varepsilon_1 \eta^* N}$) and
$\Delta = \varepsilon_1 \eta^* - \gamma(1 + \varepsilon_1) > 0$,

$$
\#G_{N + j}(V, V/3) \le 4 z^2 2^{\eta^*} 2^{h N - \varepsilon_1 \eta^* N} \bigl(1 + 2 C_0 N + 2 C_E N \, 2^{\gamma(1 + \varepsilon_1) N}\bigr) \le K_1 N \, 2^{(h - \Delta) N},
$$

with explicit constant $K_1 = 4 z^2 2^{\eta^*}(1 + 2 C_0 + 2 C_E)$.
For any $\delta' \in (0, \Delta)$, since
$N \cdot 2^{-(\Delta - \delta') N} \le \frac{1}{e (\ln 2)(\Delta - \delta')}$
and $2^N \le V$, we obtain $\#G_{N + j}(V, V/3) \le B_1 V^{h - \delta'}$
for all $V \ge 2^{N_0}$ with explicit
$B_1 = \frac{K_1}{e(\ln 2)(\Delta - \delta')}$. Setting
$B = \max(B_1, 2^{N_0})$ covers $3 \le V < 2^{N_0}$ (since
$\#G_0(V, V/3) \le V < 2^{N_0} \le B V^{h - \delta'}$ for $V \ge 1$ and
$h - \delta' > 0$; note $\Delta \le \varepsilon_1 \eta^* < \eta^* < h$,
so $h - \delta' > 0$). Finally, Step C of `L13584` clause (a2)
(variable-$M$ charging over powers of $3$ using `L980`'s $A(V) = 0$ for
$V < 3$ on every divergent positive orbit) gives

$$
A(V) \le \frac{B}{1 - 3^{-(h - \delta')}}\, V^{h - \delta'} = D_{\delta'}\, V^{1 - (\eta^* + \delta')} \qquad \text{for all } V \ge 1. \qquad \blacksquare
$$
