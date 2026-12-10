---
name: theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/_proof
desc: |
  Complete zero-import proof of L13766: true-trough local master equations,
  signed two-hop determinant and four unnormalized quadrant margins, 32-state
  1.46 ordinary-clock transport, small-cofactor recurrence and A<=1/50 plus
  monotone A<=1/4 divergence kills, mixed-stretch two-hop test, H1 clock
  bands, L13755(a3) >23% floor, W1-W4 / paired / jitter local floors, and
  self-contained dyadic-shell summability removing Evertse from L13748(a) for
  B < 1.6622868846... .
tags: []
sources: []
created: 2026-12-10T07:15:48Z
updated: 2026-12-10T07:15:48Z
---

# theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/_proof

[[theory/g1_tower/L13766_zero_import_small_cofactor_divergence_kill_and_h1_bank_floors/_index|..]]

***

Every clause of `L13766` is completely zero-import, prime-free, and
Padé-free, and uses no cyclicity hypothesis. Throughout, all logarithms are
base $2$ unless written $\ln$, $\theta := \log_2 3 = 1.5849625007...$,
$\beta := \theta - 1$, $k := \beta/\theta$, and $U := 317/200 > \theta$.

## 1. Local integer equations, clock correspondence, and the four exact margins

Under the shortcut map $T$, an **ordinary start** $x$ (first odd state of a
maximal odd run) has $x + 1 = 2^d m$ with $d \ge 1$ and $m \ge 1$ odd,
$H := \log_2 m$, $h := d + H = \log_2(x + 1)$, and $\alpha := H/h$. After
$d$ odd shortcut steps the even exit is $3^d m - 1$; after
$g := v_2(3^d m - 1) \ge 1$ even steps the next ordinary start
$x' = (3^d m - 1)/2^g$ has $x' + 1 = 2^{d'} m'$, giving the exact ordinary
hop identity

$$
2^{g + d'} m' = 3^d m + 2^g - 1. \tag{1}
$$

A **true trough** is an ordinary start with $d \ge 2$ (equivalently
$x \equiv 3 \pmod 4$). A depth-one ordinary start has $x \equiv 1 \pmod 4$,
so its next Syracuse step contracts. Label the ordinary starts of a finite
orbit segment in order and let $b_0 < b_1 < \dots < b_N$ be the indices of
its true troughs. Starting from a true trough $x$ of depth $d \ge 2$, set
$u := d - 1 \ge 1$; exactly $u$ Syracuse rises reach the odd peak
$p + 1 = 2 \cdot 3^u m$, followed by $v \ge 1$ Syracuse contractions with
exponents $e_j \ge 2$ ($1 \le j \le v$) down to the next true trough $y$
(with $y + 1 = 2^{d'} m'$). Between consecutive true troughs $b_k$ and
$b_{k+1}$, there are exactly $b_{k+1} - b_k - 1$ intermediate depth-one
ordinary starts, each executing one Syracuse contraction, plus the initial
contraction from the peak $p \equiv 1 \pmod 4$; hence
$v_k = b_{k+1} - b_k$ identically.

Put $S := \sum_{j=1}^v e_j \ge 2v$, $M := u + v = d - 1 + v$, and
$L := d' - 1 + S$. Define $I_0 = S_0 = 0$, $I_{j+1} = 3 I_j + 2^{S_j}$, and
$S_{j+1} = S_j + e_j$. Inducting on $2^{e_j} x_{j+1} = 3 x_j + 1$ gives
$2^S y = 3^v p + I_v$, with $0 < I_v$ and $3^v + I_v \le 2^S$ (since
$3 \cdot 2^{S_j} + 2^{S_j} \le 2^{S_j + e_j} = 2^{S_{j+1}}$). Substituting
$p = 2 \cdot 3^u m - 1$ and $y = 2^{d'} m' - 1$ yields

$$
2^L m' = 3^M m + c, \qquad 2c = 2^S - 3^v + I_v, \qquad 0 < c < 2^S. \tag{2}
$$

Define the target-relative carry $\rho := c / (2^L m')$,
$R := 1 / (1 - \rho)$, and $e := \log_2 R = -\log_2(1 - \rho)$. Since
$3^v / 2^S \le (3/4)^v \le 3/4$, we have $f := 2c / 2^S \in [1/4, 2)$ and

$$
\rho = f \cdot 2^{-h'}, \qquad
\frac{1}{4(y + 1)} \le R - 1 < \frac{2}{y - 1}. \tag{3}
$$

For every true trough $y \ge 3$, this gives $0 < e < 1$ unconditionally, and
for $h' \ge 43$ it gives $e < 2^{-40}$ via $\ln(1 + t) \le t$ and
$\ln 2 > 1/2$. Because every contraction sends $z$ to at most
$(3z + 1)/4 \le z$, even intermediate post-contraction states obey

$$
h' \le h + \beta(d - 1) \le \bigl(1 + (U - 1)(1 - \alpha)\bigr) h \le U h. \tag{4}
$$

Now index two consecutive complete runs by $0, 1$ and their three true-trough
endpoints by $0, 1, 2$. Write $z_+ := \max(z, 0)$. Eliminating the common
product from (2) produces the signed integer determinant

$$
D := m_1 c_0 3^{(M_1 - M_0)_+} - m_0 c_1 3^{(M_0 - M_1)_+}
= m_1^2 2^{L_0} 3^{(M_1 - M_0)_+} - m_0 m_2 2^{L_1} 3^{(M_0 - M_1)_+}. \tag{5}
$$

Then $2^{\min(L_0, L_1)} \mid D$, and dividing the first expression by
$m_0 m_1 3^{\max(M_0, M_1)}$ yields
$\frac{D}{m_0 m_1 3^{\max(M_0, M_1)}} = \frac{\rho_0 - \rho_1}{(1 - \rho_0)(1 - \rho_1)}$,
so $\operatorname{sign}(D) = \operatorname{sign}(\rho_0 - \rho_1)$
unconditionally (note $195 \to 55 \to 47$ attains $D = 0$ with
$R_0 = R_1 = 64/63$). In particular, $h_2 \ge h_1 + 4$ forces $D > 0$ by
(3). Whenever $D > 0$, bounding $D$ strictly above by its first term with
$c_0 < 2^{S_0}$ and taking base-$2$ logarithms gives

$$
F := \min(L_0, L_1) - H_1 - S_0 - \theta (M_1 - M_0)_+ < 0. \tag{6}
$$

Substituting $M_i = h_i - H_i - 1 + v_i$,
$L_i = \theta M_i + H_i - H_{i+1} + e_i$, and
$S_i = L_i - h_{i+1} + H_{i+1} + 1$ into (6) yields the four exact
unnormalized-bit expressions:

| $M_0 : M_1$ | $L_0 : L_1$ | Exact expression for $F$ |
|---|---|---|
| $\le$ | $\le$ | $\theta(h_0 - H_0 + v_0 - v_1) - (\theta - 1) h_1 - (2 - \theta) H_1 - 1$ |
| $\ge$ | $\le$ | $h_1 - 2 H_1 - 1$ |
| $\le$ | $\ge$ | $h_1 - H_0 - H_2 - 1 + e_1 - e_0$ |
| $\ge$ | $\ge$ | $(1 + \theta) h_1 - \theta h_0 - \theta H_1 + (\theta - 1) H_0 - H_2 - 1 - \theta(v_0 - v_1) + e_1 - e_0$ |

Collecting $\theta$-terms shows that replacing $\theta$ by $U > \theta$
changes Row 1 by $(U - \theta)(M_0 - M_1) \le 0$ and Row 4 by
$(U - \theta)(M_1 - M_0) \le 0$, so substituting $\theta \to U$ simultaneously
in every occurrence yields a valid lower bound on $F$ in both rows.

## 2. Proof of Clause (a): Arbitrary-orbit `1.46` ordinary-clock transport

Let $Z_{ij} > 0$ be the $32 \times 32$ positive integer array in
`evidence/pair_cert.py`, indexed by the 32 cofactor-fraction bins partitioning
$[0, 1]$ (choosing the lower-index bin on shared boundaries), with
$z_- := \min_{i, j} Z_{ij}$, $z_+ := \max_{i, j} Z_{ij}$, $\mu := 73/50$,
$C := 59581/50000$, and $D_0 := 13/10$.

Consider two consecutive complete runs between true troughs $b_k, b_{k+1}, b_{k+2}$
with trough heights $\ge 20{,}000$, landing in bins $(i, j, k)$. Put
$\lambda := \mu^2 Z_{ij} / Z_{jk}$.

- **Short pairs ($v_0 + v_1 \le 3$, hence $v_0, v_1 \in \{1, 2\}$ and
  $|v_0 - v_1| \le 1$).** Let $g := 1 + (U - 1)(1 - a_{\mathrm{lo}})$ and
  $G := 1 + (U - 1)(1 - b_{\mathrm{lo}})$ be the upper factors from (4) at
  the lower endpoints of bins $i, j$. If $g G \le \lambda$, then
  $h_2 \le g G h_0 \le \lambda h_0$ directly by (4). Otherwise assume for
  contradiction that $h_2 / h_0 \ge \lambda$; then $x := h_1 / h_0 \in [\lambda/G, g]$
  and $y := h_2 / h_0 \in [\lambda, g G]$. Across all $5{,}042$ triples
  requiring the determinant (out of $32^3 = 32{,}768$), `pair_cert.py` checks
  $\lambda - g \ge 4/20000 \ge 4/h_0$, forcing $h_2 \ge h_1 + 4$ and hence
  $D > 0$. Using $0 \le v_i / h_0 \le 2/20000$ and
  $0 \le e_i / h_0 < 2^{-40}$, the normalized differences
  $(M_0 - M_1)/h_0 = 1 - a - (1 - b) x + (v_0 - v_1)/h_0$ and
  $(L_0 - L_1)/h_0 = \theta - [\theta + (2 - \theta) b] x - (\theta - 1) a + c y + \theta(v_0 - v_1)/h_0 + (e_0 - e_1)/h_0$
  are enclosed over the bin intervals and $[\lambda/G, g]$; in every
  quadrant whose sign enclosure is not ruled out, the corresponding lower
  bound from the four-row table (with $H_2 / h_0 \le c_{\mathrm{hi}} G x$) is
  verified $\ge 0$, contradicting (6). Thus $h_2 \le \lambda h_0$.
- **Long pairs ($v_0 + v_1 \ge 4$).** Equation (4) gives $h_2 \le U^2 h_0$,
  and `pair_cert.py` checks $U^2 z_+ \le \mu^4 z_-$, so
  $h_2 Z_{jk} \le \mu^{v_0 + v_1} h_0 Z_{ij}$.

Hence $h_{k+2} z_{k+1} \le \mu^{b_{k+2} - b_k} h_k z_k$ ($z_k := Z_{i_k, i_{k+1}}$)
holds on every pair of high true troughs. Multiplying by $h_{k+1}$ and
telescoping over $k = 0, \dots, N - 2$ with $h_N \le U h_{N-1}$ and
$h_1 \le U h_0$ gives

$$
z_- h_N^2 \le U^2 z_+ \mu^{(b_{N-1} - b_0) + (b_N - b_1)} h_0^2.
$$

Since $(b_{N-1} - b_0) + (b_N - b_1) \le 2(b_N - b_0) - 2$ and
$U^2 z_+ \le C^2 \mu^2 z_-$, taking square roots gives
$h(b_N) \le C \mu^{b_N - b_0} h(b_0)$ for $N \ge 2$; $N = 1$ uses
$U \le C \mu$ and $N = 0$ uses $C \ge 1$.

To handle arbitrary ordinary-start endpoints and low troughs: reaching an
interior depth-one start after the last true trough costs at most $U$ by (4)
and consumes at least one ordinary-hop label, and $C U \le (13/10) \mu$. If
any trough on the segment has height $< 20{,}000$, restart immediately after
the last such trough; the next ordinary start (whether high true trough or
interior contraction) has height at most
$U \cdot 20{,}000 = \mu \cdot (1585000/73)$, paid by the first intervening
label. An initial run of depth-one ordinary starts is nonincreasing until
its first true trough (or segment end), covering terminal `1 -> 1` runs as
well. No cyclicity is used anywhere. $\square$

## 3. Proof of Clause (b): Small-cofactor recurrence and divergence exclusions

Define $s_i := -\log_2 \rho_{i-1}$ at each true trough with an incoming run.
By (3), $h_i - 1 < s_i \le h_i + 2$ for every true trough $x_i \ge 3$ (no
height threshold). Fix a four-trough window with true troughs
$0, 1, 2$ after the incoming run, all having $\alpha_j \le A \le 1/4$.
Because $\operatorname{sign}(D) = \operatorname{sign}(\rho_0 - \rho_1) = \operatorname{sign}(s_2 - s_1)$
unconditionally, both $D < 0$ and $D = 0$ satisfy $s_2 \le s_1$, landing
directly in the first branch of the recurrence.

Assume now $s_2 > s_1$, equivalently $D > 0$, so $F < 0$ by (6). Using
$H_j \le A h_j$, $h_1 \le U h_0$, $h_2 \le U h_1 \le U^2 h_0$, and $0 < e_j < 1$,
each of the four rows of Section 1 bounds $h_2$ directly:

1. **Row 1 ($M_0 \le M_1, L_0 \le L_1$):** With
   $E(A) := U(1 - A) - [U - 1 + (2 - U) A] U$, replacing $\theta$ by $U$
   gives $0 > F \ge E(A) h_0 - U v_1 - 1$. For $0 \le A \le 1/4$,
   $E(A) \ge E(1/4) = 0.09708125 > 0.09$, $U^3 / E(A) < 41.1 < 50$, and
   $U^2 / E(A) < 25.9 < 50$, yielding
   $h_2 \le U^2 h_0 < \frac{U^2(U v_1 + 1)}{E(A)} < 50(1 + v_1)$.
2. **Row 2 ($M_0 \ge M_1, L_0 \le L_1$):** $0 > F \ge (1 - 2 A) h_1 - 1$, so
   $h_2 \le U h_1 < \frac{U}{1 - 2 A} \le \frac{U}{1/2} = 3.17 < 50$.
3. **Row 3 ($M_0 \le M_1, L_0 \ge L_1$):** Since $H_2 \le A U h_1$ and
   $e_0 < 1$, $0 > F > (1 - U A) h_1 - A h_0 - 2$, giving
   $h_2 \le U h_1 < \frac{U A}{1 - U A} h_0 + \frac{2 U}{1 - U A}$. For
   $0 \le A \le 1/4$, $\frac{2 U}{1 - U A} < 5.26 < 50$, and
   $\frac{U A}{1 - U A} \le B(A) = \frac{U^2}{1 + U - 2 U A}$ because
   $A(1 + U + U^2) - 2 U A^2 \le \frac{1}{4}(1 + U + U^2) < 1.28 < U$.
4. **Row 4 ($M_0 \ge M_1, L_0 \ge L_1$):** Replacing $\theta$ by $U$ and
   dropping $(\theta - 1) H_0 \ge 0$ and $e_1 > 0$ while using $e_0 < 1$ and
   $H_2 \le A U h_1$ gives
   $0 > F > (1 + U - 2 U A) h_1 - U h_0 - U v_0 - 2$, hence
   $h_2 \le U h_1 < B(A) h_0 + \frac{U^2 v_0 + 2 U}{1 + U - 2 U A}$. Both
   overhead coefficients are $< 1.77 < 50$.

In all four quadrants $h_2 < B(A) h_0 + 50(1 + v_0 + v_1)$. Since
$B(A) \le B(1/4) = 100489/71700 < 2$, $h_0 < s_0 + 1$, and $s_2 \le h_2 + 2$,
we have $B(A) + 2 < 4 < 5$, proving

$$
s_{i+2} \le \max\bigl\{s_{i+1},\; B(A) s_i + 55(1 + v_i + v_{i+1})\bigr\}. \tag{7}
$$

With $q := q(A) = \max(1, \sqrt{B(A)})$, dividing (7) by $q^{i+2}$ and
inducting from $n = 0, 1$ bounds $s_n$ by
$q^n \bigl(\max(s_0, s_1) + 55 \sum_{j < n} (1 + v_j + v_{j+1})\bigr)$.
Because the true-trough count $n$ is at most the ordinary-hop count
$b_n - b_0 = \sum_{j < n} v_j$ and each $v_j$ appears at most twice, this
yields the limsup exponential ceiling $q(A)$ per ordinary hop (and per true
trough whenever $\sum_{j < n} v_j$ is subexponential in $n$). Direct rational
evaluation gives $B(1/4) = 100489/71700$ ($q < 1.18386$),
$B(1/10) = 100489/90720$ ($q < 1.05247$), and
$B(1/50) = 100489/100864 < 1$ ($q = 1$), with exact $B(A) = 1$ cutoff
$A_* = (1 + U - U^2)/(2 U) = 0.02295741... > 1/50$.

For $A \le 1/50$ (where $B(A) < 1$), induction on (7) bounds $s_n$ by
$K_n := \max\bigl\{s_0, s_1, \frac{55(1 + 2 \max_{j < n} v_j)}{1 - B(A)}\bigr\} = O(1 + \max_{j < n} v_j)$,
at most linear in $b_n - b_0$. If a capped tail diverges ($h_i \to \infty$,
hence $s_i \to \infty$) and $v_i + v_{i+1} = o(h_i)$, then eventually
$B(A) s_i + 55(1 + v_i + v_{i+1}) < s_i$, so (7) implies
$s_{i+2} \le \max(s_i, s_{i+1})$ forever, contradicting $s_i \to \infty$.

Finally, at any depth-one ordinary start $x \equiv 1 \pmod 4$ with $x \ge 5$,
$m = (x + 1)/2 \ge 3$, so
$\alpha(x) = \frac{\log_2 m}{1 + \log_2 m} \ge \frac{\log_2 3}{1 + \log_2 3} = 0.613147... > 1/2$.
On a divergent positive integer orbit, $x \to \infty$ (eventually $x \ge 5$).
Thus an eventual cap $\alpha \le 1/50$ (or even $\alpha \le 1/4$) on all
ordinary starts forces depth-one ordinary starts to disappear completely past
some index, giving $v_i = 1$ eventually:

- For **(b1)** ($A \le 1/50$), $v_i = 1$ eventually gives $v_i + v_{i+1} = 2 = o(h_i)$,
  contradicting divergence.
- For **(b2)** ($A \le 1/4$ with eventually nondecreasing ordinary depths),
  $v_i = 1$ gives $M_i = d_i$, so $d_1 \ge d_0$ restricts $D > 0$ to Rows 1
  and 3 (ties included). In Row 1 ($v_0 = v_1 = 1$), $F \ge E(1/4) h_0 - 1 > 0.097 h_0 - 1$;
  in Row 3 ($h_1 \ge d_1 \ge d_0 \ge (1 - A) h_0$),
  $F > [(1 - U A)(1 - A) - A] h_0 - 2 > 0.202 h_0 - 2$. Both are strictly
  positive eventually, forcing $D \le 0$ and hence $s_{i+2} \le s_{i+1}$ on
  every late pair, contradicting $s_i \to \infty$. $\square$

## 4. Proof of Clause (c): Mixed `H1` test, bank floors, and Evertse-free `L13748(a)`

### Step 1. Mixed-stretch bridge, `H1` clearance direction, and Clause (c1)

Between two selected ordinary starts separated by a stretch of $G \ge 1$
shortcut letters (starting with `0`, containing $o$ odd letters), iterating
the shifted maps $Y \mapsto (Y + 1)/2$ (even) and $Y \mapsto 3 Y / 2$ (odd)
from $Y = 0$ yields $C / 2^G \le (3/2)^o$, giving

$$
2^L m' = 3^M m + C, \qquad L = G + d', \qquad M = d + o, \qquad 0 < C \le 2^G (3/2)^o. \tag{8}
$$

Then $\rho := C / (2^L m') \le 2^{-E}$ with $E := h' - \beta o$. From
$\theta(d + o) = L + H' - H - e$ ($e = -\log_2(1 - \rho) > 0$) we eliminate
$o$ using $k = \beta/\theta$:

$$
E = h' - k\bigl(L + H' - H - e - \theta d\bigr)
> d' - k L + \beta d + k H + (1 - k) H'. \tag{9}
$$

On consecutive `L577` present-dominated (pd) anchors of an `H1` tower,
$G_i \le \frac{3}{2} d_{i+1}$ holds eventually: indeed the exit-discounted
maximum of $3 d_r - 2 r$ is attained at the first subsequent pd run start on
a positive-clearance block, giving clearance $Q_i = 3 d_{i+1} - 2 G_i$; if
$Q_i$ stayed bounded along infinitely many pd starts, choosing depth
$a = \lceil Q_i / 5 \rceil$ inside the run (which raises the score by $5 a$)
would produce a bounded-depth pd point, contradicting `H1`. Thus
$E_i \ge (1 - \frac{3}{2}\beta) d_{i+1} \to \infty$ and $0 < e_i < 1$
eventually.

For any two consecutive bridges (8), define
$X := 2^{(L_0 - L_1)_+} 3^{(M_1 - M_0)_+} m_1^2$ and
$Y := 2^{(L_1 - L_0)_+} 3^{(M_0 - M_1)_+} m_0 m_2$. Substituting
$3^{M_i} m_i = 2^{L_i} m_{i+1}(1 - \rho_i)$ cancels the common powers of $2$
and $3$ and gives $X(1 - \rho_0) = Y(1 - \rho_1)$, hence
$|X - Y| = |X \rho_0 - Y \rho_1| \le \max(X \rho_0, Y \rho_1)$ (as
$X \rho_0, Y \rho_1 > 0$). If $\max(X \rho_0, Y \rho_1) < 1$, then $X = Y$;
since $m_0, m_1, m_2$ are odd, comparing $2$-adic valuations forces
$(L_0 - L_1)_+ = (L_1 - L_0)_+ = 0$, i.e., $L_0 = L_1$. Writing
$\Delta := L_1 - L_0$, $T := 2 H_1$, and $J := H_0 + H_2$, taking base-$2$
logarithms in (8) gives the exact identities

$$
\log_2 X = \max\bigl((-\Delta)_+ + T,\; \Delta_+ + J + e_0 - e_1\bigr), \qquad
\log_2 Y = \max\bigl(\Delta_+ + J,\; (-\Delta)_+ + T + e_1 - e_0\bigr). \tag{10}
$$

This establishes Clause `(c1)`.

### Step 2. Proof of Clause (c2) (mixed `H1` clock-variation bands)

Suppose eventually $|L_{i+1}/L_i - 1| \le \delta$ and $\alpha_i \le A$ at
consecutive pd starts, and measure bits in units of $L := L_i$. Set
$z := A / (1 - A)$, so $H_j \le z d_j$. Eventual clearance
$G_{j-1} \le \frac{3}{2} d_j$ gives $\frac{2}{5} L_{j-1} \le d_j \le L_{j-1}$,
so $(H_0, H_1, H_2)/L$ lies in the box
$[0, z/(1 - \delta)] \times [0, z] \times [0, z(1 + \delta)]$. Since
$2/5 - k = 0.030930... > 0$, (9) yields

$$
E_0 / L \ge b_0 + k \frac{H_0}{L} + (1 - k) \frac{H_1}{L}, \qquad
E_1 / L \ge b_1 + k \frac{H_1}{L} + (1 - k) \frac{H_2}{L},
$$

with $b_0 := \frac{2}{5} - k + \frac{2\beta}{5(1 + \delta)}$ and
$b_1 := (\frac{2}{5} - k)(1 - \delta) + \frac{2\beta}{5}$. For both
$(\delta, A) = (1/20, 1/10)$ and $(1/5, 1/200)$, checking all $8$ box
corners in 256-bit `flint.arb` (`evidence/main.py`) certifies that both
lower bounds exceed $\delta + \max(T, J)/L + 1/1000$ (minimum slacks
$0.01231...$ and $0.01492...$). Because each split comparison is affine in
$(H_0, H_1, H_2)/L$, the inequality holds across the entire box. Since
$e_i \in (0, 1)$ eventually and $L \to \infty$, (10) forces
$\max(X \rho_0, Y \rho_1) < 1$ on every late pair, whence $L_{i+1} = L_i$
eventually, contradicting $L_i \ge d_{i+1} \to \infty$.

### Step 3. Proof of Clause (c3) (`L13755(a3)` `> 23%` cofactor floor)

Consider either the guarded ($j = 2$) or unguarded ($j = 1$) schedule of
`L13755(a3)`: $d_{i+1} = \lceil 21 d_i / 20 \rceil$ and
$G_i = \lfloor 3 d_{i+1}/2 \rfloor - j \lceil \sqrt{d_i} \rceil$, with
arbitrary interior bits and $d_1 \ge 10^6$ (smallest realized $d_1 \ge 10^6$
is $1{,}000{,}001$ from $d_0 = 952{,}381$). Measuring in units of $d_1$:

- $d_0 / d_1 \in [0.95, 0.953]$ and $d_2 / d_1 \in [1.05, 1.051]$;
- since $1 + 2(\sqrt{d_1} + 1) \le 0.003 d_1$, each
  $2.5 d_{i+1} - L_i \in [0, 0.003 d_1]$, giving
  $0 < \Delta = L_1 - L_0 < 0.132 d_1$ (as $L_1 > 2.5 \cdot 1.05 d_1 - 0.003 d_1 > 2.5 d_1 \ge L_0$);
- $E_0 \ge (1 - \frac{3}{2}\beta) d_1 > 10^5$ and $E_1 > 10^5$, so
  $e_0, e_1 \in (0, 2^{-100000}) \subset (0, 1)$.

If $\max_{0 \le i \le 2} \alpha_i \le 23/100$, then
$H_i \le \frac{23}{77} d_i$, so $(H_0, H_1, H_2)/d_1$ lies in the box with
upper corner $\frac{23}{77}(0.953, 1, 1.051)$. By (9), $E_0 / d_1$ and
$E_1 / d_1$ are at least
$(1 - 2.5 k + 0.95 \beta) + k H_0/d_1 + (1 - k) H_1/d_1$ and
$1.05(1 - 2.5 k) + \beta + k H_1/d_1 + (1 - k) H_2/d_1$. All $8$ corners of
this box are certified in 256-bit `flint.arb` to exceed
$\max(2 H_1, 0.132 d_1 + H_0 + H_2)/d_1 + 10^{-6}$ (minimum slack
$0.00750...$). By (10) and Clause `(c1)`, this forces $\Delta = 0$,
contradicting $\Delta > 0$.

*(Remark on `L13748(d)`: on positive integer followers of its irregular box
$d' \ge 8 d / 5$, $G \le 0.58 d$, $o \le 0.6 G$, (8) gives
$H' - H = \theta(d + o) - G - d' + e \le -(8/5 - \theta) d - (1 - 0.6 \theta) G + e$
with both coefficients strictly positive and $e < 1$ eventually, forcing
negative bank heights on iteration.)*

### Step 4. Proof of Clause (c4) (zero-import local ramp floors)

First consider two consecutive ordinary hops with $d_0 \ge 1000$ in `W1`–`W4`
or any paired orientation tape of `L13747`/`L13754`:

- For `W1`–`W4`, $0 \le d_1 - d_0 \le 1$, $g_0 \le 0.58 d_0$, and
  $L_1 \ge L_0$.
- For paired orientations (whether starting at an even or an odd hop index),
  $d_1 - d_0 = 1$, $g_0 \le d_0/2 + 1$, and $-1 \le g_1 - g_0 \le 2$, so
  $L_1 - L_0 = (g_1 + d_2) - (g_0 + d_1) = (g_1 - g_0) + 1 \ge 0$.

In both cases $c_1 / c_0 = (2^{g_1} - 1)/(2^{g_0} - 1) \le 7$ (since
$2^{g_0 + 2} - 1 = 4(2^{g_0} - 1) + 3 \le 7(2^{g_0} - 1)$ for $g_0 \ge 1$).
From the first bridge (1), $m_1 / m_0 > 2^{\theta d_0 - L_0}$. Even for `W2`,
$\theta d_0 - L_0 \ge (\theta - 1.58) d_0 - 1 > 3.9 > 3$ at $d_0 \ge 1000$
(and the other schedules have even larger margins). Hence
$m_1 c_0 3^{d_1 - d_0} > 8 m_0 c_0 > m_0 c_1$, so $D > 0$ in (5) with
$M_i = d_i$ and $\min(L_0, L_1) = L_0$. Dividing $2^{L_0} \le D < m_1 c_0 3^{d_1 - d_0} < m_1 2^{g_0} 3^{d_1 - d_0}$
by $2^{g_0} 3^{d_1 - d_0}$ and taking base-$2$ logarithms yields
$H_1 > L_0 - g_0 - \theta(d_1 - d_0) = d_1 - \theta(d_1 - d_0)$. Substituting
into $H_0 = H_1 + L_0 - \theta d_0 - e_0$ with $e_0 < 1$ gives
$H_0 > (2 - \theta) d_1 + g_0 - 1$.

For the perturbed jitter ramp $1^{64 + 2 i + \epsilon_i} 0^{24 + i} 010$ of
`L13754(b)` with $d_0 \ge 1000$, we have $G_i = 27 + i$, $o_i = 1$,
$1 \le d_1 - d_0 \le 3$, and $L_1 > L_0$ (with $L_i = G_i + d_{i+1}$). Since
the final gap letter is `0`, $2^{G_i - 1} \le C_i \le 2^{G_i + \beta}$, so
$C_1 / C_0 \le 2^{2 + \beta} < 8$. Since $G_0 \le d_0 / 2 - 5$ and
$d_1 \le d_0 + 3$, $\theta(d_0 + 1) - L_0 > 3$, again forcing $D > 0$ with
$M_i = d_i + 1$ and $\min(L_0, L_1) = L_0$. Then
$2^{L_0} \le D < m_1 C_0 3^{M_1 - M_0} \le m_1 2^{G_0 + \beta} 3^{d_1 - d_0}$
gives $H_1 > d_1 - \beta - \theta(d_1 - d_0) \ge d_1 - \beta - 3\theta$, and
$H_0 = H_1 + L_0 - \theta(d_0 + 1) - e_0 > (2 - \theta) d_1 + G_0 - \theta - \beta - 1$.

### Step 5. Proof of Clause (c5) (Evertse-free `L13748(a)` prescribed-drift exclusion)

Suppose a positive fixed-odd-denominator rational $n_0 / q$ ($q \ge 1$ odd)
follows an infinite tape of `L13748(a)` with integer numerators
$n_t \ge 1$ ($n_{t+1} = n_t/2$ if even, $(3 n_t + q)/2$ if odd). All $n_t$
are distinct, because a repeat would force a periodic tail, incompatible
with unbounded odd runs and infinitely many `0`s.

First we prove $\sum_{t \ge 0} 1/n_t < \infty$ completely elementarily.
Consider all times $t$ in the dyadic shell $n_t \in [2^{j-1}, 2^j)$
($j \ge 1$). No two such times share the same length-$j$ parity word
$w_{t, \dots, t+j-1}$: if they did (with $o$ odd steps), then
$n_{t_2 + j} - n_{t_1 + j} = \frac{3^o}{2^j}(n_{t_2} - n_{t_1}) \in \mathbb{Z}$,
forcing $2^j \mid (n_{t_2} - n_{t_1})$, impossible since
$0 < |n_{t_2} - n_{t_1}| < 2^{j-1}$. Split the distinct length-$j$ words
occurring on this shell into two classes:

- **High odd count ($o > 3 j / 5$):** Exponential tilting with weight $3/2$
  gives $\#\{w \in \{0, 1\}^j : o(w) > 3 j / 5\} \le (1 + 3/2)^j (3/2)^{-3 j / 5} = (5/2)^j (3/2)^{-3 j / 5} < 2^{39 j / 40}$,
  equivalent to the exact integer inequality $5^{40} < 2^{55} 3^{24}$.
- **Low odd count ($o \le 3 j / 5$):** Iterating the affine maps from
  $n_t < 2^j$ and dropping contractions on injected $q/2$ terms bounds the
  terminal numerator by
  $n_{t+j} < 3^o + q\bigl((3/2)^o - 1\bigr) < (1 + q) 3^{3 j / 5} < (1 + q) 2^{39 j / 40}$,
  using the exact integer inequality $3^{24} < 2^{39}$. Since the terminal
  numerators $n_{t+j}$ are distinct positive integers, there are fewer than
  $(1 + q) 2^{39 j / 40}$ times $t$ in this class.

Hence the $j$-th shell contains at most $(2 + q) 2^{39 j / 40}$ terms, so
$\sum_{t \ge 0} 1/n_t \le \sum_{j \ge 1} (2 + q) 2^{39 j / 40} \cdot 2^{-(j-1)} < \infty$.
Since each odd step multiplies $n_t$ by $\frac{3}{2}(1 + \frac{q}{3 n_t})$,
telescoping $\log_2(n_{t+1}/n_t)$ yields
$\log_2 n_t = \theta O(t) - t + O_{n_0, q}(1)$.

Now evaluate at the selected anchor start times $c_i$. Because each gap
$g_i$ is `0`-delimited (starts and ends with `0`, as in `L13748(a)`),
$v_2(n_{c_i} + q) = d_i$ exactly, so $m_i := (n_{c_i} + q)/2^{d_i}$ is a
positive odd integer. From the prescribed cumulative odd count
$O_i = \lfloor (c_i + B(D_i - D_0))/\theta \rfloor$ and $d_i = D_i + O(1)$,
we obtain $h_i := \log_2(n_{c_i} + q) = B d_i + O(1)$ and
$H_i := \log_2 m_i = (B - 1) d_i + O(1)$, immediately ruling out $B < 1$.
For $B \ge 1$, the depth and gap schedules satisfy $d_{i+1}/d_i \to 1$,
$d_{i+1} - d_i = O(1)$, $G_i / d_i \to 3/2$, $L_i / d_i \to 5/2$,
$\Delta_i = L_{i+1} - L_i = O(1) = o(d_i)$, and
$o_i = O_{i+1} - O_i - d_i = \bigl(\frac{5}{2\theta} - 1 + o(1)\bigr) d_i$.
In shifted coordinates, the fixed-denominator rational bridge simply
replaces $C_i$ by $q C_i$ in (8), so
$-\log_2 \rho_i \ge h_{i+1} - \beta o_i - \log_2 q = \bigl[B - \beta(\frac{5}{2\theta} - 1) + o(1)\bigr] d_i$,
which is strictly positive linear in $d_i$ for all $B \ge 1$, giving
$e_i = o(1)$. Equations (10) and Clause `(c1)` apply verbatim to the
positive odd integers $m_i$ and yield
$\max(\log_2 X, \log_2 Y) = [2(B - 1) + o(1)] d_i$. Whenever

$$
2(B - 1) < B - \beta\left(\frac{5}{2\theta} - 1\right)
\iff B < 2 - \beta\left(\frac{5}{2\theta} - 1\right) = 1.6622868846...,
$$

we have $\max(X \rho_0, Y \rho_1) < 1$ for all sufficiently large $i$, so
Clause `(c1)` forces $L_{i+1} = L_i$ eventually, contradicting
$L_i \to \infty$. $\square$
