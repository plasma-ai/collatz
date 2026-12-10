---
name: theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_proof
desc: |
  Proof of L13761: self-contained mod-2^15 descent through 1,450,000,000,
  distinct-odd packing and L328 tail yielding k >= 79,335, DEN > 3,611, and
  F_1 > (2N)^3610, congruence verification of all 40 rise rows, unconditional
  m >= 60 and global dominance m > 2.77 ln K (and m > 2.82 ln K - O(1)), and
  bounded-even-gap concentration < 0.261395.
tags: []
sources: []
created: 2026-12-10T07:20:00Z
updated: 2026-12-10T07:20:00Z
---

# theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_proof

[[theory/g0_cycles/L13761_unconditional_global_circuit_dominance_277_and_den_3611/_index|..]]

***

This proof consumes only
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]],
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], and
[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760]].
It uses no external verification bound ($F_{71}$ or $F_{68}$), no Hercher
Theorem 23, and no Subspace Theorem. All finite computations and certified
2500-bit `flint.arb` ball comparisons are verified in
[evidence/main.py](evidence/main.py).

## Proof of Clause (a): Self-contained mod-$2^{15}$ descent through $W = 1{,}450{,}000{,}000$

Set $W := 1{,}450{,}000{,}000 > 2^{30}$ and $s := 15$, $M := 2^{15} = 32{,}768$.
Write any integer $x \ge 1$ as $x = M q + t$ with $q \ge 0$ and $0 \le t < M$.
By induction on $j \in \{0, 1, \dots, 15\}$, the parity of $T^j(x)$ depends
only on $x \bmod 2^{15 - j}$ and hence agrees with the parity of $T^j(t)$. If
the first $j$ shortcut steps from $t$ include $a$ odd steps, then

$$
T^j(M q + t) = 2^{15 - j} 3^a q + T^j(t).
$$

Whenever some $1 \le j \le 15$ satisfies both $3^a \le 2^j$ and $T^j(t) < t$,
every $q \ge 0$ satisfies $T^j(M q + t) \le M q + T^j(t) < M q + t$, so the
entire residue class $t \pmod M$ strictly descends below itself. Precomputing
the $15$-step affine table $(A_t, v_t)$ ($T^{15}(M q + t) = A_t q + v_t$)
eliminates all but $1{,}296$ odd residues modulo $M$ (including $t = 1$, for
which $q \ge 1$ covers $x > 1$).

For each of the $1{,}296$ surviving odd residues $t$ and every
$x = M q + t \in [3, W]$ ($57{,}348{,}629$ seeds in total), `evidence/main.py`
applies the exact $15$-step affine block $y \mapsto A_{y \bmod M} \lfloor y / M \rfloor + v_{y \bmod M}$
repeatedly in exact Python integer arithmetic until $y < x$. Every even integer
$x \ge 2$ descends in one step ($T(x) = x/2 < x$). By strong induction on $x$,
every positive integer $1 \le x \le W$ reaches $1$ under $T$. Since a
nontrivial positive integer $T$-cycle never enters $\{1, 2\}$, every state of
every nontrivial cycle satisfies $x > W = 1{,}450{,}000{,}000 > 2^{30}$.

## Proof of Clause (b): Reduced-cell floor, packing multiplicity, `DEN > 3,611`, and conductor floor

Let $C$ be a nontrivial positive integer $T$-cycle of least period $N$, odd
count $K = g k$, $g = \gcd(N, K)$, reduced coprime cell $(p, k) = (N/g, K/g)$,
$\Lambda = N L - K \ln 3$, and $\delta = p L - k \ln 3 = \Lambda / g > 0$. By
Clause `(a)` and distinctness of the $K$ odd states of $C$, sorting them in
increasing order gives $x_j \ge W + 1 + 2 j > W + 2 j$ for $0 \le j \le K - 1$.
Applying [[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (i)–(ii)]]
($\ln(1 + 1/(3 x)) < 1/(3 x)$) gives the pointwise bound $0 < 3 W \delta < k$
and the integral packing bound

$$
g \delta = \Lambda < \sum_{j = 0}^{K - 1} \frac{1}{3(W + 2 j)}
< \frac{1}{3 W} + \int_0^K \frac{dt}{3(W + 2 t)}
= \frac{1}{3 W} + \frac{1}{6}\ln\!\left(1 + \frac{2 g k}{W}\right).
$$

Dividing both sides by $g > 0$, the right-hand side
$\frac{1}{3 W g} + \frac{1}{6 g}\ln(1 + 2 g k / W)$ is strictly decreasing in
$g > 0$ because $\frac{d}{dg}\bigl[g^{-1}\ln(1 + c g)\bigr] = g^{-2}\bigl(\frac{c g}{1 + c g} - \ln(1 + c g)\bigr) < 0$
for all $c, g > 0$. Therefore, if some positive integer $g_1$ satisfies
$g_1 \delta > \frac{1}{3 W} + \frac{1}{6}\ln(1 + 2 g_1 k / W)$, every valid
multiplicity satisfies $g < g_1$. Moreover,
$p / k = \theta + \delta / (k L) < \theta + 1/(3 W L) < 2$ (verified explicitly
in `evidence/main.py`), so $p < 2 k$ and $N = g p < 2 g k = 2 K$.

**Finite range $1 \le k < k_0 := 2{,}000{,}000$.**
Because $0 < p - k\theta < k/(3 W L) < 0.00067 < 1$, the numerator $p$ is
uniquely forced to be $\lfloor k \theta \rfloor + 1$. Using a 128-bit integer
enclosure $T_{\mathrm{lo}} = \lfloor 2^{128} \theta \rfloor$, `evidence/main.py`
verifies $k (T_{\mathrm{lo}} + 1) < p \cdot 2^{128}$ for every $1 \le k < k_0$
(certifying that the floor never straddles an integer). Since $3 L > 2$
(verified explicitly), $3 W \delta < k$ implies $p - k\theta < k/(2 W)$, which
filters candidates before checking $\gcd(p, k) = 1$ and the strict 2500-bit
`flint.arb` condition $3 W \delta_{\mathrm{lo}} < k$. Exactly $403$ coprime
cells survive; the first is $(p, k) = (125743, 79335)$, establishing
$k \ge 79{,}335$, $p \ge 125{,}743$, and $K = g k \ge 79{,}335$.

For each of the $403$ surviving cells, doubling and integer bisection using
strict lower/upper `flint.arb` endpoints finds the tightest packing ceiling
$g \le g_{\max}$ (at $(125743, 79335)$, $g = 120{,}687$ is strictly excluded,
giving $g_{\max} = 120{,}686$). Inserting $g_{\max}$ into the exact ratios

$$
\frac{p}{\log_2(2 N)} \ge \frac{p L}{\ln(2 g_{\max} p)}, \qquad
\frac{\log_2 F_1}{\log_2(2 N)} \ge \frac{p L + \ln(1 - e^{-\delta})}{\ln(2 g_{\max} p)}
$$

certifies strictly $> 3611$ and $> 3610$ on all $403$ cells, with global finite
minima $3611.123669...$ and $3610.605078...$ attained at
$(125743, 79335, g_{\max} = 120686)$.

**Infinite tail $k \ge k_0 = 2{,}000{,}000$.**
Since $2 g k / W < 2 g k$ and $\frac{1}{3 W} + \frac{1}{6}\ln(1 + 2 g k / W) < \ln(2 g k)$
for all $g \ge 1, k \ge k_0$, combining packing with
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]
($\delta > L / (360 k^{133/10})$) yields
$g / \ln(2 g k) < (360 / L) k^{133/10}$. Because $g \mapsto g / \ln(2 g k)$ is
strictly increasing for $2 g k > e$, and
$k_0^{17/10} > (360 / L) \ln(2 k_0^{16})$ holds at $k_0 = 2{,}000{,}000$ (and
persists for all $k \ge k_0$ since $k^{17/10} / \ln(2 k^{16})$ is strictly
increasing), $g \ge k^{15}$ is impossible. Hence $g < k^{15}$.

With $p > \theta k$ and $2 g p < 4 k^{16}$, we have
$\log_2(2 N) = \log_2(2 g p) < 2 + 16 \log_2 k$. Moreover,
$1 - e^{-\delta} \ge \min(\delta/2, 1/2) > L / (720 k^{133/10}) > 2^{-11} k^{-14}$
because $720 / L < 2048 = 2^{11}$ (verified explicitly), whence
$\log_2 F_1 = p + \log_2(1 - e^{-\delta}) > p - 11 - 14 \log_2 k$. For
$k \ge k_0$, $k / (2 + 16 \log_2 k)$ is strictly increasing while
$(11 + 14 \log_2 k) / (2 + 16 \log_2 k)$ is strictly decreasing, so evaluating
at $k_0 = 2{,}000{,}000$ certifies

$$
\frac{p}{\log_2(2 N)} > \frac{\theta k_0}{2 + 16 \log_2 k_0} = 9408.955307... > 9408,
\qquad
\frac{\log_2 F_1}{\log_2(2 N)} > \frac{\theta k_0 - 11 - 14 \log_2 k_0}{2 + 16 \log_2 k_0} = 9408.052851... > 9300.
$$

Thus $p / \log_2(2 N) > 3{,}611$ and $F_1 > (2 N)^{3610}$ hold unconditionally
for every nontrivial positive integer $T$-cycle. If a primitive-word estimate
$\log_2 q(w) \ge c(N/g) - C \log_2(2 N)$ with $c > 0$ and $C/c \le 3{,}611$
holds on positive-window cycle words, then on any integer cycle ($q(w) = 1$)
we get $0 = \log_2 1 \ge c \log_2(2 N) (p / \log_2(2 N) - C/c) > 0$, a
contradiction.

## Proof of Clause (c): Forty unconditionally certified natural rise rows

A rise row $(r, N_0, B)$ asserts that for every positive odd integer $x$ with
$y := x + 1 \le 2^{N_0}$, the sum of the first $r$ consecutive maximal odd-run
lengths $d_0 + \dots + d_{r - 1}$ is at most $B$. No cyclicity is used. All
$40$ rows in the statement are regenerated from exact $2$-adic congruences in
`evidence/main.py` via five exact methods:

1. *Bitmask two-run verification (all 23 width-2 rows through $N_0 = 37{,}351$).*
   Write $x + 1 = 2^a u$ ($1 \le a \le N_0$, $u \le 2^{A}$ odd with
   $A := N_0 - a$) and $\delta := B + 1 - N_0 > 0$. If the first even gap has
   length $e \ge 1$ and $d_0 + d_1 \ge B + 1$, then
   $u \equiv (1 - 2^e) I_a \pmod{2^{A + \delta + e}}$ where $I_a := 3^{-a}$,
   and $2^e < 3^a u \le 2^{2 N_0}$ bounds $e \le 2 N_0$. Working modulo
   $2^{3 N_0 + \delta + 2}$ (with $I_a$ stepped by exact division by $3$), the
   congruence $u \equiv I_a \pmod{2^e}$ bounds $e$ by the lowest set bit of
   $I_a \gg \max(1, A)$ (at $A > 0$, $u = 2^A$ is even and impossible; at
   $A = 0$, $u = 1 = 2^0$ is tested by strict comparison `residue > limit`).
   Since $I_a \equiv I_a 2^e + u \pmod{2^{A + \delta + e}}$ with $1 \le u \le 2^A$,
   the $\delta$ bits of $I_a$ starting at position $A + e$ equal either the
   $\delta$ bits at position $A$ or that $\delta$-bit word plus $1$ modulo
   $2^\delta$. Shifted bitmask intersection tests all shifts $e$ simultaneously,
   and every surviving shift undergoes the full-modulus residue check
   `((I_a - (I_a << e)) mod 2^(A + delta + e)) > 2^A`.
2. *Direct iterated three-run verification for $(3, 134, 144)$.* Putting
   $A := \max(1, N_0 - a)$ ($u < 2^A$), $p := e + c$, $q := p + f$,
   $I := 3^{-a}$, $J := 3^{-(a + c)}$, $x_1 := I(1 - 2^e)$,
   $y_1 := x_1 + 2^p J$ modulo $2^{N_0 + B + 100}$, repeated substitution gives
   $u \equiv I \pmod{2^e}$, $u \equiv x_1 \pmod{2^p}$, $u \equiv y_1 \pmod{2^q}$,
   and $u \equiv y_1 - 2^q J \pmod{2^{q + E}}$ ($E := \max(1, B + 1 - a - c)$).
   Each exponent is bounded by the lowest set bit at or above $A$ (with
   explicit word-size guard $q_{\max} + E \le W$), and every final residue is
   checked to be $\ge 2^A$ ($13{,}239{,}580$ final indices).
3. *Master parity-word congruence and meet-in-the-middle (remaining 11 width-3 rows through $2{,}247$ bits, 3 width-4 rows, and 2 width-5 rows).*
   In $y := x + 1$ coordinates, an odd step maps $y \mapsto 3 y / 2$ and an
   even step maps $y \mapsto (y + 1) / 2$. Inverting a shortcut parity word of
   length $L_0$ step by step yields the necessary congruence
   $y \equiv \sum_{[s, t)} (2^s - 2^t) 3^{-A_s} \pmod{2^{L_0}}$ summed over all
   maximal even intervals $[s, t)$ (with $A_s$ the preceding odd count).
   Deleting the first even gap (width $3$ and batched width $4$, $L_0 = \min(B + 1)$)
   or the first two even gaps (batched width $5$) leaves at most $1$, $2$, or
   $2$ remaining even intervals inside the first $L_0$ positions, whose sum
   modulo $2^{L_0}$ is $G$. Restoring the removed prefix $C$ and total deleted
   gap length $j$ yields $y \equiv C + 2^j G \pmod{2^{L_0 + j}}$, hence
   $y = 2^j z + t$ where $t = C \bmod 2^j$ and
   $z = (G - l) \bmod 2^{L_0} \le \lfloor (2^{N_0} - t) / 2^j \rfloor$
   ($l = -\lfloor C / 2^j \rfloor \bmod 2^{L_0}$). Top-bit cyclic bucket joins
   (covering wraparound past $2^{L_0}$) enumerate every candidate $y \le 2^{N_0}$
   and directly replay its exact odd-run sum; prefixes reaching position $N_0$
   already fix $y \bmod 2^{N_0}$ uniquely (with $0$ representing $2^{N_0}$) and
   are replayed directly.

## Proof of Clause (d): Unconditional $m \ge 60$ and universal global dominance

Put $\mu := 57/40$, $s_1 := 317/200$, $F := 20{,}000$, and let $w$, $P_i$, and
$\max w = 1416187 / 10^6$, $\min w = 1$, $D_{\max} = 10^6 / 1416187$ be the
transport constants of
[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760 (b)]].

**Step 1. Global Rhin + `L13760` odd-step budget.**
Rotate any nontrivial positive integer $T$-cycle to start at its minimum
$x_0 = x_* := x_{\min}$ (an odd head, since an even state or an odd predecessor
of a minimum is smaller), with $H_* := \log_2(x_* + 1)$. By `L3(ii)` and `L328`,
$\Lambda < K / (3 x_*)$ and $\Lambda > L / (360 K^{133/10})$, so
$x_* < (120 / L) K^{143/10}$ and $x_* + 1 < 256 K^{15}$ (as $120 / L + 1 < 256$),
whence $H_* < 8 + 15 \log_2 K$ for all $K \ge 1$. Summing `L13760(b3)` over
$0 \le j \le m - 1$ gives

$$
K = \sum_{j = 0}^{m - 1} d_j \le \sum_{j = 0}^{m - 1} H_j
\le (\max w)\left(\frac{s_1}{\mu}\right)^3 \frac{\mu^m - 1}{\mu - 1} \max(H_*, F)
< 5 \mu^m \max(F, H_*),
$$

since $(\max w)(s_1/\mu)^3 / (\mu - 1) = 4.585375... < 5$. The function
$x / \max(F, 8 + 15 \log_2 x)$ is strictly increasing for all $x \ge 2$
(because $15 / L < F$). For every cap $M \le 1850$, $5 F \mu^M < 2^{1000}$ and
$8 + 15 \cdot 1000 < F$; evaluating the increasing function at $2^{1000}$ first
forces $K < 2^{1000}$, hence $H_* < F$, and then gives the explicit starting
budget $K \le K_0(M) := \lceil 5 F \mu^M \rceil$.

**Step 2. Certified height profiles, Farey brackets, and marked convolutions.**
Work at fixed binary scale $S := 2^{48}$. Starting from $H_0 \le B$ on any
cycle with all heads $\ge 2^\ell$, propagate integer upper bounds $h_j$ on
$S H_j$ and $p_j$ on $S P_j$: set $h_0 = B S$, $h_j = \lceil s_1 h_{j - 1} \rceil$,
apply every eligible Clause `(c)` rise row $(r, N_0, B_r)$ with $j \ge r$ and
$h_{j - r} \le N_0 S$ via
$H_j \le H_{j - r} + (s_1 - 1) B_r - r + 2 r / 2^\ell$ (using
$\epsilon_i < 2 / x_{i + 1} \le 2 / 2^\ell$ and $b_i \ge 1$), set
$p_j = \lceil (\max w) h_j \rceil$, and for $j \ge 4$ tighten
$p_j = \min\bigl(p_j, \lceil \mu^4 \max(p_{j - 4}, F S) \rceil\bigr)$ and
$h_j = \min(h_j, p_j)$ (from `L13760(b1)` and $\min w = 1$). Then the odd
depth satisfies $d_j \le d_j(B) := \min(\lfloor h_j / S \rfloor, \lfloor (p_j / S) D_{\max} \rfloor)$.

For any odd-step budget $U$, Farey mediant insertion from $1/1 < \theta < 2/1$
until $q_l + q_u > U$ yields unimodular neighbors $p_l / q_l < \theta < p_u / q_u$
($p_u q_l - p_l q_u = 1$) certifying $\Lambda \ge \delta_U := p_u L - q_u \ln 3$
for every integer pair $(N, K)$ with $1 \le K \le U$ and $N / K > \theta$
(primitive or non-primitive). Because odd states in each circuit grow by at
least $3/2$, each circuit contributes strictly less than $1 / x_i$ to $\Lambda$,
so $\Lambda < m / x_*$. Whenever $(2^R - 1) \delta_U > M$, this forces
$H_* \le R$, allowing $U$ to be replaced by $\sum_{j = 0}^{M - 1} d_j(R)$ and
iterated.

**Step 3. Unconditional $m \ge 60$ (`(d1)`).**
Applying the profile-and-lattice sweep with $\ell = 30$ (valid by Clause `(a)`,
$W > 2^{30}$) at cap $M = 59$ cascades $K_0(59)$ to $K_{59} = 136{,}452{,}969$
and $R_{59} = 34$. For each dyadic cell $H_* \in (b, b + 1]$ ($30 \le b < 34$),
setting $U_b := \min\bigl(K_{59}, \sum_{j = 0}^{M - 1} d_j(b + 1)\bigr)$ and
expanding $(N, K) = a (p_u, q_u) + t (p_l, q_l)$ over all integers $a \ge 1$
with $a \le q_l M / (2^b L) + U_b (q_l \theta - p_l)$ and
$1 \le a q_u + t q_l \le U_b$ enumerates every admissible pair (primitive or
not) with $0 < \Lambda < M / 2^b$. Because odd states from $x_*$ grow at most
as $(3/2)^j (x_* + 1)$ and $\ln(1 + 1/(3 x)) \ge 1/(3 x + 1)$, we have
$(x_* + 1) \Lambda > s_K := 1 - (2/3)^{\min(K, 128)}$, which discards any pair
with $2^{b + 1} \Lambda < s_K$ and bounds every head's reciprocal by
$I_0 := \min(2^{-b}, \Lambda / (s_K - \Lambda))$ (computed via explicit
`.upper()` endpoints). For every integer mark $B \in [b + 1, b + 37]$, defining
$D_B(t) := \sum_{j = 1}^t d_j(B)$ and
$C_B(n) := \max_{1 \le t \le n}(D_B(t) + C_B(n - t))$ ($C_B(0) = 0$) bounds any
configuration of $n$ heads $> B$ by $K \le (M - n) B + C_B(n)$ (with verified
monotonicity $C_B(n + 1) - C_B(n) \ge B$). Taking the minimum required high
count $v_B$ across successive marks gives the joint clock ceiling
$\Lambda < M I_0 - \sum_j v_{B_j}(I_{j - 1} - I_j)$ ($I_j = 2^{-B_j}$). Because
every bound is monotone in $m \le M$, `evidence/main.py` excludes all $20$
admissible cell/pair combinations at $M = 59$, simultaneously proving $m \ge 60$
for every nontrivial positive integer $T$-cycle.

**Step 4. Universal $m > 2.77 \ln K$ and elementary asymptotic (`(d2)`–`(d3)`).**
Put $c := 277 / 100$. On $60 \le m \le 1850$, partition the integers into
consecutive blocks $[a, b]$ with $b = \min(1850, a + \max(1, \lfloor a / 40 \rfloor))$.
Bootstrapping the upper cap $b$ at $\ell = 30$ yields a simultaneous budget $U$
and height ceiling $R$ valid for every $m \in [a, b]$. For each integer
$m \in [a, b]$, setting $K_{\mathrm{ub}}(m) := \min\bigl(U, \sum_{j = 0}^{m - 1} d_j(R)\bigr)$,
`evidence/main.py` certifies $m / \ln K_{\mathrm{ub}}(m) > c$ with tightest
lower endpoint $2.774174... > 2.77$ at $m = 395$.

For $m \ge 1851$, put $s := 1/c - \ln(57/40) > 0$. If $K \ge e^{m / c}$, then
Step 1 and the monotonicity of $x / \max(F, 8 + 15 \log_2 x)$ give

$$
e^{s m} = e^{m / c} \mu^{-m} < 5 \max\!\left(F,\; 8 + \frac{15 m}{c L}\right).
$$

At $m = 1850$, certified 2500-bit `flint.arb` arithmetic verifies
$1850 s = 12.652180... > 1$, $e^{1850 s} > 5 F$, and
$e^{1850 s} > 5(8 + 15 \cdot 1850 / (c L))$. Because $s m > 1$ for all
$m \ge 1850$, both $e^{s m}$ and $e^{s m} / (8 + 15 m / (c L))$ are strictly
increasing on $[1850, \infty)$, contradicting the displayed inequality for all
$m \ge 1851$. Together with `(d1)` ($m \ge 60$), this proves
$m > (277/100)\ln K$ for every nontrivial positive integer $T$-cycle. Since
$(277/100)\ln\theta = 1.275753... > 1$, it follows universally that
$\ln K < m \ln(\log_2 3)$.

Finally, rearranging Step 1 directly gives
$m > \bigl(\ln K - \ln(5 \max(20000, 8 + 15 \log_2 K))\bigr) / \ln(57/40)$.
Since $1 / \ln(57/40) = 2.823488... > 2.82$, subtracting $2.82 \ln K$ leaves a
positive linear term in $\ln K$ minus $O(\ln \ln K)$, bounded below on $K \ge 2$,
yielding $m > (282/100)\ln K - O(1)$.

## Proof of Clause (e): Bounded even gaps ($b_i \in \{1, 2\}$)

Suppose $C$ is a nontrivial positive integer $T$-cycle with $b_i \in \{1, 2\}$
for every $1 \le i \le m$, and fix one circuit of maximal odd-run length $d$.
Among the remaining $m - 1$ circuits, let $U$ be the sum of positive height
changes $\max(0, H_{j + 1} - H_j)$ and $D$ the sum of negative height-change
magnitudes $\max(0, H_j - H_{j + 1})$. Traversing from the minimum head
$x_*$ ($H_* = \log_2(x_* + 1)$) to the selected circuit gives $d \le H_* + U$.
For every other circuit of odd-run length $a \ge 1$ and even gap $b \in \{1, 2\}$,
$H_{j + 1} - H_j \in [\beta a - b, \beta a]$ implies $H_{j + 1} - H_j \le \beta a$
when positive and $H_j - H_{j + 1} \le b - \beta a \le (2 - \beta) a$ when
negative (as $a \ge 1$). Since positive and negative circuits are disjoint,
$K - d \ge U / \beta + D / (2 - \beta)$. Closing the height telescope around
the cycle gives $D = U + (H_{\text{next}} - H_{\text{sel}}) \ge U + \beta d - 2$.
Substituting this lower bound on $D$ and $U \ge d - H_*$ into
$K - d \ge U / \beta + D / (2 - \beta)$ and simplifying via
$2 + \beta^2 + \beta(2 - \beta) = 2 \theta$ yields

$$
\frac{d}{K} \le \frac{\beta}{\theta}\left(1 - \frac{\beta}{2} + \frac{1}{K}\right) + \frac{H_*}{\theta K}.
$$

By Clause `(b)`, $K \ge 79{,}335$. Cover $K \ge 79{,}335$ by the $14$ dyadic
intervals $[79335, 2^{17}]$, $[2^{b - 1}, 2^b]$ ($18 \le b \le 30$), and the
tail $K > 2^{30}$. On each interval $[l_0, U_0]$, the Farey lower gap
$\delta_{U_0}$ gives $x_* < U_0 / (3 \delta_{U_0})$ by `L3(ii)`, hence
$H_* / K < \log_2(1 + U_0 / (3 \delta_{U_0})) / l_0$; on $K > 2^{30}$,
`L328` gives $H_* / K < (8 + 15 \log_2 K) / K \le (8 + 15 \cdot 30) / 2^{30}$.
Taking the maximum upper endpoint across all $15$ pieces in `evidence/main.py`
(attained on $[79335, 2^{17}]$ at $0.000421918...$) and substituting
$1/K \le 1/79335$ certifies

$$
\frac{d}{K} \le 0.261394... < \frac{261395}{10^6} = 0.261395.
$$
