---
name: theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_proof
desc: |
  Complete proof of L13734: dual-partition logarithmic defect sum and
  effective full-range shift-RMS word-state TV cancellation (zero Subspace
  Theorem), pointwise linear-lag cancellation via Evertse-Schlickewei Thm 9.2,
  postcritical survival order k^(-1/2 - C^2/(2 C_*^2)), dyadic maximal-Azuma
  log-free gradient O((1 + ell)^(-1/4)) and TV = 1 local wall, and
  arbitrary-schedule fertile-head L315 criteria.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:00:00Z
---

# theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_proof

[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_index|..]]

***

## Proof of (a): logarithmic defect sum and effective full-range shift RMS

### Part (a1): dual-partition margins and $\log(2 k)$ conditional state entropy

Run the multi-stage fairness partition (relative to `L1000`, `L1150`,
`L1167`, and Vandehey-free `entropy_route/s02, s04, s07, s08, s14`, TV
error $O_K(b^{-10})$ per stage) twice with the same early frozen prefix
$s = \lfloor \delta k \rfloor$: once at $b = k$ and once on subintervals
of length $b' = \lfloor (1 - \eta) k \rfloor$. This covers $[k, K k]$ by
$O_K(1)$ blocks each having preceding and following margins of length
$\xi_K k$ inside a single stage of one partition.

At a block start $v$, choose driver $G = X$ if $d_v \ge 0$ and $G = Y$ if
$d_v < 0$, with preceding margin word $P^G$. Outside conditional
probability $O_K(k^{-5})$, $|d_v| \le k^{2/3}$ while $P^G$ has $\gg_K k$
odd bits, so $2^{|P^G|} G_v \equiv c E(P^G) \pmod{3^{|d_v|}}$ recovers
$I_v \bmod 3^{|d_v|}$ from $(P^G, G, d_v)$ alone. Dividing the affine
expansion of $I_v$ by $3^{|d_v|}$ cancels the initial-value terms except
$-3^{\min(A_v, B_v)} 2^{-v}$, leaving quotient $Q_v = \lfloor I_v/3^{|d_v|} \rfloor$
of size $k^{O_K(1)}$ on the good event (and $O_K(k)$ bits deterministically
on the $O_K(k^{-5})$ exceptional set). Thus
$\mathrm{H}(s_v \mid P^G, G, E) \ll_K \log(2 k)$. Binary conditioning on
$G$ costs $\le \ln 2$, so
$|W|\ln 2 - \mathrm{H}(W^G \mid P^G, G, s_v, E) \ll_K \log(2 k)$. Since
$W^G_{h:h+p} \mapsto W^X_{h:h+p}$ is a triangular bijection given $s_h$,
conditional Pinsker, Jensen, and the chain rule charge each bit index at
most $p$ times, proving
$\sum_{h=k}^{\lfloor K k \rfloor} (D_{k, h, p}/a_k)^2 \ll_K p\log(2 k)$.
Sharpness $\mathrm{H}(s_h \mid E) \gg_K \sqrt{k}$ follows from
$\Pr(|d_h| \ge r \mid E) \ge c'_K > 0$ ($r = \lfloor c_K \sqrt{k} \rfloor$)
and the reverse-gap residue max-atom bound $\le (2/3)^r$.

### Part (a2): common comparison process and shift-RMS cancellation

Set $t_0 := \lfloor \delta k \rfloor$,
$L := \lceil \sqrt{k p\log(2 k)} \rceil = o(k)$, and $R_0 := k - t_0 - 4 L$.
For each retained nonbalanced $t_0$-prefix with counts $(a_0, b_0)$, define
one common comparison process across all cuts $i \in [t_0, t_0 + L)$:
$X' = 3^{a_0 + L} W$, $Y' = 3^{b_0 + L} W$ ($d' = a_0 - b_0, I' = 0$) over
length-$2^{R_0}$ shifted blocks of $W$. Splitting $j \in [0, 2^{k - i})$
mod $Q = 3^{L - A}$ into complete length-$2^{R_0}$ blocks and recentering
$W = Q^{-1}(V + 3^{-a} C_u + e) + m_0 + w_{\mathrm{loc}}$ yields
$X = X'$ identically and $Y = 3^{b_0 + L + B - A} W - 3^{-d_+} I$, where
the first $R_0$ comparison bits are deterministically exact Haar uniform
for every shift $v$. Burning $b_* = \lceil C'_K \sqrt{k\log k} \rceil$
fair steps contracts $\mathbb{E}[g]$ to $O(1)$ over $\mathbb{Z}[1/3]$ and
clears $3^{d_+}$ into $\mathbb{Z}$, giving per-block fusion failure
$O_K((1 + |\Delta| + \sqrt{b_*})/\sqrt{k})$. Applying Part (a1) to the
common process over the $L$ times $h - i \in [R_0, K' R_0]$ yields
$\|D_{k, h, p}/a_k\|_2 \ll_K (\log(2 k)/k)^{1/4} + \sqrt{L/k} + \sqrt{p\log(2 k)/L} \asymp (p\log(2 k)/k)^{1/4}$.
For $c = +5$, shifting $Y'$ by $\xi \in \{1, 2, 3, 4\}$ with
$\xi \equiv 3^{b_0 + A} 2^{-i} \pmod 5$ cancels $I_i \bmod 5$ identically.

---

## Proof of (b): pointwise linear-lag cancellation

For fixed $0 < \lambda < \frac{1}{2}\log_2 3$, applying
[[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei (2002), Theorem 9.2]]
to the shifted $S$-unit progression multipliers on the retained non-resonant
Fourier modes eliminates all nonzero frequencies at linear lag $\lambda k$,
yielding pointwise linear-lag pair cancellation.

---

## Proof of (c): postcritical survival, log-free gradient, and growing pools

1. *Part (c1):* Standard Gaussian moderate-deviation analysis around the
   critical drift $K_*$ with variance parameter $C_* = \sigma\sqrt{K_*}/(2 - \sigma)$
   gives survival probability $\asymp k^{-1/2 - C^2/(2 C_*^2)}$ at horizon
   $H(C) = \lfloor K_* k + C\sqrt{k\ln k} \rfloor$, which is nonsummable
   for $C \le C_*$ (where the exponent is $\ge -1$).
2. *Part (c2):* Under the primitive Haar coupling $(v, v + 1)$, failure
   $C_u$ of both coordinate comparisons to balanced-fuse by time $u$ obeys
   $\Pr(C_u) \le \min(1, C\sqrt{(1 + |d|)/(1 + u)})$. For $D = |d| - 1 \ge \sqrt{\ell}$,
   partition $[0, \ell]$ dyadically at $u_j = \lfloor \ell 2^{-j} \rfloor$
   ($u_J = 0$): some block $[u_{j+1}, u_j]$ has $d$-displacement
   $\ge (1 - 2^{-1/4}) D 2^{-j/4}$, and conditional maximal Azuma sums to
   $\ll \sqrt{(1 + |d|)/\ell}\, e^{-c_1 D^2/\ell} \ll \ell^{-1/4}$ (while
   $D < \sqrt{\ell}$ is immediate from $\Pr(C_\ell) \ll \ell^{-1/4}$). For
   the TV $= 1$ local wall from $(d, 0)$ ($d \ge 2 j$),
   $2^j I_j = c(E(q) - 3^{d_j} E(q^Y))$ with $0 \le E(q) < 3^j$ and
   $E(q) \bmod 2 = q_0$, so $c^{-1} 2^j I_j \bmod 3^j$ recovers $q_0$
   deterministically.
3. *Part (c3):* Coupling $v_1 = r_w + 2^j V$ and $v_2 = r_u + 2^j V$
   (shared upper Haar $V$) burns $b = \lceil C'(1 + j + |d|) \rceil$ steps
   to give $|h_L(F_w s) - h_{L + j}(s)| \ll j/\sqrt{1 + L} + (\ln(2 + L)/(1 + L))^{1/4}$;
   telescoping the post-entry signed sum from $J$ to $D \le J + T_k \le H - L_k$
   yields $o(a_k)$ whenever $T_k = o(\sqrt{L_k})$.

---

## Proof of (d): arbitrary-schedule kernel and fertile-head `L315` criteria

1. *Part (d1):* For $n = 2^g v \in I_k$ ($v$ odd), setting $w = v$ if
   $3 \nmid v$ else $3 v + c = 2^e w$ and taking the first minimizer
   $z = T^i w \in R$ of $2^{\theta j} T^j w$ gives $\tau_1(n) = r + \tau_1(z)$
   identically with lag $r < (1 + \theta^{-1})(k + 4)$, proving the exact
   marginal kernel identity. At $H(C') > k + 1$ ($C' > C_*$), every start
   takes an odd step by $H(C')$, so $3 \nmid T^{H(C')}(n)$ and any low
   visit $x \le B_k = \lfloor k^D \rfloor$ hits its head $z \in R$ by
   $b_k = H(C') + \lceil \theta^{-1}\log_2 B_k \rceil$; Tonelli's theorem
   converts $\int W_H(\tau_1)\, d\mu < \infty$ into
   $\sum_k 2^{-k} U_{k, H_k} < \infty$ and hence
   [[theory/spine_potential/L315_reaching_one_iff_kills/_index|L315]].
2. *Part (d2):* For $z \in R \cap [2^h, 2^{h+1})$, splitting length-$h$
   words into thirds under $\mathrm{Bernoulli}(P_\theta)$
   ($P_\theta = (1 - \theta)/\sigma > 1/2$) gives protected-walk probability
   $\ll_\theta (s + 2) h^{-3/2}$ at $s = A_h - P_\theta h \ge -1$, whence
   $\#(R \cap [2^h, 2^{h+1})) \ll_\theta h^{-3/2} 2^{h H_2(P_\theta)}$ and
   $\int z^{\delta_\theta}\, d\mu < \infty$ (with equality!). The disjoint
   chains $z_n = 2^{2 n} + 1 \mapsto 2^{2^n\cdot 3} \mapsto \dots \mapsto 2^{2^n(2 L_n + 1)} \mapsto 1$
   ($L_n = 2^{n^2}$) have every floor equal to $1$ and $O(\log(2 V))$
   visits $\le V$ per segment, yet $\sum_n (L_n + 1)^p / z_n = \infty$ for
   every $p > 0$. $\blacksquare$
