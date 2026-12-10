---
name: theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_proof
desc: |
  Proof of L13762: Barina F_71 + Rhin L328 root cascade H_min -> 91 -> 81
  using L13760 elementary 57/40 transport and L13761's 40 rise rows,
  exhaustive unimodular lattice enumeration and marked-population clock
  exclusion of all 45 cell/pair combinations for 1 <= m <= 137, and exact
  identification of the m = 138 open relaxation at (73, 74] / p41.
tags: []
sources: []
created: 2026-12-10T07:22:00Z
updated: 2026-12-10T07:22:00Z
---

# theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_proof

[[theory/g0_cycles/L13762_certified_cycle_circuit_floor_138_under_barina_f71/_index|..]]

***

This proof consumes
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]],
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760]],
[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|L13761]],
and the explicit external hypothesis
[[../library/barina_2025_improved_verification_limit/section_6|Barina (2025), Section 6]]
($F_{71}$). The orbit growth (`L13760`), the $40$ rise rows (`L13761(c)`), and
the finite exclusion use no Padé approximants and no prime-counting bounds;
`L328` itself is Rhin's published Padé measure. All finite computations and
2500-bit `flint.arb` ball comparisons are verified in
[evidence/main.py](evidence/main.py).

## Proof of Clause (a): Certified circuit-count floor $m \ge 138$

Let $C$ be a nontrivial positive integer $T$-cycle of least period $N$, odd
count $K \ge 1$, and $m$ circuits in one least period. Rotate $C$ so that its
first head is its minimum element $x_0 = x_* := x_{\min}$ (an odd circuit head,
since any even state or odd predecessor of a minimum would be smaller), and put
$H_* := \log_2(x_* + 1)$. Assume for contradiction that $1 \le m \le M := 137$.

**Step 1. Height floor and initial odd-step budget.**
By [[../library/barina_2025_improved_verification_limit/section_6|Barina (2025), Section 6]]
($F_{71}$), every positive integer $n < 2^{71}$ reaches $1$ under $T$. Since
$C$ is disjoint from $\{1, 2\}$, every state of $C$ satisfies $x \ge 2^{71}$,
so $x_* + 1 \ge 2^{71} + 1 > 2^{71}$ and $H_* > 71$.

Put $\mu := 57/40$, $s_1 := 317/200$, $F := 20{,}000$, and
$\Lambda := N L - K \ln 3$. Exactly as in `L13761(d)` Step 1, combining
`L3(ii)` ($\Lambda < K / (3 x_*)$) with `L328`
($\Lambda > L / (360 K^{133/10})$ for every $K \ge 1$) gives
$H_* < 8 + 15 \log_2 K$, and summing `L13760(b3)` over $0 \le j \le m - 1$
gives $K < 5 \mu^m \max(F, H_*) \le 5 \mu^M \max(F, H_*)$. Since
$5 F \mu^{137} < 2^{1000}$, $8 + 15 \cdot 1000 < F$, and
$x / \max(F, 8 + 15 \log_2 x)$ is strictly increasing on $x \ge 2$ (as
$15 / L < F$), evaluating at $2^{1000}$ forces $K < 2^{1000}$, hence
$H_* < F$, and therefore yields the initial odd-step budget

$$
K \le K_0 := \lceil 5 F \mu^{137} \rceil = 118{,}205{,}154{,}562{,}059{,}262{,}182{,}597{,}424.
$$

**Step 2. Certified $40$-row height profiles and root cascade $H_* \to 91 \to 81$.**
At binary scale $S := 2^{48}$ and state floor $\ell := 71$, compute the
certified height and odd-depth profile $(h_j, d_j(B))_{0 \le j < M}$ starting
from $H_0 \le B$ exactly as in `L13761(d)` Step 2: start from $h_0 = B S$,
propagate $h_j = \lceil s_1 h_{j - 1} \rceil$, apply all $40$ unconditionally
certified rise rows $(r, N_0, B_r)$ of `L13761(c)` (independently regenerated
from $2$-adic congruences in `evidence/main.py`) via
$H_j \le H_{j - r} + (s_1 - 1) B_r - r + 2 r / 2^{71}$ whenever $j \ge r$ and
$h_{j - r} \le N_0 S$, tighten the `L13760(b1)` potential
$p_j = \min\bigl(\lceil (\max w) h_j \rceil, \lceil \mu^4 \max(p_{j - 4}, F S) \rceil\bigr)$
for $j \ge 4$ with $h_j = \min(h_j, p_j)$ ($\min w = 1$), and set
$d_j(B) := \min(\lfloor h_j / S \rfloor, \lfloor (p_j / S) D_{\max} \rfloor)$
($D_{\max} = 10^6 / 1416187$). Since $m \le M$ and all $d_j(B) \ge 0$, we have
$K = \sum_{j = 0}^{m - 1} d_j \le \sum_{j = 0}^{M - 1} d_j(B)$ whenever
$H_* \le B$.

For any odd-step budget $U$, Farey mediant search from $1/1 < \theta < 2/1$
until $q_l + q_u > U$ produces unimodular neighbors $p_l / q_l < \theta < p_u / q_u$
($p_u q_l - p_l q_u = 1$) certifying $\Lambda \ge \delta_U := p_u L - q_u \ln 3$
for every integer pair $(N, K)$ with $1 \le K \le U$ and $N / K > \theta$
(primitive or non-primitive; `evidence/main.py` also independently verifies the
five named Farey thresholds `p35`, `p39`, `p41`, `p43`, and `p49`). Because
odd states within each circuit increase by at least $3/2$, each circuit
contributes strictly less than $1 / x_i$ to $\Lambda$, giving
$\Lambda < m / x_* \le M / x_*$. Hence $(2^R - 1) \delta_U > M$ implies
$x_* < 2^R - 1$, i.e. $H_* \le R$, which replaces $U$ by
$\sum_{j = 0}^{M - 1} d_j(R)$.

Iterating this cascade from $K_0$ at $M = 137$ yields two exact reductions:

1. From $K_0$, the Farey gap forces $H_* \le 91$, tightening the budget to
   $K_1 = \sum_{j = 0}^{136} d_j(91) = 1{,}135{,}071{,}822{,}937{,}691{,}499{,}741$.
2. From $K_1$, the tighter Farey gap forces $H_* \le 81$, tightening the budget
   to $K_2 = \sum_{j = 0}^{136} d_j(81) = 1{,}134{,}879{,}162{,}296{,}603{,}674{,}218$.

Thus $71 < H_* \le 81$ and $1 \le K \le K_2$.

**Step 3. Exhaustive unimodular lattice enumeration across the ten dyadic cells.**
Partition $(71, 81]$ into the ten dyadic cells $(b, b + 1]$ for
$b \in \{71, 72, \dots, 80\}$. In cell $b$, $H_* \le b + 1$ gives the cell
odd-step cap $U_b := \min\bigl(K_2, \sum_{j = 0}^{136} d_j(b + 1)\bigr)$, while
$H_* > b$ gives $x_* \ge 2^b$ and hence $0 < \Lambda < M / 2^b$. Letting
$p_l / q_l < \theta < p_u / q_u$ be the Farey bracket for $U_b$, unimodularity
writes every integer pair $(N, K)$ uniquely as
$(N, K) = a (p_u, q_u) + t (p_l, q_l)$ with integers $a, t$. Since
$a = q_l N - p_l K = q_l \Lambda / L + K (q_l \theta - p_l)$, every admissible
pair with $1 \le K \le U_b$ and $0 < \Lambda < M / 2^b$ (including all
non-primitive pairs with $\gcd(N, K) > 1$) satisfies

$$
1 \le a \le \left\lfloor \frac{q_l M}{2^b L} + U_b (q_l \theta - p_l) \right\rfloor,
\qquad
-\left\lfloor \frac{a q_u - 1}{q_l} \right\rfloor \le t \le \left\lfloor \frac{U_b - a q_u}{q_l} \right\rfloor.
$$

Enumerating this exact finite box across all ten cells $71 \le b \le 80$ yields
exactly $45$ admissible cell/pair combinations $(b, K, \Lambda)$ ($29$
primitive and $16$ non-primitive).

**Step 4. Lower clock cut and joint marked-population convolution exclusion.**
Follow the odd states of $C$ starting from $x_*$. At odd index $j \ge 0$, the
shifted value satisfies $x_j + 1 \le (3/2)^j (x_* + 1)$. Using
$\ln(1 + 1/(3 x)) \ge 1/(3 x + 1)$ and summing the geometric series over
$0 \le j < K$ gives

$$
\Lambda = \sum_{j = 0}^{K - 1} \ln\!\left(1 + \frac{1}{3 x_j}\right)
\ge \sum_{j = 0}^{K - 1} \frac{1}{3(3/2)^j (x_* + 1) - 2}
> \frac{1}{3(x_* + 1)} \sum_{j = 0}^{K - 1} \left(\frac{2}{3}\right)^j
= \frac{1 - (2/3)^K}{x_* + 1}.
$$

Putting $s_K := 1 - (2/3)^{\min(K, 128)} \le 1 - (2/3)^K$, any pair with
$2^{b + 1} \Lambda < s_K$ contradicts $x_* + 1 \le 2^{b + 1}$ and is discarded.
For every remaining pair, $s_K > \Lambda$ holds strictly (verified explicitly),
giving $x_* > s_K / \Lambda - 1 = (s_K - \Lambda)/\Lambda$ alongside
$x_* \ge 2^b$, so every circuit head $x_i$ satisfies
$1 / x_i \le 1 / x_* \le I_0 := \min\bigl(2^{-b}, \Lambda / (s_K - \Lambda)\bigr)$
(computed in `evidence/main.py` using explicit `.upper()` endpoints without
relying on `min` of overlapping balls).

For each integer mark $B \in [b + 1, b + 37]$, at least one circuit head of $C$
(namely $x_*$) has height $\le B$. Define $D_B(t) := \sum_{j = 1}^t d_j(B)$
($1 \le t \le M$) and the superadditive convolution $C_B(0) := 0$,
$C_B(n) := \max_{1 \le t \le n}(D_B(t) + C_B(n - t))$ ($1 \le n \le M$).
Splitting the cyclic list of circuit heads at the heads of height $\le B$ into
maximal strings of heads above $B$ (say $n \in [0, m - 1]$ high heads in total)
yields $K \le (m - n) B + C_B(n) \le (M - n) B + C_B(n)$. Direct verification
confirms $C_B(t + 1) - C_B(t) \ge B$ for every mark $B$ (and explicitly checks
all superadditivity inequalities $D_B(a) + C_B(n - a) \le C_B(n)$ at $B = 80$
and $B = 85$), so $n \mapsto (M - n) B + C_B(n)$ is nondecreasing on
$0 \le n \le M - 1$. If $B + C_B(M - 1) < K$, the pair is excluded immediately;
otherwise the least $v_B \in \{0, \dots, M - 1\}$ with
$(M - v_B) B + C_B(v_B) \ge K$ is a rigorous lower bound on the number of heads
in $C$ with height $> B$ (hence reciprocal $< 2^{-B}$).

Sweeping marks $B_1 < B_2 < \dots$ with $I_j := 2^{-B_j} < I_{j - 1}$ subtracts
at least $v_{B_j}(I_{j - 1} - I_j)$ from the trivial head-reciprocal sum
$m I_0 \le M I_0$ (each head subtracts increments only up to its attained
height bin), yielding the joint upper clock bound

$$
\Lambda < \sum_{i = 0}^{m - 1} \frac{1}{x_i}
\le M I_0 - \sum_j v_{B_j}(I_{j - 1} - I_j).
$$

Certified 2500-bit `flint.arb` evaluation with explicit `.upper()`/`.lower()`
endpoints confirms that all $45$ admissible cell/pair combinations at $M = 137$
violate either the capacity bound or this joint clock bound (with minimum
relative clock margin $> 0.53\%$). Because every bound is monotone in
$m \le 137$, no nontrivial positive integer $T$-cycle can have $1 \le m \le 137$.
Therefore $m \ge 138$.

## Proof of Clause (b): Exact first open relaxation at $m = 138$

Executing the identical cascade, lattice enumeration, and marked-population
clock sweep at cap $M = 138$ in `evidence/main.py` passes all earlier cells and
reaches a first surviving cell/pair relaxation at $b = 73$ ($H_* \in (73, 74]$)
with the coprime pair

$$
(N, K) = (325919355854421968365,\; 205632218873398596256),
$$

whose odd count $K = 205{,}632{,}218{,}873{,}398{,}596{,}256$ equals the exact
denominator sum $q_l + q_u$ of the `p41` unimodular Farey bracket. No integer
cycle realizing this relaxation is claimed or exhibited.
