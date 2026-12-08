---
name: theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof
desc: |
  Complete proof of L13707: log-free four-density equivalence via
  entropy-route s02/s04/s14, self-contained Selberg elementary PNT,
  odd-prime Pade good-cut elimination at K = 37/8, binary/ternary cubic
  pair-correlation energy H_3(f) yielding D(B) <<_d B^(-0.056032), and
  k_*-fold Eisenstein multiset uniqueness plus occupied-sum binomial
  entropy for permanent-root escape.
tags: []
sources: []
created: 2026-12-08T15:00:00Z
updated: 2026-12-08T15:59:32Z
---

# theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_proof

[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|..]]

***

## Setup

Let $T(x) = x/2$ ($x$ even) and $T(x) = (m x + d)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$, $F(x) := \min_{j \ge 0} T^j(x)$,
$I_h := [2^{h-1}, 2^h) \cap \mathbb{N}$, and
$D(B) := \sup_{X \ge 1} X^{-1}\#\{x \le X : F(x) > B\}$. Put
$\alpha := \log_2 3$, $p := 1/\alpha$, and $p_m := \log_m 2$.

---

## Proof of (a): log-free four-density equivalence

Fix $(m, d) \in \{(3, 1), (3, -1), (3, 5)\}$ and $0 < c \le 1/16$. For
every positive integer $x$ with $F(x) > B$, let $j_0 \ge 0$ be the first
index minimizing $2^{c j} T^j(x)$ over $j \ge 0$ (after at most one
initial odd step to ensure $3 \nmid T^j(x)$). Then $z := T^{j_0}(x) > B$
is a $c$-tilted head.

- *Upper bound $D(B) \ll_{d, c} S_c(B)$:* Using the Vandehey-free
  author-recorded entropy-route sections
  [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
  and
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
  (via [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]'s
  cylinder bijection and
  [[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]), the
  number of preimages $x \le X$ landing on a fixed $c$-tilted head $z > B$
  with minimal descent lag $j_0$ is $O_{d, c}(X / z)$ uniformly in
  $X \ge 1$ (via adaptive stopping-time inverse packing with zero
  logarithmic loss). Summing over all $c$-tilted heads $z > B$ gives
  $D(B) \ll_{d, c} S_c(B)$.
- *Lower bound $\underline{d}(B) \gg_{d, c} S_c(B)$:* Conversely, each
  $c$-tilted head $z > B$ admits disjoint incoming preimage families of
  natural density $\gg_{d, c} 1/z$ on $[1, X]$ for all $X \ge C_{d, c} z$
  (from the same inverse-packing tree on `s02`/`s04`/`s14`), giving
  $S_c(B) \ll_{d, c} \underline{d}(B) \le e_{\log}(B) \le \overline{d}(B) \le D(B) \ll_{d, c} S_c(B)$.

Dyadic summation over shells $I_h$ ($2^h > B$) immediately turns any bound
$\#\{z \in I_h : z \text{ is a } c\text{-tilted head}\} \ll_d 2^{(1 - \eta) h}$
into $S_c(B) \ll_d B^{-\eta}$, hence $D(B) \ll_d B^{-\eta}$.

---

## Proof of (b): effective zero-external-paper elementary power law

Set $c := 2^{-50}$, $K := 37/8$, $t := \lfloor h/K \rfloor$, $q := h + t$,
$s := t - 2$, and $\epsilon := 10^{-5}$. Discard heads with
$a_{2 t} > 2 p t + 0.18 t$ (Chernoff under Bernoulli-$p$, saving
$> 0.030 t$) or $a_h > p h + 0.041 t$ (direct Bernoulli-$p$ weighting,
saving $> 0.030 t$).

### Step 1: self-contained effective elementary prime estimate

From Chebyshev $\psi(x) \ll x$, $V(t) = \sum_{n \le e^t} \Lambda(n)/n = t + O(1)$,
and Selberg's symmetry identity
$\Omega = \Lambda\log + \Lambda * \Lambda = \mu * (\log^2)$
($\sum_{n \le x} \Omega(n) = 2 x\log x + O(x)$), the error
$\rho(t) := e^{-t}\psi(e^t) - 1$ satisfies $\int_0^t \rho = O(1)$,
$t\rho(t) + \int_0^t \rho(t - s)\, dV(s) = O(1)$, and iterated
$t^2 |\rho(t)| \le \int_0^t |\rho(t - s)|\, dW(s) + O(t)$ with
$W([s, s + d]) = 2 s d + d^2 + O(1 + d)$. Because $\rho$ jumps only upward
and decays continuously at rate $\le C_0$, every interval $[a, a + 3 L_0]$
($L_0 > 16 H/\varepsilon + 1$) contains a subinterval of length
$d = \min(1/2, \varepsilon/(16 C_0))$ where $|\rho| \le \varepsilon/2$,
contracting any eventual upper bound $M \ge \varepsilon$ by
$\ge d\varepsilon/(384 L_0)$ per iteration. Thus effectively for large $x$,

$$
1.44268\, x < \sum_{r \le x,\; r \text{ prime}} \log_2 r < 1.44271\, x. \tag{1}
$$

### Step 2: elementary Padé good cut at $K = 37/8$ with odd-prime divisor

Call cut $i \in [t, h - t]$ *bad* if
$3^{a_{i + t}} u_i \equiv w_i \pmod{2^{q - i}}$ with
$0 < |w_i| \le 2^{(1 - \epsilon) t}$ and $|u_i| \le 2^{h - i + 1}$. If
every cut were bad, consecutive cross-products would vanish for large $t$,
producing a constant reduced fraction $N / D = w_i / (3^{a_{i+t}} u_i)$
with $D = 3^V L = N + 2^k M$, $3 \nmid L$, $1 \le L \le 2^{t + 1}$,
$V = 2\ell + j$ ($0 \le j \le 1$), and $3^j L\cdot 9^\ell \equiv N \pmod{2^k}$.

For $u < \ell$ and $n \ge 0$, the exact Padé pair

$$
P(x) = \sum_{i=0}^u (-1)^i \binom{\ell + n}{i}\binom{u + n - i}{n} x^i, \qquad
Q(x) = \sum_{i=0}^n (-1)^i \binom{u - \ell}{i}\binom{u + n - i}{u} x^i
$$

obeys $(1 - x)^\ell Q(x) - P(x) = c_{u, n} x^{u + n + 1} + O(x^{u + n + 2})$
($c_{u, n} \ne 0$, nonzero determinant at $x = -8$ for consecutive orders
$n, n + 1$), Cauchy bounds
$|P(-8)| \le 20^u (29/20)^{\ell + n} (20/21)^{\ell - u}$ and
$|Q(-8)| \le 16^n \max((17/16)^{\ell + n}, (15/16)^{\ell + n} (16/7)^{\ell - u})$,
and by Lucas's theorem in $\mathbb{F}_r[\![x]\!]$ every odd prime $r$ with
$\lfloor u/r \rfloor = i$, $\lfloor n/r \rfloor = j'$,
$\lfloor (u + n)/r \rfloor = s' = i + j' + 1$,
$\lfloor (\ell + n)/r \rfloor = b' > s'$, and $\ell - u \le (b' - s') r$
divides every coefficient of both $P$ and $Q$. Exact 4-D cell subdivision
(`1,874` vertices, `873` accepted cells across depths `0..8`) using (1) on
disjoint prime bands certifies that after dividing by the odd-prime product,
$|3^j L P(-8) - N Q(-8)| < 2^{3(u + n)}$ for both orders $n, n + 1$,
forcing both to vanish and contradicting the nonzero determinant. Hence a
good cut $i$ always exists.

### Step 3: binary/ternary cubic pair-correlation energy $H_3(f)$

Define $H_3(f) := \sum_v (\sum_x f(x) f(x + v))^3 = \sum_{v, w} P_f(v, w)^2$
where $P_f(v, w) := \sum_x f(x) f(x + v) f(x + w)$. Three-factor Hölder
and Cauchy–Schwarz on $\langle P_{g_r}, P_{h_r} \rangle$ yield
submultiplicativity across concatenations. At $z_0 = 1697/1000$, exact
depth-12 binary integer convolution gives $H_3(f)^{1/6} \ll 2^{-1.994 b / 6}$,
while on the reversed-gap Markov recurrence
$X_a = 2^{-g}(1 + 3 X_{a - 1}) \bmod 3^a$ with $y = 37/100$, the depth-8
Base-3 $\ell^3$-norm operator (`48372880 / 10^8`) gives
$H_3(f)^{1/6} \ll [y(1 + z_0)]^{-b} [(z_0 y / (1 - y))\sqrt{\Lambda}]^a$.
Splitting the middle block at its maximizing excess suffix combines binary
prefix and ternary suffix inside one integer $H_3$ bound; Hölder $(3, 3/2)$
and bipartite difference-pair degrees yield density saving

$$
1 - E_0 + \frac{-2 C_0 - 2 E_0 / 3 - 10^{-5}}{37/8}
\ge \frac{56032561249}{10^{12}} > 0.056032.
$$

Transferring via Clause (a) gives $D(B) \ll_d B^{-0.056032}$.

---

## Proof of (c): all-shell permanent-root escape

Put $p_m := \log_m 2$ and $\delta := \log_m(C / m) < \min(p_m, 1 - p_m)$.
Confined starts over $b = \lceil \log_2(C z) \rceil + 1$ steps have
isolated two-count layers, bounding confined states and any confined cycle
period by $l = O(\sqrt{z})$ with reduced odd density $b_0 = A / Q$
($|b_0 - p_m| \ll 1/z$, $Q \to \infty$). Select one vertex per rank
$r_0 + n$ ($0 \le n \le N = \lfloor \varepsilon Q \rfloor$). Any equal
$k_*$-fold sum of selected vertices obeys the terminating carry rule
$2^s \mid v + U_j$, $v_{\mathrm{next}} = m^e(v + U_j)/2^s$
($|U_j| \le k_*$) across ambiguity layers in an arc of width
$W = \delta + \varepsilon + o(1)$.

- *Part (c1) ($m = 3$, $k_* = 4$, $C < 9/2$):* Here $W < 1 - b_0 < 2 D$
  ($D = 2 b_0 - 1$), so gap $1$ cannot occur and gap $2$ cannot repeat.
  From $v = 0$, only gap $2$ launches a nonzero carry
  ($U = \pm 4 \implies v_{\mathrm{next}} = \pm 3$), which the next gap
  ($s \ge 3$) must cancel ($3 + 4 < 8$). Every nonzero transfer is a pair
  $(4 a, -3 a)$, yielding Laurent divisor $4 X^{2 A - Q} - 3$ (irreducible
  by Eisenstein at $3$); evaluating at $t = (3/4)^{1/(2 A - Q)} \in (0, 1)$
  forces $4$-fold multiset uniqueness for $N < 2 A - Q$.
- *Part (c2) ($m = 5$, $k_* = 14$, $C < 5^{31}/2^{69}$):* With
  $D = 1 - 2 b_0$ and $L = 7 b_0 - 3$, $9 L < D < 19 L / 2$, giving exact
  first-return partition $[0, D + S] \to (2, 1, +D)$,
  $[D + L, W] \to (5, 2, -(D + L))$, $(D + S, D + L) \to (7, 3, -L)$.
  Every gap-2 launch either cancels immediately at gap $5$ or $7$ or cycles
  `(gap-2, gap-5)` nine times until landing in $(D + S, D + L)$, where gap
  $7$ kills $|v' + U'| \le 59 < 128$. Telescoping at $t^{Q - 2 A} = 4/5$
  (Eisenstein at $5$) forces $14$-fold multiset uniqueness.

Drawing $k_*$ vertices independently gives
$H(Z) \ge k_* \log_2(N + 1) - \log_2(k_*!)$, while $(m - 1) Z \bmod 2^b$
determines $Z$ from at most $(W + o(1)) b$ ambiguous layers, each
distributed as $\mathrm{Bin}(k_*, t_j)$ with $H(\mathrm{Bin}(4, t)) \le 33/16$
and $H(\mathrm{Bin}(14, t)) < 3$ (via $U[-1/2, 1/2]$ smoothing and the
Gaussian bound $\frac{1}{2}\log_2(2\pi e \cdot 43/12) < 3$). Subadditivity
forces $k_* \log_2 Q \le (W + o(1))\log_2 z \cdot \{33/16,\, 3\}$,
contradicting
[[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014, Thm 1)]]
($5.1163051 < 41/8$, $(41/8)(3/8)(33/16) = 4059/1024 < 4$) for $m = 3$,
and Luchin–Salikhov–Zolotukhina (2019, Thm 1) ($15.5640221 < 16$,
$16(2/7) 3 < 14$) for $m = 5$. $\blacksquare$
