---
name: theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_proof
desc: |
  Proof of L13749: effective circuit-count floor m > (21/10) ln K for m >= 92
  (and conditional full-cycle clause), arbitrary-subset concentration and
  bounded-descent < 26.4% bound, conductor floor F_1 > (2n)^802, nonbase-cancellation
  stratum identity and exact maxima up to (260, 164), unconditional DEN > 850
  via L328 alone, and exact homogeneous phase-block integrals.
tags: []
sources: []
created: 2026-12-10T01:14:03Z
updated: 2026-12-10T01:14:03Z
---

# theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_proof

[[theory/g0_cycles/L13749_effective_circuit_floor_21_10_den_850_and_nonbase_stratum/_index|..]]

***

Clause `(a1)` consumes
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3]],
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]], and
[[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (a)]];
Clause `(a2)` additionally takes
[[../library/hercher_2023_no_mcycles_91/_index|Hercher (2023), Theorem 23]] as
an explicit conditional hypothesis. Clause `(b)` consumes `L3`, `L328`,
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578 (b)]],
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]],
[[theory/g0_cycles/L13740_kummer_ideal_collapse_primitive_parseval_and_den_spine/_index|L13740 (d1)]],
and
[[theory/g0_cycles/L13745_nonlocal_phase_cycle_floor_14271_and_den_upgrade/_index|L13745 (b)]].
Clause `(c)` is self-contained (using `L3` for the numerator cap). Clause `(d)`
consumes `L3`, `L328`, `L13628(1a)`, `L13740(d)`, and `L13745(a)–(b)` (with
`(d3)` self-contained).

## Proof of Clause (a): Effective circuit-count floor $m > (21/10)\ln K$

Let $C$ be a nontrivial positive integer $T$-cycle of least period $n$, odd
count $K \ge 1$, minimum $z := x_{\min}$, and $m$ circuits with odd-run heads
$x_i$, odd-run lengths $a_i \ge 1$, peaks $y_i = ((3/2)^{a_i}(x_i + 1) - 1)$,
and even-gap lengths $b_i \ge 1$. Put $\theta := \log_2 3$,
$\beta := \theta - 1$, $h(x) := \log_2(x + 1)$, and $u := 317/200$. By exact
integer powers $3^{125} > 2^{198}$ and $3^{200} < 2^{317}$, we have
$73/125 < \beta < 117/200$ and $\theta < u$.

**Step 1. Height recursion and global bounds.**
At each head $x_i$, $2^{a_i} \mid (x_i + 1)$ gives $a_i \le h(x_i)$. Across
circuit $i$, $x_{i + 1} + 1 = 2^{-b_i}((3/2)^{a_i}(x_i + 1) + 2^{b_i} - 1) \le (3/2)^{a_i}(x_i + 1)$,
so $h(x_{i + 1}) \le h(x_i) + \beta a_i \le \theta h(x_i)$. Rotating so that
$x_0 = z$ and iterating gives $a_j \le h(x_j) \le \theta^j h(z)$ and hence

$$
K = \sum_{j = 0}^{m - 1} a_j \le h(z) \frac{\theta^m - 1}{\beta}.
$$

Meanwhile, putting $\Lambda := n \ln 2 - K \ln 3 > 0$,
[[theory/g0_cycles/L3_cycle_product_identity/_index|L3 (i)]] gives
$\Lambda = \sum_{\text{odd } x} \ln(1 + 1/(3 x)) < K / (3 z)$. Telescoping
along each odd run $x_i + 1 \mapsto (3/2)^{a_i}(x_i + 1) = y_i + 1$ also gives

$$
\Lambda = \sum_{i = 1}^m \bigl[\ln(1 + 1/x_i) - \ln(1 + 1/y_i)\bigr] < \frac{m}{z}.
$$

By [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]],
$\Lambda = K (\ln 2)(n/K - \theta) > (\ln 2) / (360 K^{133/10})$, so
$z < K / (3 \Lambda) < (120 / \ln 2) K^{143/10}$, whence
$z + 1 < 256 K^{15}$ (as $120/\ln 2 + 1 = 174.12... < 256$) and
$h(z) < 8 + 15 \log_2 K$ for all $K \ge 1$.

**Step 2. Finite height range under $m \le (21/10)\ln K$.**
Assume for contradiction that $m \ge 92$ and $m \le (21/10)\ln K$. The first
six Taylor terms of $e^{97/210}$ strictly exceed $u = 317/200 > \theta$, so
$\theta^m < e^{(97/210) m} \le K^{97/100}$. Setting $t := \log_2 K$, Step 1
yields $2^{3 t / 100} < (8 + 15 t) / (73/125)$. At $t = 460$, exact integer
powers verify $(8 + 15 \cdot 460)^{100} \cdot 125^{100} < 73^{100} \cdot 2^{1380}$,
and for $t \ge 460$ we have $(3/100)(\ln 2)(8 + 15 t) > 15$, so
$2^{3 t / 100} / (8 + 15 t)$ is strictly increasing on $[460, \infty)$. Thus
$K < 2^{460}$ and $m \le \lfloor (21/10) \cdot 460 \ln 2 \rfloor = 669 < 677$.

Certified 1000-bit `flint.arb` continued-fraction expansion of $\theta$ through
the first convergent denominator exceeding $2^{460}$ yields $274$ partial
quotients $a_0, \dots, a_{273}$ with $q_{272} \le 2^{460} < q_{273}$ and
$\max_{1 \le j \le 273} a_j = 964 \le 8228$. For any $1 \le K < 2^{460}$, pick
the largest $j \ge 1$ with $q_j \le K < q_{j + 1}$ (possible since
$q_0 = q_1 = 1, q_2 = 2$). By best approximation of the second kind,
$|n - K \theta| \ge |p_j - q_j \theta| > 1/(q_j + q_{j + 1}) > 1/((a_{j + 1} + 2) q_j) \ge 1/(8230 K)$,
so $\Lambda > (\ln 2)/(8230 K)$. The circuit-product bound $\Lambda < m / z$
now gives $z < 8230 m K / \ln 2 < (8230 \cdot 677 / \ln 2) K$, whence
$z + 1 < 2^{24} K$ and $h(z) < 24 + 460 = 484 < 487$. Moreover, if
$m \le 209$, Step 1 gives $K < 484 u^{209} / (u - 1) < 2^{150}$, hence
$h(z) < 24 + 150 = 174 < 179$.

**Step 3. Application of the eleven two-run cutoffs.**
By [[theory/g0_cycles/L13510_no_cycle_with_at_most_98_circuits/_index|L13510 (a)]]
(and independently verified in `evidence/assets/pair_sieve.c` + `evidence/main.py`
across all $409{,}346{,}813$ pairs $(d, \ell)$ and all $25{,}808$ screened
residues), for every cutoff
$h_c \in \{104, 179, 298, 487, 786, 1260, 2012, 3204, 5093, 8087, 12832\}$ and
every odd integer $z_0$ with $z_0 + 1 \le 2^{h_c}$, the odd run starting at
$z_0$ and the immediately following odd run have combined odd-step length at
most $h_c + 24$. Across such a pair of circuits, the height rises by at most
$\beta (h_c + 24) \le \lceil (117/200)(h_c + 24) \rceil$, which matches each
successive cutoff in the sequence and ends at $h_{\mathrm{end}} = 20{,}353$
after $12{,}832$. The sum of all eleven pair budgets $h_c + 24$ is
$34{,}606$.

Starting from $x_0 = z$:

- If $m \ge 210$, then $h(z) < 484 < 487$, allowing $s = 8$ consecutive cutoff
  pairs ($487$ through $12{,}832$, consuming $16$ circuits and leaving
  $h(x_{16}) \le 20{,}353$).
- If $92 \le m \le 209$, then $h(z) < 174 < 179$, allowing $s = 10$ consecutive
  cutoff pairs ($179$ through $12{,}832$, consuming $20$ circuits and leaving
  $h(x_{20}) \le 20{,}353$).

Bounding the remaining $m - 2 s$ circuits by Step 1 gives

$$
K \le 34606 + 20353 \frac{u^{m - 2 s} - 1}{u - 1} < 35000\, u^{m - 2 s},
$$

since $34606 < 20353/(u - 1) < 35000$. Put $R := 1609/1000$; the first six
Taylor terms of $e^{10/21}$ strictly exceed $R > u$. Exact rational arithmetic
certifies both endpoint inequalities

$$
35000\, u^{210 - 16} < R^{210}, \qquad 35000\, u^{92 - 20} < R^{92}.
$$

Because $R / u > 1$, the first inequality propagates to every $m \ge 210$ and
the second to every $92 \le m \le 209$. In both regimes
$K < R^m < e^{10 m / 21}$, contradicting $m \le (21/10)\ln K$. This proves
Clause `(a1)`. Clause `(a2)` follows immediately by combining `(a1)` with the
explicit conditional hypothesis that no nontrivial positive integer $T$-cycle
has $m \le 91$ circuits (Hercher 2023, Theorem 23).

## Proof of Clause (b): Subset concentration, bounded-descent floor, entropy/variance, and conductor threshold

**Proof of (b1).**
On any positive `(V2)` cycle, write $h_i := \log_2(x_i + 1)$. Since
$x_{i + 1} + 1 = 2^{-b_i}((3/2)^{a_i}(x_i + 1) + 2^{b_i} - 1)$ and $x_i + 1 \ge 2^{a_i}$,
we have $\beta a_i - b_i \le h_{i + 1} - h_i \le \beta a_i$ and
$a_i \le h_i$ for every $i$. Rotate the cycle to begin at its minimum $x_0 = x_{\min}$
($h_0 = h$). Given any subset $J$ of $r \ge 1$ circuits, let $U$ be the sum of
all positive height changes $\max(0, h_{i + 1} - h_i)$ over unselected circuits
$i \notin J$, and let $D$ be the sum of all negative height-change magnitudes
$\max(0, h_i - h_{i + 1})$ over $i \notin J$. For the $j$-th selected circuit
$i_j \in J$ in traversal order ($1 \le j \le r$), summing positive increments
from $0$ to $i_j$ yields
$a_{i_j} \le h_{i_j} \le h + U + \beta \sum_{t < j} a_{i_t}$. By induction on
$j$, $a_{i_j} \le \theta^{j - 1}(h + U)$, so summing over $1 \le j \le r$ gives
$M := \sum_{i \in J} a_i \le S_r (h + U)$ with
$S_r := (\theta^r - 1)/\beta$. Since every unselected circuit has
$h_{i + 1} - h_i \le \beta a_i$, we have $U \le \beta (K - M)$, so
$M \le S_r (h + \beta K - \beta M)$. Rearranging and dividing by
$1 + \beta S_r = \theta^r$ yields $M \le (1 - \theta^{-r})(K + h/\beta)$.

If $b_i \le B$ for all $i \notin J$ ($B \ge 1 > \beta$), then an unselected
circuit with $h_{i + 1} - h_i > 0$ satisfies $h_{i + 1} - h_i \le \beta a_i$,
while one with $h_{i + 1} - h_i < 0$ satisfies
$h_i - h_{i + 1} \le b_i - \beta a_i \le (B - \beta) a_i$ (as $a_i \ge 1$).
Because these two subsets of unselected circuits are disjoint,
$K - M \ge U/\beta + D/(B - \beta)$. Closing the height telescope around the
cycle gives $0 = U - D + \sum_{i \in J} (h_{i + 1} - h_i)$, hence
$D = U + \sum_{i \in J} (h_{i + 1} - h_i) \ge U + \beta M - \sum_{i \in J} b_i$.
Substituting this lower bound on $D$ together with $U \ge M/S_r - h$ into
$K - M \ge U/\beta + D/(B - \beta)$ and solving for $M$ gives

$$
M \le (1 - \theta^{-r})\Bigl[(1 - \beta/B) K + \frac{h}{\beta} + \frac{1}{B}\sum_{i \in J} b_i\Bigr].
$$

**Proof of (b2).**
Assume $C$ is a nontrivial positive integer $T$-cycle with $b_i \in \{1, 2\}$
for all $i$. By
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628 (1a)]],
$K \ge 12{,}276$. For $K \le 2^{460}$, the certified 274-term continued-fraction
bound of Clause `(a)` together with $z < K / (3 \Lambda)$ gives
$z < 8230 K^2 / (3 \ln 2) < 2^{13} K^2$ and hence $h < 13 + 2 \log_2 K$; for
$K > 2^{460}$, `L328` gives $h < 8 + 15 \log_2 K$. Both $(13 + 2 \log_2 K)/K$
and $(8 + 15 \log_2 K)/K$ are decreasing on their respective ranges, with
$(8 + 15 \cdot 460) / 2^{460} < 41 / 14271 < 41 / 12276$ and
$13 + 2 \log_2(12276) < 13 + 2 \cdot 14 = 41$. Thus $h/K < 41/12276$. Applying
`(b1)` with $r = 1$, $B = 2$, and $\sum_{i \in J} b_i \le 2$ gives

$$
\frac{\max_i a_i}{K}
\le \frac{\beta}{\theta}\Bigl(1 - \frac{\beta}{2} + \frac{1}{K} + \frac{h}{\beta K}\Bigr)
< \frac{117/200}{317/200}\Bigl(1 - \frac{73}{250} + \frac{1}{12276} + \frac{41}{12276 \cdot (73/125)}\Bigr)
= \frac{259866256}{986385125}
= 0.263453... < \frac{264}{1000}.
$$

Replacing `L13628(1a)` with `L13745(b)` ($K \ge 14{,}271$) gives
$7242108549 / 27520434250 = 0.263153... < 264/1000$.

**Proof of (b3).**
Write $w_i := a_i / K$ in decreasing order $w_{(1)} \ge \dots \ge w_{(m)}$. By
`(b1)` and $h < 8 + 15 \log_2 K$, for every $1 \le r \le m$,
$\sum_{j = 1}^r w_{(j)} \le \min(1, (1 + c)(1 - \theta^{-r})) =: P_r$ with
$c := (8 + 15 \log_2 K) / (\beta K)$. Because $v_j := P_j - P_{j - 1}$ is
decreasing and sums to $1$, $v$ majorizes $(w_{(1)}, \dots, w_{(m)})$ (after
padding by zeros). By Schur-concavity of Shannon entropy, $H(w) \ge H(v)$. As
$K \to \infty$, $c \to 0$ and $v_j \to (1 - \theta^{-1}) \theta^{-(j - 1)}$
with uniform geometric domination, so $H(v)$ converges to
$-\log_2(1 - \theta^{-1}) + (\log_2 \theta)/\beta = 2.573915...$.

When $b_i \le B$ for all $i$ and $K \ge 2$, the positive-cycle inequality
$n > K \theta$ gives $B m \ge \sum_{i = 1}^m b_i = n - K > \beta K$, so
$m > (\beta / B) K$. Among all compositions of $K$ into $m$ positive integers,
$(K - m + 1, 1, \dots, 1)$ majorizes every other composition, so
$\prod_{i = 1}^m a_i^{a_i} \le (K - m + 1)^{K - m + 1} \le K^{K - m + 1}$,
giving

$$
H = \log_2 K - \frac{1}{K}\sum_{i = 1}^m a_i \log_2 a_i
\ge \frac{m - 1}{K}\log_2 K > \Bigl(\frac{\beta}{B} - \frac{1}{K}\Bigr)\log_2 K,
$$

where strictness uses $m > (\beta/B) K$ and $\log_2 K > 0$ (which requires
$K \ge 2$).

For the variance floor, put $Z_i := b_i - \beta a_i$. Its sample mean is
$\overline{Z} = (n - K - \beta K)/m = \eta / m$. If $a_i \le A$ for all $i$,
then $|Z_i| \ge \|\beta a_i\| \ge d_A > 0$, so
$\operatorname{Var}(Z) = m^{-1}\sum_{i = 1}^m Z_i^2 - \overline{Z}^2 \ge \max(0, d_A^2 - (\eta/m)^2)$.
The Minkowski inequality on centered vectors gives
$\sqrt{\operatorname{Var}(Z)} \le \sqrt{\operatorname{Var}(b)} + \beta \sqrt{\operatorname{Var}(a)}$.
The $b_i \le B$ case is identical using $|b_i - \beta a_i| = \beta |b_i/\beta - a_i| \ge d'_B$.

For the sharpness barrier, take the greedy `(V2)` family of
[[theory/g0_cycles/L13578_v2_rational_cycle_sdw_sharpness/_index|L13578 (b)]]
with starting depth $s = \lfloor m / 25 \rfloor$. Before the final adjustment
of the last run, iterating $a_{j + 1} = \lfloor \theta a_j - 1 \rfloor$ gives
$(s - C)\theta^{j - 1} \le a_j \le s \theta^{j - 1}$ for an absolute constant
$C$. The final adjustment reduces $a_m$ by at most $\theta^{m - 1}$, so
$(s - C - 1) S_m \le K \le s S_m$, whence for every fixed $j \ge 0$,
$a_{m - j} / K \to (1 - \theta^{-1}) \theta^{-j}$ as $m \to \infty$ (with
uniform geometric tail bound). Therefore the top $r$ runs attain the limiting
share $1 - \theta^{-r}$ for every fixed $r$, the entropies converge to
$2.573915...$, and $x_{\min} = x_1 > 2^s - 1 \to \infty$.

**Proof of (b4).**
Let $C$ be a nontrivial positive integer $T$-cycle with reduced cell $(p, k)$
and $\epsilon := p - k \theta > 0$. By `L13628(1a)`, $0 < g \epsilon < 1$, so
$\epsilon < 1$ and $F_1 = 2^p(1 - 2^{-\epsilon}) > 2^{p - 2} \epsilon$ (in fact
$1 - 2^{-\epsilon} > \epsilon / 2$). For $p \ge 2^{18}$, `L328` gives
$\epsilon > (360 k^{133/10})^{-1} > 2^{-9} p^{-14}$, so
$\log_2 F_1 > p - 11 - 14 \log_2 p$ while $g < 1/\epsilon < 360 p^{133/10}$
gives $\log_2(2 n) = \log_2(2 g p) < 10 + 15 \log_2 p$. At $p = 2^{18}$,
$2^{18} - 11 - 14 \cdot 18 = 261{,}881 > 224{,}560 = 802 (10 + 15 \cdot 18)$,
and $\frac{d}{dp}[(p - 11 - 14 \log_2 p) - 802(10 + 15 \log_2 p)] = 1 - \frac{14 + 802 \cdot 15}{p \ln 2} > 0$
for all $p \ge 2^{18}$.

For $p < 2^{18}$, $\epsilon < 1$ forces $p = \lceil k \theta \rceil$. Certified
256-bit `flint.arb` bounds enclose $10^{20} \theta$ between consecutive
integers $T_{\mathrm{lo}} = 158496250072115618145$ and
$T_{\mathrm{hi}} = 158496250072115618146$, whose ceilings agree for every
$1 \le k \le 2^{18}$. Over this scan,
$\min_k (p \cdot 10^{20} - k T_{\mathrm{hi}}) = 9306465315598 > 10^{20} / 2^{24}$,
so $\epsilon > 2^{-24}$, $F_1 > 2^{p - 26}$, and
$g \le G := \lfloor (10^{20} - 1)/(p \cdot 10^{20} - k T_{\mathrm{hi}}) \rfloor$.
Every coprime pair with $22{,}619 \le p < 2^{18}$ satisfies
$820 \cdot \mathrm{bitlength}(2 p G) \le p - 26$ (hence $(2 p G)^{820} < F_1$)
except the three pairs $(22619, 14271)$ ($G = 6569$, greatest integer $e$ with
$(2 p G)^e < F_1$ is $e = 803$), $(23673, 14936)$ ($G = 11207$, $e = 816$), and
$(24727, 15601)$ ($G = 38096$, $e = 802$). Together with `L13745(b)`
($p \ge 22{,}619$), this proves $F_1 > (2 n)^{802}$. On the wider range
$19{,}457 \le p < 22{,}619$ (`L13740(d1)`), the only additional pairs failing
the quick screen are $(19457, 12276)$ ($G = 2931, e = 726$), $(20511, 12941)$
($G = 3594, e = 755$), and $(21565, 13606)$ ($G = 4647, e = 781$), certifying
$F_1 > (2 n)^{726}$ without `L13745`.

## Proof of Clause (c): Nonbase-cancellation stratum identity, multiplicity cap, exact maxima, and global $q = 5$ scan

**Step 1. Block identity and exact base gcd.**
Write $w$ as the concatenation of $g$ blocks $w_0, \dots, w_{g - 1}$ of length
$p$, with weights $k_t := |w_t|_1$, carries $c_t := \rho(w_t)$, and
$e_t := \sum_{j = 0}^{t - 1}(k_j - k)$ ($e_0 = e_g = 0$). In $\rho(w)$, block
$t$ starts at bit position $t p$ (factor $2^{t p} = X^t$) and is followed by
$\sum_{j = t + 1}^{g - 1} k_j = (g - 1 - t) k - e_{t + 1}$ ones (factor
$3^{(g - 1 - t) k - e_{t + 1}} = 3^{-e_{t + 1}} Y^{g - 1 - t}$). Multiplying by
$3^E$ ($E := \max_{1 \le i \le g} e_i$) clears all negative powers of $3$ and
yields $3^E \rho(w) = \sum_{t = 0}^{g - 1} f_t X^t Y^{g - 1 - t}$ with
$f_t := 3^{E - e_{t + 1}} c_t \in \mathbb{Z}_{\ge 0}$.

Since $X \equiv Y \pmod{F_1}$, reducing modulo $F_1$ gives
$3^E \rho(w) \equiv Y^{g - 1} S_0 \pmod{F_1}$ ($S_0 := \sum_{t = 0}^{g - 1} f_t$).
On the nonbase-cancellation stratum $L_{\mathrm{nb}} \mid \rho(w)$
(equivalently $q = \Delta / \gcd(\Delta, \rho(w)) \mid F_1$), write
$\rho(w) = L_{\mathrm{nb}} W_0$. Then $x_0 = \rho(w) / \Delta = W_0 / F_1$,
so $q = F_1 / \gcd(F_1, W_0)$. Also
$L_{\mathrm{nb}} = \sum_{t = 0}^{g - 1} X^t Y^{g - 1 - t} \equiv g Y^{g - 1} \pmod{F_1}$.
Because $\gcd(F_1, 6) = 1$, $Y^{g - 1}$ and $3^E$ are units modulo $F_1$, so
$S_0 \equiv g 3^E W_0 \pmod{F_1}$, whence

$$
d := \gcd(F_1, S_0) = \gcd(F_1, g W_0)
= \gcd(F_1, W_0) \cdot \gcd\Bigl(\frac{F_1}{\gcd(F_1, W_0)}, g\Bigr)
= \frac{F_1}{q} \gcd(q, g).
$$

**Step 2. Finite multiplicity cap.**
A primitive $q$-denominator cycle in $(g p, g k)$ has $g k$ distinct odd
positive numerators $a_1 < \dots < a_{g k}$, so $a_j \ge 2 j - 1$. By
`L3(i)` and $\ln(X/Y) > F_1 / X$,

$$
g \frac{F_1}{X} < g \ln(X/Y) = \sum_{j = 1}^{g k} \ln\Bigl(1 + \frac{q}{3 a_j}\Bigr)
< \frac{q}{3}\sum_{j = 1}^{g k} \frac{1}{2 j - 1}
\le \frac{q}{3}\bigl(1 + \ln(g k)\bigr).
$$

On the stratum $q \mid F_1$ ($q \le F_1$), dividing by $F_1$ yields
$g < (X/3)(1 + \ln(g k))$. Set $\psi(g) := 3 g / X - 1 - \ln(g k)$. At
$g_0 := X(p + k + 2)$, $\ln X < p$, $\ln(p + k + 2) < p + k + 2$, and
$\ln k < k$ give $\psi(g_0) = 3(p + k + 2) - 1 - \ln X - \ln(p + k + 2) - \ln k > p + k + 3 > 0$,
and $\psi'(g) = 3/X - 1/g > 0$ for all $g \ge g_0$. Hence $g < X(p + k + 2)$.

**Step 3. Exhaustive maxima and global $q = 5$ scan.**
For any fixed reduced ray $(p, k)$ and denominator $q$, the minimum odd
numerator $a$ satisfies $g F_1 / X < g \ln(X/Y) < g k q / (3 a)$, hence
$a < q k X / (3 F_1)$. Moreover $3 \nmid a$, since every odd-to-odd image
$(3 a + q)/2^e$ is nonzero modulo $3$ when $3 \nmid q$. Prime factorizations
$2^{27} - 3^{17} = 5 \cdot 71 \cdot 14303$ and
$2^{65} - 3^{41} = 19 \cdot 29 \cdot 17021 \cdot 44835377399$ are verified by
deterministic trial division.

For $(81, 51), (108, 68), (135, 85)$, scanning unreduced offset $q = F_1 = 5077565$
up to $a \le \lfloor 17 \cdot 2^{27} / 3 \rfloor = 760{,}567{,}125$ in
`evidence/assets/scan.c` (with 64-bit overflow guards discharged in exact
Python integers) finds every divisor $q \mid F_1$ simultaneously ($5343$,
$1153$, and $311$ primitive cycles respectively). For $(130, 82)$ and
$(260, 164)$, ordering divisors $q \mid F_1$ by increasing $q / \gcd(q, g)$
(equivalently decreasing $d$) and stopping once all four categories
`(primitive, saturated, (V2), saturated+(V2))` are populated guarantees
exhaustiveness of every reported maximum: at $(130, 82)$, divisors
$1, 19, 29, 551$ yield zero hits and $q = 17021$ yields $3$ hits (two
saturated-`(V2)`, attaining $d = 24{,}704{,}292{,}946{,}849$ at
`1694275/17021`); at $(260, 164)$, divisors $1, 19, 29, 551, 17021, 323399$
yield zero hits, $q = 493609$ yields $2$ saturated non-`(V2)` hits
($d = 851{,}872{,}170{,}581$ at `36843347/493609`), and $q = 9378571$ yields
$8$ reduced hits including the saturated-`(V2)` witness `952033685/9378571`
($d = 44{,}835{,}377{,}399$).

For the global $q = 5$ scan, `evidence/assets/five_scan.c` tests all
$22{,}369{,}622$ odd numerators $a \le 5 \cdot 2^{24}$ with $\gcd(a, 15) = 1$,
halting on descent $v < a$ or return $v = a$ and delegating the three
step-cap/overflow cutoffs $a \in \{7, 11, 259\}$ to exact arbitrary-precision
cycle-detection replay in `evidence/main.py` (all three enter a cycle strictly
below or above without returning to $a$). The unique five minimal returns are
$(1, 3, 1), (19, 5, 3), (23, 5, 3), (187, 27, 17), (347, 27, 17)$, all having
$g = 1$.

## Proof of Clause (d): Unconditional `DEN > 850`, multiplicity exclusions, and homogeneous phase-block integrals

**Proof of (d1).**
Let $C$ be a nontrivial positive integer $T$-cycle. Every odd state $y \in C$
satisfies $3 \nmid y$ (as every odd-to-odd transition produces a nonzero
residue modulo $3$). By `L13628(1a)`, $y > Z = 2^{24}$, and by `L13745(a)`,
every odd integer in $[17 Z / 16, 23 Z / 16]$ descends strictly below $Z$ (and
hence reaches $1$). If $y \in (Z, 17 Z / 16)$ is an odd unit modulo $3$:

- if $y \equiv 2 \pmod 3$, its odd donor $(2 y - 1)/3$ satisfies
  $(2 y - 1)/3 < 17 Z / 24 < Z$, so it reaches $1$, hence $y$ reaches $1$;
- if $y \equiv 1 \pmod 3$, its odd donor $(4 y - 1)/3$ lies in
  $((4 Z - 1)/3, 17 Z / 12) \subset (17 Z / 16, 23 Z / 16)$, so it reaches $1$,
  hence $y$ reaches $1$.

Therefore every odd state (and hence every state, since even states halve to a
smaller odd state) of $C$ exceeds $W = 23 Z / 16 = 24{,}117{,}248$.

For unit packing, every interval $(W + 6 r, W + 6 r + 6]$ ($r \ge 0$) contains
exactly two odd integers coprime to $3$. Because the $K = g k$ odd states of
$C$ are distinct and $> W$, pairing them consecutively (rounding an odd $K$ up
by keeping the final pair bound, or integrating up to $3(K - 1) < 3 K$) gives

$$
\sum_{i = 0}^{K - 1} \frac{1}{x_i}
< \frac{2}{W} + \sum_{r = 1}^{\lceil K/2 \rceil - 1} \frac{2}{W + 6 r}
< \frac{2}{W} + \int_0^{K/2} \frac{2\, dr}{W + 6 r}
= \frac{2}{W} + \frac{1}{3}\ln\Bigl(1 + \frac{3 K}{W}\Bigr).
$$

Combined with `L3(ii)` ($R(p, k) := 3 Z (p L - k \ln 3) / k < K^{-1} \sum Z/x_i$),
this yields $R(p, k) < U(K) := (Z/K)(2/W + \frac{1}{3}\ln(1 + 3 K / W))$,
where $U(K)$ is strictly decreasing in $K > 0$ (as $\ln(1 + u) > u/(1 + u)$).

By `L13745(b)`, $k \ge 14{,}271$ and $p \ge 22{,}619$. For each row
$(p_0, k_0) \to (p_1, k_1)$ in the three intervals
$(22619, 14271) \to (23673, 14936)$, $(23673, 14936) \to (24727, 15601)$, and
$(24727, 15601) \to (75235, 47468)$, setting $(a, b) := (p_1 - p_0, k_1 - k_0)$
gives $p_0 b - k_0 a = 1$ and $a/b < \theta < p_0/k_0$, so by the unimodular
basis lemma (`L13740(d)` Step 1) every coprime $(p, k)$ with $p/k > \theta$ and
$k_0 \le k < k_1$ satisfies $p/k \ge p_0/k_0$, hence
$R(p, k) \ge R(p_0, k_0)$. Since $K = g k \ge g k_0$ and $U$ is decreasing,
certifying $U(k_0 G) < R(p_0, k_0)$ forces $g < G$:

- Row 1 ($14271 \le k < 14936$, $G = 1250$): $U = 0.366501... < 0.372092... = R$;
- Row 2 ($14936 \le k < 15601$, $G = 5000$): $U = 0.174566... < 0.208419... = R$;
- Row 3 ($15601 \le k < 47468$, $G = 24000$): $U = 0.057687... < 0.058699... = R$.

To sharpen Row 3 to $g < 11000$, put $M := 2^{16}$ and $T_0 := 32 W$. Each odd
start $x \in C$ has $s \in \{1, \dots, 16\}$ odd steps among its first $16$
shortcut steps, placing it in one of $\binom{15}{s - 1}$ residue classes modulo
$M$ (each splitting into two odd-unit classes modulo $3 M$). Because
$M T^{16}(x) = 3^s x + c$ with $0 \le c < 3^s M$ and $T^{16}(x) > W$, every
such state satisfies $x > (M / 3^s) W - M$. Put $v(t) := (1/t - 1/T_0)_+$.
For each progression $x \equiv r \pmod{3 M}$ with $x > \ell W$ ($1 \le \ell \le 32$),
comparing the decreasing sum to an integral bounds its $v$-mass by
$1/W + (\ln(32/\ell) - 1 + \ell/32)/(3 M)$ (and $0$ for $\ell \ge 32$, which
covers all $1 \le s \le 6$). Summing over all $2 \sum_{s = 7}^{16} \binom{15}{s - 1} = 55648 < M$
unit progressions (with lower thresholds $\ell = 29.9, 9.98, 3.32, 1.10, 1$ for
$s = 7, 8, 9, 10, 11\text{–}16$) yields, for every $K \ge K_0 := 11000 \cdot 15601$,

$$
\frac{1}{K}\sum_{i = 0}^{K - 1} \frac{1}{x_i}
\le \frac{1}{T_0} + \frac{1}{K}\sum_{i = 0}^{K - 1} v(x_i)
\le \frac{1}{T_0} + \frac{1}{K_0}\Bigl(\frac{M}{W} + \frac{2}{3 M}\sum_{s = 7}^{16} \binom{15}{s - 1} \phi(\ell_s)\Bigr).
$$

Multiplying by $K_0$: the right-hand side is strictly below $0.596$, whereas
`L3(ii)` requires $\sum_{i = 0}^{K - 1} 1/x_i > 3 g (p L - k \ln 3) \ge 3 \cdot 11000 (24727 L - 15601 \ln 3) > 0.6004 > 0.596$
(divided by $K$, the packing ceiling is $1/T_0 + \text{const}/K$, strictly
decreasing in $K$). Hence $g < 11000$ throughout $15601 \le k < 47468$.

**Proof of (d2).**
Every nontrivial positive integer $T$-cycle falls into one of five ranges of $k$:
1. $14271 \le k < 14936$ ($p \ge 22619, g < 1250$): $p / \log_2(2 g p) > 22619 / \log_2(2 \cdot 22619 \cdot 1250) = 878.306... > 850$.
2. $14936 \le k < 15601$ ($p \ge 23673, g < 5000$): $p / \log_2(2 g p) > 23673 / \log_2(2 \cdot 23673 \cdot 5000) = 850.975... > 850$.
3. $15601 \le k < 47468$ ($p \ge 24727, g < 11000$): $p / \log_2(2 g p) > 24727 / \log_2(2 \cdot 24727 \cdot 11000) = 852.096... > 850$.
4. $47468 \le k < 190537$ ($p \ge 75235$): the convergent $(P, Q) = (301994, 190537)$
   satisfies $0 < P - Q\theta < 1/Q$. Since $p Q - k P \ge 1$ (if $p Q - k P \le 0$
   then $p Q \le k P$ would force $p - k \theta \le (k/Q)(P - Q\theta) < 1/Q$,
   impossible since $P/Q$ is an upper convergent and $k < Q$ with $p Q - k P = 0$
   excluded by $k < Q$; explicitly, $p Q - k P = Q(p - k\theta) - k(P - Q\theta) > -k/Q > -1$,
   so the integer $p Q - k P \ge 0$, and $p Q - k P = 0$ would force $Q \mid k$,
   impossible for $1 \le k < Q$), we have $p Q - k P \ge 1$ and hence
   $p - k \theta > 1/Q$. Combined with `L13628(1a)` ($g(p - k\theta) < 0.99254 < 1$),
   this forces $g < Q = 190537$, yielding
   $p / \log_2(2 g p) > 75235 / \log_2(2 \cdot 75235 \cdot 190537) = 2165.732... > 850$.
5. $k \ge 190537$ ($p \ge 301994$): by `L328` and `L13628(1a)` (exactly as in
   `L13740(d)` Step 3), $\log_2(2 g p) < B_{\mathrm{L328}}(p; 0.99254) = \log_2(720 \cdot 0.99254) + \log_2 p + (133/10) \log_2(p/\theta)$,
   and $p / B_{\mathrm{L328}}(p; 0.99254)$ is strictly increasing for
   $p \ge 301994$ (where $B_{\mathrm{L328}} > 260 > 143/(10 \ln 2)$), giving
   $p / \log_2(2 g p) > 301994 / B_{\mathrm{L328}}(301994; 0.99254) = 1157.227... > 850$
   from `L328` alone (without `L13505(b)`).

Thus $p / \log_2(2 g p) > 850$ holds unconditionally, giving the `DEN`
acceptance consequence as in `L13740(d)`.

**Proof of (d3).**
*Homogeneous block integral.* In the homogeneous model (dropping $+1$), write
$x_j / Z = 2^{n_j} u_j$ with $1 \le u_j < 2$, $u_{j + 1} = (3/2) u_j / 2^{a_j}$,
$a_j := \mathbf{1}_{u_j \ge 4/3}$. Integer exponents $e_j \ge 1$ correspond
exactly to transitions $n_{j + 1} \le n_j + a_j$. Writing $b_j := \mathbf{1}_H(u_j)$
for a measurable hole set $H \subseteq [1, 2)$, backward induction on an
$m$-step block shows that the coordinatewise minimal allowed heights satisfy
$h_{m - 1} = b_{m - 1}$ and $h_j = \max(b_j, h_{j + 1} - a_j)$, attained
simultaneously by a single valid path. Because $u_j < 4/3 \implies u_{j + 1} = (3/2) u_j \ge 3/2 \ge 4/3$,
two consecutive $a_j = 0$ are impossible; hence for every nonterminal index
$0 \le j \le m - 2$, $h_j = 1$ if and only if $u_j \in H \cup P$, where
$P := ([1, 4/3) \cap \frac{2}{3} H) \setminus H$ (when $a_j = 0$ and
$u_{j + 1} = (3/2) u_j \in H$). Integrating
$F_m^0(t) = \frac{1}{m}\sum_{j = 0}^{m - 1} 2^{-h_j} / u_j$ over $t \in [0, 1)$
via rotation invariance of $t \mapsto t + \theta \bmod 1$ and $dt = du / (u L)$
gives

$$
L \int_0^1 F_m^0(t)\, dt
= \int_1^2 \frac{du}{u^2} - \frac{1}{2}\int_H \frac{du}{u^2} - \frac{1}{2}\Bigl(1 - \frac{1}{m}\Bigr)\int_P \frac{du}{u^2}
= \frac{1}{2} - \frac{1}{2}\int_H \frac{du}{u^2} - \frac{1}{2}\Bigl(1 - \frac{1}{m}\Bigr)\int_P \frac{du}{u^2}.
$$

Direct evaluation gives $1/2$ ($H = \emptyset$), $295/782$ ($H_B = [17/16, 23/16]$,
where $(2/3) H_B = [17/24, 23/24] \subset (0, 1)$ so $P = \emptyset$),
$1/4 + 1/(8m)$ ($H_T = [4/3, 2]$, where $P = [1, 4/3)$ has
$\int_P du/u^2 = 1/4$), $163/636 + 1/(8m)$ ($H_* = [4/3, 53/36] \cup [3/2, 2]$,
where $P = [1, 4/3)$ and $\int_{H_*} du/u^2 = 1/4 + 3/4 - 36/53 + 2/3 - 1/2 = 1/2 + 2/3 - 36/53$,
giving $\frac{1}{2} - \frac{1}{2}(7/6 - 36/53) - \frac{1}{8}(1 - 1/m) = 163/636 + 1/(8m)$),
and $1/4$ ($H = [1, 2)$).

*Finite-$Z$ drift.* Including $+1$ at scale $Z$, the phase after $j$ steps
drifts forward from the rigid rotation by at most $j C$ with $C := 1/(3 Z L)$.
On the bare and $H_B$ models, the pointwise optimizer $f(u) = 2^{-\mathbf{1}_H(u)} / u$
remains achievable at every actual phase (any successor $< 2$ is $\ge 3/2 > 23/16$),
so the moving supremum/infimum over a one-sided window of width $j C$ differs
in circle integral from $\int f$ by at most $j C V^+(f)$, where $V^+(f)$ is the
positive total variation of $f$ on $\mathbb{R}/\mathbb{Z}$ ($V^+ = 1/2$ for
bare, $V^+ = 1/2 + 8/23$ for $H_B$). Averaging $j = 0, \dots, m - 1$ bounds the
difference by $(m - 1) V^+ / (6 Z L)$ ($1.822... \times 10^{-7} < 1.9 \times 10^{-7}$
at $m = 16, Z = 2^{24}$). For $H_T$ and $H_*$, the finite-$Z$ transition slit
$[A_Z, 4/3)$ ($A_Z = (4 Z - 1)/(3 Z)$) adds reciprocal integral at most
$1/(3 Z L)$ and every profile has positive variation at most $2$, keeping the
difference within $(m - 1)/(3 Z L) + 1/(3 Z L) = m/(3 Z L) < 5 \times 10^{-7}$
for $m \le 16$.

*Cost-optimal two-band design.* Under ordinary-length verification cost
$\int_H du$, partition $[1, 2)$ into the paired strips $(u, 3 u / 2)$
($u \in [1, 4/3)$) and the unpaired middle strip $[4/3, 3/2)$. Verifying the
high point $v = 3 u / 2$ covers both $u$ (via $P$) and $v$ in the cyclic
envelope. In units of $du$, choosing only $u \in [1, 4/3)$ costs $du$ and
removes weight $du/u^2$ (benefit/cost $1/u^2$); choosing $v = 3 u / 2 \in [3/2, 2)$
costs $(3/2) du$ and removes $du/u^2 + d(3u/2)/(3u/2)^2 = (5/3) du/u^2$
(benefit/cost $10/(9 u^2) = 5/(2 v^2)$); choosing both adds cost with zero
extra weight. For every $v \in [3/2, 2)$ and $w \in [4/3, 3/2)$,
$5/(2 v^2) > 5/8 > 9/16 \ge 1/w^2$, and $1/w^2$ is strictly decreasing on
$[4/3, 3/2)$. By the Neyman–Pearson lemma, any cost-optimal measurable set
achieving target cyclic integral $I_* \in (1/(4L), 3/(8L))$ is (up to null
sets) $[4/3, b] \cup [3/2, 2]$ with
$I_* L = \frac{1}{4} + \frac{1}{2}\int_b^{3/2} du/u^2 = \frac{1}{4} + \frac{1}{2}(b^{-1} - 2/3)$,
giving $b = (1/6 + 2 I_* L)^{-1}$. At $b = 53/36$, total length is
$(53/36 - 4/3) + (2 - 3/2) = 23/36$ ($23/36 - (23/16 - 4/3) = 77/144$ beyond
$H_B$), and certified 120-digit arithmetic confirms
$163/(636 L) + 4 \cdot 14271 / (3 Z L) + 2/14271 = 0.371523... < 0.371525 < 0.372092 < R(22619, 14271)$.

*Ordered $r$-edge progression count.* Fix an odd-to-odd exponent word
$(e_0, \dots, e_{r - 1})$ with $D := 3^r$, $H_e := 2^{\sum e_j}$, and carry $b$
defined recursively by $H_e x_{i + r} = D x_i + \sigma b$ ($\sigma \in \{+1, -1\}$)
on odd numerators $n$ over odd $q$ coprime to $3$. Writing $x_i = n/q$ and
$x_{i + r} = y/q$ gives $D n + \sigma q b = H_e y$. Since $y$ is odd,
$D n + \sigma q b \equiv H_e \pmod{2 H_e}$, which determines the unique residue
$n \equiv (H_e - \sigma q b) D^{-1} \pmod{2 H_e}$ (conversely, this residue
automatically forces every intermediate $2^{e_j}$ division and oddness). Every
visit starting in $I$ and ending in $J$ satisfies $n \in I \cap (H_e J - \sigma q b)/D$
and $3 \nmid n$; distinctness of cycle numerators bounds the visit count by the
exact cardinality of that progression minus multiples of $3$.
