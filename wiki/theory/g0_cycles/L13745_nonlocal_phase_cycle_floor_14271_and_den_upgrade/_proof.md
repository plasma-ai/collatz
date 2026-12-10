---
name: theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_proof
desc: |
  Complete proof of L13745: exhaustive C11 descent through 23*2^20, blockwise
  logarithmic-phase circle coupling and two-arc superlevel bound on
  [17/16, 23/16], unimodular basis cell reduction excluding (19457, 12276),
  (20511, 12941), and (21565, 13606), and unconditional DEN spine upgrade to
  109.00 and 535.20.
tags: []
sources: []
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_proof

[[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|..]]

***

Clauses `(a)` and `(b)` are self-contained given the finite C11 shortcut
descent verification in `evidence/assets/band_verify.c` (with base descent on
$1 \le x < 2^{24}$ also established independently by
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]]).
Clause `(c)` consumes
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]],
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], and
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]],
together with the self-contained certified 4,748-term CF-$8228$ expansion of
$\theta = \log_2 3$.

## Proof of Clause (a): Exhaustive finite descent and state floor

Set $Z := 2^{24} = 16{,}777{,}216$, $17 Z / 16 = 17 \cdot 2^{20} = 17{,}825{,}792$,
and $23 Z / 16 = 23 \cdot 2^{20} = 24{,}117{,}248$.

1. **Base descent on $[1, Z]$.** Every even integer $2 m > 1$ satisfies
   $T(2 m) = m < 2 m$. The C11 program `evidence/assets/band_verify.c` checks
   all $8{,}388{,}607$ odd integers $3 \le x < Z$, verifying at every odd step
   the strict pre-tripling guard $x \le (2^{64} - 2)/3$ (so $3 x + 1$ fits
   without overflow in `uint64_t`) and confirming that each odd seed reaches a
   state strictly below itself. By strong induction, every integer $1 \le x < Z$
   reaches $1$ under $T$, and $T^{24}(Z) = 1$, so every $1 \le x \le Z$ reaches
   $1$.
2. **Missing-band descent on $[17 Z / 16, 23 Z / 16]$.** Both endpoints are
   even. The C11 verifier iterates over all $(23 - 17) \cdot 2^{19} = 3{,}145{,}728$
   odd integers $17{,}825{,}793 \le x \le 24{,}117{,}247$ under the same strict
   overflow guard and confirms that each reaches a shortcut state strictly
   below $Z$. The longest first descent below $Z$ is $292$ steps (at seed
   $20{,}638{,}335$) and the largest visited shortcut state before crossing
   below $Z$ is $153{,}148{,}462{,}601{,}876$ (at seed $19{,}638{,}399$).
   Continuing to the first multiple of $12$ shortcut steps with state below $Z$
   gives at most $26$ length-$12$ blocks. Crossing strictly below $Z$ once
   suffices (even if a trajectory were to re-enter the band, it already
   entered $[1, Z - 1]$, every point of which reaches $1$).
3. **Lower-gap descent on $(Z, 17 Z / 16)$.** The same C11 verifier checks all
   $2^{19} = 524{,}288$ odd integers $16{,}777{,}217 \le x \le 17{,}825{,}791$
   and confirms that every seed descends strictly below $Z$ within at most
   $216$ steps (at seed $17{,}392{,}879$, peak $30{,}171{,}305{,}459{,}816$ at
   seed $16{,}786{,}431$). Every even integer $x \in (Z, 23 Z / 16]$ satisfies
   $T(x) = x/2 \le 23 \cdot 2^{19} < Z$, hence also reaches $1$.

Therefore every positive integer $1 \le x \le 24{,}117{,}248$ reaches $1$ under
$T$. Since a nontrivial positive integer $T$-cycle $C$ is disjoint from the
basin of $\{1, 2\}$, every state (and in particular every odd state) of $C$
satisfies $x > 24{,}117{,}248$.

## Proof of Clause (b): Non-local logarithmic-phase coupling and reduced-cell floor

Let $C$ be a nontrivial positive integer $T$-cycle with least shortcut period
$N$, odd count $K$, $g := \gcd(N, K)$, and reduced coprime cell
$(p, k) := (N/g, K/g)$. In this clause we consume only $x_i > Z = 2^{24}$ and
$x_i \notin [17 Z / 16, 23 Z / 16]$ for every odd state $x_i$ of $C$
($0 \le i < K$, indices modulo $K$).

### Step 1. Logarithmic transport and mean inequality

Let $e_i \ge 1$ be the halving exponent from odd state $x_i$ to the next odd
state $x_{i + 1}$, so $2^{e_i} x_{i + 1} = 3 x_i + 1$ and
$\sum_{i = 0}^{K - 1} e_i = N$. Put $\theta := \log_2 3$,
$c_i := \log_2(1 + 1 / (3 x_i))$, and $C_Z := (3 Z \ln 2)^{-1}$. Taking
base-$2$ logarithms gives

$$
\log_2\!\left(\frac{x_{i + 1}}{Z}\right) = \log_2\!\left(\frac{x_i}{Z}\right) + \theta - e_i + c_i.
$$

Summing over $0 \le i < K$ cancels the telescoped $\log_2(x_i / Z)$ terms and
gives the global mean identity

$$
\mu := \frac{p}{k} - \theta = \frac{N}{K} - \theta = \frac{1}{K} \sum_{i = 0}^{K - 1} c_i.
$$

Because $x_i > Z$ and $\ln(1 + u) < u$ for all $u > 0$, we have
$0 < c_i < (3 x_i \ln 2)^{-1} < C_Z$, hence $0 < \mu < C_Z$. Multiplying by
$3 Z \ln 2$ yields the strict mean lower bound

$$
0 < R(p, k) := \frac{3 Z (p \ln 2 - k \ln 3)}{k} = 3 Z (\ln 2) \mu < \frac{1}{K} \sum_{i = 0}^{K - 1} \frac{Z}{x_i}.
$$

### Step 2. Blockwise drift against a rotated regular $k$-grid

Partition $\{0, 1, \dots, K - 1\}$ into $g$ consecutive blocks
$\{s, s + 1, \dots, s + k - 1\}$ of length $k$ ($s = r k$, $0 \le r < g$).
For any $0 \le j < k$, summing the logarithmic transport identity from $s$ to
$s + j - 1$ and reducing modulo $1$ removes every integer halving exponent
$e_i$ and yields, in $\mathbb{R}/\mathbb{Z}$,

$$
\log_2\!\left(\frac{x_{s + j}}{Z}\right) \equiv \log_2\!\left(\frac{x_s}{Z}\right) + \frac{j p}{k} + \Delta_{s, j} \pmod 1,
\qquad
\Delta_{s, j} := \sum_{i = s}^{s + j - 1} (c_i - \mu).
$$

Both $\sum_{i = s}^{s + j - 1} c_i$ and $j \mu$ lie in $[0, j C_Z]$, so their
difference satisfies $|\Delta_{s, j}| \le j C_Z \le k C_Z$ (no local block-mean
identity is assumed). Define the actual fractional phase
$t_{s + j} := \{\log_2(x_{s + j}/Z)\} \in [0, 1)$ and the grid point
$u_{s, j} := \{\log_2(x_s/Z) + j p / k\} \in [0, 1)$. Because $\gcd(p, k) = 1$,
as $j$ runs over $0, \dots, k - 1$ the points $u_{s, j}$ visit the $k$
equally spaced points of a translated regular $k$-grid on $\mathbb{R}/\mathbb{Z}$
once each, and the geodesic circle distance obeys
$d_{\mathbb{R}/\mathbb{Z}}(t_{s + j}, u_{s, j}) \le k C_Z$.

### Step 3. Missing-band envelope and two-arc superlevel lemma

Set $A := 17/16$, $B := 23/16$, $a := \log_2 A$, and $b := \log_2 B$
($0 < a < b < 1$). Define $f : [0, 1) \to (0, 1]$ by

$$
f(t) := 2^{-t}\left(1 - \frac{1}{2} \mathbf{1}_{[a, b]}(t)\right).
$$

For any odd state $x_i > Z$, let $m_i := \lfloor \log_2(x_i / Z) \rfloor \ge 0$
and $t_i := \log_2(x_i / Z) - m_i \in [0, 1)$, so $x_i = 2^{m_i} Z 2^{t_i}$.
If $t_i \in [a, b]$, then $m_i = 0$ would place $x_i = Z 2^{t_i}$ inside the
closed forbidden band $[A Z, B Z] = [17 Z / 16, 23 Z / 16]$, impossible by
Clause `(a)`; hence $m_i \ge 1$ and $Z / x_i \le 2^{-t_i} / 2 = f(t_i)$. For
$t_i \notin [a, b]$, $m_i \ge 0$ gives $Z / x_i \le 2^{-t_i} = f(t_i)$. Thus
$Z / x_i \le f(t_i)$ for every $0 \le i < K$. Integrating $f$ over $[0, 1)$
gives

$$
I := \int_0^1 f(t)\,dt = \int_0^1 2^{-t}\,dt - \frac{1}{2}\int_a^b 2^{-t}\,dt
= \frac{1}{2 \ln 2} - \frac{A^{-1} - B^{-1}}{2 \ln 2}
= \frac{1 - A^{-1} + B^{-1}}{2 \ln 2}.
$$

We verify that for EVERY $y \in \mathbb{R}$, each superlevel set
$E_y := \{t \in \mathbb{R}/\mathbb{Z} : f(t) > y\}$ (and similarly $\{f \ge y\}$)
is a union of at most two arcs on $\mathbb{R}/\mathbb{Z}$:

- Partition $[0, 1)$ into the three intervals $[0, a)$, $[a, b]$, and $(b, 1)$.
  On $[0, b]$, $f$ is strictly decreasing with a downward jump at $a$; on
  $(b, 1)$, $f$ is strictly decreasing. Their images are
  $(1/A, 1] = (16/17, 1]$, $[1/(2 B), 1/(2 A)] = [8/23, 8/17]$, and
  $(1/2, 1/B) = (1/2, 16/23)$, respectively.
- Because $8/17 < 1/2 < 16/23 < 16/17$, the three images are pairwise disjoint
  and ordered $[8/23, 8/17] < (1/2, 16/23) < (16/17, 1]$.
- For any $y \in \mathbb{R}$, $E_y \cap [0, b]$ is an initial interval of
  $[0, b]$ (empty, a subinterval of $[0, a)$, $[0, a)$, or $[0, c)$ / $[0, b]$
  with $c \in [a, b]$), and $E_y \cap (b, 1)$ is an initial interval of $(b, 1)$
  (empty, $(b, c')$, or $(b, 1)$). Whenever the middle piece $[a, b]$
  contributes ($y < 8/17$), the entire first piece $[0, a)$ also contributes
  and the entire third piece $(b, 1)$ also contributes. Specifically:
  - for $y \ge 1$: $E_y = \emptyset$ (at $y = 1$, $\{f \ge 1\} = \{0\}$, one singleton arc);
  - for $16/17 \le y < 1$: $E_y$ is a single interval $[0, -\log_2 y) \subset [0, a)$;
  - for $16/23 \le y < 16/17$: $E_y = [0, a)$, one arc;
  - for $1/2 \le y < 16/23$: $E_y = [0, a) \cup (b, -\log_2 y)$, two arcs;
  - for $8/17 \le y < 1/2$: $E_y = [0, a) \cup (b, 1)$, which under $0 \equiv 1$
    merges into the single circle arc $(b, 1 + a)$;
  - for $8/23 \le y < 8/17$: $E_y = [0, -\log_2(2 y)) \cup (b, 1)$ (or
    $[0, b) \cup (b, 1)$ at $y = 8/23$, omitting the single point $b$), which
    under $0 \equiv 1$ is a single circle arc;
  - for $y < 8/23$: $E_y = \mathbb{R}/\mathbb{Z}$, the full circle.

In every case $E_y$ is a union of at most two arcs (possibly open, half-open,
closed, or a singleton). Enlarging a single arc on $\mathbb{R}/\mathbb{Z}$ by
geodesic radius $\delta \ge 0$ adds at most $2 \delta$ to its Lebesgue measure
$\lambda$, so the $\delta$-neighborhood $E_y^{(\delta)}$ satisfies
$\lambda(E_y^{(\delta)}) \le \min\{1, \lambda(E_y) + 4 \delta\}$.

### Step 4. Voronoi coupling and deterministic average ceiling

Fix a block starting at $s$ and let $U$ be uniform on $\mathbb{R}/\mathbb{Z}$.
Assign $U$ to the unique grid point $u_{s, j}$ whose length-$1/k$ Voronoi cell
contains $U$ (resolving ties arbitrarily, a set of measure zero), and then map
$u_{s, j}$ to the actual phase $t_{s + j}$. Because each Voronoi cell has
measure $1/k$, the induced random phase $T_s$ puts mass $1/k$ on each index
$j \in \{0, \dots, k - 1\}$ (counting multiplicities if phases coincide), and
its geodesic distance from $U$ satisfies

$$
d_{\mathbb{R}/\mathbb{Z}}(T_s, U) \le d_{\mathbb{R}/\mathbb{Z}}(T_s, u_{s, j}) + d_{\mathbb{R}/\mathbb{Z}}(u_{s, j}, U)
\le k C_Z + \frac{1}{2 k} =: \delta.
$$

Consequently, whenever $T_s \in E_y$, we have $U \in E_y^{(\delta)}$, so

$$
\frac{1}{k} \#\{0 \le j < k : f(t_{s + j}) > y\} = \mathbb{P}(T_s \in E_y)
\le \mathbb{P}(U \in E_y^{(\delta)}) = \lambda(E_y^{(\delta)})
\le \lambda(E_y) + 4 \delta.
$$

Integrating over $y \in [0, 1]$ (since $0 < f \le 1$) gives

$$
\frac{1}{k} \sum_{j = 0}^{k - 1} f(t_{s + j}) = \int_0^1 \mathbb{P}(T_s \in E_y)\,dy
\le \int_0^1 \lambda(E_y)\,dy + 4 \delta = I + \frac{2}{k} + 4 k C_Z.
$$

Averaging over all $g$ blocks and combining with $Z / x_i \le \min(1, f(t_i))$
and Step 1 establishes the deterministic necessary inequality

$$
0 < R(p, k) < \frac{1}{K} \sum_{i = 0}^{K - 1} \frac{Z}{x_i}
\le \min\left\{1,\; I + \frac{2}{k} + \frac{4 k}{3 Z \ln 2}\right\}.
$$

### Step 5. Exact reduced-cell exclusion via unimodular basis

We show that no coprime pair $(p, k)$ with $1 \le k \le 14{,}270$ satisfies
$0 < R(p, k) \le \min(1, I + 2/k + 4 k C_Z)$.

First, $3 Z \ln 2 > 34{,}000{,}000 > 14{,}271$, so $1/k > C_Z$ for all
$1 \le k \le 14{,}271$. Since $0 < p/k - \theta < C_Z < 1/k$, we must have
$p = \lceil k \theta \rceil$.

Second, consider the two integer vectors $(485, 306)$ and $(1054, 665)$.
Their determinant is $485 \cdot 665 - 1054 \cdot 306 = 322{,}525 - 322{,}524 = 1$,
so they form a unimodular $\mathbb{Z}$-basis of $\mathbb{Z}^2$. Write any
admissible $(p, k)$ with $1 \le k \le 14{,}271$ and $0 < R(p, k) < 1$ as
$(p, k) = u(485, 306) + v(1054, 665)$ ($u, v \in \mathbb{Z}$). Eliminating $v$
gives

$$
u = 665 p - 1054 k = 665(p - k \theta) + k(665 \theta - 1054).
$$

Using the certified rational enclosures
$1584962500721156 / 10^{15} < \theta < 1584962500721157 / 10^{15}$ and
$693/1000 < \ln 2 < 694/1000$ (derived via $32$ terms of $2\operatorname{atanh}(t)$
at $t = 1/3, 1/5$ with geometric tail bound, and verified independently to $256$
bits in `evidence/main.py`), we have $0 < 665 \theta - 1054 < 1/15000$ and
$0 < p - k \theta < k C_Z < k / 34{,}000{,}000$. Thus

$$
0 < u < 14271\left(\frac{665}{34000000} + \frac{1}{15000}\right) < 1.24 < 2.
$$

Hence $u = 1$. Since $k = 306 + 665 v \in [1, 14271]$, we have $0 \le v \le 21$.
For $(p_v, k_v) = (485 + 1054 v, 306 + 665 v)$, the slope $p_v / k_v$ decreases
strictly with $v$ (because $(485 + 1054(v+1))(306 + 665 v) - (485 + 1054 v)(306 + 665(v+1)) = -1 < 0$),
so $R(p_v, k_v)$ decreases strictly with $v$.

At $v = 17$ ($(18403, 11611)$), $p_{17} - k_{17} \theta > 0.000403$, giving
$R(p_{17}, k_{17}) > 1$, so all $0 \le v \le 17$ fail $R < 1$. The remaining
four cells $18 \le v \le 21$ have certified outward millionth enclosures (each
displayed integer $M$ denotes $(M, M + 1) \times 10^{-6}$):

| $v$ | $p$ | $k$ | $10^6 R(p, k)$ | $10^6(I + 2/k + 4 k C_Z)$ | Status |
|---:|---:|---:|---:|---:|---|
| 18 | 19457 | 12276 | $(969508, 969509)$ | $(545809, 545810)$ | excluded |
| 19 | 20511 | 12941 | $(749903, 749904)$ | $(545877, 545878)$ | excluded |
| 20 | 21565 | 13606 | $(551764, 551765)$ | $(545946, 545947)$ | excluded (gap $> 0.005817$) |
| 21 | 22619 | 14271 | $(372092, 372093)$ | $(546015, 546016)$ | first admissible cell |

An independent all-denominator scan across every $1 \le k \le 14{,}271$ in
`evidence/main.py` confirms the exact same four cells with $0 < R < 1$ and the
exclusion of the first three. Therefore every nontrivial positive integer
$T$-cycle satisfies $k \ge 14{,}271$, and hence $p \ge \lceil 14271 \theta \rceil = 22{,}619$,
$K = g k \ge 14{,}271$, and $N = g p \ge 22{,}619$.

## Proof of Clause (c): Unconditional `DEN` acceptance spine upgrade

Let $C$ be a nontrivial positive integer $T$-cycle with least period $N = g p$,
odd count $K = g k$, reduced margin $\eta' := p - k \theta > 0$, and full
margin $\eta = g \eta'$. By
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]],
$\eta < \eta_{\max} := 0.99254$ unconditionally; by Clause `(b)`,
$p \ge p_0 := 22{,}619$ and $k < p / \theta$.

1. **Branch 1 (`L328`).** By
   [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
   $\eta' = k(p/k - \theta) > (360 k^{133/10})^{-1} > (360 (p/\theta)^{133/10})^{-1}$,
   whence $g = \eta / \eta' < 360 \eta_{\max} (p/\theta)^{133/10}$ and

   $$
   \log_2(2 N) = \log_2(2 g p) < B_1(p) := \log_2(720 \eta_{\max}) + \log_2 p + \frac{133}{10} \log_2\!\left(\frac{p}{\theta}\right).
   $$

   Writing $B_1(p) = a_1 + b_1 \log_2 p$ with $b_1 = 143/10$, the derivative of
   $\ln(p / B_1(p)^d)$ has the sign of $B_1(p) - b_1 d / \ln 2$. For
   $d \in \{1, 2, 4\}$, $b_1 d / \ln 2 \le 572 / (10 \ln 2) < 82.6$, whereas
   certified evaluation gives $207.496922 < B_1(p_0) < 207.496923$. Hence
   $p / B_1(p)^d$ is strictly increasing on $[p_0, \infty)$, and substituting
   $p_0 = 22{,}619$ yields

   $$
   \frac{p}{\log_2(2 N)} > \frac{p_0}{B_1(p_0)} > 109.00,
   \qquad
   \frac{p}{(\log_2(2 N))^2} > \frac{p_0}{B_1(p_0)^2} > 0.52535,
   \qquad
   \frac{p}{(\log_2(2 N))^4} > \frac{p_0}{B_1(p_0)^4} > 0.000012201.
   $$

2. **Branch 2 (certified CF-$8228$ + `L13505(b)`).** Certified $18{,}000$-bit
   `flint.arb` continued-fraction expansion of $\theta = \log_2 3$ (verified in
   `evidence/main.py`) computes the first $4{,}748$ partial quotients
   $a_0, \dots, a_{4747}$ and certifies $q_{4746} \le 2^{8192} < q_{4747}$ with
   $\max_{1 \le r \le 4747} a_r = 8228$.
   - For $k \le 2^{8192}$, choose $r \le 4746$ with $q_r \le k < q_{r + 1}$.
     The standard convergent error lower bound gives
     $\eta' = |p - k \theta| \ge |p_r - q_r \theta| > (q_{r + 1} + q_r)^{-1} > ((a_{r + 1} + 2) q_r)^{-1} \ge (8230 k)^{-1}$.
     Hence $g < 8230 \eta_{\max} k < 8230 \eta_{\max} (p/\theta)$ and

     $$
     \log_2(2 N) < B_2(p) := \log_2\!\left(\frac{16460 \eta_{\max}}{\theta}\right) + 2 \log_2 p.
     $$

     Here $b_2 = 2$, so $b_2 d / \ln 2 \le 8 / \ln 2 < 11.6$, while
     $42.261920 < B_2(p_0) < 42.261921$. Thus $p / B_2(p)^d$ is strictly
     increasing on $[p_0, \infty)$, and evaluating at $p_0 = 22{,}619$ gives

     $$
     \frac{p}{\log_2(2 N)} > 535.20,
     \qquad
     \frac{p}{(\log_2(2 N))^2} > 12.6641,
     \qquad
     \frac{p}{(\log_2(2 N))^4} > 0.0070904.
     $$

   - For $k > 2^{8192}$ (so $p > 2^{8192} \theta$),
     [[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505 (b)]]
     gives $p \ln 2 - k \ln 3 > 2^{-53} k^{-25/6}$, hence
     $\eta' > 2^{-53} (p/\theta)^{-25/6} / \ln 2$ and
     $\log_2(2 N) < B_3(p) := \log_2(2^{54} (\ln 2) \eta_{\max}) + \log_2 p + \frac{25}{6} \log_2(p/\theta)$
     with log-slope $b_3 = 31/6$. At $p = 2^{8192} \theta$, $42000 < B_3(p) < 2^{16}$,
     so $B_3(p) > 31 d / (6 \ln 2)$ and $p / B_3(p)^d > 2^{8192 - 64} > 2^{8100}$
     for all $d \in \{1, 2, 4\}$, far exceeding the $p = p_0$ thresholds.

3. **`DEN` exclusion consequence.** Any nontrivial positive integer $T$-cycle
   read over its least period $N$ produces a primitive positive-window parity
   word $w$ with denominator $q(w) = 1$. If a proved bound
   $\log_2 q(w) \ge c(N/g) - C \log_2(2 N)$ ($c > 0$) holds on every primitive
   positive-window word, then $q(w) = 1$ forces $p / \log_2(2 N) \le C/c$,
   contradicting Branch 1 whenever $C/c \le 109.00$ and contradicting Branch 2
   whenever $C/c \le 535.20$.
