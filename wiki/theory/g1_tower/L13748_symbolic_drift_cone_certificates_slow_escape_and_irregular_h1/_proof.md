---
name: theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_proof
desc: |
  Complete proof of L13748: fixed-denominator reciprocal height identity and
  Evertse Theorem 2 symbolic drift exclusion with dim-0.57685... construction,
  expanding-window polynomial annihilator with sharpened exact common orders
  (1,880 / 5,522 bits) and one-site dim-3/5 corollary, nested rational-plateau
  construction for arbitrarily slow rank escape with exact two-coin formula,
  and irregular geometrically growing H1 family with explicit exact-order raw
  shifted pairs.
tags: []
sources: []
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_proof

[[theory/g1_tower/L13748_symbolic_drift_cone_certificates_slow_escape_and_irregular_h1/_index|..]]

***

Throughout, $\alpha := \log_2 3$, $\beta := \alpha - 1$,
$A_t := \alpha \#\{u < t : w_u = 1\} - t$, and `H1` / pd anchor conventions are
those of [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]].
Clauses `(b)`, `(c)`, and `(d)` are completely self-contained (with
opposite-sign-cone transference $H_+/2 \le S_N \le H_+$ from
[[theory/g2_divergence/L13717_opposite_sign_cone_rf_equivalence_and_optimal_rational_prefix_floor/_index|L13717]]
also recalled directly where needed). Clause `(a)` consumes
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2, display (14)]]
(library read status *claims checked; proof not verified*, constant $C > 0$
read in the standard positive sense).

## Proof of Clause (a): Fixed-denominator symbolic drift exclusion and dimension-$0.57685...$ family

### Step 1. Fixed-denominator reciprocal summability and $\log_2 n_t = A_t + O_{n_0, q}(1)$

Let $n_t / q$ ($t \ge 0$) be a positive rational `H1` orbit on a fixed positive
odd denominator $q$ (numerator map $n \mapsto n/2$ when $n$ even,
$n \mapsto (3 n + q)/2$ when $n$ odd). If a numerator repeats ($n_s = n_t$ for
$s < t$), the trajectory becomes periodic; a positive periodic tail has bounded
odd-run depths and recurrent pd times, contradicting `H1`. Hence all numerators
$n_t$ are pairwise distinct positive integers and $n_t \to +\infty$.

For any length $\ell \ge 1$, the $\ell$-letter parity word $w[t, t + \ell)$
uniquely determines $n_t \bmod 2^\ell$: if $n \equiv n' \pmod{2^\ell}$,
inductively each step divides $n - n'$ by $2$ with an odd multiplier ($1$ or
$3$) and preserves parity, while two residues differing by $2^{\ell - 1}$ have
opposite next parities because $q$ is odd. Thus on $1 \le n_t \le 2^\ell$, each
$\ell$-letter word occurs at most once.

Count the indices $t$ with $n_t \in [2^{\ell - 1}, 2^\ell)$:

- **High-odd words ($o > 3 \ell / 5$):** Using the binomial tilt $3/2$, the
  number of binary words of length $\ell$ with $o > 3 \ell / 5$ ones is at most
  $(1 + 3/2)^\ell (3/2)^{-3 \ell / 5} = (5/2)^\ell (3/2)^{-3 \ell / 5} < 2^{39 \ell / 40}$,
  since $5^{40} < 2^{55} 3^{24}$.
- **Low-odd words ($o \le 3 \ell / 5$):** On any such word starting at
  $n_t \le 2^\ell$, the linear part of $n_{t + \ell}$ is
  $3^o n_t / 2^\ell \le 3^o$. Dropping all intervening even contractions from
  the affine injections bounds the carry contribution by
  $(q/2) \sum_{j = 0}^{o - 1} (3/2)^j = q[(3/2)^o - 1]$. Hence
  $n_{t + \ell} \le 3^o + q (3/2)^o \le (1 + q) 3^{3 \ell / 5} < (1 + q) 2^{39 \ell / 40}$,
  since $3^{24} < 2^{39}$. Because the endpoints $n_{t + \ell}$ are distinct
  positive integers, there are at most $(1 + q) 2^{39 \ell / 40}$ such times $t$.

Summing both counts gives at most $(2 + q) 2^{39 \ell / 40}$ orbit times in the
dyadic shell $[2^{\ell - 1}, 2^\ell)$, contributing $O_q(2^{-\ell/40})$ to
$\sum_t 1 / n_t$. Summing over $\ell \ge 1$ yields $\sum_{t \ge 0} 1/n_t < \infty$.
Telescoping $n_{t + 1} / n_t = 1/2$ (even) or $(3/2)(1 + q / (3 n_t))$ (odd)
gives

$$
\log_2 n_t = \log_2 n_0 + A_t + \sum_{u < t:\, w_u = 1} \log_2\!\left(1 + \frac{q}{3 n_u}\right)
= A_t + O_{n_0, q}(1),
$$

whence $A_t \to +\infty$, $\sum_t 2^{-A_t} < \infty$, and
$h_r := \log_2(n_{c_r} + q) = A_{c_r} + O_{n_0, q}(1) \to +\infty$.

### Step 2. Fixed-$k$ Evertse window bound

In shifted coordinates $y_t := n_t + q$, an odd step sends $y \mapsto 3 y / 2$
and an even step sends $y \mapsto (y + q)/2$. At selected pd anchor $c_i$ of
depth $d_i = v_2(y_{c_i})$, write $y_{c_i} = 2^{d_i} m_i$ with $m_i \ge 1$ odd.
After the $d_i$ odd steps, $y_{e_i} = 3^{d_i} m_i$. Across the stretch of
length $G_i = c_{i + 1} - e_i$ with $o_i$ odd letters, composition gives
$y_{c_{i + 1}} = (3^{o_i} y_{e_i} + q U_i) / 2^{G_i}$. Because the stretch
begins with an even exit letter, its first injection contributes an odd term
to the cleared carry while later even letters carry positive powers of $2$;
thus $U_i$ is a positive odd integer. Evaluating the normalized $q = 1$ stretch
starting at $y = 0$, each even step sends $y \mapsto (y + 1)/2 \le \max(1, y)$
and each odd step multiplies by $3/2$, giving $U_i / 2^{G_i} \le (3/2)^{o_i}$,
i.e. $\log_2 U_i \le G_i + \beta o_i$. Setting $K_i := G_i + d_{i + 1}$, the
hop identity reads

$$
2^{K_i} m_{i + 1} = 3^{d_i + o_i} m_i + q U_i.
$$

Fix $k \ge 1$ and compose $k$ consecutive rows from $i = r$ through
$r + k - 1$: writing $K := \sum_{i = r}^{r + k - 1} K_i$ and
$D := \sum_{i = r}^{r + k - 1} (d_i + o_i)$, we obtain $2^K m_{r + k} = x_0 + x_1 + \dots + x_k$
where the $k + 1$ integer coordinates are

$$
x_0 := 3^D m_r, \qquad
x_{i - r + 1} := q U_i \, 2^{\sum_{j = r}^{i - 1} K_j} \, 3^{\sum_{j = i + 1}^{r + k - 1} (d_j + o_j)}
\quad (r \le i < r + k).
$$

Every coordinate is a positive integer, so every nonempty subsum (including the
full sum) is strictly positive (nonzero). Apply
[[../library/evertse_1984_sums_of_s_units/theorem_2|Evertse (1984), Theorem 2, display (14)]]
over $\mathbb{Q}$ with $S = \{\infty, 2, 3\}$, $T = \{2\}$, and dimension index
$k$ (reading $C(k, \varepsilon) > 0$):

- $\max_{0 \le u \le k} |x_u|_2 = |x_0|_2 = 1$ (as $m_r$ is odd), while
  $|x_0 + \dots + x_k|_2 = |2^K m_{r + k}|_2 = 2^{-K}$;
- $\prod_{u = 0}^k \prod_{v \in S} |x_u|_v$ strips every power of $2$ and $3$,
  leaving at most $m_r q^k \prod_{i = r}^{r + k - 1} U_i$;
- $\|x\|_\infty = \max_u |x_u| \le 2^K m_{r + k}$.

Taking base-$2$ logarithms of display (14) yields, for every $\varepsilon > 0$
and some constant $C_1(k, \varepsilon)$ independent of $r$:

$$
K \le \log_2 m_r + \sum_{i = r}^{r + k - 1} \log_2 U_i + k \log_2 q + \varepsilon \log_2(2^K m_{r + k}) + C_1(k, \varepsilon).
$$

Put $L := \sum_{i = r}^{r + k - 1} (K_i - \log_2 U_i)$. On the eventual
positive-clearance tail ($Q_i = 3 d_{i + 1} - 2 G_i > 0$), we have
$G_i < 3 d_{i + 1} / 2$, so $o_i \le G_i < 3 d_{i + 1} / 2$ and
$K_i - \log_2 U_i \ge d_{i + 1} - \beta o_i > (1 - \frac{3}{2}\beta) d_{i + 1} =: c_0 d_{i + 1}$
with $c_0 = 1 - \frac{3}{2}(\alpha - 1) > 0$ (since $3^3 < 2^5$, i.e. $\beta < 2/3$).
Hence $K = \sum (G_i + d_{i + 1}) < \frac{5}{2} \sum d_{i + 1} \le \frac{5}{2 c_0} L$.
From anchor $c_r$ to $c_{r + k}$ there are $d_r + K - d_{r + k}$ steps, and
every step multiplies $y \ge q$ by at most $3/2$, so
$\log_2(2^K m_{r + k}) = \log_2(2^{K - d_{r + k}} y_{c_{r + k}}) \le K - d_{r + k} + \log_2 y_{c_r} + \beta(d_r + K - d_{r + k}) \le \alpha(K + d_r) + \log_2 m_r$.
Adding $d_r - \sum \log_2 U_i$ to Evertse's inequality, substituting
$h_r = d_r + \log_2 m_r$ and $d_r \le h_r$, and absorbing $\varepsilon \alpha \frac{5}{2 c_0} L$
into the left-hand side gives (for small $\varepsilon > 0$):

$$
\left(1 - \frac{5 \alpha \varepsilon}{2 c_0}\right)(d_r + L)
\le (1 + (\alpha + 1) \varepsilon) h_r + k \log_2 q + C_1(k, \varepsilon).
$$

Dividing by $h_r \to \infty$, taking $\limsup_{r \to \infty}$, sending
$\varepsilon \downarrow 0$, and using $h_r / A_{c_r} \to 1$ establishes

$$
\limsup_{r \to \infty} \frac{d_r + \sum_{i = r}^{r + k - 1} (K_i - \log_2 U_i)}{A_{c_r}} \le 1.
$$

Replacing $K_i - \log_2 U_i \ge d_{i + 1} - \beta o_i$ gives the second form.

### Step 3. Comparable-depth consequence and dimension-$0.57685...$ excluded family

If there is $b > 0$ such that for each fixed $k$, eventually
$d_{r + j} \ge b d_r$ ($1 \le j \le k$), then on any subsequence where
$A_{c_r} / d_r \le M < \infty$, the ratio in Step 2 has $\liminf$ at least
$(1 + k b c_0) / M$, contradicting $\le 1$ once $k > (M - 1)/(b c_0)$. Hence
$A_{c_r} / d_r \to +\infty$. Also $c_{r + k} - c_r \le d_r + K \le d_r + \frac{5}{2 c_0} L$
and $A_{c_r} \le \beta c_r$ yield $\sup_k \limsup_r c_{r + k} / c_r < \infty$.

Now fix a bounded jitter bound $|\delta_i| \le J_0$ and $B > 0$, take
$D_i := D_0 + i$ or $D_i := D_0 + \lfloor \log_2(i + 1) \rfloor$,
$d_i := D_i + \delta_i$, $s_i := \lfloor \sqrt{d_{i + 1}} \rfloor$, and
$G_i := \lfloor (3 d_{i + 1} - 6 s_i)/2 \rfloor$. Force both endpoints and all
offsets divisible by $s_i$ in stretch $i$ to be `0`. Prescribe the cumulative
odd count through $c_i$ to be $O_i := \lfloor (c_i + B(D_i - D_0)) / \alpha \rfloor$
(with $c_0 = 0$). Then the required number of ones inside stretch $i$ is
$o_i = O_{i + 1} - O_i - d_i$: since $c_{i + 1} - c_i = d_i + G_i = \frac{5}{2} d_{i + 1} + O(\sqrt{d_{i + 1}})$
and $D_{i + 1} - D_i \in \{0, 1\}$, we have $o_i = p G_i + O_B(\sqrt{d_{i + 1}} + 1)$
where

$$
p := \frac{5 / (2 \alpha) - 1}{3 / 2} \in (0, 1).
$$

The number of free interior sites in stretch $i$ is $G_i - O(\sqrt{d_{i + 1}})$,
so taking $D_0$ sufficiently large makes every stretch feasible. Every stretch
has clearance $Q_i = 3 d_{i + 1} - 2 G_i \in \{6 s_i, 6 s_i + 1\} \to \infty$
and internal odd runs of length $< s_i$ (so $3 a < 3 s_i < Q_i$). Main-anchor
scores strictly decrease by $5 d_i - Q_i > 0$, so every future maximum is
attained at the next main anchor (and within main runs, pd holds iff
$5 a \ge Q_i$), confirming formal `H1`. Yet $A_{c_i} = \alpha O_i - c_i = B(D_i - D_0) + O(1) = O(d_i)$,
contradicting $A_{c_i} / d_i \to +\infty$ since $d_{i + j} / d_i \to 1$. Hence
no tape in this family has a positive rational entrance on any fixed odd
denominator $q$.

For each fixed depth list, stretch $i$ admits
$\binom{G_i - O(\sqrt{d_{i + 1}})}{(p + o(1)) G_i} = 2^{G_i (H_2(p) + o(1))}$
legal fillings. Because $G_i / (d_i + G_i) \to 3/5$ and each single piece has
length $o(c_i)$, covering by complete-piece cylinders bounds the Hausdorff
dimension above by $\frac{3}{5} H_2(p)$. Placing the product measure of
independent uniform choices over legal fillings of each completed stretch bounds
every partial cylinder's mass by the mass of its last completed prefix
($2^{-(3/5 H_2(p) - o(1)) N}$), yielding the matching lower bound by the mass
distribution principle. Certified $256$-bit `flint.arb` and exact rational
evaluation gives $\frac{3}{5} H_2(p) \in (0.5768506779, 0.5768506780)$.

## Proof of Clause (b): Expanding positive-cone valuation certificates and one-site corollary

### Step 1. Shifted affine recurrence and inverse geometric modes

Let $Y := n + q$ ($q$ odd). Across piece $i$, the odd run $1^{D + h i}$
multiplies $Y$ by $(3/2)^{D + h i}$, the zero run $0^{G + j i}$ sends $Y$ to
$2^{-G - j i} Y + (1 - 2^{-G - j i}) q$, and the suffix $W$ (empty or ending
in `0`, length $w = |W|$, odd count $o = \#1(W)$) acts as $Y \mapsto u Y + v q$
with $u = 3^o / 2^w > 0$ and $v \ge 0$. Composing gives

$$
Y_{i + 1} = a b^i Y_i + q\bigl[u + v - u \, 2^{-G - j i}\bigr],
\qquad a := \frac{3^{D + o}}{2^{D + G + w}},
\qquad b := \frac{3^h}{2^\ell} > 1,
$$

where the toll bracket $u(1 - 2^{-G - j i}) + v$ is strictly positive even for
$W = \emptyset$ ($u = 1, v = 0, G \ge 1$). Iterating backwards $m$ hops from
$i$ to $i + m$ writes $Y_i = R_i - \sum_{k = 1}^m (\text{toll terms})$, where

$$
R_i := a^{-m} b^{-m i - \binom{m}{2}} Y_{i + m},
$$

and each toll term is a constant (independent of $i$, carrying $q$) times
$(2^{-e} b^{-k})^i$ for $1 \le k \le m$ and $e \in \{0, j\}$ (from multiplying
the first $k$ inverse slopes $a^{-k} b^{-k i - \binom{k}{2}}$ by the toll
evaluated at $i + k - 1$).

### Step 2. Polynomial annihilation and exact $2$-adic valuation floor

Let $\mathcal{E} := \{0\}$ if $j = 0$ ($s = 1$) and $\mathcal{E} := \{0, j\}$
if $j > 0$ ($s = 2$). For each $(k, e) \in \{1, \dots, m\} \times \mathcal{E}$,
$2^{\ell k - e} / 3^{h k} = 2^{-e} b^{-k}$ (with $\ell k - e \ge \ell - j = h \ge 1$).
Define the integer polynomial of degree $s m$:

$$
P(X) := \prod_{k = 1}^m \prod_{e \in \mathcal{E}} (3^{h k} X - 2^{\ell k - e}) = \sum_{u = 0}^{s m} P_u X^u.
$$

With $E$ denoting forward shift in hop index, $P(E)$ annihilates every toll
mode $(2^{-e} b^{-k})^i$. Putting $J := m$ and $F := P(E) Y_J = P(E) R_J$ uses
endpoints up to $Y_{J + s m + m} = Y_{(s + 2) m}$, all within the prescribed
window. Set $L_0 := D + G + w$ and
$T_0 := \sum_{k = 1}^m \sum_{e \in \mathcal{E}} (\ell k - e)$.

For each $0 \le u \le s m$, forming $P_u$ chooses $u$ leading $3^{h k}$ terms
in place of $-2^{\ell k - e}$ terms; each replacement removes at most $\ell m$
powers of $2$, so $v_2(P_u) \ge T_0 - u \ell m$. On any compatible integer
representative following the cylinder, $Y_{J + u + m}$ is an integer, so
$v_2(R_{J + u}) \ge m L_0 + \ell\bigl(m(J + u) + \binom{m}{2}\bigr)$ (all
powers of $3$ are $2$-adic units). Adding the two bounds cancels $u \ell m$
identically, so the ultrametric inequality gives

$$
v_2(F) \ge \nu := m L_0 + \ell\left(m J + \binom{m}{2}\right) + T_0.
$$

### Step 3. Positivity of both coefficients, certificate normalization, and quadratic gain

Write $F = A' n + B' q$ with dyadic rational coefficients $A', B'$. Evaluate
the formal affine rows independently on $(n, q) = (1, 0)$ and $(n, q) = (0, 1)$:
both keep $Y > 0$ across any history and satisfy $Y_{i + 1} \ge a b^i Y_i \ge a b^J Y_i$
for $i \ge J$. Every root $2^{\ell k - e} / 3^{h k}$ of $P$ lies in $(0, 1)$,
so relative to the positive leading term $P_{s m} Y_{J + s m}$, the sum of the
magnitudes of all lower-order terms is at most
$(1 + (a b^J)^{-1})^{s m} - 1$. Since $\log_2(a b^J) = \sigma m + O(D + G + w)$,
for $D + G + w = o(m)$ (or fixed $D, G, w$ and large $m$) this relative sum is
$o(1) < 1$, forcing BOTH $A' > 0$ and $B' > 0$.

Let $t := c_{J + s m}$ be the total shortcut time through anchor $J + s m$
(including history length $b_0$). Clearing denominators produces positive
integers $A := 2^t A'$, $B := 2^t B'$. Testing both matching integer
representatives $(n, q) = (r_N, 1)$ and $(r_N + 2^N, 1)$ gives
$2^{t + \nu} \mid A r_N + B$ and $2^{t + \nu} \mid A(r_N + 2^N) + B$:

- if $t + \nu \le N$, multiply $(A, B)$ by $2^{N - t - \nu}$;
- if $t + \nu > N$, subtracting the two congruences gives
  $2^{t + \nu - N} \mid A$ and hence $2^{t + \nu - N} \mid B$, so divide
  $(A, B)$ by $2^{t + \nu - N}$.

In both cases we obtain a positive integer congruence pair modulo $2^N$ with
certified discount $S_N \ge 2^\nu / (A' + B')$.

To bound $A' + B' = F(1, 1)$, note
$\|P\|_1 = \prod_{k, e} (3^{h k} + 2^{\ell k - e}) \le 2^{s m} 3^{h s m(m + 1)/2}$.
On $(n, q) = (1, 1)$, before the window $\log_2 Y_0 \le 1 + \beta b_0$.
Unfolding $Y_i$ through $I := (1 + s) m$ hops gives at most $I + 1$ summands,
each bounded by the history or a toll of height $O(1 + w)$ times a product of
suffix slopes whose log-sum is at most $\frac{1}{2} \sigma I^2 + O((1 + D + G + w) m)$.
Moreover $T_0 - \log_2 \|P\|_1 \ge -\frac{1}{2} s \sigma m^2 - O_{h, j}(m)$,
while $\nu - T_0$ supplies $\ell(m^2 + \binom{m}{2}) = \frac{3}{2} \ell m^2 + O(m)$.
Subtracting gives $\Gamma = \frac{3}{2} \ell - \frac{1}{2}(s + (1 + s)^2) \sigma$
and $\log_2 S_N \ge \Gamma m^2 - \beta b_0 - O_{h, j}((1 + D + G + w) m + \log(m + 1))$.
Positivity of $\sigma$ and $\Gamma$ is equivalent to
$11 \alpha / 14 - 1 < j/h < \alpha - 1$ for $j > 0$ ($s = 2$) and $\beta < 3/5$
for $j = 0$ ($s = 1$).

### Step 4. Exact sharpened valuations (`1,880` and `5,522` bits) at $(64, 24, 2, 1, \mathtt{010})$

At $(D, G, h, j, W) = (64, 24, 2, 1, \mathtt{010})$ ($b_0 = 0, s = 2, \ell = 3, L_0 = 91$),
for $m \in \{16, 32\}$ put $I = 3 m$, $t = 91 I + 3 \binom{I}{2}$, and
$T_0 = \sum_{k = 1}^m (6 k - 1) = m(3 m + 2)$ ($T_0 = 800, 3136$; $t = 7752, 22416$;
$\nu = 3384, 10608$; $N = 11872, 36032$).

- **A priori theorem discounts:** On $(1, 1)$, the leading toll-free term is
  $B_* := 2 \cdot 3^{2 m(m + 1) + 65 I + 2 \binom{I}{2}} / 2^t$, with
  $a = 3^{65}/2^{91} > 4096$, $a b^m > 2^{14}$ ($m = 16$) and $> 2^{15}$
  ($m = 32$), yielding $255/256 < F(1, 1) / B_* < 257/256$ and
  $\lfloor \log_2(2^\nu / F(1, 1)) \rfloor = 1752$ ($m = 16$) and $5330$
  ($m = 32$).
- **Exact common order sharpening (`1,880` and `5,522` bits):** Consider the
  exact valuation of each summand $P_u R_{m + u}$ ($0 \le u \le 2 m$) in
  $F = \sum_{u = 0}^{2 m} P_u R_{m + u}$ on any compatible integer representative.
  For $0 \le u < 2 m$, the endpoint $Y_{2 m + u}$ begins the prescribed odd run
  of depth $d_{2 m + u} = 64 + 2(2 m + u)$, so $v_2(Y_{2 m + u}) = d_{2 m + u}$
  strictly (not merely $\ge 0$!). At $u = 0$, $v_2(P_0) = T_0$ exactly and
  $v_2(P_0 R_m) = \nu + d_{2 m}$ exactly ($d_{32} = 128$, $d_{64} = 192$). For
  every $0 < u < 2 m$, $v_2(P_u R_{m + u}) \ge \nu + d_{2 m + u} > \nu + d_{2 m}$.
  At $u = 2 m$, the leading coefficient $P_{2 m}$ is odd, so its surplus over
  the lower bound $T_0 - 2 m \cdot 3 m$ is $6 m^2 - T_0 = 736$ ($m = 16$) and
  $3008$ ($m = 32$), both strictly exceeding $d_{2 m}$. By the strict
  ultrametric principle, the unique lowest term $u = 0$ fixes the EXACT common
  order $E_* = t + \nu + d_{2 m}$ on every integer representative:
  $E_* = 11{,}136 + 128 = 11{,}264$ ($m = 16$) and
  $E_* = 33{,}024 + 192 = 33{,}216$ ($m = 32$). Scaling the exact same explicit
  row $(A, B)$ by $2^{N - E_*}$ raises the certified floors by $d_{2 m}$ bits
  to **$1{,}752 + 128 = 1{,}880$ bits** ($m = 16$) and
  **$5{,}330 + 192 = 5{,}522$ bits** ($m = 32$), verified independently by
  literal-word reconstruction in `evidence/main.py`.

### Step 5. One-site adaptive corollary

At any controllable parity site after $t$ known letters, at most one reduced
positive fraction $p/v$ with $p + v \le 2^{t/2}$ can match the length-$t$
prefix: two distinct such fractions would have nonzero determinant
$p v' - p' v$ divisible by $2^t$ yet strictly smaller in magnitude than
$(p + v)(p' + v') \le 2^t$. Prescribe the next parity bit opposite that unique
fraction's prediction (or arbitrarily if none exists). If controllable sites
have successive spacings $o(t)$, then at precision $u$, the preceding decision
was at $t = u - o(u)$, so every compatible primitive positive rational has
height $> 2^{u/2 - o(u)}$. For any positive-cone pair $(p, v)$ at precision $N$,
strip its common power $2^j$: axes cost $\ge 2^N$; if $j < N$ then oddness of
$r_N$ forces both reduced coordinates odd, and removing their odd gcd leaves a
primitive positive rational matching $N - j$ bits, costing at least
$2^{j + (N - j)/2 - o(N)}$ (with bounded $N - j$ costing $2^{N - O(1)}$).
By $H_+/2 \le S_N$, $\log_2 S_N \ge N/2 - o(N)$ eventually at every precision.
On the guarded `H1` mask $i + 256 \le d_i \le 2(i + 256)$,
$w_i = 6 \lfloor \sqrt{i + 256} \rfloor$ using the free gap site at offset $1$,
spacings are $O(\sqrt{N})$ and the total constrained sites are $o(N)$, giving
$\log_2 S_N \ge N/2 - O(\sqrt{N})$ on a family of parity Hausdorff dimension
$3/5$.

## Proof of Clause (c): Adversarial plateau construction and exact two-coin formula

### Step 1. Exact two-coin formula and post-mismatch bound

Let a reduced positive rational $n/q$ ($q$ odd, $\gcd(n, q) = 1$) match
precision $N$, with $M := 2^N$, $A := \max(n, q)$, $B := \min(n, q)$, and
$M > A^2$. Any nonnegative integer pair $(a, b) \ne (0, 0)$ with
$a r_N + b \equiv 0 \pmod M$ satisfies $a n + b q = k M$ for an integer
$k \ge 1$. For $k \ge 2$, $a + b \ge (a n + b q)/A \ge 2 M / A$. For $k = 1$,
minimizing $a + b = (M + (A - B) \min\text{-coin count}) / A$ over nonnegative
representations of $M$ by coins $A, B$ selects the unique $u \in [0, A)$
solving $B u \equiv M \pmod A$ ($u = 0$ if $A = 1$, where $A = B$ forces
$A = B = 1$), attaining $H_-(N) = (M + (A - B) u) / A < 2 M / A$. For $H_+(N)$,
if $M > (n + q)^2$, any pair $(p, v)$ nonparallel to $(n, q)$ has nonzero
determinant divisible by $M$, so $M \le |p q - v n| \le (n + q)(p + v)$ gives
$p + v \ge M / (n + q) > n + q$, proving $H_+(N) = n + q$. If another tape
first disagrees with $n/q$ at bit $L$, then at $N = L + s$ ($s \ge 1$) any
parallel vector pays at least $2^s(n + q)$ while any nonparallel vector has
nonzero determinant divisible by $2^L$, paying at least $2^L / A$.

### Step 2. Nested rational-plateau construction for arbitrarily slow escape

For any integer $d \ge 80$, set $g := \lceil \beta d \rceil$. By irrationality
of $\log_2 3$, $3^d < 2^{d + g} < 2 \cdot 3^d$, so the periodic tile $1^d 0^g$
has positive odd-denominator fixed point
$x_* := (3^d - 2^d) / (2^{d + g} - 3^d) > 1 - (2/3)^d > 0$ (whose affine
fixed-point congruence reproduces the entire tile periodically).

Build the tape in stages $j = 0, 1, 2, \dots$ of strictly increasing depths
$d^{(j)} \ge 80$. Stage $0$ uses finitely many copies of $1^{80} 0^{47}$. Given
a built prefix of length $b$ and odd count $o$ ending just before the even exit
of its last run of depth $d_{\mathrm{old}}$ with ordinary affine map
$x \mapsto (3^o x + C)/2^b$, choose $d = d^{(j)}$ large enough that with
$G := \lfloor (3 d - 2 d_{\mathrm{old}})/2 \rfloor \ge 1$:
1. $x^{(j)} := (2^{b + G} x_* - C) / 3^o > 0$ (reduced odd denominator);
2. $2^{b + G} > 2^j (3^o + C)$.

Appending $0^G$ followed by $R_j$ repetitions of $1^d 0^{\lceil \beta d \rceil}$
is shadowed at every step by the single positive rational $x^{(j)} = n_j / q_j$,
which matches through the entire stage! For every matching exit precision $N$
in this plateau, $a n_j + b' q_j \ge 2^N$ yields $S_N \le \max(n_j, q_j)$
independently of $R_j$. Because $f$ is unbounded, choose $R_j$ large enough
that the final anchor rank $k_j$ of stage $j$ satisfies $f(k_j) > \max(n_j, q_j)$
(and the second half of the stage has length at least $1$). The subsequent
stage begins with a zero gap of length $\ge 1$, preserving the first even
letter at exit $e_{k_j}$ and hence keeping $S_{e_{k_j} + 1} \le \max(n_j, q_j) < f(k_j)$.

At the end of each transition zero gap $0^G$, the nonnegative pair $(3^o, C)$
obeys $3^o r_{b + G} + C \equiv 0 \pmod{2^{b + G}}$, certifying
$S_{b + G} \ge 2^{b + G} / (3^o + C) > 2^j$. Because $S_N \le H_+(N)$, $H_+$
is unbounded; by nestedness $H_+$ is nondecreasing, so $H_+(N) \to +\infty$,
and $S_N \ge H_+(N) / 2$ forces $S_N \to +\infty$ along ALL precisions $N$.

Finally, check `H1`: interior clearances are
$3 d - 2 \lceil \beta d \rceil \ge (3 - 2 \beta) d - 2 > 0$ (strictly below
$5 d$ and tending to $+\infty$), transition clearances are $2 d_{\mathrm{old}}$
or $2 d_{\mathrm{old}} + 1 \in (0, 5 d_{\mathrm{old}})$, and all stretches are
all-zero (no internal odd runs). Hence main-anchor scores strictly decrease,
every exit maximum is attained at the next main anchor, and every pd run depth
tends to $+\infty$ by the $5 a \ge Q_i$ test of `L577`.

## Proof of Clause (d): Irregular geometrically growing `H1` family

Let $d_0 \ge 64$, with integers $d_i, G_i, o_i$ satisfying
$\frac{8}{5} d_i \le d_{i + 1} \le \frac{13}{8} d_i$,
$1 \le G_i \le \frac{29}{50} d_i$, and $o_i \le \frac{3}{5} G_i$, each stretch
beginning and ending in `0`. Note that for every $d_i \ge 64$, the interval
$[8 d_i / 5, 13 d_i / 8]$ has width $d_i / 40 \ge 8/5 > 1$, so it always
contains at least one integer, and $d_i \to +\infty$ geometrically.

1. **Formal `H1` and nonperiodicity.** The exit clearance obeys
   $Q_i = 3 d_{i + 1} - 2 G_i \le \frac{39}{8} d_i - 2 < 5 d_i$ and
   $Q_i \ge \left(\frac{24}{5} - \frac{58}{50}\right) d_i = \frac{182}{50} d_i > 3 G_i$.
   Hence every interior stretch run (even with all ones clustered) has score
   at most $3 G_i < Q_i$ and loses to the next main anchor. Main-anchor scores
   strictly decrease by $5 d_i - Q_i > 0$, so every exit maximum is attained at
   the next main anchor, within-run pd is $5 a \ge Q_i$, and $Q_i \to +\infty$.
   Unbounded depths with recurring zero stretches preclude eventual periodicity.
2. **Height bound on raw shifted prefix pairs.** In shifted coordinates
   $U_t := x_t + 1$, a `1` multiplies by $3/2$ and a `0` sends
   $U \mapsto (U + 1)/2$. Tracking the cleared affine relation
   $3^{D_t} U_0 + C_t^+ = 2^t U_t$ ($D_t := \#\{u < t : w_u = 1\}$), each `1`
   multiplies the row by $3$ and each `0` at time $j$ adds $2^j$, giving
   $C_i^+ = C_i - 3^{D_i} + 2^{c_i}$ and

   $$
   \frac{C_i^+}{3^{D_i}} = \sum_{j < c_i:\, w_j = 0} \frac{2^j}{3^{D_j}} = \sum_{j < c_i:\, w_j = 0} 2^{S_j},
   \qquad S_j := j - \alpha D_j.
   $$

   We prove $S_j \le 0$ for all $j \ge 0$ by induction across blocks: $S_0 = 0$;
   across main run $i$, $S$ drops by $\beta d_i$; across any prefix of stretch
   $i$, $S$ increases by at most $G_i \le \frac{29}{50} d_i < \beta d_i$ (as
   $2^{79} < 3^{50}$). Hence $S_j \le 0$ everywhere, every summand is $\le 1$,
   and $0 < C_i^+ \le c_i 3^{D_i}$ for all $i \ge 1$. Putting
   $(b_i, p_i) := (3^{D_i}, -C_i^+)$, both coordinates are nonzero for
   $i \ge 1$ and $H(b_i, p_i) := \max(|b_i|, |p_i|) \le (1 + c_i) 3^{D_i}$.
3. **Exact $2$-adic valuation and divergent surplus.** At anchor $c_i$, the
   next $d_i$ letters are `1` followed by a `0` at $e_i = c_i + d_i$, so
   $U_{c_i} = x_{c_i} + 1 = 2^{d_i} m_i$ with $m_i \in \mathbb{Z}_2^\times$ odd.
   Therefore $b_i U - p_i = 3^{D_i} U + C_i^+ = 2^{c_i + d_i} m_i$ has exact
   valuation $v_2(b_i U - p_i) = N_i := c_i + d_i$. Expanding
   $N_i - \alpha D_i$:

   $$
   N_i - \alpha D_i = d_i - \beta \sum_{h = 0}^{i - 1} d_h + \sum_{h = 0}^{i - 1} (G_h - \alpha o_h).
   $$

   Because $o_h \le \frac{3}{5} G_h$ and $\frac{3}{5} \alpha < 1$ (since
   $3^3 < 2^5$), every term $G_h - \alpha o_h \ge 0$. From
   $d_{h + 1} \ge \frac{8}{5} d_h$, we have
   $\sum_{h = 0}^{i - 1} d_h \le d_i \sum_{s \ge 1} (5/8)^s = \frac{5}{3} d_i$,
   and $c_i = \sum_{h < i} (d_h + G_h) \le \frac{79}{50} \cdot \frac{5}{3} d_i = O(d_i)$.
   Combining with $\log_2 H(b_i, p_i) \le \alpha D_i + \log_2(1 + c_i)$ gives

   $$
   N_i - \log_2 \max(|b_i|, |p_i|)
   \ge \left(1 - \frac{5}{3}(\alpha - 1)\right) d_i - \log_2(1 + c_i).
   $$

   Since $3^5 = 243 < 256 = 2^8$, $\alpha < 8/5$, so
   $1 - \frac{5}{3}(\alpha - 1) > 0$, and the right-hand side diverges to
   $+\infty$.
4. **Exclusion of every signed rational entrance.** Suppose $U = P/Q$ for some
   integers $P, Q$ with $Q > 0$ odd. Because $v_2(b_i U - p_i) = N_i < \infty$,
   the integer $b_i P - p_i Q = Q (b_i U - p_i)$ is NONZERO and divisible by
   $2^{N_i}$, forcing
   $2^{N_i} \le |b_i P - p_i Q| \le (|P| + Q) \max(|b_i|, |p_i|)$, hence
   $N_i - \log_2 \max(|b_i|, |p_i|) \le \log_2(|P| + Q)$, contradicting
   divergence as $i \to \infty$. Thus $U$ is irrational in $\mathbb{Z}_2$.
