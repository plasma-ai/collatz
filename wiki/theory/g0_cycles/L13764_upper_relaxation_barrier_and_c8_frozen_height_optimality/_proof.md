---
name: theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_proof
desc: |
  Proof of L13764: fixed-length positive-gap impossibility, cyclic
  difference-inequality projection duality, parametric geometric-ramp Weyl
  grid and exact thresholds (125/138 and 188/196), flat height-143/2 family
  and L13578 lower-product separation, literal 278-phase projected rise
  interval, and determinant-1 optimality over the unrestricted frozen height
  sum.
tags: []
sources: []
created: 2026-12-10T07:22:09Z
updated: 2026-12-10T07:22:09Z
---

# theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_proof

[[theory/g0_cycles/L13764_upper_relaxation_barrier_and_c8_frozen_height_optimality/_index|..]]

***

The proof is mathematically self-contained and compares its lower-product
barrier directly against the `(V2)` positive rational cycles of
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]. All
finite exact checks and frozen-table verifications are executed in
[evidence/main.py](evidence/main.py) against
`evidence/assets/c8_witness.json`.

## Proof of Clause (a): Fixed-length impossibility

Fix finite positive rational heights $H_0, \dots, H_{m - 1}$. Because every
integer rise satisfies $2 \le \kappa_j \le \lfloor H_j \rfloor$, the set
$\mathcal{K}$ of attainable integer totals $K = \sum_{j = 0}^{m - 1} \kappa_j$
is a finite subset of $[2m,\, \sum_{j = 0}^{m - 1} \lfloor H_j \rfloor]$. For
each fixed $K \in \mathcal{K}$, the smallest integer $P$ with
$P \ln 2 - K \ln 3 > 0$ is $P = \lceil K \theta \rceil$ (since $2^P \ne 3^K$
for positive integers by unique factorization, so $K \theta \notin \mathbb{Z}$),
giving gap $(\ln 2)(\lceil K \theta \rceil - K \theta) > 0$. Taking the minimum
over the finite nonempty set $\mathcal{K}$ yields the exact formula

$$
\Lambda_{\min}(\mathcal{K}) = (\ln 2) \min_{K \in \mathcal{K}} (\lceil K \theta \rceil - K \theta) > 0.
$$

Moreover, $2^P \ge 3^K + 1$ gives
$\Lambda = \ln(2^P / 3^K) \ge \ln(1 + 3^{-K}) \ge \ln(1 + 3^{-\max \mathcal{K}})$,
confirming that arbitrarily small positive $\Lambda$ cannot be attained at any
fixed length $m$ with fixed finite heights.

For the two domain remarks: $2^H - 1 > 2^{\lfloor H \rfloor}$ is equivalent to
$2^H > 2^{\lfloor H \rfloor} + 1$, i.e. $H > \log_2(2^{\lfloor H \rfloor} + 1)$
(at $H = 101/100$, $\lfloor H \rfloor = 1$ and $2^{1.01} - 1 < 2$). And on an
elementary rising step $H_{j + 1} \le H_j + (\theta - 1) \kappa_j - 1$ with
$\kappa_j \le H_j$, we have $H_{j + 1} \le \theta H_j - 1 < \theta H_j$, which
excludes $H_1 = \mu H_0$ for any $\mu \ge \theta$ whenever $m \ge 2$.

## Proof of Clause (b): Cyclic projection and sharp parametric ramp thresholds

### (b1) Exact cyclic difference-inequality projection

Fix heights $H_0, \dots, H_{m - 1}$, integer site bounds
$l_j \le \kappa_j \le u_j$, and any finite list of cyclic upper-sum constraints
$\sum_{t = 0}^{w - 1} \kappa_{(i + t) \bmod m} \le C$ ($w \ge 1$). For any
integer vector $(\kappa_0, \dots, \kappa_{m - 1})$ summing to $K$, define
extended prefix sums $S_0 := 0$, $S_{j + 1} := S_j + \kappa_{j \bmod m}$ for
$j \ge 0$, so $S_{j + m} = S_j + K$. Every cyclic upper-sum constraint writes
equivalently as

$$
S_{(i + w) \bmod m} - S_i \le C - t K, \qquad t := \left\lfloor \frac{i + w}{m} \right\rfloor,
$$

each site upper bound $\kappa_i \le u_i$ is the case $w = 1$, and each site
lower bound $\kappa_i \ge l_i$ writes as the reverse edge

$$
S_i - S_{(i + 1) \bmod m} \le -l_i + \left\lfloor \frac{i + 1}{m} \right\rfloor K.
$$

If $(\kappa_j)$ is feasible with total $K$, summing these inequalities around
any simple directed cycle $\gamma$ cancels all $S_v$ and yields
$t_\gamma K \le C_\gamma$, where $C_\gamma$ and $t_\gamma$ are the label sums
along $\gamma$. Conversely, fix an integer $K$ satisfying
$t_\gamma K \le C_\gamma$ for every simple directed cycle $\gamma$. Because
every closed directed walk decomposes into simple directed cycles, the weighted
digraph with edge weights $C_e - t_e K$ has no negative directed cycle.
Attaching an auxiliary source with $0$-weight edges to all vertices
$0, \dots, m - 1$, shortest-path distances $d_0, \dots, d_{m - 1}$ exist, are
integers (since every edge weight is an integer), and satisfy every difference
inequality. Setting $S_j := d_j - d_0$ and
$\kappa_j := S_{j + 1} - S_j$ (with $S_m := K$) yields integer rises realizing
total $K$ and satisfying every site and cyclic constraint. Single-site upper
and lower bounds provide directed cycles with $t_\gamma = \pm 1$, so the
feasible set $\mathcal{K}_m$ is the exact integer interval
$[\max_{t_\gamma < 0} \lceil C_\gamma / t_\gamma \rceil,\, \min_{t_\gamma > 0} \lfloor C_\gamma / t_\gamma \rfloor]$
(provided every $t_\gamma = 0$ cycle has $C_\gamma \ge 0$).

### (b2) Parametric geometric ramp and exact threshold computation

Take rationals $H \ge 2$ and $1 < \mu < \theta$ with
$(\theta - \mu) H \ge \theta$, set $H_j := H \mu^j$ ($0 \le j < m$), and fix
$\kappa_{m - 1} = 2$. For $0 \le j < m - 1$, the elementary step
$H_{j + 1} \le H_j + (\theta - 1) \kappa_j - 1$ together with
$2 \le \kappa_j \le H_j$ gives the integer rise box $[l_j, h_j]$ with
$l_j = \max(2, \lceil ((\mu - 1) H_j + 1)/(\theta - 1) \rceil)$ and
$h_j = \lfloor H_j \rfloor$. Since $H_j \ge H$, the assumption
$(\theta - \mu) H \ge \theta$ implies
$((\mu - 1) H_j + 1)/(\theta - 1) \le H_j - 1 < \lfloor H_j \rfloor$, so
$l_j \le h_j$ and the box is nonempty. (Replacing $\theta - 1 = 0.584962...$ by
the slightly looser $117/200 = 0.585$ lowers the raw fraction and preserves
nonemptiness.) At the wrap $j = m - 1$, $H_0 \le H_{m - 1}$ and
$2(\theta - 1) > 1$ (and $2 \cdot (117/200) > 1$) guarantee the wrap step at
$\kappa_{m - 1} = 2$. Starting at $(l_0, \dots, l_{m - 2}, 2)$ and incrementing
coordinates one unit at a time up to $h_j$ attains every integer total in
$[A_m, B_m] = [2 + \sum_{j < m - 1} l_j,\, 2 + \sum_{j < m - 1} h_j]$.

**Weyl-gap convergent grid.** Let $\varepsilon \in (0, \ln 2)$, put
$\delta := \varepsilon / \ln 2 \in (0, 1)$, and take a continued-fraction
convergent $a/q$ of $\theta$ with $\gcd(a, q) = 1$, $|q \theta - a| < 1/q$, and
$q > 3/\delta$. On any block of $q$ consecutive integers
$\{K_0, \dots, K_0 + q - 1\}$, the fractional parts $\{- (K_0 + j) a / q\}$
($0 \le j < q$) form a uniform $1/q$-spaced grid on $\mathbb{R}/\mathbb{Z}$, so
some $j$ places $\{-(K_0 + j) a / q\}$ within $1/(2 q)$ of $\delta / 2$. Since
$|q \theta - a| < 1/q$ shifts the fractional part by less than $j / q^2 < 1/q$,
the irrational point $\{-(K_0 + j) \theta\} = \lceil (K_0 + j)\theta \rceil - (K_0 + j)\theta$
lies in $(\delta/2 - 3/(2 q),\, \delta/2 + 3/(2 q)) \subset (0, \delta)$. Thus
every $m \ge m_q$ (where $m_q$ is the least $m$ with $B_m - A_m + 1 \ge q$,
existing since $h_j - l_j \to \infty$) contains a hit.

**Exhaustive unimodular search for $m < m_q$.** Starting from upper
$U = (2, 1)$ and lower $L = (1, 1)$ bracketing $\theta$ with determinant
$U_P L_K - U_K L_P = 1$, repeatedly replace the same-side endpoint by the
mediant $U + L$ until the first upper record $U$ with
$e_U := U_P - U_K \theta < \delta$ is reached, with determinant-$1$ lower
neighbor $L$ ($e_L := L_P - L_K \theta < 0$). Before $U$ is reached, every
positive-error pair $(P, K)$ with $1 \le K < U_K$ writes as
$A U_{\text{prev}} + B L_{\text{prev}}$ with $A \ge 1, B \le 0$ (otherwise
either the sign of $P - K \theta$ or $K < U_{\text{prev}, K} + L_{\text{prev}, K}$
fails), so its error is at least the incumbent upper error $\ge \delta$. Hence
$U_K$ is the exact least positive denominator achieving error $< \delta$. For
any hit $(P, K) = a U + b L$ with $1 \le K \le C := B_{m_q - 1}$ and
$e := P - K \theta \in (0, \delta)$, inverting the determinant-$1$ matrix gives

$$
1 \le a = L_K e - K e_L < L_K \delta - C e_L, \qquad
-U_K \delta < b = K e_U - U_K e < C e_U.
$$

Enumerating all integer pairs $(a, b)$ in these finite outward-rounded bounds
in 800-bit `flint.arb` arithmetic in [evidence/main.py](evidence/main.py),
checking strict sign separation on every boundary, and intersecting the hit set
with $[A_m, B_m]$ for $1 \le m < m_q$ yields the exact sharp thresholds at
$H_0 = 143/2, \mu = 140117/100000$ (verified identically under both
$\theta - 1$ and $117/200$):

- $\Lambda < 1/(3 x_0 + 1)$: first hit at $m = 125$, last failure at $m = 137$,
  every $m \ge 138$ succeeds (grid starts at $m_q = 143$ with
  $q = 31150961018190238869556$).
- $\Lambda < 2^{-100}$: first hit at $m = 188$, last failure at $m = 195$,
  every $m \ge 196$ succeeds (grid starts at $m_q = 205$ with
  $q = 35270892459770675836042178475339$).

## Proof of Clause (c): Flat height-$143/2$ family and `L13578` separation

**(c1) Flat height-$143/2$ family.** Set $H_j = 143/2$ for all
$0 \le j < m$, allow integer rises $2 \le \kappa_j \le 15$, and pin
$\kappa_{m - 1} = 2$ (optional; omitting the pin enlarges the upper total to
$15 m$). For every $\kappa \in \{2, \dots, 15\}$, the cofactor percentage
$100(1 - \kappa / (143/2))$ lies in one of the four source intervals
$[76, 82], [82, 88], [88, 94], [94, 100]$ (states `167–170`), verified directly
against `evidence/assets/c8_witness.json`. Constant heights trivially satisfy
the elementary step ($2 \cdot (117/200) > 1$), the incoming bound
($15 < 72 \cdot 199^2 \cdot (143/2)$), and both local growth bounds. All
`1,946` matrix cases have guard threshold $\ge 20{,}000 > 143/2$ and all `834`
pair cases have guard threshold $5 \times 10^8 > 143/2$, so every matrix and
pair guard is inactive. Among the `508` clock rows whose `startCap` is
$\ge 143/2$, direct exact scan certifies that the minimum ratio
`riseCap / width` is $106/7 > 15$, attained at row `(7, 80, 106)`. Hence every
window sum of width $w$ is at most $15 w < (106/7) w \le \mathrm{riseCap}$
(including windows wrapping past $m$), while a uniform cap of `16` violates
`(7, 80, 106)` ($7 \cdot 16 = 112 > 106$), making `15` sharp.

The attainable rise totals are $[2m, 15m - 13] \cap \mathbb{Z}$. For any
tolerance $\varepsilon > 0$, once $13(m - 1) + 1 \ge q$ the Weyl-gap grid
argument guarantees a hit. The one-sided mediant algorithm of `(b2)` finds the
exact least positive denominator $K_*$ hitting $\varepsilon$:
$K_* = 205632218873398596256$ ($P_* = 325919355854421968365$) for
$\Lambda < 1/(3 x_0 + 1)$ and $K_* = 378155609259623725703103696043$
($P_* = 599362460113865624518687902158$) for $\Lambda < 2^{-100}$. Setting
$m = \lceil (K_* + 13) / 15 \rceil$ satisfies $2 m \le K_* \le 15 m - 13$ while
$15(m - 1) - 13 < K_*$, certifying the exact first admissible lengths
`13708814591559906418` and `25210373950641581713540246404`.

**(c2) Exact lower-product separation from `L13578`.** On any genuine positive
rational shortcut cycle with odd denominators and at least one odd state (in
particular every `(V2)` cycle constructed in
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578]]),
every even step halves the state, so the minimum $x_{\min}$ occurs at an odd
state. Multiplying $T(x_i) / x_i = 1/2$ over the $P - K$ even steps and
$T(x_i) / x_i = (3 + 1/x_i)/2$ over the $K$ odd steps cancels the cycle product
and yields $2^P / 3^K = \prod_{\text{odd}} (1 + 1/(3 x_i))$. Taking logarithms
and keeping only the single term at $x_{\min}$ gives

$$
\Lambda = \sum_{\text{odd}} \ln\!\left(1 + \frac{1}{3 x_i}\right)
\ge \ln\!\left(1 + \frac{1}{3 x_{\min}}\right)
= \int_0^{1/(3 x_{\min})} \frac{dt}{1 + t}
\ge \frac{1}{3 x_{\min}} \cdot \frac{1}{1 + 1/(3 x_{\min})}
= \frac{1}{3 x_{\min} + 1}.
$$

Every profile with $\Lambda < 1/(3 x_0 + 1)$ is therefore strictly separated
from all genuine rational shortcut cycles, including those of `L13578`.

## Proof of Clause (d): 278-phase witness, literal interval, and frozen-height optimality

**(d1) Complete verification of the 278-phase countermodel and ramp falsification.**
[evidence/main.py](evidence/main.py) reads the frozen data file
`evidence/assets/c8_witness.json` (containing the `278` phase 8-tuples, `508`
clock rows, `1,946` matrix cases, `834` pair cases, and $(P, K)$) and verifies
in exact integer and `Fraction` arithmetic:

1. All `278` phases satisfy `phaseGood` ($2 \le \kappa_j \le H_j$, exact
   cofactor cell membership), $H_j \ge 143/2$ (with $H_0 = \min_j H_j = 143/2$,
   $H_1 = 907/10 \ne 1.40117 \cdot (143/2)$, $\max_j H_j = 6.036442... \times 10^{33}$),
   elementary step $200 d_j n_{j+1} \le d_{j+1}(200 n_j + (117 \kappa_j - 200) d_j)$,
   incoming cap $\kappa_{j - 1} d_j \le 72 \cdot 199^2 n_j$, local pair
   $H_{j + 2} \le 1.40117^2 H_j$, and local single
   $H_{j + 1} \le (23313/20000) \cdot 1.40117 H_j$ (which inductively implies
   the all-distance bound $H_{t + r} \le (23313/20000) \cdot 1.40117^r H_t$ by
   splitting even and odd $r$).
2. All `17,330` applicable comparisons among the `508` clock rows at all `278`
   cyclic starts pass (and the false 7-rise row `(7, 76, 105)` is absent); all
   `1,284` applicable comparisons among the `1,946` matrix cases pass; and all
   `525` applicable comparisons among the `834` pair cases pass.
3. The rise sum equals $K = 13440970859239502078545727538664847$. In 800-bit
   `flint.arb` arithmetic (cross-checked by exact rational `atanh` series
   enclosures for $\ln 2$ and $\ln 3$), $2^{71} < x_0 = 2^{143/2} - 1 < 2^{72}$,
   $2^{-116} < \Lambda_U = P \ln 2 - K \ln 3 = 1.804594... \times 10^{-35} < 2^{-115} < 2^{-100}$,
   and $5.531 \times 10^{12} < ((3 x_0 + 1)\Lambda_U)^{-1} < 5.532 \times 10^{12}$.
4. Clock row `(2, 72, 84)` is present in the 508 rows and triggers at
   $H_0 = 71.5 \le 72$. On the Clause `(b2)` geometric ramp at $H_0 = 71.5$,
   $\mu = 1.40117$, even with the looser `117/200` coefficient,
   $\kappa_0 \ge \lceil (0.40117 \cdot 71.5 + 1)/0.585 \rceil = 51$ and
   $\kappa_1 \ge \lceil (0.40117 \cdot 1.40117 \cdot 71.5 + 1)/0.585 \rceil = 71$,
   forcing $\kappa_0 + \kappa_1 \ge 122 > 84$ and falsifying the geometric ramp.

**(d2) Exact literal projected rise interval (and $\kappa_{277} = 2$ comparison).**
Fix the 278 heights $H_j$ and cofactor-percentage cells $[l_j^{\%}, h_j^{\%}]$
of the profile. Under the literal profile conditions, each integer rise
$\kappa_j$ is bounded below by
$\mathrm{low}_j := \max(2, \lceil H_j(1 - h_j^{\%}/100) \rceil, \lceil (H_{(j + 1) \bmod 278} - H_j + 1)/(117/200) \rceil)$
and bounded above by
$\mathrm{high}_j := \min(\lfloor H_j \rfloor, \lfloor H_j(1 - l_j^{\%}/100) \rfloor, \lfloor 72 \cdot 199^2 H_{(j + 1) \bmod 278} \rfloor)$.
In particular, at $j = 277$ the `incoming` constraint at $j = 0$ imposes the
exact cap $\kappa_{277} \le \lfloor 72 \cdot 199^2 \cdot (143/2) \rfloor = 203865948$
(rather than fixing $\kappa_{277} = 2$). Moreover, the largest `startCap` among
all `508` clock rows is `10,260,298,059`, which triggers only for
$0 \le j \le 112$, so **zero** triggered clock rows wrap past index `278` (the
largest row width is well below $278 - 112 = 166$, verified directly on every
row). Unrolling the acyclic difference graph on vertices $\{0, \dots, 278\}$:

- Lower endpoint: since the published rises are feasible and decreasing any
  rise down to $\mathrm{low}_j$ preserves every upper-sum clock row, the exact
  minimum feasible total is
  $\sum_{j = 0}^{277} \mathrm{low}_j = 13404889324064656160898841379619366$.
- Upper endpoint (literal): Bellman–Ford shortest-path distances $S_0 = 0, \dots, S_{278}$
  with site edges $(j, j + 1)$ of weight $\mathrm{high}_j$, reverse edges
  $(j + 1, j)$ of weight $-\mathrm{low}_j$, and nonwrapping clock edges
  $(j, j + w)$ of weight $\mathrm{riseCap}$ satisfy every difference inequality
  and carry a tight directed path of active edges from $0$ to $278$, certifying
  by LP duality the exact maximum total
  $S_{278} = 13477052394414347996192613754199754$.
- Intermediate values: decrementing the maximizing vector coordinatewise down
  to $(\mathrm{low}_j)$ realizes every integer total in the interval.
- Pinned $\kappa_{277} = 2$ comparison: replacing $\mathrm{high}_{277} = 203865948$
  by `2` shifts only the final edge $(277, 278)$ (which no clock row touches),
  reducing the upper endpoint by exactly $203865948 - 2 = 203865946$ to
  $13477052394414347996192613550333808$.

**(d3) Unrestricted frozen-height optimality via determinant-$1$ lower neighbor.**
Set $U := (P, K)$ and $L := (p_d, q_d)$ with
$p_d = 25093273470630224375724752033753782$ and
$q_d = 15832092847125917965674500891074695$. Exact integer and 800-bit
`flint.arb` arithmetic verifies:

$$
P q_d - K p_d = 1, \qquad
\Lambda_U = P \ln 2 - K \ln 3 > 0 > p_d \ln 2 - q_d \ln 3 =: \Lambda_L,
$$

and

$$
K + q_d = 29273063706365420044220228429739542
> 26616654430342583437212071849902203
= \sum_{j = 0}^{277} \lfloor H_j \rfloor.
$$

Let $(P', K')$ be ANY integer pair with $1 \le K' \le \sum_{j = 0}^{277} \lfloor H_j \rfloor$
and positive gap $\Lambda' := P' \ln 2 - K' \ln 3 > 0$. Because $\{U, L\}$ is
a unimodular $\mathbb{Z}$-basis ($P q_d - K p_d = 1$), write uniquely
$(P', K') = A U + B L$ with $A, B \in \mathbb{Z}$. Then:

- If $A \le 0$ and $B \le 0$, then $K' = A K + B q_d \le 0$, impossible.
- If $A \le 0$ and $B \ge 1$, then $\Lambda' = A \Lambda_U + B \Lambda_L < 0$,
  impossible.
- Hence $A \ge 1$. If $B \ge 1$, then $K' = A K + B q_d \ge K + q_d > \sum_{j = 0}^{277} \lfloor H_j \rfloor$,
  contradicting $K' \le \sum_{j = 0}^{277} \lfloor H_j \rfloor$.

Therefore $A \ge 1$ and $B \le 0$, giving

$$
\Lambda' = A \Lambda_U + B \Lambda_L \ge \Lambda_U,
$$

with equality if and only if $A = 1$ and $B = 0$, i.e. $(P', K') = (P, K)$.
Since $K$ is attained by the verified 278-phase profile, $(P, K)$ uniquely
minimizes the positive integer-period gap over the entire unrestricted frozen
height capacity $\sum_{j = 0}^{277} \lfloor H_j \rfloor$.
