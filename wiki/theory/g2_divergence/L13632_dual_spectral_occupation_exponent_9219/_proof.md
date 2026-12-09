---
name: theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_proof
desc: |
  Proof of L13632: simultaneous finite-block existence for the 273-pair
  Base-2 (L13630) and 11-pair Base-3 (L13631) spectral menus, exact-integer
  Lagrangian dual certification over 2810 multiplier intervals and 4000
  density cells at L = 44/25 giving R_bar = 523769205109/10^12 and
  nu < 9219/10000, orbit-charging induction via L13533 + L13609, and
  corollaries (a)-(f) plus L13496 remark.
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_proof

[[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|..]]

***

## Overview and parameters

Set $\alpha := \log_2 3$ and fix the exact rational parameters

$$
L = \frac{44}{25}, \qquad
g_L = 2\left(1 - \frac{1}{L}\right) = \frac{19}{22}, \qquad
p_0 = \frac{63092}{100000} = \frac{15773}{25000}, \qquad
e = 10^{-6}, \qquad
\beta = \frac{9219}{10000}, \qquad
\eta = \frac{781}{10000}.
$$

In 256-bit ball arithmetic (`evidence/main.py`), $\alpha$ satisfies
$\alpha_{\mathrm{lo}} < \alpha < \alpha_{\mathrm{up}}$ where

$$
\alpha_{\mathrm{lo}} = \frac{1584962500721}{10^{12}}, \qquad
\alpha_{\mathrm{up}} = \frac{1584962500722}{10^{12}},
$$

and the following elementary rational inequalities hold:

$$
\alpha_{\mathrm{up}} p_0 < 1, \qquad
\frac{9}{10} < \rho_0 := 1 - L(1 - \alpha_{\mathrm{up}} p_0) < 1, \qquad
2 \alpha_{\mathrm{lo}} \cdot \frac{8}{25} > 1, \qquad
\alpha_{\mathrm{up}} \cdot \frac{8}{25} < 1, \qquad
\frac{1}{g_L} = \frac{22}{19} < \frac{6}{5}.
$$

Fix the finite set of $13$ moment orders

$$
\mathcal{K}_{\mathrm{fin}} = \{2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 24, 32, 48\},
\qquad
\mathcal{K} = \{1\} \cup \mathcal{K}_{\mathrm{fin}} \cup \{\infty\}.
$$

## Step 1: Simultaneous finite-block Base-2 and Base-3 spectral menus

### Lemma 1.1 (Base-2 spectral menu and finite $b_2$)

Let $\mathcal{Z}_2$ be the 21-point rational tilt set

$$
\mathcal{Z}_2 = \left\{
\frac{1}{2}, \frac{3}{4}, 1, \frac{6}{5}, \frac{5}{4}, \frac{13}{10},
\frac{33}{25}, \frac{27}{20}, \frac{69}{50}, \frac{7}{5}, \frac{29}{20},
\frac{3}{2}, \frac{8}{5}, \frac{17}{10}, \frac{7}{4}, \frac{9}{5},
\frac{19}{10}, 2, \frac{11}{5}, \frac{5}{2}, 3
\right\}.
$$

For each of the $273$ pairs $(k, z) \in \mathcal{K}_{\mathrm{fin}} \times \mathcal{Z}_2$,
run [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]]
clause (c) at level $d = 9$ on the $64$ active-hull pairs
$\{4, 5, 6, 8, 12, 16, 24, 32\} \times \{33/25, 27/20, 69/50, 7/5, 17/10, 9/5, 19/10, 2\}$
and at level $d = 8$ on the remaining $209$ pairs. Each pair yields a
zero-float certified integer pair $(p_R, q_R)$ ($q_R = 10^6$) and a
256-bit `flint.arb` upper bound $\overline{F}_2(k, z) \in 10^{-12}\mathbb{Z}$
satisfying

$$
\overline{F}_2(k, z) \ge \frac{1}{2}\log_2\!\left(\frac{p_R}{v^2 q_R}\right) + 10^{-8}
\ge \limsup_{b \to \infty} F_{k,b}(z) + 10^{-8}.
$$

*Proof.* For each $(k, z)$, `L13630` clause (c) guarantees
$\limsup_{b \to \infty} F_{k,b}(z) \le \frac{1}{2}\log_2(p_R/(v^2 q_R))$,
and clause (b.2) with $\varepsilon = 10^{-8}$ supplies an explicit
$b_0(k, z)$ such that $F_{k,b}(z) < \overline{F}_2(k, z)$ for every
$b \ge b_0(k, z)$. Setting
$b_2 := \max_{(k, z) \in \mathcal{K}_{\mathrm{fin}} \times \mathcal{Z}_2} b_0(k, z) < \infty$
yields a single finite integer $b_2 \ge 1$ such that
$F_{k, b_2}(z) < \overline{F}_2(k, z)$ holds simultaneously across all
$273$ pairs. $\square$

### Lemma 1.2 (Base-3 spectral menu and finite $b_3$)

Let $\mathcal{Y}_3$ be the $11$-pair Base-3 menu $(k, y, d)$ given by:

- $k = 2$: $(17/50, 6)$, $(9/25, 6)$, $(19/50, 6)$, $(21/50, 5)$;
- $k = 3$: $(9/25, 6)$, $(3/8, 6)$, $(39/100, 6)$, $(21/50, 5)$;
- $k = 4$: $(2/5, 6)$, $(41/100, 6)$, $(21/50, 6)$.

For each $(k, y, d) \in \mathcal{Y}_3$,
[[theory/spine_potential/L13631_base3_spectral_transfer_operator/_index|L13631]]
clause (c) certifies in zero-FFT exact integer arithmetic (`int64` for
$k = 2$, 2-limb 72-bit for $k = 3$, 3-limb 84-bit for $k = 4$, all with
pre-operation overflow guards) a positive integer $p_R$ ($q_R = 10^8$) and
an integer-scaled upper bound $\overline{F}_3(k, y) \in 10^{-12}\mathbb{Z}$
satisfying

$$
\overline{F}_3(k, y) \ge \log_2\!\left(\frac{y}{1 - y}\right) +
\frac{1}{2}\log_2\!\left(\frac{p_R}{q_R}\right) + 10^{-8}
\ge \limsup_{a \to \infty} F_{k,a}^{(3)}(y) + 10^{-8}.
$$

| $k$ | $y$ | $d$ | $p_R$ ($q_R = 10^8$) | $3^{k-1}(p_R/q_R)^k$ | $10^{12}\overline{F}_3(k, y)$ |
|---:|---:|---:|---:|---:|---:|
| 2 | $17/50$ | 6 | 58553455 | 1.028552 | $-1343018165164$ |
| 2 | $9/25$ | 6 | 58198092 | 1.016105 | $-1220553108122$ |
| 2 | $19/50$ | 6 | 58009151 | 1.009518 | $-1099092582017$ |
| 2 | $21/50$ | 5 | 57878579 | 1.004979 | $-860112858729$ |
| 3 | $9/25$ | 6 | 49194541 | 1.071503 | $-1341789919979$ |
| 3 | $3/8$ | 6 | 48680790 | 1.038282 | $-1256253341340$ |
| 3 | $39/100$ | 6 | 48440973 | 1.023013 | $-1168185234278$ |
| 3 | $21/50$ | 5 | 48316989 | 1.015178 | $-990362333724$ |
| 4 | $2/5$ | 6 | 44390428 | 1.048386 | $-1170802228770$ |
| 4 | $41/100$ | 6 | 44172269 | 1.027928 | $-1114484611538$ |
| 4 | $21/50$ | 6 | 44068086 | 1.018264 | $-1056760490941$ |

*Proof.* By `L13631` clause (b.2) with $\varepsilon = 10^{-8}$, each of
the $11$ triples has an explicit $a_0(k, y)$ such that
$F_{k,a}^{(3)}(y) < \overline{F}_3(k, y)$ for all $a \ge a_0(k, y)$.
Setting $b_3 := \max_{(k, y, d) \in \mathcal{Y}_3} a_0(k, y) < \infty$
yields a single finite integer $b_3 \ge 1$ where all $11$ bounds hold
simultaneously. $\square$

## Step 2: Exact integer dual certification

Plug the finite block lengths $b_2, b_3$ and finite menus $\mathcal{Z}_2$,
$\mathcal{Y}_3$, $\mathcal{K}$ into
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
Clause (c) augmented by
[[theory/spine_potential/L13609_base3_dual_submultiplicative_moments/_index|L13609]]
Clause (e). For each $k \in \mathcal{K}_{\mathrm{fin}}$, let
$\mathcal{Y}_3(k) := \{y : \exists d,\; (k, y, d) \in \mathcal{Y}_3\}$
(empty for $k \ge 5$). For every $k \in \mathcal{K}_{\mathrm{fin}}$ and
$p \in [0, 1]$, taking the minimum over the entropy branch and all
available Base-2 and Base-3 tilt branches gives

$$
S_k^{\mathrm{dual}}(p) \le \min\!\Bigl(
\Bigl\{\frac{k + 1}{2 k} H_2(p)\Bigr\}
\cup \bigl\{\overline{F}_2(k, z) - p \log_2 z : z \in \mathcal{Z}_2\bigr\}
\cup \bigl\{p \overline{F}_3(k, y) - \log_2 y : y \in \mathcal{Y}_3(k)\bigr\}
\Bigr).
$$

By Corollary 5.2 of `L13533` (and `L13609` clause (e)),
$R_L^{\mathrm{dual}}(p_0) = \sup_{0 \le \ell \le 1/g_L} [\Psi_\ell^{\mathrm{dual}}(p_0) - \ell g_L]$
(since $0 \le \psi_\ell^{\mathrm{dual}}(p) \le H_2(p) \le 1$, prices
$\ell > 1/g_L$ give at most $0$ and may be left out). Because every
profile $\pi = \{(m_i, p_i)\}$ of mean $\sum m_i p_i \ge p_0$ and every
$\mu \ge 0$ satisfy
$\sum m_i \psi_\ell^{\mathrm{dual}}(p_i) \le \sup_{p \in [0, 1]} [\psi_\ell^{\mathrm{dual}}(p) + \mu p] - \mu p_0$,
weak duality yields

$$
R_L^{\mathrm{dual}}(p_0) \le \sup_{0 \le \ell \le 1/g_L} \inf_{\mu \ge 0}
\left(\sup_{p \in [0, 1]} \bigl[\psi_\ell^{\mathrm{dual}}(p) + \mu p\bigr] - \mu p_0 - \ell g_L\right),
$$

where $\psi_\ell^{\mathrm{dual}}(p) = \min_{k \in \mathcal{K}} \bigl[(1 - \omega(p)) H_2(p) + \omega(p) S_k^{\mathrm{dual}}(p) + \ell c(p)\omega(p)(1 - 1/k)\bigr]$,
$c(p) = \max(1, \alpha p)$, and $\omega(p) = \min(1, 2\alpha p)$, with
$[0, 1/g_L] \subset [0, 6/5]$.

### Proposition 2.1 (Certified dual rate at $L = 44/25$)

With $U = 10^{12}$, $N = 4000$ density cells $I_i = [i/N, (i+1)/N]$
($0 \le i < N$, splitting cleanly at $1280/4000 = 8/25$, where
$2\alpha_{\mathrm{lo}} (8/25) > 1$ guarantees $\omega(p) \equiv 1$ on
$[8/25, 1]$), and a contiguous 5-zone exact rational partition of $[0, 6/5]$
into $2810$ multiplier intervals $[\ell_-, \ell_+]$ (step $1/500$ on
$[0, 9/25]$ and $[27/50, 6/5]$, step $1/5000$ on $[9/25, 11/25]$ and
$[12/25, 27/50]$, step $1/40000$ on $[11/25, 12/25]$), every interval
$[\ell_-, \ell_+]$ admits a rational slope $\mu \in 10^{-5}\mathbb{Z}_{\ge 0}$
certifying in exact 64-bit integer arithmetic:

$$
R_{44/25}^{\mathrm{dual}}\!\left(\frac{15773}{25000}\right)
\le \overline{R} := \frac{523769205109}{10^{12}} = 0.523769205109,
$$

with maximum attained on $[\ell_-, \ell_+] = [3709/8000, 9273/20000]$ at
$\mu = 44029/100000$ and maximum intermediate integer magnitude
$30{,}429{,}695{,}051{,}361{,}678 \ll 2^{63} - 1$. Consequently,

$$
\nu := L(\overline{R} + e)
= \frac{44}{25} \cdot \left(\frac{523769205109}{10^{12}} + \frac{1}{10^6}\right)
= \frac{5761472256199}{6250000000000}
= 0.92183556099184 < \frac{9219}{10000} = \beta.
$$

*Proof.* On every low-density cell $I_i \subset [0, 8/25]$ ($i < 1280$),
monotone bounds on $H_2$, $\omega(p)$, and $\mu p$ bound
$\min(H_2(p) + \mu p, (1 - \omega(p)/2) H_2(p) + \ell \omega(p) + \mu p)$
upper-soundly using $k \in \{1, \infty\}$. On every unit-$\omega$ cell
$I_i = [a_i, b_i] \subset [8/25, 1]$ ($i \ge 1280$), both the Base-2
branch $\overline{F}_2(k, z) + (\mu - \log_2 z) p + \ell_+(1 - 1/k) c(p)$
and the Base-3 branch $(-\log_2 y) + (\mu + \overline{F}_3(k, y)) p + \ell_+(1 - 1/k) c(p)$
are convex functions of $p$ (sum of an affine function and a nonnegative
multiple of the convex function $c(p) = \max(1, \alpha p)$). Hence each
branch attains its maximum over $I_i = [a_i, b_i]$ at one of the two
endpoints $a_i$ or $b_i$. Replacing $\log_2 z$ by its 256-bit `flint.arb`
$10^{-12}$-floor, $-\log_2 y$ by its $10^{-12}$-ceiling, and $c(p)$ by
$\bar{c}(p) = \max(1, \alpha_{\mathrm{up}} p)$ rounded up in $10^{-12}$
units yields an exact integer upper bound on
$\sup_{p \in [0, 1]} [\psi_\ell^{\mathrm{dual}}(p) + \mu p] - \mu p_0 - \ell_- g_L$
valid for every $\ell \in [\ell_-, \ell_+]$. Taking the maximum over all
$2810$ intervals yields $\overline{R} = 523769205109 / 10^{12}$ and
$\nu = 5761472256199/6250000000000 < 9219/10000$ (margin
$\beta - \nu = 6.443900816 \times 10^{-5} > 0$). $\square$

## Step 3: Orbit charging and proof of clauses (a)–(f)

Let $h_0$ be the (non-effective) threshold returned by `L13533` Clause (c)
and `L13609` Clause (e) for the finite parameters $(b_2, b_3, \mathcal{Z}_2, \mathcal{Y}_3, \mathcal{K}, L, e)$.
For every integer $h \ge h_0$ and $q = \lfloor L h \rfloor$, the count of
integers $x \in [0, 2^h)$ with odd-step count $a_q(x) \ge p_0 q$ is at
most $2^{q(\overline{R} + e)} \le 2^{\nu h}$.

Let $x_0, x_1, \dots, x_M$ be any finite list of pairwise distinct positive
integers with $x_{i+1} = T(x_i)$. Put
$N(h) := \#\{0 \le i \le M : x_i < 2^h\}$. Fix any integer $h \ge h_1$,
where $h_1 \ge \max(h_0, 200)$ is chosen large enough that
$q = \lfloor (44/25) h \rfloor$ satisfies $2 q \le 2^{\nu h}$,
$\rho_0 h + 2 < h$, and
$q + 2^{\nu h} + 2^{\beta(\rho_0 h + 2) + 1} \le C_1 2^{\beta h}$ for a
single constant $C_1 \ge 2^{h_1}$ independent of the orbit (possible since
$\nu < \beta$ and $\rho_0 < 1$).

Partition $\{i \in [0, M] : x_i < 2^h\}$ into four classes:

1. *Terminal steps ($i > M - q$):* at most $q$ indices.
2. *High-density steps ($i \le M - q$ and $a_q(x_i) \ge p_0 q$):* since the
   $x_i$ are pairwise distinct in $[1, 2^h)$, at most $2^{\nu h}$ indices.
3. *Early drop below $2^{9h/10}$:* if some $0 \le r < q$ has
   $x_{i+r} < 2^{9h/10}$, charge $i$ to the value $x_{i+r}$; each value
   below $2^{9h/10}$ is charged by at most $q$ indices, giving at most
   $q\, N(\lceil 9h/10 \rceil)$ indices.
4. *Remaining low-density steps ($i \le M - q$, $a_q(x_i) < p_0 q$, and
   $x_{i+r} \ge 2^{9h/10}$ for all $0 \le r < q$):* along the $q$ steps,
   each odd step satisfies $T(x) = \frac{3}{2} x (1 + 1/(3x)) \le \frac{3}{2} x \exp(2^{-9h/10}/3)$,
   so
   $$
   x_{i+q}
   \le x_i \cdot 2^{-q} \cdot 3^{a_q(x_i)} \exp\!\left(\frac{q}{3 \cdot 2^{9h/10}}\right)
   < 2^h \cdot 2^{-(1 - \alpha_{\mathrm{up}} p_0) q} \cdot 2
   \le 2^{\rho_0 h + 2}.
   $$
   Charging $i$ injectively to $i + q$ gives at most
   $N(\lceil \rho_0 h + 2 \rceil)$ indices.

Summing the four classes yields, for every $h \ge h_1$,

$$
N(h) \le q + 2^{\nu h} + q\, N(\lceil 9h/10 \rceil) + N(\lceil \rho_0 h + 2 \rceil).
$$

Choose $h_2 \ge h_1$ so that for every $h \ge h_2$,
$\lceil \rho_0 h + 2 \rceil < h$,
$2^{\beta(\lceil \rho_0 h + 2 \rceil - h)} + q\, 2^{\beta(\lceil 9h/10 \rceil - h)} + (q + 2^{\nu h}) 2^{-\beta h} \le 1$,
and put $C_0 := 2^{h_2}$. Strong induction on $h \ge 0$ then proves
$N(h) \le C_0 2^{\beta h}$ for all $h \ge 0$: the base cases $h < h_2$
follow from $N(h) \le 2^h \le 2^{h_2} \le C_0 2^{\beta h}$, and for
$h \ge h_2$ the inductive hypothesis gives

$$
N(h) \le C_0 2^{\beta h}\Bigl(
2^{\beta(\lceil \rho_0 h + 2 \rceil - h)} +
q\, 2^{\beta(\lceil 9h/10 \rceil - h)} +
C_0^{-1} (q + 2^{\nu h}) 2^{-\beta h}
\Bigr) \le C_0 2^{\beta h}.
$$

For any real $V \ge 1$, letting $h = \lfloor \log_2 V \rfloor + 1$ gives
$V < 2^h \le 2 V$, so
$\#\{0 \le i \le M : x_i \le V\} \le N(h) \le C_0 2^{\beta h} \le (C_0 2^\beta) V^\beta$.
Setting $C := C_0 2^\beta$ proves **clause (a)**.

- **Clause (b):** every divergent positive $T$-orbit visits every integer
  at most once; applying clause (a) to the initial segment up to the last
  visit to $[1, V]$ gives $A(V) \le C V^\beta = C V^{1 - \eta}$.
- **Clause (c):** for any window $x_s, \dots, x_{s+N}$ with maximum
  $V = \max_{s \le t \le s+N} x_t$, all $N + 1$ distinct values lie in
  $[1, V]$, so $N + 1 \le C V^\beta$, i.e., $V \ge ((N + 1)/C)^{1/\beta}$
  with $\frac{1}{\beta} = \frac{10000}{9219} = 1.0847163466\dots > \frac{13}{12} = 1.0833333333\dots$
  (since $10000 \cdot 12 = 120000 > 119847 = 13 \cdot 9219$).
- **Clause (d):** dyadic summation over $x_t \in [2^j, 2^{j+1})$ ($j \ge 0$)
  gives for any $s > \beta$,
  $$
  \sum_{t \ge 0} x_t^{-s}
  \le \sum_{j=0}^\infty A(2^{j+1}) 2^{-j s}
  \le C 2^\beta \sum_{j=0}^\infty 2^{-j(s - \beta)}
  = \frac{C 2^\beta}{1 - 2^{-(s - \beta)}}.
  $$
  At $s = 12/13$, $12 \cdot 10000 = 120000 > 119847 = 13 \cdot 9219$, so
  $12/13 > \beta$.
- **Clause (e):** a positive $T$-cycle of period $P$ is a pairwise-distinct
  $T$-segment of length $P - 1$, so clauses (a) and (c) apply directly.
- **Clause (f):** substituting clause (a) with exponent
  $\theta = \beta = 9219/10000$ into
  [[theory/spine_potential/paid_excursion/L12950_entropy_visit_bound/_index|L12950]]
  gives $\Pi_m(H) \ge (1/\beta - 1) \log(H + 1) - c_m = (781/9219)\log(H + 1) - c_m$,
  with $\frac{781}{9219} = 0.0847163466\dots > \frac{1}{12} = 0.0833333333\dots$
  (since $781 \cdot 12 = 9372 > 9219$).

Finally, for the comparison remark with `L13496`,
$\frac{\eta^2}{1 - \eta} = \frac{781^2}{10000 \cdot 9219} = \frac{609961}{92190000} = 0.0066163466\dots > \frac{1}{152} = 0.0065789473\dots$
(since $609961 \cdot 152 = 92714072 > 92190000$). $\square$
