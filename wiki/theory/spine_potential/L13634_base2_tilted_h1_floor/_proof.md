---
name: theory/spine_potential/L13634_base2_tilted_h1_floor/_proof
desc: |
  Proof of L13634: Terras bijection lower bounds on F_(k,b)(z), exact
  three-branch Legendre transform Phi(q; w) with reflection symmetry, uniform
  Lagrangian lower bound Floor_2^(tilt)(a_0) >= Floor_2(a_0) (strict except at
  a_0 = 2p_0 - 1), global strict monotonicity in a_0, and continuous 256-bit
  flint.arb dyadic certifications across all w in [0, 1].
tags: []
sources: []
created: 2026-12-07T12:19:40Z
updated: 2026-12-09T08:21:24Z
---

# theory/spine_potential/L13634_base2_tilted_h1_floor/_proof

[[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|..]]

***

## Proof of clause (a): universal lower bound and Legendre transform

### Step 1: Lower bound $F_{k,b}(z) \ge F^{\mathrm{lb}}(z; w)$

Fix integers $b \ge 1$, $k \ge 1$ ($w = 1 - 1/k \in [0, 1]$), and real
$z > 0$. By induction on $0 \le j \le b$, for all $y, m \in \mathbb{Z}$,

$$
T^j(y + m 2^b) = T^j(y) + 3^{a_j(y)} m 2^{b - j}
$$

(immediate at $j = 0$; if it holds at $j < b$, then $b - j \ge 1$ gives
$T^j(y + m 2^b) \equiv T^j(y) \pmod 2$, so applying $x \mapsto x/2$ or
$(3x + 1)/2$ preserves the identity at $j + 1$). Hence the first $b$
parity bits $(T^j(y) \bmod 2)_{j=0}^{b-1}$ are well-defined on
$\mathbb{Z}/2^b\mathbb{Z}$. For $0 \le y_1 < y_2 < 2^b$, writing
$y_2 - y_1 = 2^r u$ with $0 \le r < b$ and $u$ odd yields
$T^r(y_2) - T^r(y_1) = 3^{a_r(y_1)} u \equiv 1 \pmod 2$, so the parity-vector
map $\mathbb{Z}/2^b\mathbb{Z} \to \{0, 1\}^b$ is injective and hence
bijective (Terras 1976). Therefore, for every real $t > 0$,

$$
\sum_{y \in \mathbb{Z}/2^b\mathbb{Z}} t^{a_b(y)}
= \sum_{v \in \{0, 1\}^b} t^{|v|_1} = (1 + t)^b.
$$

Let $\Gamma(d) := \sum_{y \bmod 2^b} z^{a_b(y) + a_b(y + d)} \ge 0$, so
$A_{k,b}(z) = \sum_{d \bmod 2^b} \Gamma(d)^k$.

1. *Diagonal term ($d = 0$):* dropping all $d \ne 0$ terms gives
   $$
   A_{k,b}(z) \ge \Gamma(0)^k = \left(\sum_{y \bmod 2^b} (z^2)^{a_b(y)}\right)^k
   = (1 + z^2)^{k b}.
   $$
   Taking $\frac{1}{2 k b}\log_2(\cdot)$ gives
   $F_{k,b}(z) \ge \frac{1}{2}\log_2(1 + z^2)$.

2. *Mean-shift Hölder bound:* summing $\Gamma(d)$ over all $2^b$ shifts
   $d \in \mathbb{Z}/2^b\mathbb{Z}$ gives
   $$
   \sum_{d \bmod 2^b} \Gamma(d)
   = \left(\sum_{y \bmod 2^b} z^{a_b(y)}\right)^2 = (1 + z)^{2 b}.
   $$
   By Hölder's inequality (power mean on $2^b$ nonnegative terms),
   $$
   A_{k,b}(z) = \sum_{d \bmod 2^b} \Gamma(d)^k
   \ge 2^{-b(k - 1)} \left(\sum_{d \bmod 2^b} \Gamma(d)\right)^k
   = 2^{-b(k - 1)} (1 + z)^{2 k b}.
   $$
   Taking $\frac{1}{2 k b}\log_2(\cdot)$ yields
   $F_{k,b}(z) \ge \log_2(1 + z) - \frac{k - 1}{2 k} = \log_2(1 + z) - \frac{w}{2}$.

Combining both inequalities proves $F_{k,b}(z) \ge F^{\mathrm{lb}}(z; w)$.

### Step 2: Exact closed form and symmetry of $\Phi(q; w)$

First observe the reflection symmetry on $(0, 1) \times [0, 1]$. For every
$q \in (0, 1)$, $w \in [0, 1]$, and $z > 0$, substituting $z \mapsto 1/z$
gives

$$
\log_2(1 + 1/z) - \frac{w}{2} - (1 - q)\log_2(1/z)
= \log_2(1 + z) - \frac{w}{2} - q\log_2 z
$$

and

$$
\frac{1}{2}\log_2(1 + 1/z^2) - (1 - q)\log_2(1/z)
= \frac{1}{2}\log_2(1 + z^2) - q\log_2 z.
$$

Thus $F^{\mathrm{lb}}(1/z; w) - (1 - q)\log_2(1/z) = F^{\mathrm{lb}}(z; w) - q\log_2 z$
for all $z > 0$, so taking the infimum over $z > 0$ yields
$\Phi(q; w) = \Phi(1 - q; w)$.

At $q = 1/2$, both $g_1(z) := \log_2(1 + z) - \frac{w}{2} - \frac{1}{2}\log_2 z$
and $g_2(z) := \frac{1}{2}\log_2(1 + z^2) - \frac{1}{2}\log_2 z$ are even
and strictly convex functions of $u = \ln z$, so both attain their unique
minimum at $z = 1$, with $g_1(1) = 1 - w/2$ and $g_2(1) = 1/2 \le 1 - w/2$.
Hence $\Phi(1/2; w) = \max(g_1(1), g_2(1)) = 1 - w/2$ for every
$w \in [0, 1]$.

Now fix $q \in (0, 1/2)$ and $w \in [0, 1]$. Put
$g_1(z) := \log_2(1 + z) - \frac{w}{2} - q \log_2 z$ and
$g_2(z) := \frac{1}{2}\log_2(1 + z^2) - q \log_2 z$ for $z > 0$, so
$\Phi(q; w) = \inf_{z > 0} \max(g_1(z), g_2(z))$.

In logarithmic coordinates $u = \ln z \in \mathbb{R}$, both
$u \mapsto g_1(e^u)$ and $u \mapsto g_2(e^u)$ are strictly convex and tend
to $+\infty$ as $u \to \pm\infty$:

- $g_1'(z) = \frac{1}{\ln 2}\bigl(\frac{1}{1+z} - \frac{q}{z}\bigr) = 0$
  uniquely at $z_1 = \frac{q}{1 - q} \in (0, 1)$, with minimum value
  $$
  g_1(z_1) = -\log_2(1 - q) - \frac{w}{2} - q \log_2\!\left(\frac{q}{1 - q}\right)
  = H_2(q) - \frac{w}{2}.
  $$
- $g_2'(z) = \frac{1}{\ln 2}\bigl(\frac{z}{1 + z^2} - \frac{q}{z}\bigr) = 0$
  uniquely at $z_2 = \sqrt{\frac{q}{1 - q}} = \sqrt{z_1} \in (z_1, 1)$,
  with minimum value
  $$
  g_2(z_2) = -\frac{1}{2}\log_2(1 - q) - \frac{q}{2}\log_2\!\left(\frac{q}{1 - q}\right)
  = \frac{1}{2} H_2(q).
  $$

Check the ordering of $g_1$ and $g_2$:

- At $w = 0$: $(1 + z)^2 > 1 + z^2$ for all $z > 0$, so $g_1 > g_2$
  everywhere and $\Phi(q; 0) = g_1(z_1) = H_2(q)$.
- At $w = 1$: $(1 + z)^2 \le 2(1 + z^2)$ for all $z > 0$, so $g_1 \le g_2$
  everywhere and $\Phi(q; 1) = g_2(z_2) = \frac{1}{2} H_2(q)$.
- For $w \in (0, 1)$, put $c_w := 2^w - 1 \in (0, 1)$. Then
  $$
  g_1(z) \ge g_2(z)
  \iff (1 + z)^2 \ge 2^w(1 + z^2)
  \iff c_w z^2 - 2 z + c_w \le 0.
  $$
  The quadratic $c_w z^2 - 2 z + c_w$ has two reciprocal positive roots
  $z_c(w) := \frac{1 - \sqrt{1 - c_w^2}}{c_w} = \frac{c_w}{1 + \sqrt{1 - c_w^2}} \in (0, 1)$
  and $1/z_c(w) > 1$. Hence $g_1(z) \ge g_2(z)$ on $[z_c(w), 1/z_c(w)]$ and
  $g_2(z) \ge g_1(z)$ on $(0, z_c(w)] \cup [1/z_c(w), \infty)$.

Since $z_1 < z_2 < 1 < 1/z_c(w)$, the unimodal function
$m(z) := \max(g_1(z), g_2(z))$ (strictly convex in $\ln z$) attains its
unique minimum at:

- $z_1$ when $z_c(w) \le z_1$, giving $\Phi(q; w) = g_1(z_1) = H_2(q) - w/2$;
- $z_2$ when $z_c(w) \ge z_2$, giving $\Phi(q; w) = g_2(z_2) = \frac{1}{2} H_2(q)$;
- the crossing point $z_c(w)$ when $z_1 < z_c(w) < z_2$ (since $g_2$ is
  strictly decreasing on $(0, z_c(w)]$ while $g_1$ is strictly increasing
  on $[z_c(w), \infty)$), giving
  $\Phi(q; w) = g_2(z_c(w)) = \frac{1}{2}\log_2(1 + z_c(w)^2) - q \log_2 z_c(w)$.

This establishes clause (a). Note also that for every fixed $q \in (0, 1)$
and $z > 0$, $w \mapsto F^{\mathrm{lb}}(z; w) = \max\bigl(\log_2(1 + z) - \frac{w}{2},\, \frac{1}{2}\log_2(1 + z^2)\bigr)$
is non-increasing and $\frac{1}{2}$-Lipschitz in $w \in [0, 1]$ uniformly in
$z > 0$ (since $|\max(a - w_1/2, b) - \max(a - w_2/2, b)| \le \frac{1}{2}|w_1 - w_2|$).
Taking the infimum over $z > 0$ therefore yields a non-increasing,
$\frac{1}{2}$-Lipschitz (hence continuous) function $w \mapsto \Phi(q; w)$ on
$[0, 1]$, satisfying $|\Phi(q; w_1) - \Phi(q; w_2)| \le \frac{1}{2}|w_1 - w_2|$.

## Proof of clause (b): universal tilted `H1` floor and monotonicity

Fix $a_0 \in (0, p_0)$ (so $q_0 = (p_0 - a_0)/(1 - a_0) \in (0, p_0) \subset (0, 1)$),
$L > 1$ ($g_L = 2(1 - 1/L)$), $b \ge 1$, a finite tilt menu
$\mathcal{Z} \subset (0, \infty)$, and a nonempty order menu
$\mathcal{K} \subset \mathbb{Z}_{\ge 1} \cup \{\infty\}$. For every
$k \in \mathcal{K}$ with $w := 1 - 1/k \in [0, 1]$ ($1/\infty = 0$):

1. *Convexity chord bound $\Phi(q_0; w) \le (1 - w/2) H_2(q_0)$:* In
   logarithmic coordinates $u = \ln z \in \mathbb{R}$, both
   $(u, w) \mapsto \log_2(1 + e^u) - \frac{w}{2} - q_0 u / \ln 2$ and
   $(u, w) \mapsto \frac{1}{2}\log_2(1 + e^{2u}) - q_0 u / \ln 2$ are
   jointly convex on $\mathbb{R} \times [0, 1]$. Their pointwise maximum
   $(u, w) \mapsto F^{\mathrm{lb}}(e^u; w) - q_0 u / \ln 2$ is therefore
   jointly convex, and its partial infimum
   $\Phi(q_0; w) = \inf_{u \in \mathbb{R}} [F^{\mathrm{lb}}(e^u; w) - q_0 u / \ln 2]$
   is convex in $w \in [0, 1]$. By clause (a) (and reflection symmetry),
   $\Phi(q_0; 0) = H_2(q_0)$ and $\Phi(q_0; 1) = \frac{1}{2} H_2(q_0)$
   for every $q_0 \in (0, 1)$, so convexity on $[0, 1]$ gives
   $$
   \Phi(q_0; w) \le (1 - w)\Phi(q_0; 0) + w \Phi(q_0; 1)
   = \left(1 - \frac{w}{2}\right) H_2(q_0) \qquad \text{for every } w \in [0, 1].
   $$

2. Therefore, for every $k \in \mathcal{K}$ (with $w = 1 - 1/k \in [0, 1]$):
   - If $k = \infty$ ($w = 1$), by definition
     $S_\infty(a_0, p_0) = \frac{1}{2}(1 - a_0) H_2(q_0) = (1 - a_0)\Phi(q_0; 1)$.
   - If $k \in \mathcal{K} \cap \mathbb{Z}_{\ge 1}$ ($w = 1 - 1/k \in [0, 1)$),
     the entropy branch satisfies
     $(1 - a_0)\frac{k + 1}{2 k} H_2(q_0) = (1 - a_0)\bigl(1 - \frac{w}{2}\bigr) H_2(q_0) \ge (1 - a_0)\Phi(q_0; w)$
     by Step 1, and for every available $z \in \mathcal{Z}$ clause (a) gives
     $(1 - a_0) F_{k,b}(z) - (p_0 - a_0)\log_2 z = (1 - a_0)\bigl[F_{k,b}(z) - q_0 \log_2 z\bigr] \ge (1 - a_0)\Phi(q_0; w)$
     (at $k = 1$, $A_{1,b}(z) = (1 + z)^{2 b}$ gives $F_{1,b}(z) = \log_2(1 + z)$
     and hence $(1 - a_0) F_{1,b}(z) - (p_0 - a_0)\log_2 z \ge (1 - a_0) H_2(q_0)$
     for every $z > 0$, so $S_1(a_0, p_0) = (1 - a_0) H_2(q_0)$).

   Hence $S_k(a_0, p_0) \ge (1 - a_0)\Phi(q_0; w)$ for every
   $k \in \mathcal{K}$ (including when $\mathcal{Z} = \emptyset$, where
   only the entropy branch enters).

3. Put $\ell_* := \frac{1}{2}\mathrm{Floor}_2^{\mathrm{tilt}}(a_0) \ge 0$.
   By definition of $\mathrm{Floor}_2^{\mathrm{tilt}}(a_0)$, every
   $w \in [0, 1]$ satisfies $(1 - a_0)\Phi(q_0; w) \ge \ell_*(2 - w)$, and
   hence $(1 - a_0)\Phi(q_0; w) + \ell_* w \ge 2 \ell_* = \mathrm{Floor}_2^{\mathrm{tilt}}(a_0)$.
   Since $\mathcal{K}$ is nonempty, evaluating the supremum defining
   $V_{g_L}(a_0, p_0)$ at $\ell = \ell_*$ yields
   $$
   L\, V_{g_L}(a_0, p_0)
   \ge L \left(\inf_{k \in \mathcal{K}} \bigl[S_k(a_0, p_0) + \ell_*(1 - 1/k)\bigr] - \ell_* g_L\right)
   \ge L \left(2 \ell_* - \ell_* \cdot 2\left(1 - \frac{1}{L}\right)\right)
   = 2 \ell_* = \mathrm{Floor}_2^{\mathrm{tilt}}(a_0).
   $$

4. *Comparison with $\mathrm{Floor}_2(a_0)$:* Put
   $a_* := 2 p_0 - 1 = 2\log_3 2 - 1 \in (0, p_0)$.
   - *Equality at $a_0 = a_*$:* Here $q_0 = 1/2$, $H_2(1/2) = 1$, and
     $\Phi(1/2; w) = 1 - w/2$ for every $w \in [0, 1]$, so
     $$
     \frac{2(1 - a_*)\Phi(1/2; w)}{2 - w} = 1 - a_* = 2(1 - p_0)
     = \frac{(1 - a_*) H_2(1/2)}{2 - H_2(1/2)} = \mathrm{Floor}_2(a_*)
     $$
     identically in $w \in [0, 1]$, giving
     $\mathrm{Floor}_2^{\mathrm{tilt}}(a_*) = \mathrm{Floor}_2(a_*)$.
   - *Strict inequality for $a_0 \in (0, p_0) \setminus \{a_*\}$:* Here
     $q_0 \ne 1/2$, so $\tilde{q}_0 := \min(q_0, 1 - q_0)$ lies in
     $(0, 1/2)$, with $\Phi(q_0; w) = \Phi(\tilde{q}_0; w)$ and
     $H_2(q_0) = H_2(\tilde{q}_0)$ by symmetry. For every $w \in [0, 1]$,
     clause (a) gives
     $\Phi(\tilde{q}_0; w) \ge \max\bigl(H_2(\tilde{q}_0) - \frac{w}{2},\; \frac{1}{2} H_2(\tilde{q}_0)\bigr)$,
     so
     $$
     \frac{2(1 - a_0)\Phi(\tilde{q}_0; w)}{2 - w}
     \ge \frac{2(1 - a_0)\max\bigl(H_2(\tilde{q}_0) - w/2,\; H_2(\tilde{q}_0)/2\bigr)}{2 - w}.
     $$
     As a function of $w \in [0, 1]$,
     $\frac{2(H_2(\tilde{q}_0) - w/2)}{2 - w} = 1 - \frac{2(1 - H_2(\tilde{q}_0))}{2 - w}$
     is strictly decreasing (since $H_2(\tilde{q}_0) < 1$), while
     $\frac{H_2(\tilde{q}_0)}{2 - w}$ is strictly increasing; the two
     branches meet uniquely at $w_0 := H_2(\tilde{q}_0) \in (0, 1)$ with
     common value $\frac{H_2(\tilde{q}_0)}{2 - H_2(\tilde{q}_0)} = \frac{\mathrm{Floor}_2(a_0)}{1 - a_0}$.
     Hence every $w \ne w_0$ satisfies
     $\frac{2(1 - a_0)\Phi(q_0; w)}{2 - w} > \mathrm{Floor}_2(a_0)$. At
     $w = w_0 = H_2(\tilde{q}_0)$, with $z_1 = \tilde{q}_0/(1 - \tilde{q}_0)$,
     $z_2 = \sqrt{z_1}$, and $g_1, g_2$ formed at $\tilde{q}_0 \in (0, 1/2)$:
     - $g_1(z_1) = H_2(\tilde{q}_0) - \frac{w_0}{2} = \frac{1}{2} H_2(\tilde{q}_0) = g_2(z_2) < g_2(z_1)$
       strictly (since $z_1 < z_2$ and $z_2$ is the unique minimizer of $g_2$),
       which forces $z_c(w_0) > z_1$;
     - by strict concavity of $\log_2$ (Jensen's inequality on $\tilde{q}_0 \in (0, 1/2)$),
       $$
       \frac{1}{2} H_2(\tilde{q}_0)
       = \tilde{q}_0 \log_2\!\frac{1}{\sqrt{\tilde{q}_0}} + (1 - \tilde{q}_0)\log_2\!\frac{1}{\sqrt{1 - \tilde{q}_0}}
       < \log_2\bigl(\sqrt{\tilde{q}_0} + \sqrt{1 - \tilde{q}_0}\bigr),
       $$
       so
       $w_0 = H_2(\tilde{q}_0) < 2\log_2(\sqrt{\tilde{q}_0} + \sqrt{1 - \tilde{q}_0}) = \log_2\frac{(1 + z_2)^2}{1 + z_2^2}$,
       which is equivalent to $g_1(z_2) > g_2(z_2)$ and forces $z_c(w_0) < z_2$.

     Thus $z_1 < z_c(w_0) < z_2$, whence
     $\Phi(q_0; w_0) = \Phi(\tilde{q}_0; w_0) = g_2(z_c(w_0)) > g_2(z_2) = \frac{1}{2} H_2(q_0)$
     strictly and
     $\frac{2(1 - a_0)\Phi(q_0; w_0)}{2 - w_0} > \mathrm{Floor}_2(a_0)$.
     Since $\frac{2(1 - a_0)\Phi(q_0; w)}{2 - w} > \mathrm{Floor}_2(a_0)$
     at every point of the compact interval $[0, 1]$ and is continuous in
     $w$, its infimum satisfies
     $\mathrm{Floor}_2^{\mathrm{tilt}}(a_0) > \mathrm{Floor}_2(a_0)$.

5. *Global continuity and strict monotonicity in $a_0 \in (0, p_0)$:*
   For $a_0 \in (0, p_0)$, we have
   $1 - q_0(a_0) = \frac{1 - p_0}{1 - a_0}$, so
   $1 - a_0 = \frac{1 - p_0}{1 - q_0}$ and
   $$
   (1 - a_0)\Phi(q_0; w)
   = (1 - p_0)\inf_{z > 0} \frac{F^{\mathrm{lb}}(z; w) - q_0 \log_2 z}{1 - q_0}.
   $$
   For every fixed $z > 0$ and $w \in [0, 1]$, we have
   $F^{\mathrm{lb}}(z; w) \ge \frac{1}{2}\log_2(1 + z^2) > \log_2 z$, so
   $$
   \frac{F^{\mathrm{lb}}(z; w) - q \log_2 z}{1 - q}
   = \log_2 z + \frac{F^{\mathrm{lb}}(z; w) - \log_2 z}{1 - q}
   $$
   is strictly increasing in $q \in (0, 1)$. Moreover, for every
   $q \in (0, 1)$ and $w \in [0, 1]$, the function
   $u \mapsto F^{\mathrm{lb}}(e^u; w) - q u / \ln 2$ is strictly convex
   and coercive on $\mathbb{R}$, so its unique minimizer $z^*(q, w) > 0$
   is attained; since $z^*(q, w)$ lies between the two branch minimizers
   $q/(1 - q)$ and $\sqrt{q/(1 - q)}$, on any compact subinterval
   $[q_{\min}, q_{\max}] \subset (0, 1)$, $z^*(q, w)$ stays inside the compact
   interval $[\min(q_{\min}/(1 - q_{\min}),\, 1),\, \max(q_{\max}/(1 - q_{\max}),\, 1)]$
   (the convex hull of $q_{\min}/(1 - q_{\min})$, $q_{\max}/(1 - q_{\max})$,
   and $1$), whence $(q, w) \mapsto \Phi(q; w)$ is
   jointly continuous on $(0, 1) \times [0, 1]$. Given
   $0 < a_0 < a_0' < p_0$, we have $0 < q_0' < q_0 < p_0 < 1$ where
   $q_0 = q_0(a_0)$ and $q_0' = q_0(a_0')$. Evaluating the infimum for
   $q_0'$ at the attained minimizer $z^* := z^*(q_0, w)$ yields
   $$
   \frac{\Phi(q_0'; w)}{1 - q_0'}
   \le \frac{F^{\mathrm{lb}}(z^*; w) - q_0' \log_2 z^*}{1 - q_0'}
   < \frac{F^{\mathrm{lb}}(z^*; w) - q_0 \log_2 z^*}{1 - q_0}
   = \frac{\Phi(q_0; w)}{1 - q_0}.
   $$
   Multiplying by $\frac{2(1 - p_0)}{2 - w} > 0$ shows that
   $(a_0, w) \mapsto \frac{2(1 - a_0)\Phi(q_0(a_0); w)}{2 - w}$ is jointly
   continuous on $(0, p_0) \times [0, 1]$ and strictly decreasing in $a_0$
   for every $w \in [0, 1]$. Taking the minimum over compact $w \in [0, 1]$
   yields a continuous, strictly decreasing function
   $\mathrm{Floor}_2^{\mathrm{tilt}}(a_0)$ on $(0, p_0)$.

## Proof of clause (c): continuous 256-bit `flint.arb` certification

To certify $\mathrm{Floor}_2^{\mathrm{tilt}}(a_0) > \mathrm{lb}$ for a
given rational $a_0 \in (0, p_0)$ and rational $\mathrm{lb} > 0$, put
$\ell_* := \mathrm{lb}/2$. Because $\Phi(q_0; w)$ is non-increasing in $w$
and $\ell_*(2 - w)$ is strictly decreasing in $w$, on any subinterval
$[w_-, w_+] \subset [0, 1]$ the inequality

$$
(1 - a_0)\Phi(q_0; w_+) > \ell_*(2 - w_-)
$$

implies $(1 - a_0)\Phi(q_0; w) \ge (1 - a_0)\Phi(q_0; w_+) > \ell_*(2 - w_-) \ge \ell_*(2 - w)$
for every $w \in [w_-, w_+]$. Covering $[0, 1]$ by adaptive dyadic
subintervals and verifying this strict inequality in 256-bit `flint.arb`
on every subinterval certifies $\mathrm{Floor}_2^{\mathrm{tilt}}(a_0) > \mathrm{lb}$
across all $w \in [0, 1]$. Evaluating
$\frac{2(1 - a_0)\Phi(q_0; w_{\mathrm{wit}})}{2 - w_{\mathrm{wit}}}$ at
one explicit rational witness $w_{\mathrm{wit}} \in (0, 1)$ in 256-bit
`flint.arb` certifies the strict upper bound
$\mathrm{Floor}_2^{\mathrm{tilt}}(a_0) < \mathrm{ub}$.

Running `evidence/main.py` executes these adaptive dyadic covers and
witness checks in 256-bit `flint.arb`:

| $a_0$ | Certified $(\mathrm{lb}, \mathrm{ub})$ | Dyadic $w$-intervals | Upper witness $w_{\mathrm{wit}}$ | Witness value |
| ---: | --- | ---: | ---: | ---: |
| $2/5$ | $(0.55673219, 0.55673220)$ | $15{,}488$ | $93419/100000$ | $0.5567321985\dots$ |
| $173/400$ | $(0.50000007, 0.50000008)$ | $17{,}921$ | $89649/100000$ | $0.5000000777\dots$ |
| $43250004/10^8$ | $(1/2, 0.50000002)$ | $24{,}511$ | $89649/100000$ | $0.5000000044\dots$ |
| $43250005/10^8$ | $< 1/2$ (upper witness) | — | $89649/100000$ | $< 0.499999987 < 1/2$ |
| $89/200$ | $(0.47666934, 0.47666935)$ | $18{,}464$ | $2199/2500$ | $0.4766693477\dots$ |

Since $\mathrm{Floor}_2^{\mathrm{tilt}}(43250004/10^8) > 1/2 > \mathrm{Floor}_2^{\mathrm{tilt}}(43250005/10^8)$
and $\mathrm{Floor}_2^{\mathrm{tilt}}$ is continuous and strictly
decreasing on $(0, p_0)$ by clause (b), the unique root $a_{\mathrm{tilt}}^*$
lies strictly inside $(0.43250004, 0.43250005)$. Consequently, for every
$a_0 \in (0, 43250004/10^8]$, strict monotonicity gives
$\mathrm{Floor}_2^{\mathrm{tilt}}(a_0) \ge \mathrm{Floor}_2^{\mathrm{tilt}}(43250004/10^8) > 1/2$,
so clause (b) yields $L V_{g_L}(a_0, p_0) \ge \mathrm{Floor}_2^{\mathrm{tilt}}(a_0) > 1/2$
for every $L > 1$, $b \ge 1$, finite $\mathcal{Z} \subset (0, \infty)$, and
nonempty $\mathcal{K} \subset \mathbb{Z}_{\ge 1} \cup \{\infty\}$. This
completes the proof of clause (c). $\square$
