---
name: theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_proof
desc: |
  Complete proof of L13768: single-hop bootstrap across all four clearance
  normalizations, strict positivity of difference exponents k' = d_0 - d_1
  and l = L_0 - L_1, oddness and nonvanishing of J = 2^l m_1^2 - 3^(k') m_0 m_2,
  raw divisibility contradiction at c_* = 0.56, Place-3 Pade contradictions
  on the difference master at c_* = 0.58 (prime-free) and c_* = 0.60 (BKLNW
  Cor 2.1 + Schoenfeld 1976 Thm 6* only), and continuous-model carry
  compression analysis.
tags: []
sources: []
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_proof

[[theory/g1_tower/L13768_two_hop_differencing_wall_bridge_through_three_fifths/_index|..]]

***

Clauses `(a)` and `(b)` are 100% zero-import and prime-free (Clause `(b)`
consumes only the zero-import Padé master inequality
[[theory/g1_tower/L13767_hypergeometric_pade_kummer_divisor_and_w1_w4_one_sided_headroom/_index|L13767(a1)]]).
Clause `(c)` consumes `L13767(a1)` together with **only**
[[../library/broadbent_kadiri_lumley_ng_wilk_2021_explicit_bounds_theta/corollary_2_1|BKLNW (2021) Corollary 2.1]]
and
[[../library/schoenfeld_1976_sharper_bounds_chebyshev/theorem_6_star|Schoenfeld (1976) Theorem 6*]]
(Rosser–Schoenfeld 1975 and BKLNW Table 14 are not used). Throughout,
$\log$ denotes $\log_2$ and $\theta := \log_2 3 = 1.5849625007...$.

## Step 1. Single-hop bootstrap and uniform conversion across all four normalizations

Put $a := 10^{-4}$, $s := 1.5847$, $t := 1.5852$, $b := 0.5401 t = 0.85616652$,
$\varepsilon := 10^{-11}$, and $p := (1 - c_* - 0.0001) s$.

On each ordinary hop $2^{L_i} m_{i+1} = 3^{d_i} m_i + 2^{g_i} - 1$
($i = 0, 1$, $L_i = g_i + d_{i+1}$, $d_{i+1} \ge 1$), the relative carry
satisfies $\rho_i := \frac{2^{g_i} - 1}{2^{L_i} m_{i+1}} = (1 - 2^{-g_i}) 2^{-h_{i+1}} < 2^{-d_{i+1}} \le 1/2$,
so $e_i := -\log(1 - \rho_i) \in (0, 1)$ unconditionally. Taking base-$2$
logarithms yields

$$
L_i = \theta d_i + H_i - H_{i+1} + e_i. \tag{1}
$$

Using $H_{i+1} \le a d_{i+1} \le a L_i$ and $H_i \ge 0, e_i > 0$ gives
$(1 + a) L_i > \theta d_i$, hence before touching $g_i$ we already have the
lower ratio bound

$$
\frac{L_i}{d_i} > \frac{\theta}{1 + a} = 1.584804... > 1.5847 = s \qquad (i = 0, 1).
$$

Now check the upper bound on $g_0$ under every one of the four clearance
normalizations. From (1), both alternative denominators satisfy
$\theta d_0 \le \theta d_0 + H_0 = Z_{\mathrm{card}, 0} = L_0 + H_1 - e_0 < L_0 + H_1 \le (1 + a) L_0$.
Because $g_0 - \log(2^{g_0} - 1) \le 1$ for every $g_0 \ge 1$, every one of
the four normalizations yields $g_0 \le c_* (1 + a) L_0 + 1$. Since
$c_* \le 0.60$, this forces
$d_1 = L_0 - g_0 \ge (1 - 0.60(1 + a)) L_0 - 1 > 0.39994 \cdot 1.5847 d_0 - 1 > 0.6337 d_0 > 6.3 \times 10^{11} > 10^{11}$
(using $d_0 \ge 10^{12}$), and consequently both $d_i, L_i > 10^{11}$ for
$i = 0, 1$.

At scale $L_i > 10^{11}$, we have $1 / L_i < 10^{-11} = \varepsilon$, so (1)
and $H_i \le a d_i \le (a / s) L_i$ place both alternative denominators
$D_i \in \{\theta d_i, Z_{\mathrm{card}, i}\}$ inside

$$
\frac{D_i}{L_i} \in \left[1 - \frac{a}{s} - \varepsilon,\; 1 + a\right].
$$

Because $0.46(1 - a/s - \varepsilon) > 0.4599$ and
$c_*(1 + a) + \varepsilon < c_* + 0.0001$, all four normalizations convert
uniformly to

$$
0.4599 \le \frac{g_i}{L_i} \le c_* + 0.0001 \qquad (i = 0, 1). \tag{2}
$$

Moreover, (1) gives $L_i / d_i \le \theta + a + \varepsilon < 1.5852 = t$.

## Step 2. Strict positivity of difference exponents and odd nonzero carry $J$

From (2) and $s < L_i / d_i < t$, since $d_{i+1} = L_i - g_i$, we obtain

$$
p = (1 - c_* - 0.0001) s \le \frac{d_{i+1}}{d_i} \le 0.5401 t = b < 1 \qquad (i = 0, 1).
$$

In particular, both exponent differences are strictly positive:

$$
k' := d_0 - d_1 \ge (1 - b) d_0 > 0.143 d_0 > 0, \qquad
l := L_0 - L_1 \in [l_- d_0,\; l_+ d_0],
$$

where $l_- := s - t b = 0.22750483... > 0.22$ and $l_+ := t - s p$. Thus
$l > 2.275 \times 10^{11}$ and $N := \lfloor l/3 \rfloor \ge 7.58 \times 10^{10}$.

Eliminating $3^{d_1} m_1$ between the two hop equations
$2^{L_0} m_1 = 3^{d_0} m_0 + 2^{g_0} - 1$ and
$2^{L_1} m_2 = 3^{d_1} m_1 + 2^{g_1} - 1$ via
$X := 2^l m_1^2$ and $Y := 3^{k'} m_0 m_2$ gives $X(1 - \rho_0) = Y(1 - \rho_1)$,
so the integer difference

$$
J := 2^l m_1^2 - 3^{k'} m_0 m_2 = X - Y
$$

satisfies $|J| \le \max(X \rho_0, Y \rho_1)$. Crucially, because $l > 0$
while $m_0, m_2$ are odd, $X = 2^l m_1^2$ is **even** and
$Y = 3^{k'} m_0 m_2$ is **odd**; therefore **$J$ is odd**, guaranteeing
$J \ne 0$ (and $|J| \ge 1$) automatically regardless of sign!

Using $\log X = l + 2 H_1$, $\log Y = \log X + e_0 - e_1$ (with $|e_0 - e_1| < 1$),
$H_1 \le a d_1 < a d_0$, and $\rho_i < 2^{-d_{i+1}} \le 2^{-d_2} \le 2^{-p^2 d_0}$
(as $d_1 \ge d_2 \ge p^2 d_0$), we obtain

$$
0 \le \log |J| < l + 2 a d_0 + 1 - p^2 d_0 \le l - w d_0, \qquad
w := p^2 - 2 a - \varepsilon. \tag{3}
$$

Subtracting (1) for $i = 1$ from (1) for $i = 0$ and using
$H_0 + H_2 \le 2 a d_0$ and $e_0 - e_1 < 1$ gives the exponent comparison

$$
\theta k' = l - H_0 + 2 H_1 - H_2 - (e_0 - e_1) \ge l - 2 a d_0 - 1 \ge l - (2 a + \varepsilon) d_0. \tag{4}
$$

## Step 3. Proof of Clauses (a), (b), and (c)

### Clause (a): $c_* = 0.56$ (divisibility alone, zero-import)

Direct rational arithmetic (`evidence/main.py`) certifies
$w = 0.48576169... > 0.48049052... = l_+$ (exact slack
$w - l_+ = 0.0052711689... > 0.00527$). Since $l \le l_+ d_0$, (3) forces
$\log |J| < (l_+ - w) d_0 < 0$, contradicting odd $|J| \ge 1$.

### Clauses (b) and (c): $c_* = 0.58$ and $c_* = 0.60$ (Place-3 Padé on the difference master)

Rewrite $J = 2^l m_1^2 - 3^{k'} m_0 m_2$ as the single signed master equation

$$
3^{k'} (m_0 m_2) + J = 2^l m_1^2,
$$

with reduced exponent $l$, active target cofactor $b_{\mathrm{new}} = m_1^2$
($\log b_{\mathrm{new}} = 2 H_1 \le 2 a d_0$), and nonzero signed carry
$J \ne 0$. Note that `L13767(a1)`'s Place-3 master inequality requires no
coprimality on $(m_0 m_2, m_1^2, J)$ and holds for either sign of $J \ne 0$.
Put $N := \lfloor l/3 \rfloor$, so $N/l \in [1/3 - \varepsilon / l_-, 1/3]$
and $N \ge 7.5 \times 10^{10} > 6.25 \times 10^7 > 2000$. Dividing
`L13767(a1)`'s master inequality
$\min(\theta k', D N) \le \max(2 H_1 + P N, \log |J| + Q N)$ by $l$ and
substituting (3)–(4) yields

$$
T := \min\left(1 - \frac{2 a + \varepsilon}{l_-},\; D\left(\frac{1}{3} - \frac{\varepsilon}{l_-}\right)\right)
\le \max\left(\frac{2 a}{l_-} + \frac{P}{3},\; 1 - \frac{w}{l_+} + \frac{Q}{3}\right). \tag{5}
$$

In 256-bit `flint.arb`, `evidence/main.py` certifies that **both** right
branches of (5) lie strictly below $T$:

- **Clause (b) ($c_* = 0.58$, prime-free):** Place-3 row `(13/25, 21/50)` at
  $N_0 = 2000$ ($\sigma = 0$, zero primes) gives $T = 0.992714846...$ versus
  Branch 1 $= 0.990456007...$ (slack $0.0022588389... > 0.00225$) and
  Branch 2 $= 0.925668170...$ (slack $0.0670466756... > 0.06704$).
- **Clause (c) ($c_* = 0.60$, BKLNW Corollary 2.1 + Schoenfeld 1976 Theorem 6\* ONLY):**
  Place-3 row `(3/5, 9/25)` with ONLY cells satisfying
  $u N_0 \ge 1{,}155{,}901$ (zero Rosser–Schoenfeld 1975 cells!) gives at
  $N_0 = 6.25 \times 10^7$ ($34$ Schoenfeld cells) $T = 0.999120897...$
  versus Branch 1 $= 0.981962208...$ (slack $0.0171586890... > 0.01715$) and
  Branch 2 $= 0.870991976...$ (slack $0.1281289210... > 0.12812$), and at
  the realized scale $N_0 = 7.5 \times 10^{10}$ ($48$ Schoenfeld cells)
  $T = 0.999120897...$ versus Branch 1 $= 0.981611331...$ (slack
  $0.0175095659... > 0.01750$) and Branch 2 $= 0.870641131...$ (slack
  $0.1284797664... > 0.12847$).

In both cases (5) is contradicted, completing the proof. $\square$

## Step 4. Continuous-model carry-compression mechanism

In the zero-bank continuous model with constant clearance $g_i / L_i = c$,
$d_{i+1} / d_i = r := (1 - c)\theta$ and $l / d_0 = \theta(1 - r)$. Raw
divisibility $\log |J| \lesssim l - d_2 = [\theta(1 - r) - r^2] d_0$ closes
the problem precisely when $r^2 > \theta(1 - r)$, i.e.,
$c < 1 - \frac{-\theta + \sqrt{\theta^2 + 4\theta}}{2\theta} = 0.5614214185...$.
At $c = 0.60$, $r = 0.4 \theta = 0.6339850002...$, so $r^2 < \theta(1 - r)$
and raw divisibility stops, yet the difference master's relative carry
exponent is only $1 - \frac{r^2}{\theta(1 - r)} = 0.3071486132... < 0.32$,
comfortably inside the Place-3 Padé range ($\le 0.43834$). By contrast,
direct positive composition $2^{L_0 + L_1} m_2 = 3^{d_0 + d_1} m_0 + (3^{d_1} c_0 + 2^{L_0} c_1)$
produces relative carry $(1 + 0.60 r)/(1 + r) = 0.8448002888... > 0.60$,
worsening the clearance rather than compressing it.
