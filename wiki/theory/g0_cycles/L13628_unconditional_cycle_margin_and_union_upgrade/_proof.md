---
name: theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_proof
desc: |
  Proof of L13628: self-contained mod-2^16 affine descent sieve on
  1 <= x < 2^24, exact K >= 12276 floor, sub-dyadic 3q-grid class-count
  and absorbing-barrier DP recursion up to 3 * 2^460 with L13496(a)
  tail 25/2^20, and bijective orbit-charging lift of L13583 to the union
  P of all nontrivial cycles.
tags: []
sources: []
created: 2026-12-07T10:45:41Z
updated: 2026-12-07T10:45:41Z
---

# theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_proof

[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|..]]

***

This page proves
[[theory/g0_cycles/L13628_unconditional_cycle_margin_and_union_upgrade/_index|L13628]].
Part 1 consumes only
[[theory/g0_cycles/L13496_collective_cycle_margin/_index|L13496]]
(tier 1, Lemmas 2.1, 2.2, 4.1 and Clause (a)), with zero external
computation hypotheses for `(1a)`. Part 2 additionally consumes
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
Clause (c) and
[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]].

## 1. Proof of Part 1 (mod-$2^{16}$ sieve and $3q$-grid absorbing-barrier certificate)

### 1.1 Exact self-contained verification of $1 \le x < 2^{24}$

Fix $K_{\mathrm{sv}} = 16$ ($2^{16} = 65536$). Direct exact integer
iteration (`evidence/main.py`) confirms that every integer
$1 \le x < 2^{16}$ reaches $1$ under $T$. For each residue
$r \in \{0, \dots, 2^{16} - 1\}$ and every integer $m \ge 1$, the first
$t \le 16$ steps of $T$ on $x = 2^{16} m + r$ follow the same parity
word as $r$ (by `L13496` Lemma 2.1) and take the exact affine form

$$
T^t(2^{16} m + r) = 3^{o_t} 2^{16 - t} m + T^t(r),
$$

where $o_t$ is the number of odd steps among the first $t$ iterates of
$r$. Whenever $3^{o_t} < 2^t$ and
$3^{o_t} 2^{16 - t} + T^t(r) < 2^{16} + r$, subtracting
$(2^{16} - 3^{o_t} 2^{16 - t})(m - 1) \ge 0$ yields
$T^t(2^{16} m + r) < 2^{16} m + r$ for **all** $m \ge 1$. This affine
criterion eliminates $63422$ of the $65536$ residue classes ($96.77\%$),
leaving $2114$ surviving classes. Checking every surviving integer
$x = 2^{16} m + r$ ($1 \le m \le 255$, $539070$ starts) directly in
`evidence/main.py` confirms $T^t(x) < x$ for some $t \ge 1$. By strong
induction on $x$, every integer $1 \le x < 2^{24}$ reaches $1$ under
$T$. Since $T^{24}(2^{24}) = 1$, no point of a nontrivial positive cycle
lies in $[1, 2^{24}]$, i.e., $P \cap [1, 2^{24}] = \emptyset$.

### 1.2 Unconditional floor $K \ge 12276$

By `L13496` Lemma 4.1(i), any nontrivial positive cycle $C$ with least
period $n$, $K$ odd points, and minimum $z_C > 2^{24}$ satisfies

$$
0 < \eta_C = \sum_{x \in C_{\mathrm{odd}}} \log_2\!\left(1 + \frac{1}{3x}\right) < \frac{K}{3 z_C \ln 2} < \frac{K}{3 \cdot 2^{24} \ln 2},
$$

so $(n - K\theta)/K < \frac{1}{3 \cdot 2^{24} \ln 2} = 2.86637... \times 10^{-8}$.
For every integer $1 \le K \le 12275$, any integer
$n \ge \lceil K\theta \rceil + 1$ gives $(n - K\theta)/K > 1/12275$,
while certified 256-bit ball evaluation at $n = \lceil K\theta \rceil$
(`evidence/main.py`) establishes

$$
\min_{1 \le K \le 12275} \frac{\lceil K\theta \rceil - K\theta}{K} = 3.48054995... \times 10^{-8} > \frac{1}{3 \cdot 2^{24} \ln 2}
$$

(attained at $K = 11611$). Therefore $K \ge 12276$.

### 1.3 Sub-dyadic $3q$-grid lemma with absorbing barrier

Suppose $P \cap [1, 2^f] = \emptyset$ ($f \in \{24, 68, 71\}$). For any
odd multiple of $3$, $M = 3q$ ($q \ge 1$), and any integer $j \ge 1$,
put $V = M \cdot 2^j$.

- **Class count.** Every residue class $r \in \{1, \dots, 2^j\}$ modulo
  $2^j$ meets $[1, 3q \cdot 2^j]$ in the $3q$ integers $r + i \cdot 2^j$
  ($0 \le i < 3q$). Partitioning into $q$ consecutive triples and using
  $\gcd(2^j, 3) = 1$, exactly one element of each triple is divisible by
  $3$ (and hence lies outside $P$, as no element of a positive cycle is
  a multiple of $3$). Thus each residue class modulo $2^j$ holds at most
  $2q = 2(M/3)$ elements of $P \cap [1, V]$.
- **Absorbing-barrier survival count.** By `L13496` Lemma 2.2, for every
  $x \in [1, M \cdot 2^j]$ and every $1 \le t \le j$ with $o = o_t(x)$
  odd steps, $2^t T^t(x) = 3^o x + c_t < 3^o(M \cdot 2^j + 2^{t - o})$,
  i.e., $2^o T^t(x) < 3^o(M \cdot 2^{j - t + o} + 1)$. Let
  $m(M, j, t; f)$ be the least integer $o \ge 0$ such that
  $3^o(M \cdot 2^{j - t + o} + 1) > 2^{f + o}$. Every
  $x \in P \cap [1, V]$ has $T^t(x) \in P$, hence $T^t(x) > 2^f$,
  forcing $o_t(x) \ge m(M, j, t; f)$ for all $1 \le t \le j$.
- **Grid recursion.** Let $S(M, j, f; o)$ denote the exact number of
  binary words $w \in \{0, 1\}^j$ with $o$ ones whose prefix sums $o_t$
  satisfy $o_t \ge m(M, j, t; f)$ for all $1 \le t \le j$ (computed by
  exact integer dynamic programming when $j \le f + 80$, and
  upper-bounded by $\binom{j}{o}$ when $j > f + 80$). For any earlier
  grid point $V' = M' \cdot 2^{j'} < V$, let $o_*(V, V')$ be the least
  $o \ge 0$ with $3^o(M \cdot 2^o + 1) > M' \cdot 2^{j' + o}$.
  Splitting $P \cap [1, V]$ into $\{T^j(x) \le V'\}$ (mapped injectively
  by $T^j$ into $P \cap [1, V']$) and $\{T^j(x) > V'\}$ (forcing
  $o_j(x) \ge o_*(V, V')$ and barrier survival) yields, by Terras's
  bijection modulo $2^j$ (`L13496` Lemma 2.1),

$$
F(V) \le F(V') + 2q \sum_{o = o_*(V, V')}^{j} S(M, j, f; o).
$$

### 1.4 Exact rational certificate and tail

Form the 8-multiplier sub-dyadic grid $V_k = M \cdot 2^{\mathrm{sh}}$
over $M \in \{3, 9, 15, 21, 27, 33, 39, 45\}$ and octaves
$6 \le j \le 460$, sorted in ascending order (with largest point
$V_{\max} = 3 \cdot 2^{460}$). Setting $B(V_k) = 0$ for $V_k \le 2^f$
and minimizing the recursion above over the preceding $32$ grid points
gives $F(V_k) \le B(V_k)$ by induction. By Abel summation,

$$
\sum_{x \in P} \frac{1}{x} = \int_{2^f}^{\infty} \frac{F(V)}{V^2}\, dV \le \sum_{V_k > 2^f} B(V_k)\!\left(\frac{1}{\max(2^f, V_{k-1})} - \frac{1}{V_k}\right) + \int_{V_{\max}}^{\infty} \frac{F(V)}{V^2}\, dV.
$$

The finite sum is evaluated in exact Python `Fraction` arithmetic by two
independent constructions (bisection vs. linear search for `min_o`,
verified to agree identically in `evidence/main.py`). The tail
$V \ge V_{\max} = 3 \cdot 2^{460} > 2^{460}$ is bounded via `L13496`
Clause (a) ($F(V) \le 10 V^{19/20}$) by

$$
\int_{V_{\max}}^{\infty} 10 V^{-21/20}\, dV = 200 V_{\max}^{-1/20} < 200 \cdot 2^{-23} = \frac{25}{2^{20}} < 2.385 \times 10^{-5}.
$$

Applying `L13496` Lemma 4.1(iv)
($\sum_C \eta_C \le \frac{1}{4\ln 2}\sum_{x \in P} 1/x$, valid also when
$P = \emptyset$) yields:

- **$f = 24$ (unconditional):**
  $\sum_{x \in P} 1/x < 2.75190 < 4\ln 2 \implies \sum_C \eta_C \le \frac{1}{4\ln 2}\sum_{x \in P} 1/x < 0.99254 < 1$,
  so every nontrivial positive cycle has $0 < n - K\theta < 1$, i.e.,
  $n = \lceil K\theta \rceil$.
- **$f = 68$ (under `(H68)`):**
  $\sum_{x \in P} 1/x < 0.41840 \implies \sum_C \eta_C < 0.15091 < 4/25 < 1/6$.
- **$f = 71$ (under `(H71)`):**
  $\sum_{x \in P} 1/x < 0.37050 \implies \sum_C \eta_C < 0.13363 < 1/7$.

## 2. Proof of Part 2 (unconditional `L13583` union-of-cycles upgrade)

Fix the certified parameters of
[[theory/g2_divergence/L13583_unconditional_occupation_exponent_9273/_index|L13583]]:
$L = 87/50$, $p_0 = 63092/100000$, $e = 10^{-6}$,
$\nu = L(\bar{R} + e) = 46363840400337/50000000000000 < \beta = 9273/10000$,
$\rho_0 = 1 - L(1 - \bar{\alpha} p_0) \in (9/10, 1)$, and threshold
$h_0 \ge 1$ from `L13533` Clause (c) such that
$\#\{x \in [0, 2^h) : a_q(x) \ge p_0 q\} \le 2^{\nu h}$ for all
$h \ge h_0$ (with $q := \lfloor L h \rfloor$).

- **Clause (2a).** Put $N_P(h) := \#(P \cap [1, 2^h)) \le 2^h$ and
  $h' := \lceil \rho_0 h \rceil + 2$. For any $h \ge h_0$, partition
  $P \cap [1, 2^h)$ into:
  1. *High-density ($a_q(x) \ge p_0 q$):* subset of
     $\{n \in [0, 2^h) : a_q(n) \ge p_0 q\}$, of cardinality at most
     $2^{\nu h}$.
  2. *Low-density ($a_q(x) < p_0 q$):* if some odd iterate $T^r(x)$
     ($0 \le r < q$) lies below $2^{9h/10}$, put
     $y := T^r(x) \in P \cap [1, 2^{h'})$ for the least such $r$;
     otherwise the low-density drop bound of `L13583` gives
     $y := T^q(x) < 2^{\rho_0 h + 2} \le 2^{h'}$, so
     $y \in P \cap [1, 2^{h'})$. Because $T : P \to P$ is a bijection
     (every cycle is mapped onto itself by $T$), each
     $y \in P \cap [1, 2^{h'})$ has a unique preimage $T^{-r}(y) \in P$
     for each $0 \le r \le q$, and hence is selected at most $q + 1$
     times. Thus the low-density class has cardinality at most
     $(q + 1) N_P(h')$.

  Hence $N_P(h) \le (q + 1) N_P(h') + 2^{\nu h}$ for all $h \ge h_0$.
  Since $\rho_0 < 1$ and $\nu < \beta$, choose $h_1 \ge \max(h_0, 1)$ so
  that $h' < h$, $(q + 1) 2^{\beta(h' - h)} \le 1/2$, and
  $2^{(\nu - \beta) h} \le 1/2$ for all $h \ge h_1$. Strong induction
  with $C_0 := 2^{(1 - \beta) h_1} \ge 1$ gives
  $N_P(h) \le C_0 2^{\beta h}$ for all integers $h \ge 0$, whence
  $F(V) \le C_1 V^\beta$ with $C_1 := 2^\beta C_0 \ge 1$ for every real
  $V \ge 1$.

- **Clause (2b).** By `L13496` Lemma 4.1(iv) and Tonelli's theorem,

$$
\sum_{z_C \ge Z} \eta_C \le \frac{1}{4\ln 2}\sum_{\substack{x \in P \\ x \ge Z}} \frac{1}{x} \le \frac{1}{4\ln 2} \int_Z^{\infty} C_1 V^{\beta - 2}\, dV = \frac{C_1}{4\eta\ln 2} Z^{-\eta} = \frac{2500\, C_1}{727 \ln 2} Z^{-727/10000}.
$$

- **Clause (2c).** Let $C$ be a flat nontrivial cycle with $K$ odd
  points, $m$ maximal odd runs, run starts $z_1, \dots, z_m$, and least
  run start $z = z_C$. Flatness gives $z_i \le m z$, so
  $m \le F(m z) \le C_1 (m z)^\beta$, yielding
  $z \ge C_1^{-1/\beta} m^{\eta/\beta}$. If $z \le K$, then
  $z_i \le m z \le K^2 \implies 2^{k_i} \le z_i + 1 \le 4 K^2 \implies k_i \le 2\log_2(2K)$,
  so $m \ge K/(2\log_2(2K))$ and
  $z \ge z_0(K) := C_1^{-1/\beta}(K/(2\log_2(2K)))^{\eta/\beta}$. If
  $z > K$, then since $C_1 \ge 1$, $\eta/\beta < 1$, and
  $2\log_2(2K) \ge 2$, we still have $z_0(K) < K^{\eta/\beta} \le K < z$.
  Applying (2b) at $Z = z \ge z_0(K)$ gives

$$
\eta_C \le \frac{2500\, C_1}{727\ln 2} z_0(K)^{-\eta} = \frac{2500\, C_1^{1 + \eta/\beta}}{727\ln 2}\left(\frac{2\log_2(2K)}{K}\right)^{\eta^2/\beta} = \frac{2500\, C_1^{10000/9273}}{727\ln 2}\left(\frac{2\log_2(2K)}{K}\right)^{528529/92730000}. \quad \square
$$
