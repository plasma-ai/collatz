---
name: theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_proof
desc: |
  Proof of L13739: probabilistic avoidance of mod-2^M backward-recurrence
  congruences for supports of size <= 6 with binomial-mode count conditioning,
  adjacent-swap denominator floor q >= sqrt(D), exact wrap-parity congruence,
  and unimodular-basis proof of the best-approximation multi-cut obstruction.
tags: []
sources: []
created: 2026-12-09T02:25:31Z
updated: 2026-12-09T02:25:31Z
---

# theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_proof

[[theory/g0_cycles/L13739_unbounded_period_even_support_dual_vector_obstruction/_index|..]]

***

The proof is completely self-contained and uses no other claim card.

## Proof of Clause (a1): Unbounded-period bounded-support dual-vector obstruction

Fix an integer $g \ge 1$ and put $\theta := \log_2 3$. Let $p/k > \theta$ run
through the upper continued-fraction convergents of $\theta$, so $\gcd(p, k) = 1$,
$k \to \infty$, and $0 < p - k \theta < 1/k$. Set $n := g p$, $K := g k$,
$\eta := n - K \theta = g(p - k \theta) \in (0, g/k)$, and
$D := 2^n - 3^K > 0$. Then $\gcd(n, K) = g$ and $\eta \to 0^+$ as $k \to \infty$.

### Step 1. Bit-pinning layout and paired word family

Assume $n \ge 16000$ and $k \ge 400 g$ (further explicit large-$n$ thresholds
below). Set $m := \lfloor n/2 \rfloor$ and $M := \lceil 160 \log_2(2 n) \rceil$.
Note that $160 \log_2(32000) < 2395 < 2667 = \lceil 16000 / 6 \rceil$, and
$n / 6 - 160 \log_2(2 n)$ is strictly increasing for $n \ge 16000$, so
$M \le \lceil n / 6 \rceil$ and $M \ge 160$.

Partition $\{0, 1, \dots, n - 1\}$ into three disjoint sets:

- **Pinned zero positions:** $Z := \{i \in \{0, \dots, n - 1\} : i \equiv 0 \pmod 8\}$.
  Every word in our family has $w_i = 0$ for all $i \in Z$. Because $0 \in Z$,
  every maximal cyclic run of ones lies strictly between two consecutive
  elements of $Z$ (or between the largest element of $Z$ and $0 \equiv n$),
  so every maximal cyclic odd run has length at most $7$.
- **Reserved adjacent pair:** $\{1, 2\} \subset [0, m) \setminus Z$. For any
  assignment to the remaining bits, define two companion words $w^{(0)}$ and
  $w^{(1)}$ that agree at every position outside $\{1, 2\}$, with
  $(w^{(0)}_1, w^{(0)}_2) = (0, 1)$ and $(w^{(1)}_1, w^{(1)}_2) = (1, 0)$.
  Each companion contributes exactly one `1` on $\{1, 2\}$.
- **Free positions:** $F := F_1 \cup F_2$, where
  $F_1 := \{i \in [0, m) : i \not\equiv 0 \pmod 8,\ i \notin \{1, 2\}\}$ and
  $F_2 := \{i \in [m, n) : i \not\equiv 0 \pmod 8\}$.

Set target one-counts $K_1 := \lfloor 3 m / 4 \rfloor$ in $[0, m)$ (so
$k_1 := K_1 - 1$ ones in $F_1$) and $K_2 := K - K_1$ in $F_2$. As $n \to \infty$,
$|F_1| = \frac{7}{8} m + O(1) = \frac{7}{16} n + O(1)$,
$|F_2| = \frac{7}{8}(n - m) + O(1) = \frac{7}{16} n + O(1)$,
$k_1 = \frac{3}{8} n + O(1)$, and
$K_2 = (1/\theta - 3/8) n + O(1)$. Therefore the densities
$p_1 := k_1 / |F_1|$ and $p_2 := K_2 / |F_2|$ satisfy

$$
p_1 \to \frac{6}{7} = 0.857142... \in \left(\frac{1}{10}, \frac{9}{10}\right),
\qquad
p_2 \to \frac{16/\theta - 6}{7} = 0.584982... \in \left(\frac{1}{10}, \frac{9}{10}\right).
$$

Hence for all sufficiently large $k$, we have $0 < k_1 < |F_1|$,
$0 < K_2 < |F_2|$, and $\max(p_1, 1 - p_1, p_2, 1 - p_2) \le 9/10$.

### Step 2. Exact $2$-adic backward recurrence and unique forbidden prefix

For ANY binary word $w \in \{0, 1\}^n$ of length $n \ge 1$ and arbitrary weight
$K' \in \{0, \dots, n\}$, the denominator $\Delta' := 2^n - 3^{K'}$ is nonzero
and odd, so the rational states $x_t(w) := \rho(\sigma^t w) / \Delta'$
($t \in \mathbb{Z}/n\mathbb{Z}$) all lie in the localization
$\mathbb{Z}_{(2)} = \{a/b \in \mathbb{Q} : 2 \nmid b\}$ and satisfy the exact
step relation

$$
2 x_{t + 1} = 3^{w_t} x_t + w_t \qquad (t \in \mathbb{Z}/n\mathbb{Z}).
$$

(When $w_t = 0$, rotating left divides every $2^j$ term in $\rho(\sigma^t w)$
by $2$, giving $\rho(\sigma^t w) = 2 \rho(\sigma^{t + 1} w)$; when $w_t = 1$,
the leading $3^{K' - 1}$ term wraps to $2^{n - 1}$, giving
$2 \rho(\sigma^{t + 1} w) = 2^n - 3^{K'} + 3 \rho(\sigma^t w) = \Delta' + 3 \rho(\sigma^t w)$.)
In particular, $x_t \equiv w_t \pmod{2 \mathbb{Z}_{(2)}}$ for every $t$.

Fix a nonempty subset $S \subseteq \mathbb{Z}/n\mathbb{Z}$ with
$1 \le |S| \le 6$, a sign assignment $c \in \{-1, 1\}^S$, and an index
$\sigma \in \{0, 1\}$. By the pigeonhole principle on the cycle
$\mathbb{Z}/n\mathbb{Z}$, there exists $j \in S$ such that the clockwise
interval $I := \{j, j + 1, \dots, j + M - 1\} \pmod n$ of length
$M \le \lceil n / 6 \rceil$ contains no element of $S \setminus \{j\}$
(if $|S| = 1$, $S \setminus \{j\} = \emptyset$ trivially). For every
$i \in S \setminus \{j\}$, write $i \equiv j - d_i \pmod n$ with
$1 \le d_i \le n - M$; then the forward arc $\{j - d_i, \dots, j - 1\} \pmod n$
from $i$ to $j$ is completely disjoint from $I$. Iterating the forward step
relation $d_i$ times along that arc yields

$$
x_j = \frac{3^{a_i} x_i + r_i}{2^{d_i}},
\qquad\text{hence}\qquad
x_i = \frac{2^{d_i}}{3^{a_i}} x_j - \frac{r_i}{3^{a_i}},
$$

where $a_i := \sum_{t = j - d_i}^{j - 1} w_t \ge 0$ and
$r_i \in \mathbb{Z}_{\ge 0}$ depend ONLY on the bits of $w^{(\sigma)}$ outside
$I$. Summing over $i \in S$ gives

$$
\sum_{i \in S} c_i x_i(w^{(\sigma)}) = U x_j(w^{(\sigma)}) + V,
\qquad
U := c_j + \sum_{i \in S \setminus \{j\}} c_i \frac{2^{d_i}}{3^{a_i}},
\qquad
V := -\sum_{i \in S \setminus \{j\}} c_i \frac{r_i}{3^{a_i}}.
$$

Both $U$ and $V$ lie in $\mathbb{Z}_{(2)}$ and depend ONLY on $S, c, \sigma$
and the bits of $w^{(\sigma)}$ outside $I$. Because $c_j \in \{-1, 1\}$ is odd
and every $d_i \ge 1$, we have $U \equiv c_j \equiv 1 \pmod{2 \mathbb{Z}_{(2)}}$,
so $U$ is a unit modulo $2^M \mathbb{Z}_{(2)}$. Define the bad event

$$
E(S, c, \sigma) := \left\{\sum_{i \in S} c_i x_i(w^{(\sigma)}) \equiv 0 \pmod{2^M \mathbb{Z}_{(2)}}\right\}.
$$

Conditioned on all bits outside $I$, the congruence $U x_j + V \equiv 0 \pmod{2^M \mathbb{Z}_{(2)}}$
pins the unique residue class $x_j \equiv -U^{-1} V \pmod{2^M \mathbb{Z}_{(2)}}$.
By induction on $M$, the residue of $x_j \bmod 2^M \mathbb{Z}_{(2)}$ uniquely
determines the length-$M$ forward parity prefix $(w_j, w_{j + 1}, \dots, w_{j + M - 1})$:
$w_j \equiv x_j \pmod{2 \mathbb{Z}_{(2)}}$, and then
$x_{j + 1} = (3^{w_j} x_j + w_j) / 2$ is uniquely determined modulo
$2^{M - 1} \mathbb{Z}_{(2)}$. Thus, conditioned on all free bits in
$F \setminus I$, at most one assignment to the free bits in $I \cap F$ can
realize $E(S, c, \sigma)$.

### Step 3. Independent product measure, binomial-mode floor, and union bound

Sample the coordinates of $F = F_1 \cup F_2$ independently, with
$\Pr(w_t = 1) = p_1$ for $t \in F_1$ and $\Pr(w_t = 1) = p_2$ for $t \in F_2$.

- **Conditional avoidance bound.** Any cyclic interval $I$ of length $M \le n$
  is the union of at most two contiguous intervals in $\{0, \dots, n - 1\}$ of
  total length $M$, so $|I \cap Z| \le M / 8 + 2$. Removing at most the $2$
  positions $\{1, 2\}$ leaves
  $|I \cap F| \ge M - (M / 8 + 2) - 2 = \frac{7}{8} M - 4 \ge M / 2$
  (valid for all $M \ge 11$). Conditioned on $F \setminus I$, the probability
  that the independent bits in $I \cap F$ match the single forbidden pattern is
  at most $(9/10)^{|I \cap F|} \le (9/10)^{M / 2}$. Taking expectations over
  $F \setminus I$ gives $\Pr(E(S, c, \sigma)) \le (9/10)^{M / 2}$.
- **Union bound across all $(S, \pm c, \sigma)$.** Since $E(S, -c, \sigma) = E(S, c, \sigma)$,
  the number of distinct events $E(S, c, \sigma)$ over $1 \le |S| \le 6$,
  $c \in \{-1, 1\}^S$ up to sign, and $\sigma \in \{0, 1\}$ is at most
  $2 \sum_{r = 1}^6 2^{r - 1} \binom{n}{r} \le 2 (\sum_{r = 1}^6 2^{r - 1} / r!) n^6 = \frac{286}{45} n^6 < 8 n^6$.
  Because $(9/10)^{20} = 9^{20} / 10^{20} < 1/8 = 2^{-3}$ (since
  $8 \cdot 9^{20} = 97261323672455430408 < 10^{20}$) and
  $M / 2 \ge 80 \log_2(2 n) = 20 \cdot 4 \log_2(2 n)$, we obtain
  $(9/10)^{M / 2} \le ((9/10)^{20})^{4 \log_2(2 n)} < (2^{-3})^{4 \log_2(2 n)} = (2 n)^{-12}$.
  Hence the union of all bad events has total probability strictly below
  $8 n^6 \cdot 2^{-12} n^{-12} = (512 n^6)^{-1} < (n + 1)^{-2}$ for every
  $n \ge 1$.
- **Exact binomial-mode lower bound.** Let $Y_1 \sim \mathrm{Bin}(|F_1|, k_1 / |F_1|)$
  and $Y_2 \sim \mathrm{Bin}(|F_2|, K_2 / |F_2|)$ be the independent counts of
  ones in $F_1$ and $F_2$. For any binomial variable $Y \sim \mathrm{Bin}(N, k/N)$
  with integer $0 < k < N$, the probability ratio
  $\Pr(Y = j + 1) / \Pr(Y = j) = (N - j) k / [(j + 1)(N - k)]$
  exceeds $1$ for $0 \le j \le k - 1$ (as $(N - j) k - (j + 1)(N - k) = (k - j - 1) N + k > 0$)
  and is strictly below $1$ for $k \le j \le N - 1$. Thus $j = k$ is the unique
  mode of $Y$, so $\Pr(Y = k) \ge (N + 1)^{-1}$. By independence, the event
  $\mathcal{G} := \{Y_1 = k_1 \text{ and } Y_2 = K_2\}$ satisfies
  $\Pr(\mathcal{G}) = \Pr(Y_1 = k_1) \Pr(Y_2 = K_2) \ge [(|F_1| + 1)(|F_2| + 1)]^{-1} > (n + 1)^{-2}$.

Therefore $\Pr\bigl(\mathcal{G} \setminus \bigcup E(S, c, \sigma)\bigr) > 0$,
so there exists a deterministic assignment on $F$ for which BOTH $w^{(0)}$ and
$w^{(1)}$ have length $n$, weight $K$ ($K_1$ ones in $[0, m)$ and $K_2$ ones in
$[m, n)$), and avoid every event $E(S, c, \sigma)$.

### Step 4. Primitivity, `(V2)`, exponential height, and $q \ge \sqrt{D}$

On BOTH $w^{(0)}$ and $w^{(1)}$, the conductor is $D = 2^n - 3^K > 0$ and the
reduced denominator $q(w^{(\sigma)}) \mid D$ is odd. Thus for every nonempty
$c \in \{-1, 0, 1\}^n$ with $1 \le |\operatorname{supp}(c)| \le 6$,
$v_2(c \cdot X(w^{(\sigma)})) = v_2\bigl(q(w^{(\sigma)}) \sum c_i x_i(w^{(\sigma)})\bigr) = v_2\bigl(\sum c_i x_i(w^{(\sigma)})\bigr) < M$,
which in particular forces $c \cdot X(w^{(\sigma)}) \ne 0$.

**1. Primitivity.** If $w^{(\sigma)}$ were fixed by a rotation $1 \le d < n$,
then $x_0 = x_d$, so $S = \{0, d\}$ with $c = (1, -1)$ would give
$c \cdot X = X_0 - X_d = 0$, contradicting $c \cdot X \ne 0$. Hence both
$w^{(0)}$ and $w^{(1)}$ are primitive.

**2. Minimum and `(V2)`.** On any positive rational cycle, every even step
halves its state ($x_{s + 1} = x_s / 2 < x_s$), so $x_{\min}$ is achieved at
an odd position ($w_s = 1$). Multiplying $x_{t + 1} / x_t = (3 + 1/x_t)/2$
over odd steps and $1/2$ over even steps gives the cycle product identity

$$
2^\eta = \frac{2^n}{3^K} = \prod_{t : w_t = 1} \left(1 + \frac{1}{3 x_t}\right) > 1 + \frac{1}{3 x_{\min}},
$$

hence $x_{\min} > [3(2^\eta - 1)]^{-1} \to \infty$ as $k \to \infty$. Since
$T(x) + 1 = \frac{3}{2}(x + 1)$ at odd states and $v_2(x + 1) = 0$ at even
states (even numerator plus odd denominator is odd), any cycle point $x$
followed by $r$ odd steps before an even state has $v_2(x + 1) = r \le 7$
(because every maximal odd run has length at most $7$). Once
$x_{\min} \ge 2^7 = 128$ (which holds for all sufficiently large $k$),
$x + 1 > 2^7 \ge 2^{v_2(x + 1)}$ at every cycle point, proving `(V2)`.

**3. Exponential height $H(w) \ge H_{\mathrm{odd}}(w)$.** Applying the first
$m$ steps from $x_0 \ge x_{\min}$ multiplies by $3/2$ (strictly more, since
$(3 x + 1)/2 > 3 x / 2$) on $K_1$ odd steps and by $1/2$ on $m - K_1$ even
steps, giving $x_m > x_{\min} \cdot 3^{K_1} / 2^m$. Let
$j^* := \max\{j < m : w_j = 1\}$. Every step from $j^* + 1$ to $m - 1$ is
even, so $x_{j^* + 1} = 2^{m - 1 - j^*} x_m \ge x_m$. Since
$x_{j^*} \ge x_{\min} > 1$, we have $(3 x_{j^*} + 1)/2 < 2 x_{j^*}$, hence

$$
H(w^{(\sigma)}) \ge H_{\mathrm{odd}}(w^{(\sigma)}) \ge x_{j^*} > \frac{1}{2} x_{j^* + 1} \ge \frac{x_{\min}}{2} \cdot \frac{3^{\lfloor 3 m / 4 \rfloor}}{2^m}.
$$

Since $\frac{3}{8} \log_2 3 - \frac{1}{2} = 0.0943609... > 9/100$, we have
$\log_2 H(w^{(\sigma)}) \ge \log_2 H_{\mathrm{odd}}(w^{(\sigma)}) \ge (9/100) n$
for all sufficiently large $k$, and $2^M \ll 2^{(9/100) n} \le H_{\mathrm{odd}}(w^{(\sigma)})$.

**4. Denominator floor $q \ge \sqrt{D}$.** Because $w_0 = 0$, the single `1`
in $\{1, 2\}$ is the first `1` of both $w^{(0)}$ and $w^{(1)}$, and every
`1` at position $j \ge 3$ has the exact same prefix weight $o_j$ in both
words. Therefore

$$
\rho(w^{(0)}) - \rho(w^{(1)}) = 3^{K - 1} (2^2 - 2^1) = 2 \cdot 3^{K - 1}.
$$

Put $d_\sigma := \gcd(D, \rho(w^{(\sigma)}))$. Any common divisor of $d_0$
and $d_1$ divides both $D$ and $2 \cdot 3^{K - 1}$; since $\gcd(D, 6) = 1$,
we get $\gcd(d_0, d_1) = 1$. Hence $d_0 d_1 \mid D$, so $d_0 d_1 \le D$ and

$$
q(w^{(0)}) q(w^{(1)}) = \frac{D^2}{d_0 d_1} \ge D.
$$

Choosing $w \in \{w^{(0)}, w^{(1)}\}$ with the larger denominator gives
$q(w) \ge \sqrt{D}$, completing the proof of Clause `(a1)`.

## Proof of Clause (a2): Explicit `(65, 41)` 4-run `(V2)` witness

For $w = 1^6 0 1^9 0 1^{13} 0 1^{13} 0^{21}$, direct exact arithmetic verifies
$n = 65$, $K = 41$, primitivity (unique gap of length $21$),
$D = 2^{65} - 3^{41} = 420491770248316829$, $\gcd(D, \rho(w)) = 1$ (so $q(w) = D$),
`(V2)` at all four odd-run heads, and exact extrema
$H(w) = 83557442191951727649882112 / D > 198{,}000{,}000$ and
$H_{\mathrm{odd}}(w) = 55704961321137228350482465 / D > 132{,}000{,}000$.
Every coordinate of $X_{\mathrm{odd}}$ is odd, so every signed sum of odd
support $r \in \{1, 3, 5\}$ is odd and has $v_2 = 0$. For $r \in \{2, 4, 6\}$,
normalizing the first sign to $+1$ and splitting every ordered support
$i_0 < \dots < i_{r - 1}$ into its first $r/2$ and last $r/2$ indices reduces
exact exhaustive search for all $c \cdot X_{\mathrm{odd}} = 0$ or
$v_2(c \cdot X_{\mathrm{odd}}) \ge M_0$ to a complete meet-in-the-middle
bucket comparison modulo $2^{M_0}$ (checked exhaustively in
[evidence/main.py](evidence/main.py)), certifying zero vanishing sums and exact
maxima $v_2 = 24, 26, 29$ for $r = 2, 4, 6$. Finally,
$2^{24} D < 2 H_{\mathrm{odd}}(w) D < 2 H(w) D$,
$2^{26} D < 4 H_{\mathrm{odd}}(w) D < 4 H(w) D$, and
$2^{29} D < 6 H_{\mathrm{odd}}(w) D < 6 H(w) D$.

## Proof of Clause (b1): Wrap-parity slab equivalence

Since $D = |2^n - 3^K|$ is odd and coprime to $3$, $3$ is invertible modulo
$D$, and $s_i(t) \equiv u_i(t) \equiv t v_i \equiv t\, 2^{E_i} 3^{-i} \pmod D$.
Summing over $0 \le i < K$ gives

$$
D S(t) = \sum_{i = 0}^{K - 1} s_i(t)
\equiv t \sum_{i = 0}^{K - 1} 2^{E_i} 3^{-i}
= t\, 3^{1 - K} \sum_{i = 0}^{K - 1} 3^{K - 1 - i} 2^{E_i}
= t\, 3^{1 - K} \rho(w) \pmod D.
$$

Moreover, $s_i(t) = u_i(t) - D \cdot \mathbf{1}_{u_i(t) > (D - 1)/2}$. Since
$D$ is odd, reducing modulo $2$ gives

$$
D S(t) = \sum_{i = 0}^{K - 1} u_i(t) - D W(t)
\equiv \sum_{i = 0}^{K - 1} (u_i(t) \bmod 2) + W(t) = B(t) + W(t) \pmod 2.
$$

Inside the open slab $|S(t)| < 1$, the integer $D S(t)$ satisfies
$-D < D S(t) < D$, so $S(t) = 0 \iff D \mid D S(t)$. Since $\gcd(D, 3) = 1$,
the congruence gives
$D \mid D S(t) \iff D \mid t \rho(w) \iff (D / \gcd(D, \rho(w))) \mid t \iff q(w) \mid t$.
Thus $S(t) \ne 0 \iff q(w) \nmid t$ inside $|S(t)| < 1$.

For the two explicit witnesses:

- On `23/5` (word `11010`, $n = 5$, $K = 3$, $E = (0, 1, 3)$, $D = 5$,
  $\rho = 23$, $q = 5$, $3^{-1} \equiv 2 \pmod 5$), at $t = 1$ we have
  $(v_0, v_1, v_2) \equiv (1, 4, 2) \pmod 5$, so
  $(s_0(1), s_1(1), s_2(1)) = (1, -1, 2)$, $D S(1) = 2 \ne 0$, $|S(1)| = 2/5 < 1$,
  yet $W(1) = 1$, $B(1) = 1$, and $W(1) + B(1) = 2 \equiv 0 \pmod 2$.
- On the $3x - 1$ cycle through `17` (word `11110111000`, $n = 11$, $K = 7$,
  $\Delta = -139$, $D = 139$, $\rho = 17 \cdot 139 = 2363$, $q = 1$), $q \mid t$
  holds for every $t$, so every multiplier entering $|S(t)| < 1$ forces
  $S(t) = 0$; direct enumeration over $1 \le t \le 138$ counts exactly $74$
  multipliers in the slab, all with $S(t) = 0$.

## Proof of Clause (b2): Best-approximation multi-cut obstruction

Let $p_r / q_r$ be the convergents of $\theta = \log_2 3 = [a_0; a_1, a_2, \dots]$
($p_0/q_0 = 1/1 < \theta$, $p_1/q_1 = 2/1 > \theta$, even indices below
$\theta$, odd indices above $\theta$), and put $\delta_r := p_r - q_r \theta$,
so $\delta_{2m - 1} > 0$ and $\delta_{2m} < 0$. The upper convergents and upper
semiconvergents of $\theta$ are $(p_1, q_1) = (2, 1)$ together with all pairs

$$
(n, K) = (p_{2m - 1} + t p_{2m},\ q_{2m - 1} + t q_{2m})
\qquad (m \ge 1,\ 1 \le t \le a_{2m + 1}),
$$

which satisfy $0 < n - K \theta \le 2 - \theta < 1$ (hence $n = \lceil K \theta \rceil$)
and $\gcd(n, K) = 1$ (since $p_{2m - 1} q_{2m} - q_{2m - 1} p_{2m} = (-1)^{2m} = 1$).

**Claim:** For every integer pair $(n', K')$ with $1 \le K' < K$ and
$n' - K' \theta > 0$, one has $n' - K' \theta > n - K \theta$.

*Proof of Claim.* For $(n, K) = (2, 1)$ the range $1 \le K' < 1$ is empty. For
$m \ge 1$, the pairs $(p_{2m - 1}, q_{2m - 1})$ and $(p_{2m}, q_{2m})$ form a
unimodular $\mathbb{Z}$-basis of $\mathbb{Z}^2$, so write
$(n', K') = u (p_{2m - 1}, q_{2m - 1}) + v (p_{2m}, q_{2m})$ with
$u, v \in \mathbb{Z}$. Then $n' - K' \theta = u \delta_{2m - 1} + v \delta_{2m} > 0$
and $K' = u q_{2m - 1} + v q_{2m} > 0$. Since $q_{2m - 1}, q_{2m}, \delta_{2m - 1} > 0$
and $\delta_{2m} < 0$, we cannot have $u \le 0$ (if $v \ge 0$ then
$u \delta_{2m - 1} + v \delta_{2m} \le 0$; if $v \le 0$ then $K' \le 0$). Thus
$u \ge 1$. Moreover, $K' < K = q_{2m - 1} + t q_{2m}$ gives

$$
(v - t) q_{2m} < -(u - 1) q_{2m - 1} \le 0,
$$

so $v \le t - 1$. Therefore $(u - 1) \delta_{2m - 1} \ge 0$ and
$(v - t) \delta_{2m} \ge -\delta_{2m} > 0$, giving

$$
(n' - K' \theta) - (n - K \theta) = (u - 1) \delta_{2m - 1} + (v - t) \delta_{2m} > 0.
$$

Now suppose for contradiction that $n = \sum_{j = 1}^h n_j$ and
$K = \sum_{j = 1}^h K_j$ with $h \ge 2$, $n_j \in \mathbb{Z}_{\ge 1}$,
$K_j \in \mathbb{Z}_{\ge 0}$, and $2^{n_j} > 3^{K_j}$ (i.e. $n_j - K_j \theta > 0$)
for every $j$. No block can have $K_j = K$: since $h \ge 2$ and all $n_i \ge 1$,
that would force $n_j \le n - 1 < K \theta$ (as $n - K \theta < 1$),
contradicting $2^{n_j} > 3^K$. Hence $0 \le K_j < K$ for every $j$:

- if $K_j = 0$, then $n_j - K_j \theta = n_j \ge 1 > n - K \theta$;
- if $1 \le K_j < K$, then $n_j - K_j \theta > n - K \theta$ by the Claim.

Summing over $j = 1, \dots, h$ gives

$$
n - K \theta = \sum_{j = 1}^h (n_j - K_j \theta) > h (n - K \theta) \ge 2 (n - K \theta),
$$

contradicting $n - K \theta > 0$. Finally, direct continued-fraction expansion
of $\theta = \log_2 3$ confirms that $(27, 17) = \mathrm{semi}(3 + 1)$,
$(46, 29) = \mathrm{semi}(3 + 2)$, $(65, 41) = \mathrm{conv}(5)$,
$(19457, 12276) = \mathrm{semi}(7 + 18)$, and
$(114208327604, 72057431991) = \mathrm{semi}(21 + 1)$ are all upper convergents
or upper semiconvergents of $\theta$.
