---
name: theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_proof
desc: |
  Proof of L13765: sharp y >= 2^53 shell-credit certificate and
  stopped-martingale 3-block ballot bound E_y(D) <<_y 2^(h D)/sqrt(1 + D) for
  L13751; growing-support s = floor(sqrt(n/(256 ell))) backward-recurrence
  avoidance, r-companion LCM denominator floor, and zero-import t_0 U + L
  cells under the 1.46 and L13760 envelopes for L13739; and unit-valuation
  charge R >= 2 K - n, one-sided mediant DEN spine, and (27, 17) Pade
  negative controls for L13740.
tags: []
sources: []
created: 2026-12-10T07:25:39Z
updated: 2026-12-10T07:25:39Z
---

# theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_proof

[[theory/g0_cycles/L13765_cycle_frontier_upgrades_l8138_2pow53_dual_vector_and_unit_den/_index|..]]

***

Clauses `(a)` and `(b)` are mathematically self-contained (zero external
Diophantine imports; using the conventions of
[[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|L13751]],
[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|L13739]],
and
[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760]]).
Clause `(c1)` and `(c3)` are self-contained (referencing the Kummer quotient of
[[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|L13740 (a)]]);
Clause `(c2)` consumes
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)–(1c)]]
and
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]. All finite exact
computations and certified ball-arithmetic checks run in
[evidence/main.py](evidence/main.py).

## Proof of Clause (a): `L13751` sharp $y \ge 2^{53}$ threshold and ballot bound

### (a1) First-arrival credit below one bit for $y \ge 2^{53}$

Let $x = x_0, x_1, \dots, x_k = y$ be a first-arrival floor word under $U$
(total halvings $n$ = total shortcut $T$-steps, all odd states $\ge y$, no
earlier visit to $y$, allowing one simple first return from $x = y$ by omitting
the terminal $y$). Let $z_0, \dots, z_{n - 1}$ be the $n$ shortcut inputs along
the path (excluding terminal $y$). These $n$ integers are pairwise distinct:
if $z_i = z_j$ with $0 \le i < j < n$, determinism forces
$z_{n - (j - i)} = z_n = y$ with $0 < n - (j - i) < n$, violating first
arrival. Every even intermediate state $z_i$ halves down to an odd state
$\ge y$, so $z_i \ge 2 y > y$. Writing $F_\ell := \#\{i < n : z_i < 2^\ell\}$,
the assumption $y \ge 2^{53}$ (odd, hence $y \ge 2^{53} + 1$) gives
$F_{53} = 0$.

For each $\ell \ge 1$, the $\ell$-step shortcut parity map on $[0, 2^\ell)$ is
a bijection onto $\{0, 1\}^\ell$: fixing a length-$i$ parity prefix fixes the
start modulo $2^i$, and adding $2^i$ shifts the time-$i$ iterate by the odd
integer $3^{a_i}$, flipping the parity of step $i$. For fixed odd count
$a \in \{0, \dots, \ell\}$, swapping an odd step followed by an even step
($E(O(z)) = (3z + 1)/4$) to an even step followed by an odd step
($O(E(z)) = (3z + 2)/4$) adds $+1/4$ before the remaining positive linear
multipliers. Hence among all length-$\ell$ parity words with $a$ odd steps,
$T^\ell(z)$ is maximized by $O^a E^{\ell - a}(z) = 3^a z / 2^\ell + (3/2)^a - 1$.
For $z < 2^\ell$, this gives

$$
T^\ell(z) < 3^a + \left(\frac{3}{2}\right)^a - 1 < 3^a + \left(\frac{3}{2}\right)^a.
$$

Define $B_\ell := \sum \binom{\ell}{a}$ summed over all $a \in \{0, \dots, \ell\}$
with $3^a (2^a + 1) > 2^{\ell - 1 + a}$. By the parity bijection, at most
$B_\ell$ integers $z \in [0, 2^\ell)$ can have $T^\ell(z) \ge 2^{\ell - 1}$.
Every other ("good") input $z_i < 2^\ell$ with $i < n - \ell$ maps injectively
(via $i \mapsto i + \ell$) to an input $z_{i + \ell} < 2^{\ell - 1}$ counted by
$F_{\ell - 1}$. Counting at most $\ell$ inputs with $i \ge n - \ell$ yields

$$
F_\ell - F_{\ell - 1} \le B_\ell + \ell \qquad (\ell \ge 1).
$$

For $\ell \ge 512$, any $a$ counted in $B_\ell$ satisfies
$4 \cdot 3^a > 2 \cdot 3^a (1 + 2^{-a}) > 2^\ell$, and since $3^5 = 243 < 256 = 2^8$,
we have $a > \frac{5}{8}(\ell - 2)$. Taking $t := 5/3$ in Chernoff's inequality:

$$
\frac{B_\ell}{2^\ell}
\le \sum_{a = 0}^\ell \binom{\ell}{a} 2^{-\ell} t^{a - \frac{5}{8}(\ell - 2)}
= t^{5/4} \left(\frac{1 + t}{2 t^{5/8}}\right)^\ell
< 2 \left(\frac{32}{33}\right)^\ell,
$$

where $t^{5/4} < 2 \iff (5/3)^5 < 16$ and
$(1 + t)/(2 t^{5/8}) < 32/33 \iff (4/3)^8 < (32/33)^8 (5/3)^5$ are verified
exactly in `Fraction` arithmetic. Doubling to pass from $2^\ell$ to
$2^{\ell - 1}$ and summing the geometric series over $\ell \ge 512$ gives

$$
\sum_{\ell = 512}^\infty \frac{B_\ell}{2^{\ell - 1}}
< 4 \cdot 33 \left(\frac{32}{33}\right)^{512}, \qquad
\sum_{\ell = 512}^\infty \frac{\ell}{2^{\ell - 1}} = \frac{4 \cdot 513}{2^{512}}.
$$

Multiplying $2^{a_i} x_{i + 1} / (3 x_i) = 1 + 1/(3 x_i)$ over $0 \le i < k$
gives the exact credit sum
$n - \log_2(3^k x / y) = \sum_{i = 0}^{k - 1} \log_2(1 + 1/(3 x_i))$. Each odd
state $z = x_i$ in shell $[2^{\ell - 1}, 2^\ell)$ contributes
$\log_2(1 + 1/(3 z)) < 1/(3 z \ln 2) \le 1 / (3 (\ln 2) 2^{\ell - 1})$.
Summing by shells $\ell \ge 54$ (using $F_{53} = 0$):

$$
n - \log_2\!\left(\frac{3^k x}{y}\right)
< \frac{1}{3 \ln 2} \sum_{\ell = 54}^\infty \frac{F_\ell - F_{\ell - 1}}{2^{\ell - 1}}
\le \frac{1}{3 \ln 2}\left(\sum_{\ell = 54}^{511} \frac{B_\ell + \ell}{2^{\ell - 1}} + 132\left(\frac{32}{33}\right)^{512} + \frac{4 \cdot 513}{2^{512}}\right).
$$

Exact rational evaluation in [evidence/main.py](evidence/main.py) confirms that
the parenthesized numerator is $2.003545... < 2.01 < 2.079441... = 3 \ln 2$,
proving $0 < n - \log_2(3^k x / y) < 1$ and hence
$n = \lfloor \log_2(3^k x / y) \rfloor + 1$ and
$n \le V_k \iff 3^k x < y 2^{V_k}$ (and at $L = 53$, the same sum is
$2.101916... > 3 \ln 2$, establishing sharpness of $y \ge 2^{53}$ for this
shell-sum certificate).

### (a2) Elementary stopped-martingale ballot bound $E_y(D) \ll_y 2^{h D} / \sqrt{1 + D}$

Call an integer $z \in [2^{\ell - 1}, 2^\ell)$ *bad* if $T^i(z) \ge 2^{\ell - 1}$
for every $0 \le i \le \ell$. Along any bad start, let $a_i$ be the number of
odd inputs before time $i$; since each odd step multiplies by at most
$(3 + 2^{1 - \ell})/2$ and each even step halves, $T^i(z) \ge 2^{\ell - 1}$
forces $2^i < 2 (3 + 2^{1 - \ell})^{a_i}$ for all $0 \le i \le \ell$. Taking
logarithms and using $\ln(1 + t) \le t$, $\ell 2^{1 - \ell} \le 1$, and
$(\ln 2 + 1/3) / \ln 3 < 1 < 2$ gives

$$
S_i := a_i - p i > -1 \ge -2 \qquad (0 \le i \le \ell),
$$

where $p = 1/\theta = \log_3 2 \in (1/2, 1)$.

**Stopped-martingale ballot lemma.** Let $Y_i = x + \sum_{r = 1}^i \xi_r$ start
at $x \ge 0$ with i.i.d. centered increments $\xi_r \in \{1 - p, -p\}$ (or
their negatives $\{- (1 - p), p\}$), so $|\xi_r| < 1$, $\mathbb{E}[\xi_r] = 0$,
and $\operatorname{Var}(\xi_r) = v := p(1 - p) > 0$. Fix an integer $l \ge 1$
and put $b := \sqrt{l}$. If $x \ge b$, then trivially
$\Pr(\min_{0 \le i \le l} Y_i \ge 0) \le 1 \le (1 + x)/\sqrt{l}$. If
$0 \le x < b$, let $\tau$ be the first exit time from $[0, b)$ capped at $l$.
Since $|\xi_r| < 1$, we have $-1 < Y_\tau < b + 1$. Optional stopping on
$Y_i + 1$ gives $\mathbb{E}[Y_\tau + 1] = x + 1$; since $Y_\tau + 1 > 0$,
Markov's inequality yields $\Pr(Y_\tau \ge b) \le (x + 1)/(b + 1)$. Next put
$f(u) := (u + 1)(b + 1 - u)$; then $f(Y_\tau) > 0$ and
$\mathbb{E}[f(Y_{i + 1}) - f(Y_i) \mid \mathcal{F}_i] = -v$ on $\{i < \tau\}$,
so $v \mathbb{E}[\tau] = f(x) - \mathbb{E}[f(Y_\tau)] \le f(x) \le (x + 1)(b + 1)$.
Hence $\Pr(\tau = l) \le \mathbb{E}[\tau]/l \le (x + 1)(b + 1)/(v l) \le 2(x + 1)/(v \sqrt{l})$.
Summing the two ways to survive without going below $0$ gives
$\Pr(\min_{0 \le i \le l} Y_i \ge 0) \ll_p (1 + x)/\sqrt{l}$ for both sign
orientations.

**Three-block Fourier local CLT and tilting.** Under i.i.d. $\mathrm{Bernoulli}(p)$
bits, fix any endpoint $a = p \ell + s$ with $s \ge -2$ ($\ell \ge 3$). Set
$l := \lfloor \ell / 3 \rfloor \ge 1$ and $v_0 := \ell - 2 l \ge l$. Split the
$\ell$ increments into three disjoint blocks of lengths $l, v_0, l$:

- The first block must stay $\ge -2$, which is survival above $0$ from $x = 2$,
  probability $O_p(l^{-1/2})$.
- The last block, read backwards with negated increments from $S_\ell = s$,
  must stay $\ge -2$, which is survival above $0$ for the negated walk from
  $x = 2 + s \ge 0$, probability $O_p((3 + s) l^{-1/2})$.
- Conditional on the outer blocks, the middle block must hit one prescribed
  binomial count $m$. By Fourier inversion on $\mathrm{Bin}(v_0, p)$,
  $\Pr(\mathrm{Bin}(v_0, p) = m) \le (2 \pi)^{-1} \int_{-\pi}^{\pi} |1 - p + p e^{i t}|^{v_0}\, dt$,
  where $|1 - p + p e^{i t}|^2 = 1 - 4 v \sin^2(t/2) \le \exp(-4 v t^2 / \pi^2)$,
  giving $O_p(v_0^{-1/2})$.

By independence of the three disjoint blocks, the tilted probability of hitting
endpoint $s$ while staying $\ge -2$ is $O_p((3 + s) \ell^{-3/2})$. Each word
with $a = p \ell + s$ ones has $\mathrm{Bernoulli}(p)$ probability
$p^a (1 - p)^{\ell - a} = 2^{-h \ell} (p / (1 - p))^s$, so its reciprocal
weight is $2^{h \ell} ((1 - p)/p)^s$. Summing over $s \ge -2$ spaced by $1$
converges uniformly because $(1 - p)/p = \theta - 1 < 1$. By the $\ell$-step
parity bijection, the number of bad shell starts satisfies

$$
\#\mathrm{bad}_\ell \ll 2^{h \ell} (1 + \ell)^{-3/2} \qquad (\ell \ge 1).
$$

**Shell-dependent arrival-depth cost and lap summation.** Fix $X \ge 1$ and
put $L := 1 + \lfloor \log_2 X \rfloor$. Track any first-arrival floor path to
$y$ from a start $x \le X$ by following good blocks (each dropping at least one
bit-length shell in at most $L$ shortcut steps) until either reaching $y$ or
hitting its first bad state $z \in [2^{\ell - 1}, 2^\ell)$. Stops at $y$ during
good blocks occur within at most $L^2$ steps, contributing $O((1 + L)^2)$
distinct depths. A first bad state $z$ in shell $\ell$ is reached after at most
$L(L - \ell + 1)$ steps (at most $L - \ell + 1$ shell drops, each taking $\le L$
steps); once $z$ is reached, its remaining first-arrival odd depth to $y$ is
uniquely fixed by determinism. Hence $z$ contributes at most
$1 + L(L - \ell + 1)$ distinct first-arrival odd depths. Summing over
$\ell \in [L/2, L]$ gives

$$
\sum_{\ell = \lceil L/2 \rceil}^L \bigl(1 + L(L - \ell + 1)\bigr)\, \#\mathrm{bad}_\ell
\ll \sum_{\ell = \lceil L/2 \rceil}^L \frac{L(L - \ell + 1)}{\ell^{3/2}} 2^{h \ell}
\ll \frac{2^{h L}}{\sqrt{1 + L}} \sum_{r = 0}^\infty (r + 1) 2^{-h r}
\ll \frac{2^{h L}}{\sqrt{1 + L}},
$$

while shells $\ell < L/2$ contribute at most $O((1 + L)^3 2^{h L / 2})$,
absorbed into $O(2^{h L} / \sqrt{1 + L})$.

Finally, any excess-$D$ floor word into $y$ has source $x < y 2^D$. If $y$
returns to itself under $U$, its least lap has positive excess
$\eta \ge \alpha_y = \log_2(1 + 1/(3 y)) > 0$ (period-independent!). Every
distinct odd depth at lap index $i \ge 0$ is a translate by $i$ periods of a
first-arrival depth from a source $\le y 2^{D - i \eta}$ (only $i \eta \le D$
arise since first-visit floor excess is $\ge 0$). Splitting the sum at
$i \eta \le D/2$ (a convergent geometric multiple of $2^{h D}/\sqrt{1 + D}$
since $2^{-h \eta} \le 2^{-h \alpha_y} < 1$) and $D/2 < i \eta \le D$
(at most $(1 + D/\alpha_y) \cdot O_y(2^{h D / 2})$) yields

$$
E_y(D) \ll_y \frac{2^{h D}}{\sqrt{1 + D}} \qquad (D \ge 0).
$$

(If $y$ never returns, only $i = 0$ occurs.) For any fixed $c < 1/(2 h)$, on
the dyadic block $M \le k < 2 M$ ($M$ large), setting
$D_M := h^{-1} \log_2(2 M) + c \log_2\log_2(2 M)$ gives
$2^{h D_M} / \sqrt{1 + D_M} \ll M (\log M)^{h c - 1/2} = o(M)$, so the number
of occupied depths in $[M, 2 M)$ is $o_y(M)$. Summing over dyadic blocks proves
natural density $1$ of empty depths.

## Proof of Clause (b): `L13739` growing support and zero-import near-full-bit sequence

### (b1) Growing support $s = \lfloor \sqrt{n / (256 \ell)} \rfloor$ and $r$-companion denominator floor

Fix $g \ge 1$ and let $(p_0, k)$ run through coprime positive cells with
$k \to \infty$ and $0 < p_0 - k\theta \to 0$. Put $n = g p_0$, $K = g k$,
$D = 2^n - 3^K > 0$, $\ell = \lceil \log_2(2 n) \rceil$,
$r = \lfloor n^{1/3} \rfloor$, $s = \lfloor \sqrt{n / (256 \ell)} \rfloor$,
$M = \lfloor n / s \rfloor$, and $m = \lfloor n / 2 \rfloor$. Reserve positions
$\{1, \dots, r\}$; companion $w^{(i)}$ ($1 \le i \le r$) places a single `1`
at position $i$ and `0` elsewhere in $\{1, \dots, r\}$. Pin positions $0$,
$r + 1$, and all multiples of $8$ outside $\{1, \dots, r\}$ to `0`. Every
maximal cyclic run of ones in every companion then has length at most $7$
(including the isolated `1` at $i \in \{1, \dots, r\}$).

Partition the remaining free positions into $F_1 \subset [0, m)$ and
$F_2 \subset [m, n)$, prescribing $K_1 := \lfloor 3 m / 4 \rfloor$ total ones
in $[0, m)$ (so $K_1 - 1$ ones in $F_1$) and $K_2 := K - K_1$ ones in $F_2$.
Since $r = o(n)$, $|F_1| = \frac{7}{16} n + o(n)$ and
$|F_2| = \frac{7}{16} n + o(n)$, so the mean densities $p_1 = (K_1 - 1)/|F_1|$
and $p_2 = K_2 / |F_2|$ converge to $6/7$ and $(16/\theta - 6)/7$, both
strictly inside $(1/10, 9/10)$. Sampling free bits independently with these
probabilities makes $K_1 - 1$ and $K_2$ modes of their respective binomial
distributions (for integer mean $k' \in (0, v)$, the ratio
$\binom{v}{j + 1} p^{j + 1} (1 - p)^{v - j - 1} / (\binom{v}{j} p^j (1 - p)^{v - j}) = \frac{(v - j) k'}{(j + 1)(v - k')}$
exceeds $1$ for $j < k'$ and is $< 1$ for $j \ge k'$), so both count constraints
hold simultaneously with probability at least $(n + 1)^{-2}$.

Now fix any companion $i \in \{1, \dots, r\}$, any nonempty support
$S \subseteq \mathbb{Z}/n\mathbb{Z}$ with $1 \le |S| \le s$, and any sign
assignment $c \in \{-1, 1\}^S$. By averaging the $|S|$ cyclic gaps around
$\mathbb{Z}/n\mathbb{Z}$, some $j \in S$ starts a clockwise interval $I$ of
length $M = \lfloor n / s \rfloor$ containing no element of $S \setminus \{j\}$.
Freeze all bits outside $I$ (and companion index $i$). As in
[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_proof|L13739]],
the forward step relation $2 x_{t + 1} = 3^{w_t} x_t + w_t$ over the arc
exterior to $I$ expresses every $x_u$ ($u \in S \setminus \{j\}$) affinely in
$x_j$, turning $\sum_{u \in S} c_u x_u$ into $V + U x_j$ with $U$ a $2$-adic
unit (since $c_j = \pm 1$). Vanishing modulo $2^M$ pins a unique residue of
$x_j$ modulo $2^M$, which uniquely fixes the next $M$ parity bits on $I$,
forbidding at most one assignment on $I \cap F$. Since $r = \lfloor n^{1/3} \rfloor = o(M)$,
$|I \cap F| \ge \frac{7}{8} M - r - 5 \ge M / 2$ for large $n$, so the bad
event has probability at most $(9/10)^{M / 2} < 2^{-M / 20}$ (since
$(9/10)^{10} < 1/2$). There are at most $r s (2 n)^s$ triples $(i, S, c)$.
Because $M \ge 256 s \ell - 1$, $M / 20 > 12 s \ell$ overwhelms
$\log_2(r s (2 n)^s (n + 1)^2) < (s + 4) \ell$ for all large $n$ (at
$n = 114208327604$, $s = 3426$, $M = 33335764$, the union bound retains over
$4.3 \times 10^6$ bits of slack using the $\frac{7}{8} M - r - 5$ free-bit count,
and over $2.4 \times 10^6$ bits even at the relaxed $M / 2$ bound). Hence some free assignment satisfies both
counts and avoids $v_2(\sum_{u \in S} c_u X_u) \ge M$ simultaneously on every
companion $w^{(1)}, \dots, w^{(r)}$ (multiplying by odd $q$ preserves $v_2$,
and distinctness of all $x_t$ — hence primitivity — follows from $2$-term
differences $x_u - x_v \ne 0$).

**Many-companion denominator floor.** Put $d_i := \gcd(D, \rho(w^{(i)}))$. For
$1 \le i < j \le r$, the reserved `1` is the first `1` of both $w^{(i)}$ and
$w^{(j)}$, and all later bits agree, giving the exact identity

$$
\rho(w^{(j)}) - \rho(w^{(i)}) = 2^i 3^{K - 1} (2^{j - i} - 1).
$$

Since $\gcd(D, 6) = 1$, $\gcd(d_i, d_j) \mid (2^{j - i} - 1)$. For every prime
$p$, letting $e_{i^*} := \max_i v_p(d_i) \le v_p(D)$ gives
$\sum_{i = 1}^r v_p(d_i) = e_{i^*} + \sum_{i \ne i^*} \min(v_p(d_i), e_{i^*}) \le v_p(D) + \sum_{1 \le i < j \le r} \min(v_p(d_i), v_p(d_j))$.
Multiplying over all primes yields
$\prod_{i = 1}^r d_i \le D \prod_{1 \le i < j \le r} \gcd(d_i, d_j) \le D \cdot 2^{\sum_{i < j} (j - i)} = D \cdot 2^{r(r^2 - 1)/6}$.
Choosing $i$ with minimal $d_i$ gives $q(w^{(i)}) = D / d_i \ge D^{1 - 1/r} 2^{-(r^2 - 1)/6}$.

Finally, $x_{\min}(w)$ occurs at an odd state, so
$2^{n - K \theta} \ge 1 + 1/(3 x_{\min}) \implies x_{\min} \to \infty$ as
$n - K \theta \to 0^+$. Maximal odd run $\le 7$ implies `(V2)` once
$x_{\min} > 128$, and the first half has $\lfloor 3 m / 4 \rfloor$ ones, giving
$x_m \ge x_{\min} 3^{\lfloor 3 m / 4 \rfloor} / 2^m$ and
$\max_{\text{odd}} x_t \ge x_m / 2 \ge 2^{(3\theta/8 - 1/2 - o(1)) n} > 2^{0.09 n}$
(since $3 \theta / 8 - 1/2 = 0.094360... > 0.09$).

### (b2) Zero-import sequence $t_0 U + L$ and `1.46` / `L13760` height envelopes

Expand $\theta = [a_0; a_1, \dots]$ by ordinary continued fractions. Consecutive
convergents have determinant $\pm 1$, opposite errors, and $|p_j - q_j \theta| < 1/q_j$
(irrationality follows from $2^a \ne 3^b$ for positive exponents). Choose
arbitrarily late upper convergents $U = (a, v)$ ($0 < e_U := a - v\theta < 1/v$)
and their preceding lower convergents $L$ ($e_L < 0$), set
$t_0 := \lceil (v^{-1/2} - e_L)/e_U \rceil \ge 1$, and form $(p_0, k) := t_0 U + L$.
Unimodularity gives $\gcd(p_0, k) = 1$, $k = t_0 v + v_L \ge v$, and
$e := p_0 - k\theta = t_0 e_U + e_L \in [v^{-1/2}, v^{-1/2} + 1/v)$. Thus
$e \to 0^+$ as $v \to \infty$, while $v \le k$ forces
$e \ge v^{-1/2} \ge k^{-1/2} \gg_g n^{-1/2}$. Putting $z := g e \in (0, 1)$
for large $v$, concavity gives $1 - 2^{-z} \ge z / 2 \gg_g n^{-1/2}$, so
$D = 2^n (1 - 2^{-z}) \gg_g 2^n / \sqrt{n}$ and $\log_2 D = n - O_g(\log n)$.
Substituting into `(b1)` with $r = \lfloor n^{1/3} \rfloor$ gives

$$
\log_2 q(w) \ge \left(1 - \frac{1}{r}\right) \log_2 D - \frac{r^2 - 1}{6}
= n - \left(1 + \frac{1}{6} + o(1)\right) n^{2/3}
= n - \left(\frac{7}{6} + o(1)\right) n^{2/3},
$$

with zero Diophantine imports. (On original upper convergents, `L328` supplies
$\log_2 D = n - O_g(\log n)$ directly, giving $\log_2 q(w) = n - O_g(n^{2/3})$.)

For the height envelopes: between any two successive true troughs (and likewise
between successive shortcut run heads), the orbit takes at most one rising odd
run of length $\le 7$ (each odd step multiplying $x + 1$ by $3/2$) followed by
one or more odd contractions with valuation $\ge 2$ (each satisfying
$(3 x + 1)/4 \le x$ for $x \ge 1$). Hence
$H(x_{i + 1}) < H(x_i) + 7 \log_2(3/2)$. Since
$2^{7 \log_2(3/2) / 0.46} - 1 = 477.244... < 478$ and
$2^{7 \log_2(3/2) / 0.425} - 1 = 793.925... < 794$, once $x_{\min}(w) \ge 478$
(resp. $x_{\min}(w) \ge 794$), every step satisfies $H(x_{i + 1}) < (73/50) H(x_i)$
(resp. $H(x_{i + 1}) < (57/40) H(x_i)$), so these rational cycles obey both the
`1.46` envelope and the `57/40 = 1.425` envelope of
[[theory/g0_cycles/L13760_four_trough_elementary_transport_1425_and_alternating_cut/_index|L13760]]
with oscillation $1$ and restart floor $0$.

## Proof of Clause (c): `L13740` unit-valuation `DEN` spine and Padé controls

### (c1) Elementary unit-valuation charge

On a nontrivial positive integer $T$-cycle of least period $n$ and $K$ odd
states $x_0, \dots, x_{K - 1}$ with odd-to-odd halving valuations
$a_0, \dots, a_{K - 1} \ge 1$ ($\sum_{i = 0}^{K - 1} a_i = n$) and minimum
$x_{\min} = \min_i x_i$, let $R := \#\{i : a_i = 1\}$. Then
$n = \sum_i a_i \ge R + 2(K - R) = 2 K - R$, giving $R \ge 2 K - n$. Because
$i \mapsto (i + 1) \bmod K$ is a bijection on $\mathbb{Z}/K\mathbb{Z}$, the $R$
distinct successors of the $a_i = 1$ positions satisfy
$x_{i + 1} = (3 x_i + 1)/2 > \frac{3}{2} x_{\min}$, each contributing
$\ln(1 + 1/(3 x_{i + 1})) < 1/(3 x_{i + 1}) < 2 / (9 x_{\min})$, while the
remaining $K - R$ odd states satisfy $x_j \ge x_{\min}$ and contribute
$< 1 / (3 x_{\min})$. Summing over the cycle gives

$$
(n - K \theta) \ln 2
= \sum_{i = 0}^{K - 1} \ln\!\left(1 + \frac{1}{3 x_i}\right)
< \frac{2 R}{9 x_{\min}} + \frac{K - R}{3 x_{\min}}
= \frac{3 K - R}{9 x_{\min}}
\le \frac{n + K}{9 x_{\min}}.
$$

Dividing both sides by $g = \gcd(n, K)$ (putting $p_0 = n/g$, $k = K/g$,
$\eta' = p_0 - k \theta > 0$) yields $x_{\min} < (p_0 + k)/(9 \ln 2 \, \eta')$.

### (c2) One-sided determinant-$1$ mediant enumeration and `L328` tail

Start with upper $U = (2, 1)$ and lower $L = (1, 1)$ bracketing $\theta$
($U_p L_k - U_k L_p = 1$) and repeatedly replace the same-side endpoint by the
mediant $U + L$, recording every upper record $U = (U_p, U_k)$ until the first
record with $U_p \ge 2^{128}$. As proved in the unimodular basis step of
[[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_proof|L13740 (d)]]
and `L13764`, between two consecutive upper records $U = (U_p, U_k)$ and
$U' = (U'_p, U'_k)$, every positive-error integer pair $(p_0, k)$ with
$U_k \le k < U'_k$ writes as $A U + B L$ with $A \ge 1$ and $B \le 0$ (where
$L$ is the last lower record before $U'$), giving:

1. $p_0 / k \ge U_p / U_k$, so the right-hand side of `(c1)`, proportional to
   $(s + 1)/(s - \theta)$ (strictly decreasing in slope $s = p_0 / k > \theta$),
   is maximized on $[U_k, U'_k)$ at $U$;
2. $p_0 \ge U_p$ (since $U_p = \lceil U_k \theta \rceil$ and $k \mapsto \lceil k \theta \rceil$
   is increasing);
3. $p_0 - k\theta \ge U_p - U_k\theta$, hence
   $g \le G_U := \lfloor \eta_{\max} / (U_p - U_k \theta) \rfloor$.

For any fixed $G \ge 1$ and $d \in \{1, 2, 4\}$, $t / (\log_2(2 G t))^d$ is
strictly increasing once $\ln(2 G t) > d$ (immediate for $t \ge 20511$). Thus
the minimum of $p_0 / (\log_2(2 g p_0))^d$ over all surviving reduced cells
with $p_0 < 2^{128}$ is bounded below by the minimum of
$U_p / (\log_2(2 G_U U_p))^d$ over all upper records $U$ passing
$(U_p + U_k)/(9 \ln 2 (U_p - U_k \theta)) > X_0$.

For the infinite tail $p_0 \ge 2^{128}$,
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] gives
$\eta' > 1/(360 k^{133/10}) > 1/(360 p_0^{133/10})$ and $\eta_{\max} < 1$ gives
$g < 360 p_0^{133/10}$, so
$\log_2(2 g p_0) < B(p_0) := \log_2 720 + \frac{143}{10} \log_2 p_0$. Since
$B(2^{128}) > 1839 > 143 d / (10 \ln 2)$ for $d \le 4$, $p_0 / B(p_0)^d$ is
strictly increasing on $[2^{128}, \infty)$ and its value at $2^{128}$ vastly
exceeds every finite-window minimum. Evaluating all mediant signs, cutoffs,
integer floors $G_U$, and `L328` tails in 1024-bit `flint.arb` in
[evidence/main.py](evidence/main.py) yields every stated first surviving cell
and downward-rounded floor (`(20511, 12941)` with `756.1656 / 26.0651 / 0.0274`
under `L13628(1a)`; `(114208327604, 72057431991)` with
`1588947345.4667 / 22106563.6773 / 4279.0238` under `L13628(1b)` and
`1592835310.1734 / 22214880.2855 / 4321.0588` under `L13628(1c)`).

### (c3) Direct Padé-divisor negative controls in matched cell `(27, 17)`

For $P_{N, p, q}(z) = \sum_{i = 0}^p (-1)^i \binom{p + q - i}{q} \binom{N + q}{i} z^i$
and $Q_{N, p, q}(z) = \sum_{i = 0}^q \binom{p + q - i}{p} \binom{N - p - 1 + i}{i} z^i$,
direct exact integer calculation in [evidence/main.py](evidence/main.py)
verifies in cell $(n, K) = (27, 17)$ ($\gcd(27, 17) = 1$,
$D = 2^{27} - 3^{17} = 5077565 = 5 \cdot 1015513$):

1. **Place 2 ($N = \lfloor 17/2 \rfloor = 8, (p, q) = (3, 2)$):**
   $\gcd(P_{8, 3, 2}, Q_{8, 3, 2}) = 5$ and $\gcd(P_{8, 4, 2}, Q_{8, 4, 2}) = 5$,
   yet the primitive words with ones at $\{0, \dots, 16\}$ and at
   $(\{0, \dots, 16\} \setminus \{1\}) \cup \{20\}$ have reduced denominators
   $D / \gcd(D, \rho(w)) = 5077565$ (divisible by `5`) and `1015513` (not
   divisible by `5`).
2. **Place 3 ($N = \lfloor 27/3 \rfloor = 9, (p, q) = (2, 5)$):**
   $\gcd(P_{9, 2, 5}, Q_{9, 2, 5}) = 7$ and $\gcd(P_{9, 3, 5}, Q_{9, 3, 5}) = 14$,
   yet $D \equiv 3 \pmod 7$, so `7` is coprime to $D$ (and in `L13740(a)`'s
   quotient $R / \beta R \cong \mathbb{Z}/D\mathbb{Z}$, multiplying or dividing
   by a unit coprime to $D$ preserves ideal membership identically).
3. **Single-degree Kummer defect exception:** At $(N, p, q, \ell) = (9, 4, 1, 5)$,
   $\lfloor (N + q)/\ell \rfloor = 2 \ge \lfloor p/\ell \rfloor + \lfloor q/\ell \rfloor + \lfloor (N - p - 1)/\ell \rfloor + 2 = 2$,
   yet $Q_{9, 5, 1}(z) = 6 + 4 z$ evaluates to $-26 \equiv 4 \pmod 5$ at $z = -8$
   and $42 \equiv 2 \pmod 5$ at $z = 9$, confirming that Kummer defect `2` must
   be checked at *both* adjacent degrees $p$ and $p + 1$.
4. **Full floor-word offset barrier:** For any unnormalized full floor word
   $2^n y = 3^k x + C$ ($k \ge 3$, $n \le V_k \le 2 k$), the leading term of
   $C = \sum_{i = 0}^{k - 1} 3^{k - 1 - i} 2^{A_i}$ gives $C \ge 3^{k - 1}$, so
   $(\log_2 C)/n \ge \theta(k - 1)/(2 k) \ge \theta/3 = 0.528320... > 1/2 > 0.4591$,
   outside the small-offset hypergeometric Padé clearance ceiling.
