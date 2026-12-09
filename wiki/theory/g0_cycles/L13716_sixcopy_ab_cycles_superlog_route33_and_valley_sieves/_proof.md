---
name: theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_proof
desc: |
  Proof of L13716: single-congruence Holder obstruction and Sturmian-strip
  spread <= 4 valuation bound, six-copy {110, 10} transfer certificate via
  Schlickewei (1977) + Wu-Wang (2014) / L13505(b), superlogarithmic Route 33
  simplex covering via Evertse-Ferretti (2013) Thm 3.1, balanced two-orientation
  climbs, exact 332/347-bit valley CRT, and 138-bit {110, 10} minimum/swap/Hamming
  exclusions.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T22:53:40Z
---

# theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_proof

[[theory/g0_cycles/L13716_sixcopy_ab_cycles_superlog_route33_and_valley_sieves/_index|..]]

***

## Proof of Clause (a): Single-congruence Hölder floor and spread-$\le 4$ valuation bound

### Part (a1): Single-congruence Hölder obstruction and six-piece floor

For every $p_i \ge 2$, monotonicity of $L^p$ norms on the normalized counting
space $\mathbb{Z}/M\mathbb{Z}$, Parseval's identity, and integrality
$f_i(x) \in \mathbb{Z}_{\ge 0}$ give
$\|\widehat{f}_i\|_{p_i} \ge \|\widehat{f}_i\|_2 = (\sum_x f_i(x)^2)^{1/2} \ge \sqrt{N_i}$,
while retaining $\xi = 0$ gives $\|\widehat{f}_i\|_{p_i} \ge N_i M^{-1/p_i}$.
Multiplying over $i = 1, \dots, r$ with $\sum_i 1/p_i = 1$ yields
$\prod_i \|\widehat{f}_i\|_{p_i} \ge \max(\sqrt{N}, N/M)$. For
$N = V^{d R - o(1)}$ and $M = V^{R - 1}$, minimizing
$\max(d R / 2, d R - R + 1)$ over $R > 1$ equates the two arguments at
$R = 2/(2 - d)$, giving $d/(2 - d) = 0.446889479201...$.

For sharpness at $N_i \asymp M^{2/p_i}$, draw $N_i$ independent uniform atoms
in $\mathbb{Z}/M\mathbb{Z}$. At any $\xi \ne 0$ and integer $j \ge 1$ with
$2 j \ge p_i$, expanding $\mathbb{E}|\widehat{f}_i(\xi)|^{2 j}$ kills every
tuple with a singleton index, giving $\mathbb{E}|\widehat{f}_i(\xi)|^{2 j} \ll_j N_i^j$.
Separating $\xi = 0$ (where $N_i^{p_i}/M \asymp N_i^{p_i/2}$) before applying
Jensen's inequality to $t \mapsto t^{p_i/(2 j)}$ on the nonzero frequencies
yields

$$
\mathbb{E}\|\widehat{f}_i\|_{p_i}^{p_i}
= \frac{N_i^{p_i}}{M} + \frac{1}{M}\sum_{\xi \ne 0} \mathbb{E}|\widehat{f}_i(\xi)|^{p_i}
\le \frac{N_i^{p_i}}{M} + \left(\frac{1}{M}\sum_{\xi \ne 0} \mathbb{E}|\widehat{f}_i(\xi)|^{2 j}\right)^{p_i/(2 j)}
\ll_{p_i} N_i^{p_i/2},
$$

supplying a deterministic realization with $\|\widehat{f}_i\|_{p_i} \ll_{p_i} \sqrt{N_i}$.

For two groups of $k$ equal critical valuation pieces of $\ell$ odd steps
each, interchanging initial valuations $1, 2$ shifts the fixed-composition
intercept by $2 \cdot 3^{\ell - 2}$, so separating $k - 1$ pieces by width
forces $M \ge 3^{(k - 1)\ell - o(\ell)}$ inside total modulus $3^{2 k \ell}$,
giving $R \ge 2 k/(k + 1) - o(1)$ and diagonal exponent
$\ge k d / (k + 1) = 3 d / 4 = 0.463293311920...$ at $k = 3$.

### Part (a2): Spread-$\le 4$ binary-valuation occupation $V^{213/500}$

Fix a dyadic shell $y \in [X, 2 X]$ and take $m = \lceil \log_3(2 X) \rceil + 1$
reverse valuation steps $x' = (2^v x - 1)/3$, which by hypothesis all satisfy
$v \in \{1, 2\}$. Let $J_i$ be the cumulative count of $v = 2$ steps after $i$
steps. Since every phase along the window satisfies $x \ge X/4$, taking base-2
logarithms confines $J_i - t i$ to a strip $[c, c + 2 + O(m/X)]$, leaving two
ordinary integer states $\lceil t i + c \rceil$ and $\lceil t i + c \rceil + 1$
on all but $o(m)$ rows (by irrationality of $t$) and $O(m)$ combinatorial strip
patterns as $c$ varies.

On ordinary rows, the $2 \times 2$ transition matrix is
$\bigl(\begin{smallmatrix} 1 & 1 \\ 0 & 1 \end{smallmatrix}\bigr)$ or
$\bigl(\begin{smallmatrix} 1 & 0 \\ 1 & 1 \end{smallmatrix}\bigr)$ (each of
Euclidean operator norm $\phi = (1 + \sqrt{5})/2$), while two consecutive lower
steps give $\bigl(\begin{smallmatrix} 1 & 0 \\ 2 & 1 \end{smallmatrix}\bigr)$
of operator norm $1 + \sqrt{2}$. Since $3 t < 2$ ($3^3 < 2^5$), the binary
increment sequence of $\lceil t i + c \rceil$ avoids `111` and thus contains
at least $(2 t - 1) m - O(1)$ disjoint adjacent `11` pairs ($2 t > 1$ from
$3^{12} > 2^{19}$). Hence the total number of reverse words is at most
$\exp(o(m))\, \phi^m ((1 + \sqrt{2})/\phi^2)^{(2 t - 1) m}$. Each reverse word
fixes the $3$-adic residue of $y$ modulo $3^m$: writing $y = j + r/q$ with
$0 \le r < q$, for each fixed residue class $r \bmod q$ the integer part $j$ is
uniquely determined modulo $3^m$, leaving at most one phase in $[X, 2 X]$ per
residue $r \bmod q$ (since $X < 3^m$). Using $\phi < 16181/10000$,
$1 + \sqrt{2} < 24143/10000$, $2 t - 1 > 1/6$, and the exact integer inequality
$(16181^4 \cdot 24143)^{250} < 3^{639} \cdot 10000^{1250}$ certifies

$$
\frac{\ln \phi + (2 t - 1)\ln((1 + \sqrt{2})/\phi^2)}{\ln 3}
= 0.425481671552... < \frac{213}{500}.
$$

Summing over dyadic shells $X = 2^j \le V$ proves $F_{q, \mathrm{spread}\le 4}^{\mathrm{val}}(V) \ll q V^{213/500}$.

## Proof of Clause (b): Six-copy `{110, 10}` transfer certificate and cycle counts

### Part (b1): $F_q^{AB}(V) \ll q V^{5461/25000}$

Set $m = 6 \ell$, $X = 2^{5 \ell}$, $M = 2^\ell$, and $\delta = 10^{-6}$, and
bound **all** starts $y \in [1, X]$ simultaneously (rather than a single dyadic
shell). Starts visiting $< X^{1 - \delta}$ in $m$ steps contribute at most
$(m + 1) F_q^{AB}(X^{1 - \delta})$. On remaining starts $y \in [X^{1 - \delta}, X]$,
the integer part still lies in an interval of length $\le X < 2^m$ and every
cumulative prefix $(b, e)$ obeys $3^e \ge 2^b / (2 X^\delta)$ and
$e_{\mathrm{tot}} \ge m(1/\alpha - \delta)$.

Splitting $m$ into six equal pieces of length $\ell$ and fixing each piece's
odd count, initial trailing-ones state in $\{0, 1, 2\}$, and maximal-suffix
parameters $(b', a')$ realizing $S_+ := \max_{\mathrm{suffix}} 3^{a'}/2^{b'}$
(polynomially many profiles), Fourier inversion plus six-fold Hölder bounds
each profile by $O(\prod_{i = 1}^6 E_{3, 3}(i)^{1/6})$ where $E_{3, 3}(i)$ is
the rounded three-against-three additive energy of piece $i$'s circle phases
$-(3^e)^{-1} C(w) / P_s \pmod 1$ ($P_s = 2^{m - s}$, with $e$ the **cumulative**
odd count at the end of piece $i$).

For a single piece with cumulative end odd count $e$, let
$U = \sum_{t = 1}^3 C(w_t) - \sum_{t = 4}^6 C(w_t)$ ($|U| \ll \ell M S_+$). If
two collisions yield $0 < |v| = |U_1 - U_2| < M X^{-2\delta}$, rounding gives
$w \equiv (3^e)^{-1} v \pmod{P_s}$ with $|w| \ll P_s / M$. Applying
Schlickewei (1977, *Arch. Math.* 29, 267–270) to $(z_0, z_1) = (3^e w, v)$ over
$S = \{\infty, 2, 3\}$ with coordinate forms at $\infty, 3$ and
$(z_0 - z_1, z_1)$ at $2$ gives unnormalized product
$\le |w v| / P_s \ll X^{-2\delta}$, confining $(3^e w, v)$ to finitely many
rational lines $\lambda_0 z_0 + \lambda_1 z_1 = 0$, each impossible for large
$X$ (since $v \ne 0$, $P_s \nmid v$, and $3^e \ge M/(2 X^\delta) \gg |\lambda_1 v|$).
Thus there are at most $O(\ell S_+ X^{2\delta})$ feasible values of $U$, and
for each $U$ Cauchy–Schwarz/Parseval bounds the translate multiplicity by the
unshifted local six-copy (`+++---`) energy modulo $2^\ell$.

Normalizing the sixth coefficient to $-1$ and tracking the five remaining
powers of $3$ mod $4$ (sorted within the three positive and two free negative
copies), the carry mod $8$, and six trailing-ones states gives a
$681{,}408$-state binary transfer operator $T_z$. Exact overflow-guarded
`int64` Perron vectors certify $T_{13/2} v \le 2546 v$ and
$T_{78061/10000} v_+ \le 5095 v_+$ (where $(78061/10000)^6 \ge 3(13/2)^6$
absorbs $3^{a'/6}$ on the maximal suffix). Since $2546 < 5095/2$, combining
the six pieces against $X = 2^{5 \ell}$ yields exponent

$$
2\delta + \frac{6}{5}\left(\frac{\log_2(5095/2)}{6} - \left(\frac{1}{\alpha} - \delta\right)\log_2\!\left(\frac{13}{2}\right)\right)
< \frac{5461}{25000},
$$

closing induction over $X = 2^{5 \ell}$ (and monotonicity of $F_q^{AB}(V)$
covers all intermediate cutoffs $V \in [X/32, X]$ up to a constant factor
$32^{5461/25000}$), proving (b1).

### Parts (b2) and (b3): Arbitrary-spread cycle counts

Every primitive integral `{110, 10}` cycle of odd length $K \le H$ satisfies
$n \ln 2 - K \ln 3 = \sum_{x\text{ odd}} \ln(1 + \frac{1}{3 x}) > 0$. By
[[../library/wu_wang_2014_irrationality_measure_log3/_index|Wu–Wang (2014) Theorem 1]],
$n \ln 2 - K \ln 3 \gg_\varepsilon H^{-\omega - \varepsilon}$ with
$\omega = 41163051 / 10^7$. Put $\sigma = 5461/25000$ and
$Y = H^{\omega + \varepsilon}$. Cycles visiting $[1, Y]$ number at most
$F_1^{AB}(Y) \ll Y^\sigma$; cycles staying above $Y$ are disjoint and each
consumes odd reciprocal mass $\gg H^{-\omega - \varepsilon}$ out of total mass
$\ll Y^{\sigma - 1}$ (by dyadic summation of (b1)), giving
$\ll H^{\omega + \varepsilon} Y^{\sigma - 1} = Y^\sigma = H^{\sigma(\omega + \varepsilon)}$
cycles. Exact rational multiplication gives
$\sigma \omega = 224791421511/250000000000 = 0.899165686044 < 9/10$, proving
(b2). Replacing Wu–Wang by
[[theory/g0_cycles/L13505_cycle_spread_five_halves/_index|L13505(b)]]
($n \ln 2 - K \ln 3 > 2^{-53} K^{-25/6}$) with $Y = H^{25/6}$ gives
$N^{AB}(H) \ll H^{\sigma \cdot 25/6} = H^{5461/6000}$, proving (b3).

## Proof of Clause (c): Superlogarithmic and balanced-run Route 33

In $h = (x - 1)/6$, $y = q h$, $P = 3^9 = 19683$, $D = 2^{14} = 16384$,
$u = P/D$, climb steps obey $D y' = P y + q f$
($f \in \mathcal{D} = \{7395, 7907, 8483, 9131, 9860\}$) and descent steps
obey $32 y' = 27 y + q d$ ($d \in \{3, 4\}$), with $y_j + q a < 4 Q_0 u^j$.

### Part (c1): Superlogarithmic comparable-flank Route 33

Partition the $r$ climb runs into $\lceil r/k \rceil$ groups of at most $k$
runs. Telescoping a group of length $B$ starting at slot $j$ with switches
$0 < T_1 < \dots < T_{m - 1} < B$ ($m \le k$) and climb digits
$f_1, \dots, f_m \in \mathcal{D}$, set $Z_0 := P^B((P - D) y_j + q f_1)$ and
$Z_i := q(f_{i + 1} - f_i) P^{B - T_i} D^{T_i}$ ($1 \le i \le m - 1$), giving
$\sum_{i = 0}^{m - 1} Z_i = D^B((P - D) y_{j + B} + q f_m)$, where
$v_3(f_{i + 1} - f_i) \le 6$ forces
$v_3(Z_0) \ge 9 B > 9(B - T_1) + 6 \ge v_3(Z_1) > \dots > v_3(Z_{m - 1})$
strictly decreasing.

Put $K_0 := 10^7 k^4(1 + \log_2 Q_0)$ and $J := j + K_0$. On any large group
($B \ge J$), merge consecutive terms across switch gaps $< L := B/(1000 k^2)$
to form $d$ cluster sums $z_{\mathrm{raw}} = (z_1, \dots, z_d) \in (\mathbb{Z}\setminus\{0\})^d$
of combined internal width $< k L$. The product formula rules out $d = 1$, so
$2 \le d \le k$. Passing to the primitive vector
$z = z_{\mathrm{raw}}/\gcd(z_1, \dots, z_d) \in \mathbb{Z}^d$ with projective
sup height $H(z) = \|z\|_\infty$ and coordinate forms at $\infty, 3$ and
$(\sum x_i, x_2, \dots, x_d)$ at $2$, cluster-by-cluster bounds give raw
product
$\prod_{v \in S} \prod_{i = 1}^d |L_i^{(v)}(z_{\mathrm{raw}})|_v \le (k + 1) 2^{16} Q_0 u^j (k 2^{16} q)^{d - 1} P^{k L} D^{-B} \le 2^{-12 B}$
and height upper bound
$H(z) \le \|z_{\mathrm{raw}}\|_\infty \le (k + 1) 2^{16} Q_0 u^j P^B \le 2^{17 B}$.
Because $\prod_{v \in S} |g|_v \ge 1$ ($g = \gcd(z_1, \dots, z_d)$) and
$\prod_{v \in S} \|z\|_v \ge H(z)$, homogeneity gives
$\prod_{v \in S} \prod_{i = 1}^d r_{i v} \le 2^{-12 B} H(z)^{-d} \le H(z)^{-d - 12/17} < H(z)^{-d - 1/2}$.
Moreover, $3$-adic valuations drop by at least $9 L - 6 \ge L$ between
distinct clusters, so removing $g$ leaves two nonzero integer coordinates whose
$3$-adic valuations differ by at least $L$, forcing
$H(z) \ge 3^L \ge 3^{10^4 k^2} > d^{4 d}$.

Discretizing the $3 d$ local exponents on a mesh $\Delta = 1/(12 d)$ covers
the simplex by at most $\binom{12 d^2 + 6 d - 1}{3 d - 1} \le (20 d)^{3 d} = \exp(O(d \log d))$
tuples with $\sum d_{i v} = -d - 1/4$. Applying
[[../library/evertse_ferretti_2013_quantitative_subspace/theorem_3_1|Evertse–Ferretti (2013) Theorem 3.1]]
($K = \mathbb{Q}, S = \{\infty, 2, 3\}, H^* = 1, \varepsilon = 1/4, C_1 = d^{4 d}$)
to each tuple places all solutions in at most $\exp(O(d \log d))$ proper
$\mathbb{Q}$-hyperplanes $\sum \beta_i z_i = 0$. On each hyperplane, the
minimum $3$-adic valuation is attained at least twice, trapping $B$ inside
$[w/12, 1000 k^2 w]$ ($w = |v_3(\beta_i / \beta_j)|$) and confining the
log-progress of all large groups covered by one pair to an $O(k)$ interval.
Since non-large groups add at most $\log 2$ to $\log J$,

$$
\log\frac{s + K_0}{K_0} \le \lceil r/k \rceil \log 2 + \exp(O(k \log k)).
$$

Setting $k = \lfloor c \log\log n / \log\log\log n \rfloor$ for small $c > 0$
yields $\log_2 Q_0 = n^{1 - o(1)}$, and `L328` ($1 - \lambda \gg n^{-133/10}$)
gives $\log_2 q = n^{1 - o(1)}$.

### Part (c2): Balanced two-orientation climbs

A balanced binary switch word $w \in \{0, 1\}^s$ has factor complexity at most
$m + 1$ at every length $m$, giving at most $2 L$ distinct two-digit climb
factors of length $L = \lfloor s/3 \rfloor$. By pigeonhole, two slots
$0 \le a < b \le 2 L$ share the same length-$L$ climb word; subtracting their
affine maps forces $D^L \mid (y_b - y_a)$ with
$0 < y_b - y_a < y_b < 4 Q_0 u^{2 L}$, proving $D^L < 4 Q_0 u^{2 L}$ and
hence $\log_2 Q_0 \ge (14 - 2\log_2 u) L - 2 = \Omega(s)$. Applying `L328`
gives $\log_2 q = \Omega(s)$.

## Proof of Clauses (d) and (e): Valley CRT sieves and coprimality-free `{110, 10}` bounds

1. **Clause (d1) (332-bit valley, 99-digit $K$, rational windows, run bounds):**
   Short flanks $s < 26$ satisfy $h < 4000$ and are exhausted directly (empty
   at $q = 1$; unique `h = 51/13` for $q \le 2500$). For $s \ge 26$, the
   $m$-step climb congruence is
   $y \equiv -q \sum_{i = 0}^{m - 1} f_i D^i P^{-i - 1} \pmod{D^m}$ and each
   reverse descent tests $32 y \equiv q d \pmod{27}$ ($d \in \{3, 4\}$). At
   $q = 1, m = 26$ ($D^{26} = 2^{364}$), splitting into two 13-row halves
   projected mod $2^{44}$ across $1024$ shards with exact mod-$27^3$
   reverse-descent tagging eliminates all $347{,}218{,}033$ coarse pairs
   (`141,155` exact `< 2^{332}`, `0` surviving 12 reverse descents), proving
   $h \ge 2^{332}$ and $\eta < 6 / 2^{332}$. Applying a determinant-$1$ Farey
   walk **directly on $\alpha = \log_2 3$** with error $6 / 2^{332}$ certifies
   the 99-digit floor on the least odd period $K$ (without assuming $3 \mid K$,
   live-verified in `evidence/main.py`). Exact geometric run-length recurrences
   ($14 B \le A + (9\alpha - 14) j$, $3\alpha B \le A' + (5 - 3\alpha) j$)
   combined with a second Farey guard below $2^{333}$ and `L328` above
   $2^{333}$ certify $r \ge 11{,}650$ climb runs and $r' \ge 4{,}342$ descent
   runs ($\ge 15{,}990$ switches). Analogous 14- and 18-step rational
   meet-in-the-middle sieves (with the factor $q$ included) leave `h = 51/13`
   unique in both stated rational windows.
2. **Clause (d2) (347-bit restricted valley):** Telescoping 28-step climb
   words with $\le 8$ switches around a shared middle digit $f \in \mathcal{D}$
   and sorting coarse gaps modulo $D^{28} = 2^{392}$ in units of $G = 2^{335}$
   certifies minimum forward gap $5367$ and backward gaps $\ge 2111 > 5$,
   forcing $h > (5367 - 4) 2^{335} = 5363 \cdot 2^{335} > 2^{347}$.
3. **Clause (e1) (138-bit `{110, 10}` minimum & 29-digit $K$):** Macro maps
   $B(x) = (3 x + 1)/4$ and $A(x) = (9 x + 5)/8$ have deterministic reverse
   congruences $x \equiv 1 \pmod 9$ ($B$) and $x \equiv 22 \pmod{27}$ ($A$).
   Direct elimination of $x < 65536$ and a 32-left $\times$ 23-right meet-in-the-middle
   join (`521,617,981` coarse hits) filtered mod $3^{12}$ and decoded in reverse
   proves $x_{\min} \ge 2^{138}$. Injective slab charging over
   $[3 \cdot 2^j, 6 \cdot 2^j)$ ($136 \le j \le 199$) plus tail bound gives
   $\eta < 41 / 10^{30}$, and a determinant-$1$ Farey walk on $\alpha$
   certifies $K \ge 11{,}322{,}003{,}431{,}549{,}588{,}082{,}278{,}945{,}047$.
4. **Clause (e2) (Hamming $> 2{,}518$ and $> 247\text{T}$ swaps in `{110, 10}*`):**
   For $r$ disjoint adjacent swaps of a `{110, 10}*` cycle, sign preservation
   across matched bits and swapped tiles maps nonzero difference $\Delta$ to
   $(3\Delta \pm 1)/4$. Labeling the $m = n - K$ cyclic zeros by lifted
   positions $z_i$ (where `00`- and `111`-avoidance give zero gaps $\in \{2, 3\}$,
   $n/m \ge 5/2$, and some zero phase $\le 4 x_{\min}$), corresponding zeros
   obey $z_{i + u} = z_i + k + e_i$ ($e_i \in \{-1, 0, 1\}$, $r$ nonzero).
   Setting $D_i := z_i - i n / m$, choosing consecutive $+u$-orbit
   representatives from a global minimum $D_{\min}$ (using zero gaps $\le 3$
   and $n/m \ge 5/2$) bounds the average of $D_i$ at swap origins by
   $D_{\min} + (r - 1)/2$. Together with
   $|\log_2(x_{z_j}/x_{z_i}) - c(D_j - D_i)| \le \eta$ ($c = \alpha m / n$)
   and $2^\ell \mid \Delta$ on matched gaps, summing the $r$ gaps gives
   $n/r \le 4 + 2\eta + \log_2 x_{\min} + c(r + 1)/2$, which with `L328`
   ($x_{\min} < 360 K^{143/10}$) forces $r > 247 \times 10^{12}$.
   For Hamming distance $H$ in `{110, 10}*` with $J \le H/2$ clusters and
   $d = H/2 - J$, setting $C := \log_2(3(x_{\min} + 9)) + 2(d + 2)$ and
   forward/backward expansion constants $F = 105665/10^5$ and
   $G = 126187/10^5$ gives
   $n \le F^i(18(C + 2) + H - 2 J + 4) + G^{J + 1 - i}(4(\lceil 1.27 C \rceil + 3) + H - 2 J + 4)$
   ($i = \lfloor 81(J + 1)/100 \rfloor$). For $K_{\min} \le K < 2^{96}$, the
   certified rational approximant $p/Q$ ($2^{97} < Q < 2^{98}$,
   $|\alpha - p/Q| < 1/Q^2$) forces $\eta \ge 1/(2 Q)$ and $x_{\min} < 2^{195}$;
   for $K \ge 2^{96}$, `L328` gives $x_{\min} < 360 K^{143/10}$; combining both
   regimes forces $H > 2{,}518$.
