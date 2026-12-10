---
name: theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_proof
desc: |
  Proof of L13750: LTE single-profile collapse and semistable EF Theorem 8.1
  one-circuit counts, exact 3^(2 mu) cancellation and 465-profile two-circuit
  crossing bound F_(12/5)(2) <= 19,571,569,585,630, r-circuit anchoring
  lowering the cycle dominance threshold to ln m >= 23 (m >= 9,547,073,247),
  and sharp double-spike valley rigidity across fixed, polynomially bounded,
  and unrestricted incoming gaps.
tags: []
sources: []
created: 2026-12-10T01:21:00Z
updated: 2026-12-10T01:21:00Z
---

# theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_proof

[[theory/g0_cycles/L13750_two_circuit_crossing_threshold_23_and_valley_rigidity/_index|..]]

***

Clauses `(a)` and `(c)` consume no corpus claims; Clause `(b)` consumes
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]] and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]. External
Diophantine inputs are
[[../library/evertse_ferretti_2013_quantitative_subspace/_index|Evertse and Ferretti (2013)]]
(Theorems 3.1, 3.3, and 8.1, p. 540, using the projective sup-norm height
$H(\mathbf x) = \prod_v \|\mathbf x\|_v$ and twisted height
$H_{\mathcal L, \mathbf c, Q}$ of
[[../library/evertse_ferretti_2013_quantitative_subspace/definitions|definitions]])
and the qualitative rational
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Subspace Theorem (Corvaja–Zannier 2005, p. 741)]].

## Preliminaries: Evertse–Ferretti Theorem 8.1 in dimension 2

We recall the specialization of Evertse–Ferretti (2013), Theorem 8.1 (Annals of
Mathematics **177** (2013), p. 540, equations `(8.1)–(8.11)`) over $K = \mathbb Q$
with $n = 2$ and place set $S = \{\infty, 2, 3\}$ ($R := |S| = 3$). Let
$\mathcal L = (\mathbf L_v)_{v \in S}$ be linearly independent rational linear
forms in $X, Y$ at each $v \in S$, with coordinate forms $(X, Y)$ outside $S$
(in particular at the non-archimedean place $v_0 = 5 \notin S$, satisfying
`(8.8)`), and real weights $\mathbf c = (c_{i v})$ satisfying
$\sum_{i = 1}^2 c_{i v} = 0$ for each $v$, $\sum_{v \in S} \max_i c_{i v} = 1$,
and $c_{i v} = 0$ for $v \notin S$. Assume every nonzero $2 \times 2$ minor
has $|\det| = 1$ and all coefficients lie in $\{0, 1\}$, so the exterior height
and determinant invariants satisfy $H_{\mathcal L} = \Delta_{\mathcal L} = 1$.
For every proper nonzero subspace $U \subset \overline{\mathbb Q}^2$ (i.e.
every 1D line), its stability weight `(2.19)` is

$$
w_{\mathcal L, \mathbf c}(U) = \sum_{v \in S} \min_{\substack{i \in \{1, 2\} \\ L_{i v}|_U \ne 0}} c_{i v}.
$$

If the system is strictly semistable in the sense of `(8.9)` — namely
$w_{\mathcal L, \mathbf c}(U) < 0$ for every 1D subspace $U$ — then for any
$0 < \delta \le 1$, Theorem 8.1 gives an integer

$$
M_2 := \lfloor 61 n^6 2^{2 n} \delta^{-2} \ln(22 n^2 2^n R / \delta) \rfloor
= \lfloor 62464\, \delta^{-2} \ln(1056 / \delta) \rfloor
$$

such that all $Q \ge C_2 := (2 H_{\mathcal L})^{M_2^{2 M_2}} = 2^{M_2^{2 M_2}}$
for which there exists a nonzero $\mathbf x \in \mathbb Q^2$ with
$H_{\mathcal L, \mathbf c, Q}(\mathbf x) \le Q^{-\delta}$ lie in the union of
at most $M_2$ intervals $[Q_h, Q_h^{\omega_2})$ with $\omega_2 := M_2^{5/2}$.

**Verification of semistability `(8.9)` for our three-place system.**
Given $0 < t, s, r \le 1$ with $t + s + r = 2 + \epsilon$ ($\epsilon > 0$),
assign at $\infty$: forms $(X, Y)$ with weights $(+t/(2+\epsilon), -t/(2+\epsilon))$;
at $2$: forms $(X+Y, Y)$ with weights $(-s/(2+\epsilon), +s/(2+\epsilon))$;
at $3$: forms $(X, Y)$ with weights $(-r/(2+\epsilon), +r/(2+\epsilon))$.
Locally $\sum_i c_{i v} = 0$, and globally
$\sum_{v \in S} \max_i c_{i v} = (t + s + r)/(2 + \epsilon) = 1$. Every
$2 \times 2$ determinant is $\pm 1$, so $H_{\mathcal L} = \Delta_{\mathcal L} = 1$.
The three small forms $Y, X + Y, X$ have pairwise distinct 1D kernels
$\{Y = 0\}, \{X + Y = 0\}, \{X = 0\}$ in $\overline{\mathbb Q}^2$. Thus:

- on a generic line $U$ where none of $Y, X + Y, X$ vanishes, every place picks
  its minimum weight, giving $w(U) = -(t + s + r)/(2 + \epsilon) = -1 < 0$;
- on the kernel of one small form with weight magnitude $w \in \{t, s, r\} \subset (0, 1]$,
  that single place must pick $+w/(2 + \epsilon)$ while the other two places
  pick their negative weights, giving
  $w(U) = -1 + 2 w / (2 + \epsilon) \le -1 + 2 / (2 + \epsilon) = -\epsilon / (2 + \epsilon) < 0$.

Hence `(8.9)` holds for every 1D subspace $U$. Now suppose a primitive integer
vector $\mathbf x = (X, Y) \in \mathbb Z^2$ with $H = \max(|X|, |Y|)$ satisfies
$|Y|_\infty / H \le H^{-t}$, $|X + Y|_2 \le H^{-s}$, and $|X|_3 \le H^{-r}$.
Put $Q := H^{1 + \epsilon / 2}$ and $\delta := \epsilon / (2 + \epsilon)$, so
$H^w = Q^{2 w / (2 + \epsilon)}$ for each $w \in \{t, s, r\}$. At each active
place $v \in S$, the small form has $c_{i v} = -w / (2 + \epsilon)$ and
$|L_{\text{small}}(\mathbf x)|_v Q^{-c_{i v}} \le \|\mathbf x\|_v Q^{-2 w / (2 + \epsilon)} Q^{+w / (2 + \epsilon)} = \|\mathbf x\|_v Q^{-w / (2 + \epsilon)}$,
while its companion form has $c_{i v} = +w / (2 + \epsilon)$ and
$|L_{\text{comp}}(\mathbf x)|_v Q^{-c_{i v}} \le \|\mathbf x\|_v Q^{-w / (2 + \epsilon)}$.
Multiplying over all places (via `(2.13)`) gives

$$
H_{\mathcal L, \mathbf c, Q}(X, Y)
= \prod_v \max_{i = 1, 2} \bigl(|L_{i v}(X, Y)|_v Q^{-c_{i v}}\bigr)
\le H \cdot Q^{-(t + s + r)/(2 + \epsilon)} = H Q^{-1} = Q^{-\delta}.
$$

**Scale counting from Theorem 8.1.**
Suppose every eligible crossing at scale $U = B^j h_* \ge U_0$ ($h_* \ge 1$)
produces $(X, Y)$ satisfying the system above with $l_H U \le \log_2 H \le u_H U$.
Set $q_l := (1 + \epsilon / 2) l_H$, so $\log_2 Q \ge q_l U$. For any integer
upper bound $D \ge M_2$:
1. Ineligible scales $U = B^j h_* < U_0$ satisfy $j < (\ln U_0)/\ln B$, so there
   are at most $n_0 := \lceil (\ln U_0)/\ln B \rceil$ such indices $j \ge 0$.
2. Eligible scales with $Q < C_2 = 2^{M_2^{2 M_2}}$ satisfy
   $q_l B^j \le \log_2 Q < D^{2 D}$, so
   $j < (2 D \ln D - \ln q_l)/\ln B$, contributing at most
   $n_c := \max(0, \lceil (2 D \ln D - \ln q_l)/\ln B \rceil)$ scales across
   *all* profiles sharing $(\epsilon, l_H)$.
3. Inside any single high interval $[Q_h, Q_h^{\omega_2})$, the largest and
   smallest represented scales satisfy
   $U_{\max} / U_{\min} < (u_H / l_H) \omega_2 \le (u_H / l_H) D^{5/2}$; since
   $k$ distinct grid levels have ratio $\ge B^{k - 1}$, we have
   $k - 1 < ((5/2)\ln D + \ln(u_H/l_H))/\ln B$, hence at most
   $n_I := \lceil ((5/2)\ln D + \ln(u_H/l_H))/\ln B \rceil$ scales per interval.

Summing over $P_{\mathrm{prof}}$ profiles sharing $(\epsilon, l_H, u_H)$ gives
at most $n_0 + n_c + P_{\mathrm{prof}} n_I D$ total fast crossings.

## Proof of Clause (a): One- and two-circuit fast-crossing ceilings

**Proof of (a1).**
For any circuit $x \mapsto z$, $a = v_2(x + 1) \le h(x)$ and
$h(z) \le h(x) + d a \le \theta h(x)$. Since $B > \theta$, a one-circuit
crossing $t_{j + 1}^{(B)} - t_j^{(B)} = 1$ forces $j \ge 1$ (at $j = 0$,
$h(x_1) \le \theta h_* < B h_*$). Anchoring at $t_j^{(B)} - 1$ gives three
consecutive valleys $x_0, x_1, x_2$ with $U := B^j h_*$, $h_0 < U$,
$h_1 \ge B U / \theta$, $h_1 < \theta U$, and $h_2 \ge B U$. Putting
$a, a'$ for the first two odd-run lengths, $b$ for the intervening even gap,
$u = (x_0 + 1)/2^a$, $u' = (x_1 + 1)/2^{a'}$, $A = 3^a u = 2^b x_1 + 1$,
$V = 2^b - 1$, $g = \gcd(A, V)$, $(X, Y) = (A/g, V/g)$, $H = X$, $L = \log_2 H$,
and $N = v_2(X + Y) = b + a'$, we have $L \le h_0 + d a < \theta U$,
$\log_2(X/Y) > h_1 - 1$, $L > h_1 - 1$, and $a' \le N < L + 1$.

By lifting the exponent at the prime $3$, $v_3(2^b - 1) = 0$ for odd $b$, and
for even $b = 2 k$, $v_3(4^k - 1) = 1 + v_3(k) = 1 + v_3(b/2)$. Thus
$3^{v_3(g)} \le 3^{v_3(2^b - 1)} \le 3 b$, giving
$\theta v_3(X) \ge \theta a - \log_2(3 b)$ with $3 b < 3 \theta U < 5 U$.

- *Evertse–Ferretti Theorem 3.3 ($U_0 = 4096$):* For $U \ge 4096$, dyadic
  subdivision using $10 \cdot 4096 < 2^{32}$ gives $\log_2(5 U) \le U/128$.
  With $l = 19/12 < \theta < c = 27/17$, $v = B/c$, $D_a = (v - 1)/(c - 1)$,
  $f = (B - c)/(c - 1)$, we have $h_1 > v U$, $a > D_a U$, $a' > f U$, and the
  single fixed weight triple $(t, s, r)$ satisfies $(v - 1/4096)/c > t$,
  $f/c > s$, and $((1 - r) l + r) D_a - r > 1/128$ (since
  $\theta a - r L \ge \theta a - r(U + d a) > [((1 - r)l + r) D_a - r] U$).
  At $B = 9/4$ take $(89/100, 7/10, 157/200)$ ($\epsilon = 3/8$), and at
  $B = 12/5$ take $(19/20, 173/200, 181/200)$ ($\epsilon = 18/25$). Both clear
  Theorem 3.3's cutoff $C_1 = 2^{2/\epsilon}$ via $L > v U - 1 > 2/\epsilon$,
  and satisfy $f B > c + 1/4096$, so $N_2 > f B U_1 > c U_1 + 1 > N_1$ puts at
  most one eligible scale on the distinguished line. Theorem 3.3 supplies at
  most $I = \lfloor 10^8 \cdot 2^{18} \epsilon^{-2} \ln(9/\epsilon) \rfloor$
  high intervals of width $\omega = 6 \epsilon^{-1} \ln 9$, each containing at
  most $k_B = 5$ (for $9/4$) or $4$ (for $12/5$) scales, plus $n_0 \le 12$
  ineligible scales and $1$ distinguished-line scale:
  $F_{9/4}(1) \le 13 + 5 \cdot 592432173015275 = 2{,}962{,}160{,}865{,}076{,}388 < 3 \cdot 10^{15}$
  and
  $F_{12/5}(1) \le 13 + 4 \cdot 127720796630698 = 510{,}883{,}186{,}522{,}805 < 5.2 \cdot 10^{14}$.
- *Evertse–Ferretti Theorem 8.1 ($U_0 = 2^{20}$):* Using the tighter rational
  enclosure $l = 1584962/10^6 < \theta < c = 1584963/10^6$ and
  $\log_2(5 U) \le 24 U / 2^{20}$ for $U \ge 2^{20}$ (since $10 \cdot 2^{20} < 2^{24}$),
  rounding $t = (v - 2^{-20})/c$, $s = f/c$,
  $r = (l D_a - 24 \cdot 2^{-20})/(1 + (l - 1) D_a)$ down to $10^{-5}$ gives
  $(89566, 71729, 80083)/10^5$ ($\epsilon = 20689/50000$) at $B = 9/4$ and
  $(95537, 87908, 92013)/10^5$ ($\epsilon = 37729/50000$) at $B = 12/5$, with
  $(l_H, u_H) = (v - 2^{-20}, c)$. Applying the Theorem 8.1 scale count gives
  $F_{9/4}(1) \le 18 + 765577270 + 52 \cdot 18547882 = 1{,}730{,}067{,}152$ and
  $F_{12/5}(1) \le 16 + 247194208 + 46 \cdot 6873179 = 563{,}360{,}458$.

**Proof of (a2).**
For a two-circuit crossing $t_{j + 1}^{(B)} - t_j^{(B)} \le 2$ at $B = 12/5$,
anchor at $\max(0, t_j^{(B)} - 1)$ (including $j = 0$). The anchored arc has
initial height $\le U$, terminal height $\ge B U$, and either $2$ or $3$ runs
(one run lifts height by at most $\theta < 12/5$), with total odd depth
$W \ge (B - 1) U / d$.

Select two runs $i < j$ in the arc with odd depths $a, c'$, intervening odd
depth $e$ ($e = 0$ if adjacent, or $e = a_1$ if $i = 0, j = 2$), and $G$ total
shortcut steps from exit of run $i$ to start of run $j$. Iterating the shifted
shortcut map $x + 1 \mapsto \frac{3}{2}(x + 1)$ (odd) and
$x + 1 \mapsto \frac{1}{2}(x + 1) + \frac{1}{2}$ (even) gives

$$
A := 3^{a + e} u_i, \qquad A + V = 2^G (x_j + 1) = 2^N u_j, \qquad N := G + c',
$$

where $V = 2^{g_0} - 1$ (if adjacent) or
$V = 3^e(2^{g_0} - 1) + 2^{g_0 + e}(2^{g_1} - 1)$ (if one intermediate run of
depth $e$ lies between gaps $g_0, g_1$, with $G = g_0 + e + g_1$). In both
cases $V$ is odd and positive, and tracking the shifted carry divided by the
elapsed power of $2$ ($w \mapsto (w + 1)/2$ on even steps, $w \mapsto 3 w / 2$
on odd steps, starting from $w = 0$) gives $V / 2^G \le (3/2)^e$.

Factor $g := \gcd(A, V) = 3^\mu g'$ ($\gcd(g', 6) = 1$) and set
$(X, Y) := (A/g, V/g)$, $H := \max(X, Y)$, $L := \log_2 H$. Taking forms
$(X, Y)$ at $\infty$, $(X + Y, Y)$ at $2$, and $(X, Y)$ at $3$, all finite
sup-norms are $1$ ($X, Y$ odd, coprime), so the product $P$ of the six
normalized ratios satisfies

$$
P H^2 = 2^{-N} X Y |X|_3 |Y|_3
= 2^{-N} \cdot \frac{3^{a + e} u_i \cdot V}{3^{2 \mu} (g')^2}
\cdot 3^{-(a + e + v_3(u_i) - \mu)} \cdot 3^{-(v_3(V) - \mu)}
= \frac{2^{-N} u_i V}{3^{v_3(u_i) + v_3(V)} (g')^2}
\le 2^{-\sigma},
$$

where the factor $3^{2 \mu}$ cancels identically and
$2^{-N} u_i V = 2^{-c'} (u_i / 2^0) (V / 2^G) \le 2^{-c'} (2^{h_i - a}) (3/2)^e = 2^{-\sigma}$
with $\sigma := a + c' - h_i - d e$. Also $2 H \ge X + Y \ge 2^N$, so
$L \ge N - 1 \ge \sigma - 1$.

*Optimal 2-of-3 run selection.* If there are $2$ runs, select $(0, 1)$, giving
$\sigma \ge W - U$. If there are $3$ runs with depths $a_0, a_1, a_2$ summing
to $W$, the pairs $(0, 1), (1, 2), (0, 2)$ satisfy respectively
$\sigma \ge W - U - a_2$, $\sigma \ge W - U - \theta a_0$ (using
$h_1 \le U + d a_0$), and $\sigma \ge W - U - \theta a_1$. Choosing the pair
minimizing $\min(a_2, \theta a_0, \theta a_1) \le \frac{\theta}{\theta + 2} W$
gives $\sigma \ge \frac{2}{\theta + 2} W - U$. For $U \ge U_0 = 2^{20}$,
$V / 2^G \le 2^{d e}$ while $(A + V)/2^G = 2^{h_j}$, and in every case
$h_j > d e + 1$ (adjacent: $h_j \ge B U / \theta^2 > 1$; skipped middle:
$h_j \ge B U / \theta$ while $e \le \theta U$ and $B/\theta - d \theta > 0.587$),
forcing $A > V$, hence $H = X$ and $L \le \log_2 A = h_i + d a + \theta e$.
For adjacent pairs $L \le \theta^2 U$ (and $\le \theta U$ for 2 runs); when
$(0, 2)$ is chosen, $a_1 \le W/(\theta + 2)$ gives
$L \le \theta U + \theta W/(\theta + 2) \le p(w) U$ with $w := W/U$ and
$p(w) := c + c w / (l + 2)$. Since $(k w - 1)/p(w)$ ($k := 2/(c + 2)$) has
positive derivative numerator $k c + c/(l + 2) > 0$, evaluating at
$w_0 = (B - 1)/(c - 1)$ certifies $U/3 < L < (41/10) U$ and
$(\sigma - 1)/L > 126/1000$ uniformly for all $U \ge 2^{20}$.

*Fixed exponent profiles.* Since $X, Y$ are coprime, at most one is divisible
by $3$. If $v_3(X) = 0$, then $\log_2(H/Y)/L + \log_2(3^{v_3(Y)})/L \le 1$
(as $Y \ge 3^{v_3(Y)}$) while $N/L \le 1 + 1/L$, making total saving
$\le 2 + 1/L < 2 + \sigma/L$, contradicting $P H^2 \le 2^{-\sigma}$. Thus
$v_3(X) > 0 = v_3(Y)$ necessarily. Putting $t_0 := \log_2(H/Y)/L$,
$s_0 := \min(1, N/L)$, $r_0 := \log_2(3^{v_3(X)})/L \in [0, 1]$, we have
$t_0 + s_0 + r_0 > 2 + 126/1000$. Rounding $t_0, r_0$ down to multiples of
$1/32$ as $t = 1 - i/32, r = 1 - j/32$ and setting $\epsilon := 126/1000 - 2/32 = 127/2000$
and $s := 2 + \epsilon - t - r$ produces $0 < t, s, r \le 1$ summing to
$2 + \epsilon$ across exactly $\binom{\lfloor 32(1 - \epsilon) \rfloor + 2}{2} = \binom{31}{2} = 465$
profiles, all sharing $(\epsilon, l_H, u_H) = (127/2000, 1/3, 41/10)$.

Applying Theorem 8.1 with $D = M_2 = 688{,}861{,}061$, $n_0 = 16$, shared
$n_c = 32{,}025{,}590{,}349$, and $n_I = 61$ yields

$$
F_{12/5}(2) \le n_0 + n_c + 465 \cdot n_I \cdot D = 19{,}571{,}569{,}585{,}630 < 1.96 \cdot 10^{13}.
$$

Since every completed $(12/5)$-level takes $1$, $2$, or $\ge 3$ circuits,
$3 J \le M + F_{12/5}(1) + F_{12/5}(2) \le M + 19{,}572{,}132{,}946{,}088$.
Applying Theorem 3.3 instead ($I = 32{,}206{,}476{,}145{,}150{,}339$,
occupancy $9$, and at most $3$ scales per distinguished line since
$B^3/3 > 41/10 + 2^{-20}$ separates binary orders $N$ modulo $3$) gives
$F_{12/5}(2) \le 16 + 465(3 + 9 I) = 134{,}784{,}102{,}667{,}454{,}170{,}126$.

## Proof of Clause (b): Cycle sub-exponential dominance threshold $\ln m \ge 23$

For any integer $r \in \{1, 2, 3, 4\}$ and rationals $\gamma > \theta$,
$B > \theta^r$ with $B \ge \gamma \theta^{r - 1}$, every crossing
$t_{j + 1}^{(B)} - t_j^{(B)} \le r$ has $j \ge 1$ and exact length $r$
(as $\le r - 1$ circuits raise height by at most $\theta^{r - 1} < B / \gamma < B$,
and even $r$ circuits from $j = 0$ raise height by at most $\theta^r < B$).
Anchoring at $t_j^{(B)} - 1$ gives $r + 1$ circuits from height $< U$ to
$\ge B U$; hence the height after the first two circuits is at least
$B U / \theta^{r - 1} \ge \gamma U$, so those first two circuits satisfy the
exact one-circuit single-profile system for $\gamma$ while grid indices are
counted at the larger ratio $B$. Thus $(r + 1) J \le m + F_B(r)$ on any cycle
of $m$ circuits (and $3 J \le m + F_{12/5}(1) + F_{12/5}(2)$ for the mixed
$B = 12/5$ bound).

Now let $C$ be a nontrivial positive integer $T$-cycle with $K \ge 2$ odd
steps, $S$ shortcut steps, $m$ circuits, and minimum valley $x_*$. By `L3(iii)`
and `L328`, $x_* < K/(3(S - K\theta)\ln 2) < (120/\ln 2) K^{143/10}$, so
$x_* + 1 < 175 K^{143/10}$ and $175^{10} < 2^{77}$ gives
$h_* = \log_2(x_* + 1) < (77/10 + 143/10)\log_2 K = 22 \log_2 K$, whence
$\ln h_* < 7/2 + \ln \ln K$ (as $22/\ln 2 < e^{7/2}$). Putting $Y := \ln K$
and using $K \le m \max h_i < m h_* B^{1 + J}$ with
$(r + 1) J \le m + A$ gives

$$
Y - \ln Y < \ln m + \frac{7}{2} + (\ln B)\Bigl(1 + \frac{m + A}{r + 1}\Bigr).
$$

Put $g_r := (r + 1)\lambda - \ln B > 0$. If $\lambda m \ge 1$ and
$g_r m \ge (\ln B) A + (r + 1)(2 \ln m + 7/2 + \ln B)$, then since
$\ln \lambda < 0$ we get
$\lambda m - \ln(\lambda m) > \lambda m - \ln m \ge \ln m + 7/2 + (\ln B)(1 + (m + A)/(r + 1)) > Y - \ln Y$;
by strict monotonicity of $y \mapsto y - \ln y$ on $[1, \infty)$ (and trivially
when $Y < 1$), this forces $Y < \lambda m$, i.e. $\ln K < m \ln(\log_2 3)$
(and $S < 2 K$ since $(3 x + 1)/x < 4$ for every odd $x \ge 1$). Replacing
$2 \ln m$ by $100$ and checking $\ln m < 50$ and $g_r m > 2(r + 1)$ certifies
monotonicity for all larger $m$. Certified 160-digit `flint.arb` evaluation
(in [evidence/main.py](evidence/main.py)) verifies every row:

- EF 8.1 $r = 1$ ($\gamma = B = 2.348$, $\epsilon = 63816/10^5$):
  $F_B(1) \le 756{,}104{,}008$, sufficient $m \ge 9{,}553{,}172{,}188$ ($\ln m = 22.9801... < 23$);
- EF 8.1 $r = 2$ ($\gamma = 2.338, B = 3.705644$):
  $F_B(2) \le 526{,}588{,}727$, sufficient $m \ge 9{,}603{,}392{,}045$;
- EF 8.1 $r = 3$ ($\gamma = 2.338, B = 5.873308$):
  $F_B(3) \le 390{,}211{,}496$, sufficient $m \ge 9{,}618{,}521{,}228$ (exact 160-dps: $9{,}618{,}521{,}227$);
- EF 8.1 $r = 4$ ($\gamma = 2.342, B = 9.324902$, $\epsilon = 62461/10^5$):
  $F_B(4) \le 299{,}809{,}026$, sufficient $m \ge 9{,}547{,}073{,}247$ (exact 160-dps: $9{,}547{,}073{,}246$; $\ln m = 22.9795... < 23$);
- EF 3.3 $r = 1$ ($\gamma = B = 2.370$, $\epsilon = 68763/10^5$):
  $F_B(1) \le 570{,}315{,}895{,}189{,}174$, sufficient $m \ge 8{,}451{,}179{,}317{,}364{,}063$ ($\ln m = 36.6730... < 36.68$);
- Mixed $B = 12/5$ ($r = 2, A = F_{12/5}(1) + F_{12/5}(2) \le 19{,}572{,}132{,}946{,}088$):
  sufficient $m \ge 33{,}849{,}003{,}145{,}144$ ($\ln m = 31.1529... < 32$).

## Proof of Clause (c): Sharp double-spike valley rigidity

**Proof of (c1) (fixed gap $b$).**
If distinct positive odd integers $z < w$ satisfy $2^{v_2(z + 1)} \ge z^\alpha$,
$3^{v_3(2^b z + 1)} \ge z^\beta$ and the same for $w$, then subtracting
$(w + 1) - (z + 1) = w - z$ and $(2^b w + 1) - (2^b z + 1) = 2^b(w - z)$ (with
$2^b$ a $3$-adic unit) shows that
$2^{\min(v_2(z + 1), v_2(w + 1))} 3^{\min(v_3(2^b z + 1), v_3(2^b w + 1))} \mid (w - z)$.
Since $w > z > 0$, this gives $w - z \ge z^\alpha \cdot z^\beta = z^{\alpha + \beta}$.

If $\alpha + \beta > 1$, shrink $\alpha, \beta$ proportionally if needed so
$0 < \epsilon := \alpha + \beta - 1 \le 1$. On the primitive point $(z, 1)$
($H = z$), take forms $(X, Y)$ at $\infty$, $(X + Y, Y)$ at $2$, and
$(2^b X + Y, Y)$ at $3$, with exponents $(0, -1)$, $(-\alpha, 0)$, and
$(-\beta, 0)$. All three local determinant norms are $1$ (as $2^b$ is a $3$-adic
unit), $n = 2$, $R = 4$ (accounting for the three places plus non-unit
coefficients at $\infty$, or $S = \{\infty, 2, 3\}$ with $R = 3$ and $H^* = 2^b$;
conservatively $R = 4, H^* = 2^b, D = 1$). Every proper rational line in
$\mathbb Q^2$ contains at most one point of the form $(z, 1)$, so
Evertse–Ferretti Theorem 3.1 bounds the count of qualifying $z \ge C_1$
finitely; specifically at $\alpha = \beta = 3/5$ ($\epsilon = 1/5, R = 4$,
$C_1 = \max(2^{b/12}, 2^{10})$), Theorem 3.1 gives at most
$\lfloor 10^9 \cdot 2^{18} \cdot 125 \ln(60) \ln(5 \ln 12) \rfloor = 338{,}048{,}105{,}508{,}788{,}526$
solutions.

**Proof of (c2) (polynomially bounded gaps $2^b \le z^\eta$).**
Assume $\eta > 0$ and $\alpha + \beta > 1$. Put $t := 2^b$ and lift $(z, b)$ to
the primitive integer point $\mathbf x := (t z, t, 1) \in \mathbb Z^3$ of height
$H = t z \le z^{1 + \eta}$. Take the three fixed unimodular linear form tuples
in $(X, Y, Z)$:

$$
(X, Y, Z) \quad (\text{at }\infty), \qquad
(X + Y, Y, Z) \quad (\text{at }2), \qquad
(X + Z, Y, Z) \quad (\text{at }3).
$$

Each tuple has determinant $1$ and is completely independent of $b$. The
product of all nine absolute values at $S = \{\infty, 2, 3\}$ is

$$
(t z \cdot t \cdot 1) \cdot \bigl(|t(z + 1)|_2 |t|_2 \cdot 1\bigr) \cdot \bigl(|t z + 1|_3 \cdot 1 \cdot 1\bigr)
= (t^2 z) \cdot \bigl(t^{-2} 2^{-v_2(z + 1)}\bigr) \cdot 3^{-v_3(t z + 1)}
\le z^{-(\alpha + \beta - 1)} \le H^{-(\alpha + \beta - 1)/(1 + \eta)}.
$$

Dividing by $\prod_{v \in S} \|\mathbf x\|_v^3 = H^3$ gives the normalized
Subspace inequality $\le H^{-3 - \delta}$ with
$\delta := (\alpha + \beta - 1)/(1 + \eta) > 0$. By the rational Subspace
Theorem (Corvaja–Zannier 2005, p. 741), all qualifying points $(t z, t, 1)$
lie in finitely many proper rational planes $A t z + B t + C = 0$
($A, B, C \in \mathbb Z$, not all zero). On any such plane:

- if $C \ne 0$, then $t \mid C$ restricts $t = 2^b$ to finitely many values,
  and `(c1)` gives finitely many $z$ for each $t$;
- if $C = 0$, then $A z + B = 0$ fixes $z = -B/A$ (or has no solution), leaving
  finitely many $b$ via $2^b \le z^\eta$.

**Proof of (c3) (critical-line sharpness $\alpha + \beta \le 1$).**
By monotonicity it suffices to prove the case $\alpha + \beta = 1$. If
$(\alpha, \beta) = (0, 1)$, take $b = 1$ and $z = (3^{2 k + 1} - 1)/2$
(odd, with $2 z + 1 = 3^{2 k + 1}$); if $(\alpha, \beta) = (1, 0)$, take
$b = 1$ and $z = 2^{2 k + 1} - 1$ (odd, with $z + 1 = 2^{2 k + 1}$ and
$2 z + 1 = 4^{k + 1} - 1 \equiv 0 \pmod 3$). Thus in both endpoint cases
$3 \mid (2^b z + 1)$ holds automatically.

Now let $0 < \alpha, \beta < 1$ with $\alpha + \beta = 1$ and fix $\eta > 0$:
1. Choose arbitrarily large positive integers $(a, r)$ with
   $a - \frac{\alpha \ln 3}{\beta \ln 2} r \to 0$ (by Dirichlet approximation
   if the ratio is irrational, or exact multiples if rational). Set $q := 3^r$
   and $M := 2^a q$. Then $2^{a/\alpha} / M = (2^a / 3^{\alpha r / \beta})^{1/\alpha} \to 1$
   and $3^{r/\beta} / M \to 1$, so $\min(2^{a/\alpha}, 3^{r/\beta}) > 7 M / 8$
   for all sufficiently large $(a, r)$.
2. Fix $0 < \rho < \eta \alpha$ and $D := \lfloor \rho \log_2 M \rfloor$. For
   each $1 \le b \le D$, choose the unique $k_b \in \{1, \dots, q\}$ such that
   $z_b := 2^a k_b - 1$ satisfies $2^b z_b + 1 \equiv 0 \pmod q$ (equivalently
   $k_b \equiv 2^{-a}(1 - 2^{-b}) \pmod q$). Every $z_b$ is positive, odd,
   satisfies $2^a \mid z_b + 1$, $3^r \mid 2^b z_b + 1$, and $z_b \ge 2^a - 1$,
   so $2^b \le M^\rho \le z_b^\eta$ eventually (as $a / \log_2 M \to \alpha$).
   Any $b \in \{1, \dots, D\}$ with $z_b \le \min(2^{a/\alpha}, 3^{r/\beta})$
   immediately satisfies both spike inequalities.
3. Suppose for contradiction that *all* $1 \le b \le D$ fail this size bound
   for an infinite sequence of $(a, r)$. Put $\ell_b := q - k_b \in [0, q - 1]$.
   Since $2^a k_b - 1 = z_b > 7 M / 8 = \frac{7}{8} 2^a q$, we have
   $0 \le \ell_b < q / 8$ for every $1 \le b \le D$. Moreover,
   $k_b \equiv 2^{-a}(1 - 2^{-b}) \pmod q$ implies
   $2 k_{b + 1} \equiv k_b + 2 k_1 \pmod q$, hence
   $2 \ell_{b + 1} \equiv \ell_b + 2 \ell_1 \pmod q$. Because both sides lie in
   $[0, 3 q / 8) \subset [0, q)$, this is an **exact integer equality**
   $2 \ell_{b + 1} = \ell_b + 2 \ell_1$ for all $1 \le b < D$. Induction yields
   $2^{b - 1} \ell_b = (2^b - 1) \ell_1$, forcing $2^{D - 1} \mid \ell_1$.
   Also $\ell_1 > 0$, because $k_1 \equiv 2^{-a}(1 - 2^{-1}) \equiv 2^{-a - 1} \not\equiv 0 \pmod 3$,
   so $k_1 < q$.
4. Set $w := M - z_1 = 1 + 2^a \ell_1$. Then $2^{a + D - 1} \mid (w - 1)$,
   $3^r \mid (2 w - 1)$ (as $2 z_1 + 1 \equiv 0 \pmod q$ and $q \mid M$), and
   $w \ge 2^{a + D - 1} \to \infty$. Because $w < M$, the product of these
   guaranteed local factors is
   $2^{a + D - 1} 3^r = M 2^{D - 1} \ge \frac{1}{4} M^{1 + \rho} > w^{1 + \rho / 2}$
   for all sufficiently large $(a, r)$. Applying the 2D rational Subspace
   Theorem to $(w, 1)$ with forms $(X, Y)_\infty, (X - Y, Y)_2, (2 X - Y, Y)_3$
   places all such $(w, 1)$ in finitely many lines, each containing at most one
   point $(w, 1)$ — contradiction.

Hence for all sufficiently large $(a, r)$ there is at least one qualifying
$z_b \ge 2^a - 1 \to \infty$. Finally, whenever $3 \mid (2^b z + 1)$ with $z$
odd and $b \ge 1$, the integer $u := (2^b z + 1)/3$ is positive and odd, so
$x := 2 u - 1$ satisfies $T(2 x) = x$, $T(x) = (3 x + 1)/2 = 3 u - 1 = 2^b z$
(a 1-step odd run followed by $b$ even steps to $z$, with an even predecessor
$2 x$ making $x$ a genuine valley). Thus every constructed $(z, b)$ is a true
one-circuit positive integer destination.

**Proof of (c4) (unrestricted $b$).**
If $\alpha > 1$, then $2^{v_2(z + 1)} \le z + 1 < z^\alpha$ for all
sufficiently large $z$, giving finiteness immediately. Conversely, if
$\alpha \le 1$ and $\beta \ge 0$ is arbitrary, then for every $k \ge 1$ take
$z := 2^{2 k + 1} - 1$ (odd, $3 \nmid z$, $2^{v_2(z + 1)} = z + 1 > z^\alpha$).
Choose $r \ge 1$ with $3^r \ge z^\beta$. By `(a1)`'s LTE identity, $2$ has
multiplicative order $2 \cdot 3^{r - 1} = \varphi(3^r)$ modulo $3^r$, so $2$
generates $(\mathbb Z / 3^r \mathbb Z)^\times$; hence there exists $b \ge 1$
with $2^b z \equiv -1 \pmod{3^r}$. Again $3 \mid (2^b z + 1)$ yields a genuine
integer predecessor circuit $2 x \to x \to 2^b z \to z$.
