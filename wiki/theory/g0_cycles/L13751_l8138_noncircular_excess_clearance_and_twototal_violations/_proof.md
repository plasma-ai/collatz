---
name: theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_proof
desc: |
  Proof of L13751: period-independent and improved uniform fixed-endpoint floor
  word bounds, elementary and L13583-transferred distinct-depth and
  intermediate-window clearances, congruence rank collapse and restricted-head
  pair count with octave bound, unconditional M^(25 nu / 6) all-cycle pair
  bound and multiplicity obstruction, and unconditional two-total gap
  equivalence (y >= 2^319), 2^32 empty-strip horizons, and first global floor
  violations.
tags: []
sources: []
created: 2026-12-10T01:26:00Z
updated: 2026-12-10T01:26:00Z
---

# theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_proof

[[theory/g0_cycles/L13751_l8138_noncircular_excess_clearance_and_twototal_violations/_index|..]]

***

Clauses `(a1)`, `(b1)`, `(c1)`, `(c3)`, `(e)`, and the elementary $\beta = h$
part of `(a2)` are self-contained. Clause `(c2)` consumes
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]. The
$\nu$-branches of Clauses `(a2)`, `(b2)`, `(b3)`, and `(d)` consume
[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]
(and its ineffective threshold in
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (c)]]);
Clause `(d)` additionally consumes
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]]
and
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]].

## Proof of Clause (a): Non-circular and improved uniform word bounds

**Proof of (a1).**
For any floor word $w$ of odd depth $k \ge 1$ and total halvings $n$ from odd
source $x = x_0$ to $x_k = y$ ($x_i \ge y$), multiplying
$2^{a_i} x_{i + 1} / (3 x_i) = 1 + 1/(3 x_i)$ over $0 \le i < k$ gives the
exact excess identity

$$
d := n - s k = \log_2(x / y) + \sum_{i = 0}^{k - 1} \alpha_{x_i} > 0,
$$

so $x < y 2^d$. Because the forward map $U$ determines the word from $(x, k)$,
and $(w, y)$ determines $x$ by inverse division, counting floor words with
$d \le D$ is equivalent to counting valid pairs $(x, k)$.

If $y$ never returns to itself under $U$, every source $x$ visits $y$ at most
once (allowing time $0$ for $x = y$), so $x \le y 2^D$ gives $J_y(D) \le y 2^D$.
If $y$ is periodic with least odd period $P \ge 1$ and lap total $N$, every
visit adds $l \ge 0$ complete laps to the first visit (dropping the floor on
upper counts only increases the count). The lap excess satisfies
$\eta := N - s P = \sum_{i = 0}^{P - 1} \alpha_{U^i(y)} \ge \alpha_y > 0$,
since $y$ itself appears once on the lap. Hence $2^{-\eta} \le 2^{-\alpha_y} = 3 y / (3 y + 1)$,
so $(1 - 2^{-\eta})^{-1} \le 3 y + 1$. At lap index $l$, the source satisfies
$x \le y 2^{D - l \eta}$ (using first-visit excess $\ge \log_2(x/y)$). Summing
over $l \ge 0$ yields

$$
J_y(D) \le \sum_{l = 0}^\infty y 2^{D - l \eta} = \frac{y 2^D}{1 - 2^{-\eta}} \le y(3y + 1) 2^D,
$$

uniformly for all $D \ge 0$ and independent of $P$ and $\eta$.

For the $3 x - 1$ sign contrast, let $y$ be the minimum of a cycle with
negative lap excess $\eta = N - s P < 0$ (e.g. $y = 5$: $P = 2, N = 3, 2^\eta = 8/9$;
$y = 17$: $P = 7, N = 11, 2^\eta = 2^{11}/3^7$). At any large depth $k$, the
backward cycle segment of length $k$ ending at $y$ has total $n_0 = (N/P) k + O(1) < s k$
and source $x_0 \ge y$. Increasing its first halving digit by $2 h$ ($h \ge 0$
chosen so $s k < n_0 + 2 h \le s k + 2$, possible for all large $k$) replaces
$x_0$ by $x'_0 := (4^h(3 x_0 - 1) + 1)/3$, which is odd, integral
($4^h \equiv 1 \pmod 3$), $\ge x_0 \ge y$, and shares all subsequent phases
into $y$, populating $0 < d < 2$.

**Proof of (a2).**
Put $X := y 2^D$, $L := \lfloor \log_2 X \rfloor + 1$, and $Q := L(L + 1)$.
Work with the shortcut map $T$ on all positive integers; every even state
between floor-admissible odd phases exceeds $y$. For any first-passage floor
path from $x$ to $y$ of excess $\le D$, let $z_i := T^i(x)$ and $a_i$ be the
number of odd inputs before shortcut time $i$. Since the remaining excess from
$z_i$ to $y$ is at least $\log_2(z_i / y)$ (also when $z_i$ is even), we have

$$
\frac{2^i}{3^{a_i}} \le \frac{X}{z_i}.
$$

*Good/bad shell decomposition.* For each bit length $\ell \ge 1$:

- *Elementary ($\beta = h$):* On $0 \le z < 2^\ell$, the $\ell$-step parity
  map is a bijection onto $\{0, 1\}^\ell$. If $a$ of the $\ell$ inputs are odd,
  expanding the shortcut affine recursion gives
  $T^\ell(z) \le 3^a(z/2^\ell + \sum_{j = 1}^\ell 2^{-j}) < 2 \cdot 3^a$. Call
  $z$ *good* if $4 \cdot 3^a \le 2^\ell$ (so $T^\ell(z) < 2^{\ell - 1}$ drops
  bit length within $\ell$ steps) and *bad* otherwise ($a > p(\ell - 2)$). With
  $t := p / (1 - p) > 1$, Chernoff's bound gives
  $\#\mathrm{bad}_\ell \le t^{2 p} (1 + t)^\ell / t^{p \ell} = t^{2 p} 2^{h \ell}$.
- *`L13583` transfer ($\beta = \nu$):* By
  [[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]
  equations `(2.1)–(2.2)` (with ineffective threshold from `L13533(c)`), for
  all sufficiently large $\ell$ and $q = \lfloor 1.74 \ell \rfloor < 2 \ell$,
  at most $2^{\nu \ell}$ integers $z \in [0, 2^\ell)$ are *bad*, and every
  other positive $z$ encounters a state $< 2^{\ell - 1}$ within $q$ shortcut
  steps. Declaring finitely many small levels bad adds only an absolute
  ineffective constant.

Start from any first-passage floor source $x \le X$ and advance good blocks,
stopping each good block at its **first** bit-length drop (or earlier if $y$ is
reached). Halt at $y$ or at the first bad block start $z$. Because bit length
drops strictly after each completed good block (at most $2 \ell$ steps at shell
$\ell$), total elapsed shortcut time $j$ satisfies $j \le Q$, and every
pre-terminal state $z_i$ ($0 \le i < j$) satisfies $z_i \ge z / 2$ (before a
drop, states stay in or above their block's starting shell, which is strictly
above the terminal shell; if halted at $y$, the floor gives $z_i \ge y$). Also
$y \le z \le X$ (for a bad start $z$, the floor forces $z \ge y$ and each
block start decreases from $\le X$).

Fixing the terminal state $z$, elapsed shortcut time $j \le Q$, and odd count
$a \le j$, the shortcut affine identity gives

$$
x = \frac{2^j z}{3^a} - \frac{1}{3}\sum_{\substack{0 \le i < j \\ z_i \text{ odd}}} \frac{2^i}{3^{a_i}}.
$$

Each summand satisfies $2^i / 3^{a_i} \le X / z_i \le 2 X / z$, so $x$ is
confined to an interval of length at most $2 Q X / (3 z)$ (containing at most
$1 + 2 Q X / (3 z) \ll (1 + Q) X / z$ integers, since $z \le X$). Summing over
all $(j, a)$ with $0 \le a \le j \le Q$ yields $O((1 + Q)^3 X / z)$ first-passage
sources reaching terminal $z$. Summing $1/z$ over all bad states $z \ge y$ by
dyadic shells $\ell \ge \lfloor \log_2 y \rfloor + 1$ gives
$\sum_{\ell \ge L_y} 2^{1 - \ell} \cdot O(2^{\beta \ell}) \ll y^{\beta - 1}$
(since $\beta < 1$), and the terminal $z = y$ adds $1/y \le y^{\beta - 1}$.
Multiplying by $(1 + Q)^3 X \ll y 2^D (1 + \log_2 X)^6$ gives
$O(y^\beta 2^D (1 + \log_2 X)^6)$ first-passage floor words. Finally, summing
over lap indices $l \ge 0$ with $D$ replaced by $D - l \eta$ (for $D - l \eta \ge 0$)
multiplies by $\sum_{l \ge 0} 2^{-l \eta} \le 3 y + 1$ (omitted when $y$ has no
floor-admissible return), proving `(a2)`.

## Proof of Clause (b): Distinct-depth bounds and density-1 / uniform clearance

**Proof of (b1) and (b2).**
Follow the same first-drop good-block reduction from any source $x \le X$ that
first visits $y$ (note that allowing paths that drop below $y$ only enlarges
the first-arrival depth set). After at most $Q = O((1 + \log_2 X)^2)$ shortcut
steps, the orbit either has already hit $y$ (supplying at most $Q + 1$ distinct
odd depths) or hits a first bad block start $z < 2^L$. From any fixed bad state
$z$, the remaining odd depth until first hitting $y$ is a **single integer
determined solely by $(z, y)$**, so each bad state supplies at most $Q + 1$
distinct total first-arrival odd depths regardless of how many sources reach
it. Summing the bad-state counts across shells $\ell \le L$ gives
$O((1 + \log_2 X)^2 X^\beta)$ distinct first-arrival odd depths from all
$x \le X$ ($\beta = h$ elementarily; $\beta = \nu$ via `L13583` + `L13533(c)`).

For repeated arrivals at lap index $l \ge 0$, translating depths by $l P$
preserves the count of distinct depths from sources $x \le X_l := y 2^{D - l \eta}$
(zero when $X_l < 1$). Summing over $l \ge 0$ multiplies by at most
$(1 - 2^{-\beta \alpha_y})^{-1}$, giving $E_y(D) \ll_y (1 + D)^2 2^{\beta D}$.
In a dyadic depth window $[M, 2 M)$, for any $0 < c < 1/\beta$, every depth
$k \in [M, 2 M)$ with a floor word of excess $\le c \log_2 k$ has excess
$\le c \log_2(2 M)$, so the number of occupied depths is
$O_y((1 + \log M)^2 (2 M)^{\beta c}) = o(M)$. Summing over dyadic windows
proves natural density zero for occupied depths, with
$1/h = 1.0526808586...$ and $1/\nu = 1.0784266266...$.

**Proof of (b3).**
Fix $0 < a < 1$ and $0 < C < 3(1/\nu - 1) = 0.2352798798...$, and set
$H := \lfloor C y \ln y \rfloor$. Every source $x$ violating $x \ge R_k$ at
some depth $k \in [a H, H]$ satisfies
$x < y 2^{V_k} / 3^k \le y (1 + 1/(3 y))^k \le y (1 + 1/(3 y))^H \le y e^{H/(3 y)} \le y^{1 + C / 3} =: X$.
By the uniform first-arrival distinct-depth bound above (whose bad-state count
$O((1 + \log X)^2 X^\nu)$ has an absolute ineffective constant completely
independent of $y$), the number of depths $k \in [a H, H]$ admitting a
violating first-arrival source (with or without floor) is
$O((1 + \log X)^2 X^\nu) = O((\log y)^2 y^{\nu(1 + C/3)})$. Dividing by the
window length $\asymp y \ln y$ gives
$O((\log y) y^{\nu(1 + C/3) - 1}) \to 0$ as $y \to \infty$, since
$C < 3(1/\nu - 1) \iff \nu(1 + C/3) < 1$.

## Proof of Clause (c): Congruence collapse, rational counterfamily, restricted-head pairs, and octave arc bound

**Proof of (c1).**
For $2^{a_r} x_{r + 1} = 3 x_r + c$ and $C(w_r) = 3^{P - r - 1} + 2^{a_r} C(w_{r + 1})$
($A_{r + 1} = A_r + a_r$), direct substitution yields

$$
R_r = 2^{N - A_r} y - 3^{P - r} x_r - c C(w_r)
= 2^{a_r}\bigl(2^{N - A_{r + 1}} y - 3^{P - r - 1} x_{r + 1} - c C(w_{r + 1})\bigr)
= 2^{a_r} R_{r + 1}.
$$

Thus every shorter suffix congruence follows from the single full congruence by
dividing out $2^{A_r}$ and reducing modulo $3^{P - r}$. For an $r$-step head
with prescribed odd-to-odd valuations $(a_0, \dots, a_{r - 1})$, oddness of
$x_r = (3^r x_0 + c C(\text{head})) / 2^{A_r}$ is equivalent to
$3^r x_0 + c C(\text{head}) \equiv 2^{A_r} \pmod{2^{A_r + 1}}$, a single
residue class modulo $2^{A_r + 1}$ whose reductions automatically enforce every
earlier valuation.

For any prime $P \ge 5$, set $N := \lceil s P \rceil$ ($P < N < 2 P$) and
$a_i := \lfloor (i + 1) N / P \rfloor - \lfloor i N / P \rfloor$ ($0 \le i < P$).
Because $P$ is prime and $P < N < 2 P$, the word is nonconstant and primitive,
and every rotation has prefix sums satisfying $|A_i - i N / P| < 1$, whence
$A_i - i s > -1$. The rotated rational sources $x = C(w) / (2^N - 3^P)$ have
odd numerator and odd denominator coprime to $3$, satisfy $\eta = N - s P \in (0, 1)$,
and satisfy

$$
\frac{C(w)}{3^P} = \frac{1}{3}\sum_{i = 0}^{P - 1} 2^{A_i - i s} > \frac{1}{3} \cdot P \cdot \frac{1}{2} = \frac{P}{6}.
$$

Since $2^\eta - 1 \le \eta$ on $[0, 1]$ (by convexity),
$y \eta \ge y (2^\eta - 1) = C(w_{\min}) / 3^P > P / 6$.

**Proof of (c2).**
Put $m := \lfloor \log_2 M \rfloor$ ($M \ge 2$). Each positive integer minimum
$y$ belongs to at most one primitive cycle, so pairs with $1 < y \le 256 m^{15}$
contribute at most $256 m^{15}$. Now assume $y > 256 m^{15}$. For every
$1 \le r \le m$, the prefix credit satisfies
$0 < E_r := \sum_{i = 0}^{r - 1} \alpha_{x_i} \le r / (3 y \ln 2) < 1 / (360 r^{133/10})$
(since $3 \cdot 256 \ln 2 = 532.33... > 360$ and $r \le m$). By `L328`,
$\lceil s r \rceil - s r > 1 / (360 r^{133/10})$, so
$\lfloor s r + E_r \rfloor = \lfloor s r \rfloor$. Putting
$j_r := \lfloor \log_2(x_r / y) \rfloor \ge 0$, the prefix product
$A_r = s r + E_r - \log_2(x_r / y)$ forces $A_r = \lfloor s r \rfloor - j_r$,
with $j_0 = 0$ and $j_r \le j_{r - 1} + 1$ (since $U(x) < 2 x$ for $x > 1$).

Choose the $i \le b$ positions in $\{1, \dots, m\}$ where $j_r > 0$. On each
maximal contiguous run of $\ell$ positive positions (starting immediately after
a $0$), the nonnegative deficits $1 + j_{r - 1} - j_r$ sum to
$\ell + 0 - j_{\text{end}} \le \ell - 1 < \ell$, giving at most
$\binom{2 \ell}{\ell} \le 4^\ell$ valid sequences per run and at most
$\sum_{i = 0}^b \binom{m}{i} 4^i$ surviving heads in total. For each head,
$j_m \le b$ forces $A_m = \lfloor s m \rfloor - j_m \ge s m - 1 - b$, so the
unique binary cylinder class has modulus $2^{A_m + 1} > 3^m / 2^b$ and contains
at most $1 + 2^b Y / 3^m$ integers $y \le Y$, proving the boxed bound. At
$Y = M^{5/3}$ (with $3^m \asymp M^s$):

- $b = 0$: $O(M^{5/3 - s})$ with $5/3 - s = 0.08170416...$;
- $b = \lfloor m / 1024 \rfloor$: $\sum_{i = 0}^b \binom{m}{i} \le 2^{m H_2(1/1024)}$
  with $H_2(1/1024) \le \log_2(1024 e)/1024 < 12/1024$, and $2^b \cdot 4^b = 2^{3 b}$
  adds $3/1024$, giving total exponent
  $5/3 - s + 15/1024 = 0.0963526... < 0.09636$.

**Proof of (c3).**
On the real interval $[y, 2 y)$ ($y > 1$), normalize $3 x + 1$ back into
$[y, 2 y)$ by dividing by $2$ on $[y, (4 y - 1)/3)$ and by $4$ on
$[(4 y - 1)/3, 2 y)$. The higher branch maps into $[y, (6 y + 1)/4)$ and the
lower branch maps into $[(3 y + 1)/2, 2 y)$; since $(6 y + 1)/4 < (3 y + 1)/2$
for all $y > 1$, the two images are disjoint and the real map is injective with
a single cut. Inductively, its $k$-step itinerary partition has at most $k$
cuts and hence at most $k + 1$ distinct length-$k$ words. Put
$k := \lceil \log_3 y \rceil$. Every word staying in $[y, 2 y)$ has
$A_k > s k - 1$, so its binary cylinder modulus satisfies
$2^{A_k + 1} > 3^k \ge y$, containing at most one integer in $[y, 2 y)$. On a
simple arc of $t \ge k$ steps inside $[y, 2 y)$, the $t - k + 1$ length-$k$
windows start at distinct integers in $[y, 2 y)$ and must therefore realize
distinct words, forcing $t - k + 1 \le k + 1$, i.e. $t \le 2 k = 2 \lceil \log_3 y \rceil$.
Splitting an $m$-step arc at up to $b$ excursions $\ge 2 y$ gives
$m + 1 - b \le (b + 1)(2 \lceil \log_3 y \rceil + 1)$.

For the `3811/29` window at $M = 8192$ ($m = 13$, $I = [8179, 16383]$,
$D_{13} = 8.597059$), the cycle has period $41$ and total $65$. Direct
exact arithmetic on laps $P = 41 l$ ($200 \le l \le 399$) verifies that at
$l = 200$ ($P = 8200$, $N = 13000$), removing $16, 17, 18$ initial digits leaves
excesses $7.666894..., 8.251856..., 8.836819...$ against $D_{13} = 8.597059$,
so $r = 0, \dots, 17$ pass (anchored run length $18$, attained on all laps
$200 \le l \le 220$), and precisely the $73$ laps $200 \le l \le 272$ attain
anchored run length $\ge 14$.

## Proof of Clause (d): Unconditional all-cycle pair bound and multiplicity obstruction

By `L13628(1a)`, every nontrivial positive integer cycle of odd period $P$ and
total $N$ has $N = \lceil s P \rceil$, so every cycle with $M \le P < 2 M$ has
lap excess $\eta_C \ge \Delta_M := \min_{M \le j < 2 M} (\lceil s j \rceil - s j) > 0$.
Let $F(X)$ count all positive shortcut states on nontrivial cycles up to $X$,
and $F_h := F(2^h - 1)$. Using `L13583` `(2.1)–(2.2)` inside `L13628(2a)`'s
periodic injection argument (good periodic starts map injectively to a lower
shell within $q = \lfloor 1.74 h \rfloor$ steps, giving at most $(q + 1) F_{h'}$
states with $h' \le \rho_0 h + 3$, $\rho_0 = 0.999974 < 1$, while bad starts
number at most $2^{\nu h}$) gives $F_h \le (q + 1) F_{h'} + 2^{\nu h}$ for all
$h \ge h_0$. Pick $h_1 \ge h_0$ such that $(q + 1) 2^{\nu(h' - h)} \le 1/2$ for
all $h \ge h_1$, and choose $C_0 \ge 2$ dominating $F_h / 2^{\nu h}$ for all
$h < h_1$. Strong induction gives

$$
F_h \le (q + 1) C_0 2^{\nu h'} + 2^{\nu h}
\le \frac{C_0}{2} 2^{\nu h} + \frac{C_0}{2} 2^{\nu h} = C_0 2^{\nu h},
$$

retaining the **exact** exponent $\nu = 46363840400337/50000000000000$ in
$F(X) \ll X^\nu$ (with ineffective constant from `L13533(c)`).

Now split nontrivial primitive cycles with $M \le P < 2 M$ at minimum height
$Z := \Delta_M^{-1} \ge 1$. Cycles with $y_C \le Z$ have distinct minima and
number at most $F(Z) \ll Z^\nu$. For cycles with $y_C > Z$, summing the lap
identities over pairwise disjoint cycle states in dyadic shells gives

$$
\sum_{C : y_C > Z} \eta_C
\le \frac{1}{3 \ln 2} \sum_{j = 0}^\infty \frac{F(2^{j + 1} Z)}{2^j Z}
\ll Z^{\nu - 1}.
$$

Since each such cycle spends at least $\Delta_M = Z^{-1}$, there are at most
$O(\Delta_M^{-1} Z^{\nu - 1}) = O(Z^\nu)$ of them. Combining both ranges yields
$\#\{(P, y) : M \le P < 2 M\} \ll \Delta_M^{-\nu}$. Substituting `L13505(b)`
($(\lceil s j \rceil - s j)\ln 2 > 2^{-53} j^{-25/6}$ for all $j \ge 1$) gives
$\Delta_M \gg M^{-25/6}$ and therefore $\#\{(P, y) : M \le P < 2 M\} \ll M^{25 \nu / 6}$
with exact rational exponent $25 \nu / 6 = 15454613466779 / (4 \cdot 10^{12}) = 3.86365336669475$.

For the multiplicity obstruction, choose a sparse subsequence of upper
convergent denominators $P$ of $s$ ($\delta := \lceil s P \rceil - s P < 1/P$)
whose values of $1/\delta$ grow by at least $10\times$ per step, and assign to
each such $P$ exactly $\lfloor P^{1/4} \rfloor$ formal distinct odd-unit minima
$y \in [2/\delta, 3/\delta]$. Each satisfies $\alpha_y < \delta < P \alpha_y$,
total excess per group is at most $P^{1/4} \delta < \delta^{3/4}$, the count of
minima below $Z$ is $O(Z^{1/4})$, the tail excess above $Z$ is $O(Z^{-3/4})$,
and starting sufficiently late keeps $\sum \eta < 0.99254$, while admitting
$\lfloor P^{1/4} \rfloor > P^{0.10555}$ minima at one period $P$.

## Proof of Clause (e): Unconditional two-total equivalence, $y \ge 2^{319}$ threshold, $2^{32}$ empty strips, and first floor violations

**Proof of (e1).**
For any floor word from $x$ to $y$ of depth $k$ and total $n$, increasing the
first halving digit by $2$ replaces $x$ by $4 x + 1$ (since $3(4 x + 1) + 1 = 4(3 x + 1)$),
preserves all later phases and the floor, and increases $n$ by $2$. Iterating
maps any floor word with $n \le V_k$ to one with $n \in \{V_k - 1, V_k\}$.
Conversely, if a nontrivial positive integer cycle has minimum $y > 1$, period
$P$, and total $N$, then $s P < N < P(s + \alpha_y)$ forces $V_{m P} \ge m N$
for every $m \ge 1$, so $B_{m P} = y 2^{V_{m P}} / 3^{m P} > y = \omega_y^{\mathrm{all}}(m P)$,
and at every residue $k = m P + i$ the ending cycle segment has bounded source
while $B_k > \frac{1}{2} y (1 + 1/(3 y))^k \to \infty$, so every sufficiently
large depth violates. Hence unbounded all-arrival floor gaps for every odd unit
$y > 1$ exclude all nontrivial positive integer cycles (`L526`).

**Proof of (e2).**
Along any distinct first-arrival shortcut path into $y$, let $F_\ell$ count
states below $2^\ell$. Excluding the final $\ell$ positions, $T^\ell$ maps good
states below $2^\ell$ injectively into states below $2^{\ell - 1}$, so
$F_\ell - F_{\ell - 1} \le t^{2 p} 2^{h \ell} + \ell$. Writing
$L := \lfloor \log_2 y \rfloor + 1$, summing $1/(3 z \ln 2)$ over all odd
phases $\ge y$ bounds the total path credit by

$$
K_y \le \frac{1}{3 \ln 2} \sum_{\ell \ge L} 2^{1 - \ell}\bigl(t^{2 p} 2^{h \ell} + \ell\bigr).
$$

Using $5/8 < p < 2/3$ ($t^{2 p} < 4$), $h < 31/32$, and $65^{32} < 2 \cdot 64^{32}$
(giving $(1 - 2^{-1/32})^{-1} < 65$), the numerator is bounded by
$520 \cdot 2^{-L/32} + 4(L + 1) 2^{-L}$. At $L \ge 320$ (i.e. $y \ge 2^{319}$),
this is at most $520/1024 + 1284/2^{320} < 0.507813 < 1 < 3 \ln 2$, so
$K_y < 1$. Because $0 < n - \log_2(3^k x / y) = \sum_{i < k} \alpha_{x_i} \le K_y < 1$,
every first-arrival floor word satisfies $n = \lfloor \log_2(3^k x / y) \rfloor + 1$,
and therefore $n \le V_k \iff \log_2(3^k x / y) < V_k \iff 3^k x < y 2^{V_k}$
(taking the minimum over $x$ gives $3^k \omega_y(k) < y 2^{V_k}$).

**Proof of (e3).**
Any floor word in $0 < d \le \alpha_y k$ has source $x < y (1 + 1/(3 y))^k$, so
all strip words at $k \le H_b$ ($y (3 y + 1)^{H_b} \le 2^b (3 y)^{H_b}$) have
odd source $< 2^b$. Exact integer bisection certifies
$H_{25} = 330, 827, 1681$ for $y = 7, 19, 41$ and
$H_{32} = 48518, 130616, 187456$ for $y = 1063, 3077, 4541$ (with
$H_{25} = 34284, 92282, 132445$ respectively).
1. `evidence/assets/census.cpp` exhaustively scans all odd sources $y < x < 2^{25}$
   for all six endpoints (reusing classified suffixes after first descent below
   $x$, with exact 64-bit overflow guards), finding **zero** strip hits across
   all six endpoints (and recording maximum first-arrival depths well below
   $H_{25} - 3297$ for $1063, 3077, 4541$).
2. `evidence/assets/descent.cpp` partitions $[2^{25}, 2^{32})$ by a 23-bit
   affine residue tree and finishes surviving integers with exact 8-step lookup
   jumps (with 64-bit overflow guards), certifying that every integer
   $x \in [2^{25}, 2^{32})$ reaches $\le x/2$ in at most $471$ shortcut steps
   (total coverage $2^{32} - 2^{25}$ verified). Seven halvings drop every
   integer in $[2^{25}, 2^{32})$ below $2^{25}$ using at most $7 \cdot 471 = 3297$
   odd steps; combining with the $2^{25}$ census bounds every floor-admissible
   first-arrival depth from $[2^{25}, 2^{32})$ strictly below $H_{25}$ for each
   of $1063, 3077, 4541$, ruling out any strip word in $(H_{25}, H_{32}]$.

**Proof of (e4).**
A floor violation requires $B_k > y$, hence $V_k \ge h_k := \mathrm{bitlength}(3^k)$,
so $2^{h_k} y^k \le (3 y + 1)^k$, which is strictly decreasing in $y$ after
dividing by $y^k$. Exact integer bisection in [evidence/main.py](evidence/main.py)
determines the maximum eligible $y$ for each $1 \le k \le 34$ (reaching
$y_{\max}(34) = 146$) and exhaustively walks all odd $y \le x < R_k$ across all
eligible odd units $y > 1$ ($1{,}370$ total trials), certifying zero floor
violations for $1 \le k \le 33$ and the unique global first hit
$(y, k, x) = (61, 34, 63)$ ($R = 66$, $n = V = 54$, deficit
$\log_2(66/63) = 0.067114...$ bits). Direct exact integer trajectory replay
confirms `(23, 35, 31)`, `(23, 37, 27)`, `(5, 37, 47)` (with exhaustive scan
over $1 \le k \le 36$ confirming $k = 37$ is first for $y = 5$), and the deep
terminating floor violation `(5, 582, 3743559068799)` ($R = 66{,}020{,}000{,}842{,}755{,}193$,
$n = 962 \le 976 = V$, exact deficit $\log_2(R/x) = 14.106205...$ bits,
$583$ odd steps and $1549$ ordinary steps to $1$).
