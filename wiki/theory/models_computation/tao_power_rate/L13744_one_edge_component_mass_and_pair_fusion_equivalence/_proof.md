---
name: theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof
desc: |
  Complete self-contained proof of L13744 given Lau Thm 1.3 + Inselmann Thm
  1.9/3.7, L1000, L13709(c1), and L13734(c1): one-edge linear component mass
  per fertile root and cofinal s_2 = o(X) full-Collatz reduction, uniform
  log-free pair-fusion tail and O(sqrt((1 + ln(1+h))/k)) bound, equivalence
  of block/global/pool-entrance full-family gates, and s14 omitted-branch-13
  obstruction.
tags: []
sources: []
created: 2026-12-10T00:54:00Z
updated: 2026-12-10T00:54:00Z
---

# theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_proof

[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|..]]

***

## Proof of (a): One-edge component-mass full-Collatz reduction

Write $C(n) = n/2$ ($n$ even), $3 n + 1$ ($n$ odd) for the ordinary Collatz map,
$T(n) = n/2$ ($n$ even), $(3 n + 1)/2$ ($n$ odd) for the shortcut map, and
$F(z) = \mathrm{odd}(3^d(z + 1)/2^d - 1)$ ($d = v_2(z + 1)$) for the
odd-run-plus-even-run map on positive odd integers. Fix $X = 2^k$ ($k \ge 1$)
and any integer budget $B(k) \ge 1$. Let $G(X, B(k))$ be the weak graph formed
by retaining, from each odd $z \in \{1, 3, \dots, X - 1\}$, its first $B(k)$
forward $F$-edges (including vertices $> X$, and optionally one extra genuine
$F$-edge at pure-bank terminals $z + 1 = 2^d$). Notice that $G(X, 1) \subseteq G(X, B(k))$,
so proving the linear source-mass floor in $G(X, 1)$ immediately covers every
budget $B(k) \ge 1$ and the optional pure-bank fringe edge.

### 1. Proof of (a1): Linear observed component mass at one run edge

Fix any fertile odd integer $y \ge 1$ ($3 \nmid y$).

**Step 1 (Aligned run-boundary parent).** Because $2$ has multiplicative order
$6$ modulo $9$, the six values $2^e y \bmod 9$ for $2 \le e \le 7$ run through
all six units modulo $9$; exactly two of them satisfy $2^e y \equiv 1 \pmod 3$
and $2^e y \not\equiv 1 \pmod 9$. For either choice, $w := (2^e y - 1)/3$ is a
positive odd integer prime to $3$. Because $e \ge 2$, the odd shortcut update
from $w$ is $T(w) = 2^{e - 1} y$, which is even, followed by $e - 1$ halvings
landing at $y$. Thus every odd source whose forward orbit visits $w$ and
continues to $y$ finishes its current odd run at $w$ and hits $y$ at a genuine
$F$-boundary (even if the odd run containing $w$ started earlier). Note that no
nonperiodicity of $y$ is required.

**Step 2 (Linear predecessor count from Lau (2026), Theorem 1.3).** By
[[../library/lau_2026_explicit_positive_lower_density/theorem_1_3|Lau (2026), Theorem 1.3]]
(v2; claims checked against the print, with a prior external Lean build
recorded on the source card), for every $Y > 0$ at least
$\lfloor b_w Y \rfloor$ distinct positive odd integers $n < Y$ reach $w$ within
$10.46 \ln(n/w)$ **ordinary** $C$-steps, where
$b_w := w^{-25/11} / 2^{2^{2^{163}}} > 0$ (valid whether or not $w$ lies on a
cycle). Choose a fixed power of two $M$ so large that $2/M < b_w / 4$, and for
dyadic $X = 2^k \ge M$ set $Y := X/M$ and $h := \lfloor (\log_2 Y)/2 \rfloor$.
Discard all starts $n < \sqrt{Y}$ at cost $O(\sqrt{Y}) = o(Y)$.

**Step 3 (Early shortcut boxing via fair martingale).** For all sufficiently
large dyadic $X$, $2^h \mid Y$, so on the full residue interval $[0, Y)$ the
first $h$ shortcut parities are exact independent fair bits (by the Terras
parity bijection modulo $2^h$). Let $O_j$ count odd shortcut inputs among
$0, \dots, j - 1$, and put $W_j := 3^{O_j}/2^j$. Because
$\mathbb{E}[W_{j+1} \mid \mathcal{F}_j] = \frac{1}{2}\cdot\frac{3}{2} W_j + \frac{1}{2}\cdot\frac{1}{2} W_j = W_j$,
$(W_j)_{0 \le j \le h}$ is a positive mean-$1$ martingale. By Doob's optional
stopping inequality at the first crossing of $M/2$,
$\Pr(\max_{0 \le j \le h} W_j > M/2) \le 2/M$, so at most $(2/M) Y$ integers
in $[0, Y)$ violate $\max_{0 \le j \le h} W_j \le M/2$ (bounding discarded odd
starts by *all* bad integers avoids any conditioning-on-odd error). Unrolling
the shortcut affine identity gives

$$
T^j(n) = W_j\!\left(n + \sum_{\substack{0 \le i < j \\ T^i(n)\text{ odd}}} \frac{2^i}{3^{O_{i+1}}}\right)
\le W_j\bigl(n + 2^j\bigr)
\qquad (0 \le j \le h).
$$

Since $2^h \le \sqrt{Y} \le Y$, every retained start $n \in [\sqrt{Y}, Y)$
satisfies $n + 2^j \le 2 Y$, and hence $T^j(n) \le (M/2)(2 Y) = M Y = X$ for
all $0 \le j \le h$. Because every physical odd-run boundary is a shortcut
vertex, every odd-run boundary reached within the first $h$ shortcut steps lies
below $X$ (even if intermediate unshortened odd values $3 u + 1$ momentarily
exceed $X$).

**Step 4 (Late ordinary-clock boxing via Inselmann (2024)).** Set
$d_* := 3 / \ln(4/3) = 10.428178490346...$. By
[[../library/inselmann_2024_approximation_collatz_map/theorem_3_7|Inselmann (2024), Theorem 1.9 and Theorem 3.7]]
(applied at $\varepsilon = 1/100$; density-one Theorem 1.9 suffices), outside
$o(Y)$ starts $n < Y$ we have simultaneously

$$
C^s(n) \le n^{1 + 1/100} e^{-s / d_*}
\qquad \text{for all } 0 \le s \le d_* \ln n.
$$

For $n \ge \sqrt{Y}$, $h \ge \frac{1}{2}\log_2 Y - 1 \ge \frac{\ln n}{2\ln 2} - 1$.
Because $\frac{1}{2 d_* \ln 2} = \frac{\ln(4/3)}{6\ln 2} = 0.069172... > 1/100$,
we have $n^{1/100} e^{-h / d_*} < 1$ for all sufficiently large $Y$, so
$C^s(n) < n < X$ for all $h \le s \le \lfloor d_* \ln n \rfloor$. At
$s_0 := \lfloor d_* \ln n \rfloor$, $C^{s_0}(n) = O(n^{1/100})$. Using the
crude step bound $C(v) \le 4 v$ across the remaining
$(10.46 - d_*)\ln n + 1$ ordinary steps yields

$$
C^s(n) \le O\!\left(n^{1/100 + (10.46 - d_*)\ln 4}\right) < n < X
\qquad \bigl(s_0 \le s \le 10.46 \ln n\bigr)
$$

for all sufficiently large $Y$, since
$\frac{1}{100} + (10.46 - d_*)\ln 4 = 0.054113979394... < 1$. Because every shortcut
step covers at least one ordinary step, the first $h$ shortcut steps cover at
least $h$ ordinary steps, so the early (shortcut) and late (ordinary) boxes
overlap.

**Step 5 (One-edge concatenation).** After discarding $n < \sqrt{Y}$, at most
$(2/M) Y < (b_w / 4) Y$ early-martingale exceptions, and $o(Y)$ Inselmann
exceptions, at least $\frac{1}{2} b_w Y = \frac{b_w}{2 M} X$ distinct odd
starts $n < X$ survive for all sufficiently large dyadic $X$. Every surviving
start reaches $w$ with every intermediate odd-run boundary strictly below $X$;
enlarging the onset $k_y$ so the fixed segment from $w$ to $y$ also lies below
$X$, every odd-run boundary strictly before $y$ is itself an original odd
source $< X$ and therefore pays its own first $F$-edge in $G(X, 1)$.
Concatenating those already paid edges connects every surviving start to $y$ in
$G(X, 1)$, proving (a1) with $a_y := b_w / (2 M) > 0$. Since there are only
$X/2$ odd sources $< X$, exponent $1$ is sharp.

*(Shorter alternative via `L13709(c1)`.)* Invoking
[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]]
(relative to Vandehey-free `s02`/`s04`/`s08`/`s14.1`–`14.3`) directly gives
$\ge c_{\mathrm{ann}} X / w$ distinct odd starts reaching $w$ with their entire
ordinary $C$-path in $[w, X]$; appending the fixed aligned edge $w \to y$
connects all of them to $y$ inside $G(X, 1)$ for all $X$ above the fixed peak
of $w \to y$.

### 2. Proof of (a2): Cofinal $s_2 = o(X)$ implies full Collatz

The true weak component of $1$ under $F$ contains the fertile odd root $y_0 = 5$
($F(5) = 1$). Suppose some positive integer fails to reach $1$; let
$\mathcal{K}$ be its true weak component (either a nontrivial cycle basin or a
divergent orbit component). Because a positive trajectory cannot halve forever,
it executes an odd step $z \mapsto (3 z + 1)/2^v$, whose output is odd and
coprime to $3$ (powers of $2$ are units mod $3$). Thus $\mathcal{K}$ contains a
fixed fertile odd root $y_1$.

Because $F$ is deterministic, any two paths that intersect share their entire
future, so every paid edge of $G(2^k, B(k))$ stays inside one true weak
component. Therefore the observed weak components of $y_0 = 5$ and $y_1$ in
$G(2^k, B(k))$ are disjoint for every $k \ge 1$. By (a1), setting
$a := \min(a_5, a_{y_1}) > 0$, for all $k \ge \max(k_5, k_{y_1})$ both disjoint
components contain at least $a 2^k$ original odd sources, forcing
$s_2(2^k, B(k)) \ge a 2^k$ irrespective of which ranks first or second. This
contradicts $\liminf_{k \to \infty} s_2(2^k, B(k))/2^k = 0$. Hence every
positive odd integer lies in the true weak component of $1$, and in a
deterministic functional graph weak connectivity to the cycle $\{1\}$ implies
reaching $1$; every even integer reaches an odd integer by halving. Thus every
positive integer reaches $1$.

*(Signed control on $3 x - 1$.)* On $T_{-1}$, $11$ and $107$ are nonperiodic
fertile odd parents of the disjoint cycles $1$ and $5$ ($3 \cdot 11 - 1 = 32$,
$3 \cdot 107 - 1 = 2^6 \cdot 5$). Under the signed transfer of `s08`/`s14`
§§14.1–14.3, solving $2^e p \equiv -1 - 3 y_0 \pmod{3^{q_0 + 1}}$ gives
nonperiodic odd $v = (2^e p + 1)/3$ with $-v \equiv y_0 \pmod{3^{q_0}}$, signed
inverse numerators $(v + Y_i) 2^{A_i} / 3^i$ ($0 \le Y_i < 1$), and the same
four-zone prefix ceiling as `L13709(c1)`, putting $\gg_v X$ boxed odd starts
into both cycle basins already in $G_{-1}(X, 1)$.

---

## Proof of (b): Simultaneous-time pair fusion, gate equivalence, and omitted branch $13$

### 1. Proof of (b1): Log-free uniform fair absorption and spatial-shift bound

Fix $c \in \{1, -1\}$. For two trajectories $X_t, Y_t$ under $T_c$ with
cumulative odd counts $A_t, B_t$ at equal shortcut time $t$, set $d := A - B$,
$a_0 := 3^{d_+}$, $b_0 := 3^{(-d)_+}$, and $I := b_0 X - a_0 Y$. Since
$a_0, b_0$ are odd, if the left parity is $q \in \{0, 1\}$, then the right
parity is $q \oplus (I \bmod 2)$, and substituting $T_c$ reproduces the exact
transition table of
[[theory/models_computation/L1000_fair_pair_absorption/_index|L1000]]. At
absorption $s = (0, 0)$ we have $A = B$ and $X = Y$ simultaneously at the same
shortcut time, and all subsequent transitions agree identically.

**Step 1 (Inputs from `L1000`).** Put $u := I / (a_0 + b_0)$,
$G(s) := \sqrt{|u|} = \sqrt{|I|/(1 + 3^{|d|})}$, and let $h_0(s)$ be the
expected wait until $I$ is odd (zero at absorption and odd $I$). Under fair
i.i.d. left bits $q \in \{0, 1\}$:

1. *Moment contraction:* At even $I$, the two slopes of $u$ are $1/2$ and
   $3/2$; at odd $I$, they are $(3/2)/(1 + 2\lambda)$ and
   $(3/2)/(3 - 2\lambda)$ where $\lambda = a_0/(a_0 + b_0) \in (0, 1)$, and
   each additive term has magnitude $\le 1/2$. By convexity and symmetry in
   $\lambda$, $\frac{1}{2}(\sqrt{(3/2)/(1 + 2\lambda)} + \sqrt{(3/2)/(3 - 2\lambda)}) \le \frac{1}{2}(\sqrt{1/2} + \sqrt{3/2}) = (\sqrt{2} + \sqrt{6})/4 =: \kappa < 1$,
   giving $P G \le \kappa G + 1/\sqrt{2}$.
2. *Holding clock:* At $d = 0, I \ne 0$ even, $h_0(0, I) = v_2(I)$. At
   $d \ne 0$, put $\nu := v_2(3^{|d|} - 1)$ ($\nu = 1$ for odd $d$,
   $\nu = 2 + v_2(|d|)$ for nonzero even $d$ by LTE). For even $I$ with
   $v_2(I) < \nu$, both branches lower $v_2(I)$ by $1$; for $v_2(I) \ge \nu$
   (including $I = 0$), exactly one branch drops $v_2$ to $\nu - 1$ (the even
   branch if $v_2(I) = \nu$, the odd branch if $v_2(I) > \nu$). Thus
   $P h_0 - h_0 = -1$ at every nonabsorbed even state and
   $h_0(d, I) \le \nu + 1$ for $d \ne 0$.
3. *Lyapunov drift and finite-set occupation:* Put $x := D_0 + |d|$,
   $a_*(d) := x^{-3/2}/\ln x$, and $V(s) := \sqrt{x} + \varepsilon a_*(d)(G + 2 h_0)$
   (e.g., `L1000`'s explicit $D_0 = 256, \varepsilon = 1/1024$). For large
   $D_0$ and small $\varepsilon$, the neighboring ratio of $a_*(d)$ is close to
   $1$; at even nonabsorbed $I$, $P h_0 - h_0 = -1$ dominates $+1/\sqrt{2}$; at
   odd $I, |d| \ge 2$, the negative second difference of $\sqrt{x}$ pays
   $-c_0 x^{-3/2}$ against $O(\varepsilon a_* \ln x)$; at odd $I, |d| \le 1$,
   the next zero-level clock is $O(1 + \ln(2 + |I|))$ while $-(1 - M\kappa) G$
   dominates for large $|I|$. Hence $P V - V \le 0$ outside a fixed finite set
   $\mathcal{C}$, $P V - V \le -\delta_0 < 0$ on $\{d = 0\} \setminus \mathcal{C}$,
   and $0 \le V(s) \ll 1 + |d| + G(s)$. Every state has a finite absorbing path
   (halving nonzero even $I$, using one `1`-bit from $I = 0$, stepping $|d|$
   down at odd $I$, and at $d = 0, c = 1$ using `01` or `10` for $I \equiv 1, 3 \pmod 4$
   to map $I \mapsto (3 I \pm 1)/4$ down to $\pm 1$, which absorb via `100`,
   `001`; negating $I$ conjugates $c = 1$ and $c = -1$). Thus each visit to
   $\mathcal{C}$ initiates an attempt of length $\le J_0$ and absorption
   probability $\ge p_0 > 0$, bounding expected pre-absorption occupation of
   $\mathcal{C}$ uniformly by $J_0 / p_0$ from every start.

**Step 2 (Level-averaged strip stopping, removing the $\log$ loss).** Let
$\xi \le \tau$ be any bounded stopping time. Summing the drift of $V \ge 0$
over $u < \xi$ yields $\mathbb{E}_s \sum_{u < \xi} \mathbf{1}_{\{d_u = 0\}} \ll 1 + V(s)$
(positive drift on $\mathcal{C}$ is bounded by $(J_0/p_0)\max_{\mathcal{C}}(P V - V)_+$).
For every integer $i \in \mathbb{Z}$, the conditional mean increment of
$|d - i|$ is precisely $\mathbf{1}_{\{d = i,\, I\text{ odd}\}}$, so
$N_i(\xi) := \sum_{u < \xi} \mathbf{1}_{\{d_u = i,\, I_u\text{ odd}\}}$ obeys
$\mathbb{E}_s N_i(\xi) = \mathbb{E}_s |d_\xi - i| - |d_0 - i|$. Taking $i = 0$
gives $\mathbb{E}_s |d_\xi| \le |d_0| + \mathbb{E}_s N_0(\xi) \ll K$, where
$K := 1 + |d_0| + V(s) \ll 1 + |d_0| + G(s)$; the triangle inequality then
gives $\mathbb{E}_s N_i(\xi) \ll K$ uniformly in $i$.

Now fix $t \ge 1$, $m := \lceil \sqrt{t} \rceil$, and put
$\xi := \tau \wedge t \wedge \inf\{u \ge 0 : |d_u| \ge m\}$. By Markov's
inequality, $\Pr_s(|d_\xi| \ge m) \le \mathbb{E}_s |d_\xi| / m \ll K / m$. At
each nonzero level $0 < |i| < m$, each visit from its adapted entry until
departure has conditional expected full duration at most
$1 + \sup_I h_0(i, I) \le 2 + \nu_2(3^{|i|} - 1) \le 4 + v_2(|i|)$. Dominating
each truncated visit by its full duration and counting entries by departures
plus $1$ gives

$$
\mathbb{E}_s \xi
\le \mathbb{E}_s \sum_{u < \xi} \mathbf{1}_{\{d_u = 0\}} + \sum_{0 < |i| < m} \bigl(\mathbb{E}_s N_i(\xi) + 1\bigr)\bigl(4 + v_2(|i|)\bigr)
\ll K \left(1 + \sum_{i=1}^{m} (4 + v_2(i))\right)
\ll K m,
$$

because $\sum_{i=1}^{m} v_2(i) = \sum_{r \ge 1} \lfloor m / 2^r \rfloor \le m$.
On the event $\{\tau > t,\; |d_\xi| < m\}$ we have $\xi = t$, so Markov's
inequality gives
$\Pr_s(\tau > t) \le \Pr_s(|d_\xi| \ge m) + \mathbb{E}_s \xi / t \ll K / m + K m / t \ll (1 + |d_0| + G(s)) / \sqrt{1 + t}$
(and $t = 0$ is trivial).

**Step 3 (Spatial shift $h$, complete period, and block resampling).** Start at
$s_0 = (0, -h)$ ($h \ge 1$), so $G(s_0) = \sqrt{h / 2}$. Choose an absolute
constant $C_1 > 0$ so that $b_0 := \lceil C_1 \ln(2 + h) \rceil$ obeys
$\kappa^{b_0} \sqrt{h} \le 1$. Iterating $P G \le \kappa G + 1/\sqrt{2}$ gives
$\mathbb{E} G(s_{b_0}) \le \kappa^{b_0}\sqrt{h/2} + 1/(\sqrt{2}(1 - \kappa)) = O(1)$,
while $(d_u)$ is a martingale with conditional increment variance $\le 1$, so
$\mathbb{E}|d_{b_0}| \le \sqrt{b_0}$. If $b_0 \le k/2$, applying the Markov
property at time $b_0$ and Step 2 for the remaining $k - b_0 \ge k/2$ steps
gives

$$
\Pr_{(0, -h)}(\tau > k)
\ll \frac{1 + \sqrt{b_0} + O(1)}{\sqrt{1 + k/2}}
\ll \sqrt{\frac{1 + \ln(1 + h)}{k}};
$$

if $b_0 > k/2$, the right-hand side is bounded below by an absolute positive
constant, so the bound $\le C \min\{1, \sqrt{(1 + \ln(1 + h))/k}\}$ holds for
all $h, k \ge 1$.

For every $j \ge 0$, replacing $n$ by $n + 2^j$ preserves the first $j$
shortcut parities and adds the odd integer $3^{A_j}$ to $T_c^j(n)$, toggling
the $j$-th parity bit. Thus as $n$ ranges over any complete period of $2^k$
consecutive integers, its first $k$ left parities biject onto $\{0, 1\}^k$.
Since the initial state $(0, -h)$ and left parities determine all right
parities and pair states uniquely, the complete-period balanced non-fusion
probability equals $\Pr_{(0, -h)}(\tau > k)$ identically. Restricting to
$1 \le n < n + h < R = 2^k$ removes the $h + 1$ invalid starts
$0, R - h, \dots, R - 1$ and can only decrease the failure count.

Finally, for aligned blocks of width $L = 2^s$ in $[0, R)$ and independent
uniform redraws $(X, X')$ within the same block, each unordered distinct pair
$\{n, n + h\}$ ($1 \le h < L$) carries weight $2 / (R L)$. Dropping the block
restriction bounds the number of failed pairs at gap $h$ by
$R \Pr_{(0, -h)}(\tau > k)$, the diagonal $X = X'$ always succeeds, and the
padded start $0$ occurs with probability $\le 2/R$. Summing over $1 \le h < L$
gives

$$
\varepsilon_{k, s}
\le \frac{2}{R} + \frac{2}{R L} \sum_{h=1}^{L-1} R \cdot C \sqrt{\frac{1 + \ln(1 + h)}{k}}
= O\!\left(\sqrt{\frac{1 + s}{k}} + \frac{1}{R}\right).
\tag{1}
$$

### 2. Proof of (b2): Full-family equivalence and conditional implication

Fix $c = 1$, $s = \lfloor \sqrt{k} \rfloor$, $L = 2^s$, $\eta = k^{-1/8}$, and
$H = R^3 = 8^k$. First check that the box $H = R^3$ is automatic for positive
starts $n < R$ reaching $1$ by step $6 k$: for $0 \le i \le 3 k$,
$T_1^i(n) + 1 \le (3/2)^i (n + 1) \le (27/8)^k R = (27/4)^k < 8^k = H$; for
$3 k < i \le t \le 6 k$ where $T_1^t(n) = 1$, each shortcut step decreases a
positive integer by at most a factor of $2$, so
$T_1^i(n) \le 2^{t - i} < 2^{3 k} = H$.

Let $S_k \subseteq [1, R)$ be the set of positive starts reaching $1$ by step
$6 k$ (with $0 \notin S_k$), $b_I := |S_k \cap I| / L$ on each width-$L$ block
$I$, $p_k := \mathbb{E}[b_I] = |S_k| / R$, and $d_k := \Pr_I(b_I < \eta)$.
If two positive starts $(X, X')$ in a block balanced-fuse at time
$t_0 \le k$, then either neither reached $1$ before $t_0$ (so they share the
exact remaining deadline $6 k - t_0$), or one reached $1$ before $t_0$ (so the
common vertex at $t_0$ lies on the cycle $\{1, 2\}$ and both hit $1$ by
$t_0 + 1 \le k + 1 \le 6 k$). Hence $S_k$ agrees on every fused positive pair,
giving $2 \mathbb{E}[b_I(1 - b_I)] \le \varepsilon_{k, s} = O(k^{-1/4})$ by
(1). Decomposing

$$
(1 - p_k) - d_k
= \mathbb{E}\bigl[(1 - b_I)\mathbf{1}_{\{b_I \ge \eta\}}\bigr] - \mathbb{E}\bigl[b_I\mathbf{1}_{\{b_I < \eta\}}\bigr]
$$

and bounding the two nonnegative expectations by
$\varepsilon_{k, s}/(2\eta) = O(k^{-1/8})$ and
$\varepsilon_{k, s}/(2(1 - \eta)) = O(k^{-1/4})$ respectively yields
$d_k = 1 - p_k + O(k^{-1/8})$, establishing $d_k \to 0 \iff p_k \to 1$.

Now fix $C_0 > 0$ and sufficiently large $D = D(C_0)$ from Step 1 of the proof
of
[[theory/models_computation/tao_power_rate/L13734_linear_lag_pair_cancellation_and_postcritical_survival/_proof|L13734(c1)]],
which proves that on each dyadic shell $[2^j, 2^{j+1})$, the fraction of starts
missing $[1, j^D]$ within $\lfloor K_* j + C_0 \sqrt{j \ln j} \rfloor$ shortcut
steps tends to $0$ as $j \to \infty$, where
$K_* = (1 - \frac{1}{2}\log_2 3)^{-1} = 4.818841679306... < 5$ (since
$3^5 = 243 < 256 = 2^8$). Put $M := \lfloor k^D \rfloor$. For all sufficiently
large $j < k$ we have $j^D \le M$ and
$\lfloor K_* j + C_0 \sqrt{j \ln j} \rfloor \le 5 k$. Summing the shell
failure fractions with geometric weights $2^j / R$ (discarding finitely many
small shells at cost $o(1)$) proves that the fraction of positive starts $< R$
not entering $[1, M]$ by step $5 k$ is $o(1)$. Since $1 \in [1, M]$, a start
whose first entry into $[1, M]$ occurs at $(z, t)$ with $0 \le t \le 5 k$ fails
to reach $1$ by step $6 k$ if and only if $\tau_1(z) > 6 k - t$ (including
$t = 0$). Setting
$E_k := R^{-1}\sum_{t=0}^{5 k}\sum_{z \le M} J_k(z, t)\mathbf{1}_{\{\tau_1(z) > 6 k - t\}}$,
every start counted in $E_k$ lies in $[1, R) \setminus S_k$, while every start
in $[1, R) \setminus S_k$ not counted in $E_k$ must fail to enter $[1, M]$ by
step $5 k$. Hence
$0 \le (1 - p_k) - E_k \le 1/R + \Pr(\text{miss } [1, M] \text{ by } 5 k) = o(1)$,
proving $p_k \to 1 \iff E_k \to 0$ along any sequence $k \to \infty$.

Finally, if any positive integer fails to reach $1$, its orbit contains a fixed
fertile odd integer $w$ that never reaches $1$. Every predecessor of $w$ also
never reaches $1$, so by
[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]]
(or Lau Theorem 1.3), $1 - p_k \ge c_w > 0$ for all sufficiently large $k$.
Thus $p_k \to 1$ (equivalently $d_k \to 0$ or $E_k \to 0$) along any cofinal
sequence forces every positive integer to reach $1$.

### 3. Proof of (b3): Omitted-branch obstruction and failure of `s14` at $v = 13$

Fix any fertile odd vertex $v$ on $T_1$, and let
$A(v) := \{n \ge 1 : T_1^j(n) = v \text{ for some } j \ge 0\}$. Every positive
vertex $y$ has one even $T_1$-predecessor $2 y$ and at most one odd
$T_1$-predecessor $(2 y - 1)/3$ (occurring only if $2 y \equiv 1 \pmod 3$). If
$y$ has an odd predecessor, then $2 y \equiv 1 \pmod 3 \implies 4 y \equiv 2 \not\equiv 1 \pmod 3$,
so $2 y$ has no odd predecessor; hence every vertex has at most $3$ two-step
predecessors. By induction, at most $3^m$ starts reach $v$ in $2 m$ steps and
at most $2 \cdot 3^m$ in $2 m + 1$ steps; summing over $0 \le j \le k$ shows
that at most $O((\sqrt{3})^k)$ starts in $[1, R)$ visit $v$ within $k$ steps.

For a same-block pair $(X, X')$, both marginals are uniform on $[0, R)$, so if
$(X, X')$ balanced-fuses by step $k$ and neither hits $v$ before step $k$, then
$X \in A(v) \iff X' \in A(v)$. Writing $q_I := |A(v) \cap I| / L$, we obtain

$$
2 \mathbb{E}[q_I(1 - q_I)] \le \delta_k := \varepsilon_{k, s} + O\bigl((\sqrt{3}/2)^k\bigr) = O(k^{-1/4}).
$$

Let $W_k \subseteq [1, R)$ be any witness catalogue with overlap
$|A(v) \cap W_k| = o(\eta R)$ (in particular, disjoint from $A(v)$), and set
$m_I := |W_k \cap I| / L$ and $r_I := |A(v) \cap W_k \cap I| / L$. Because
$1 - q_I \ge m_I - r_I$, on blocks with $m_I \ge \eta$ we have
$q_I(1 - q_I) \ge \eta q_I - r_I$. Taking expectations gives

$$
\frac{\delta_k}{2}
\ge \mathbb{E}\bigl[q_I(1 - q_I)\mathbf{1}_{\{m_I \ge \eta\}}\bigr]
\ge \eta\,\mathbb{E}\bigl[q_I\mathbf{1}_{\{m_I \ge \eta\}}\bigr] - \mathbb{E}[r_I].
$$

Using $q_I \le 1$ on $\{m_I < \eta\}$ yields

$$
\Pr_I(m_I < \eta)
\ge \mathbb{E}\bigl[q_I\mathbf{1}_{\{m_I < \eta\}}\bigr]
= \frac{|A(v) \cap [1, R)|}{R} - \mathbb{E}\bigl[q_I\mathbf{1}_{\{m_I \ge \eta\}}\bigr]
\ge \frac{|A(v) \cap [1, R)|}{R} - \frac{\delta_k}{2\eta} - \frac{|A(v) \cap W_k|}{\eta R}.
$$

Since $\delta_k / (2\eta) = O(k^{-1/8}) \to 0$ and
[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]]
gives $|A(v) \cap [1, R)| / R \ge c_{\mathrm{ann}}(R - 1)/(v R)$ for all large
$R$, the deficient-block fraction has $\liminf \ge c_{\mathrm{ann}}/v > 0$.

Specialize to $v = 13$ (odd and coprime to $3$). Its forward shortcut path to
$1$ is $13 \to 20 \to 10 \to 5 \to 8 \to 4 \to 2 \to 1$: the last two odd
vertices before $1$ are $13$ (gap $v_2(3 \cdot 13 + 1) = v_2(40) = 3$) and $5$
(gap $v_2(3 \cdot 5 + 1) = v_2(16) = 4$), so the reverse first-hit odd-gap
prefix from $1$ is $(e_1, e_2) = (4, 3)$ with exact sum $e_1 + e_2 = 7$. Every
positive integer in $A(13)$ (including every even dyadic dilation $2^m x$) has
this unique first-hit suffix upon entering $1$. By contrast, in
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
(85)–(91), every selected inverse word starts with a common-total two-gap
routing block from
[[research/g2_divergence/positive_density_constant/entropy_route/s09_common_total_routing|s09]]
§9.1 whose first two reverse gaps satisfy
$e_1 + e_2 = 1 + 2 \cdot 3^{327501}$ (odd). As noted in `s14` §14.5, $e_1$ must
be even for $(2^{e_1} - 1)/3 \in \mathbb{Z}$, and $e_1 = 2$ would return to $1$
and force $e_2$ even as well, contradicting the odd total; hence $e_1 \ge 4$
and every selected word (and every initial dyadic dilation thereof) is a
first-hit word at $1$ whose first two reverse odd gaps sum to
$1 + 2 \cdot 3^{327501} \ne 7$. Thus the entire selected `s14` family is
disjoint from $A(13)$, and its deficient-block fraction stays bounded away from
$0$ on every cofinal sequence (even with the $6 k$ deadline removed).
$\blacksquare$
