---
name: theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_proof
desc: |
  Complete self-contained proof of L13746: finite Hankel vanishing and
  antidiagonal rank extension, integral annihilator and primitive Qz - L
  division, finite-endpoint Thue-Morse desubstitution with parity alignment
  yielding the effective Dubickas gap, two-word macro tiling exclusion and
  Borel-Cantelli maximal-complexity construction evading L9971, and exact 3/2
  radius-1/5 bound.
tags: []
sources: []
created: 2026-12-10T00:53:44Z
updated: 2026-12-10T00:53:44Z
---

# theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_proof

[[theory/g2_divergence/L13746_finite_signed_recurrence_dubickas_and_two_word_exclusion/_index|..]]

***

Clauses `(a)`, `(b)`, and `(c3)` are completely self-contained. Clause `(c1)`
uses the literal three-step macro language $\{110, 101\}$ of
[[theory/g2_divergence/L10265_ordinary_rational_power_bridge/_index|L10265]],
and Clause `(c2)` compares its constructed tapes against the match criterion of
[[theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion/_index|L9971]].
Throughout, $\lambda := 9/8$, $r := 8/9$,
$P(x) := \prod_{h \ge 0} (1 - x^{2^h})$, and $B_D := (9 - P(r))/144$.

## Proof of Clause (a): Finite Signed Recurrence Lemma

Let $M, s \in \mathbb{Z}$ with $M \ge 1$, $s \ge 4 M$, $Q := 8^M$, $L := 9^M$,
$\alpha := L/Q = \lambda^M$, $D := \lceil s/M \rceil + 2$, and
$T := 64 D \le 2^{2M}$. Note that $s \ge 4 M$ gives $D \ge 6$ and $T \ge 384$,
so the hypothesis $T \le 2^{2M}$ is vacuous for $M \le 4$ (first nonempty case
$M = 5, s = 20, D = 6, T = 384 \le 1024$). From $9^8 > 2 \cdot 8^8$ and
$9^4 < 2 \cdot 8^4$, we have $1/8 < \log_2 \lambda < 1/4$. Suppose for
contradiction that integers $H_0, \dots, H_{2T}$ with $H_0 \ne 0$, an odd
integer $C$, signs $b_0, \dots, b_{2T - 1} \in \{-1, 1\}$, and real
$1 \le Z \le 2^s$ satisfy $Q H_{j + 1} = L H_j + C b_j$ ($0 \le j < 2T$) and
$H_j = Z \alpha^j + E_j$ with $|E_j| \le 2^{4M}$ ($0 \le j \le 2T$).

### Step 1. Vanishing of leading Hankel determinants $A_D, \dots, A_T$

For $1 \le d \le T$, form the $d \times d$ Hankel determinant
$A_d := \det(H_{i + j})_{0 \le i, j < d}$ (its largest index is
$2 d - 2 \le 2 T - 2 < 2 T$).

- **Divisibility:** For $j = d - 1, d - 2, \dots, 1$ in descending order,
  replace column $j$ by $Q$ times column $j$ minus $L$ times column $j - 1$.
  This multiplies the determinant by $Q^{d - 1}$, while every entry of every
  column $1 \le j < d$ becomes $Q H_{i + j} - L H_{i + j - 1} = C b_{i + j - 1}$,
  divisible by $C$. Hence $C^{d - 1} \mid Q^{d - 1} A_d$. Because $C$ is odd
  and $Q = 8^M$, $\gcd(C, Q) = 1$, so $C^{d - 1} \mid A_d$ (valid also for
  $C < 0$ and $|C| = 1$).
- **Hadamard upper bound:** Independently, starting from the original matrix,
  for $i = d - 1, d - 2, \dots, 1$ in descending order, subtract $\alpha$ times
  row $i - 1$ from row $i$ (leaving $A_d$ unchanged). Each lower row $i \ge 1$
  has entries $(C/Q) b_{i + j - 1}$ and hence Euclidean norm $|C|\sqrt{d}/Q$.
  In row $0$, each entry satisfies
  $|H_j| \le Z \alpha^j + 2^{4M} \le (2^s + 2^{4M}) \alpha^{d - 1} \le 2^{s + 1} \alpha^{d - 1}$
  (using $2^{4M} \le 2^s$ and $\alpha > 1$), so row $0$ has Euclidean norm at
  most $\sqrt{d}\, 2^{s + 1} \alpha^{d - 1}$. By Hadamard's inequality,

  $$
  \frac{|A_d|}{|C|^{d - 1}} \le d^{d/2} \cdot 2^{s + 1} \alpha^{d - 1} Q^{-(d - 1)}
  = 2^{1 + s + (d/2)\log_2 d - (3 - \log_2 \lambda) M (d - 1)}.
  $$

For every $D \le d \le T$, we have $\log_2 d \le \log_2 T \le 2 M$,
$s \le M(d - 2)$, and $\log_2 \lambda < 1/4$, hence

$$
\log_2 \frac{|A_d|}{|C|^{d - 1}}
\le 1 + M(d - 2) + M d - \frac{11}{4} M(d - 1)
= 1 - \frac{3}{4} M(d - 1) - \frac{1}{4} M < 0
$$

(since $M \ge 5, d \ge 6$). Because $A_d / C^{d - 1} \in \mathbb{Z}$, we obtain
$A_D = A_{D + 1} = \dots = A_T = 0$.

### Step 2. Hankel rank extension to shift $T - 1$

Because $A_1 = H_0 \ne 0$ and $A_D = 0$, let $d \in [1, D - 1]$ be the largest
index with $A_d \ne 0$. Since the leading $d \times d$ Hankel matrix is
nonsingular over $\mathbb{Q}$, there exist unique rationals
$c_0, \dots, c_{d - 1}$ such that the monic polynomial
$G(z) := z^d + \sum_{r = 0}^{d - 1} c_r z^r \in \mathbb{Q}[z]$ satisfies
$g_i := (G(S) H)_i = H_{i + d} + \sum_{r = 0}^{d - 1} c_r H_{i + r} = 0$ for
all $0 \le i < d$, where $S$ denotes the forward shift $(S H)_i = H_{i + 1}$.

Suppose for contradiction that some $v \in [d, T - 1]$ satisfies $g_v \ne 0$,
and take the least such $v$. In the $(v + 1) \times (v + 1)$ Hankel matrix for
$A_{v + 1}$, for $k = v, v - 1, \dots, d$ in descending order, add
$\sum_{r = 0}^{d - 1} c_r$ times column $k - d + r$ to column $k$ (leaving
$A_{v + 1}$ unchanged). Column $k$ ($d \le k \le v$) now has entry
$g_{i + k - d}$ in row $i$. By minimality of $v$:

- in the top-right block ($0 \le i < d$, $d \le k \le v$), $i + k - d < v$, so
  every entry is $0$;
- in the lower-right $(v + 1 - d) \times (v + 1 - d)$ block ($d \le i \le v$,
  $d \le k \le v$), every entry strictly above the antidiagonal $i + k = v + d$
  has $i + k - d < v$ and vanishes, while every entry on the antidiagonal
  equals $g_v \ne 0$.

Block-triangular expansion therefore yields
$A_{v + 1} = \pm A_d \, g_v^{v + 1 - d} \ne 0$. If $v + 1 < D$ this
contradicts the maximality of $d$; if $v + 1 \ge D$ (note $v + 1 \le T$) this
contradicts Step 1. Hence $(G(S) H)_i = 0$ for all $0 \le i \le T - 1$.
Commuting $G(S)$ with $Q S - L$ gives
$C (G(S) b)_i = (Q S - L)(G(S) H)_i = 0$ for all $0 \le i \le T - 2$, and
since $C \ne 0$, $(G(S) b)_i = 0$ for all $0 \le i \le T - 2$.

### Step 3. Integral annihilator and primitive division by $Q z - L$

Consider the $(T - 1) \times (d + 1)$ matrix $B_{i, j} := b_{i + j}$
($0 \le i \le T - 2$, $0 \le j \le d$). Since $G$ is a nonzero vector in its
right kernel, its rank satisfies $r \le d$. Choose $r$ linearly independent
columns, $r$ pivot rows spanning the row space of $B$, and one additional
column. Expanding the determinant of the $(r + 1) \times (r + 1)$ matrix formed
by those $r + 1$ columns and an arbitrary row appended to the $r$ pivot rows
yields a nonzero integer vector of signed $r \times r$ minors (zero on all
other columns), defining a nonzero polynomial $R \in \mathbb{Z}[z]$ of degree
at most $d$ with $(R(S) b)_i = 0$ for all $0 \le i \le T - 2$. Every entry of
each $r \times r$ minor lies in $\{-1, 1\}$, so Hadamard's inequality gives

$$
\|R\|_1 \le (r + 1) r^{r/2} \le (d + 1) d^{d/2} \le 2^{2M} \cdot 2^{M d} = 2^{M(d + 2)} \le 2^{M(D + 1)},
$$

using $d + 1 \le D \le T \le 2^{2M}$ and $d \le D - 1$.

If $R(\alpha) = 0$, then $Q z - L$ (which is primitive since $\gcd(Q, L) = 1$)
divides $R(z)$ in $\mathbb{Z}[z]$ by Gauss's lemma: $R(z) = (Q z - L) R_1(z)$
with $0 \ne R_1 \in \mathbb{Z}[z]$ of strictly smaller degree. By the reverse
triangle inequality on coefficient $\ell^1$ norms,
$\|R\|_1 = \|Q z R_1 - L R_1\|_1 \ge (L - Q) \|R_1\|_1 \ge \|R_1\|_1$.
Put $u_i := (R_1(S) b)_i$ for $0 \le i \le T - 1$ (using $b_j$ up to index
$T - 1 + \deg R_1 \le T - 2 + d < 2 T$). For each $0 \le i \le T - 2$,
$Q u_{i + 1} - L u_i = ((Q S - L) R_1(S) b)_i = (R(S) b)_i = 0$, giving $T - 1$
homogeneous transitions $Q u_{i + 1} = L u_i$. Thus
$Q^{T - 1} u_{T - 1} = L^{T - 1} u_0$, and $\gcd(Q, L) = 1$ forces
$Q^{T - 1} \mid u_0$. Yet

$$
|u_0| \le \|R_1\|_1 \le 2^{M(D + 1)} < 2^{3 M (64 D - 1)} = Q^{T - 1},
$$

forcing $u_0 = 0$ and hence $u_i = 0$ for all $0 \le i \le T - 1$ (retaining
the full shift range $0 \le i \le T - 2$). Repeating this division until
$R(\alpha) \ne 0$ produces a nonzero $R \in \mathbb{Z}[z]$ with $\deg R \le d$,
$\|R\|_1 \le 2^{M(D + 1)}$, $R(\alpha) \ne 0$, and $(R(S) b)_i = 0$ for all
$0 \le i \le T - 2$.

### Step 4. Homogeneous collapse of $R(S) H$ and final contradiction

Set $K_i := (R(S) H)_i \in \mathbb{Z}$ for $0 \le i \le T - 1$ (using $H_j$ up
to index $T - 1 + d < 2 T$). For every $0 \le i \le T - 2$,
$Q K_{i + 1} - L K_i = C (R(S) b)_i = 0$, so $Q^{T - 1} \mid K_0$. Using
$|H_j| \le 2^{s + 1} \alpha^d$ ($0 \le j \le d$), $s \le M(D - 2)$, and
$\log_2 \alpha = M \log_2 \lambda < M / 4$,

$$
\log_2 |K_0| \le \log_2 \|R\|_1 + s + 1 + d \log_2 \alpha
< M(D + 1) + M(D - 2) + 1 + \frac{M d}{4} < 3 M (64 D - 1) = \log_2 Q^{T - 1}.
$$

Hence $K_0 = 0$, and by the homogeneous transitions $K_{T - 1} = 0$.

On the other hand, expanding $H_j = Z \alpha^j + E_j$ at index $T - 1$ gives
$K_{T - 1} = Z \alpha^{T - 1} R(\alpha) + (R(S) E)_{T - 1}$. Since
$Q^d R(L/Q)$ is a nonzero integer and $Z \ge 1$, we have
$|Z \alpha^{T - 1} R(\alpha)| \ge \alpha^{T - 1} Q^{-d}$, whose base-$2$
logarithm satisfies (using $\log_2 \lambda > 1/8$ and $d \le D - 1$)

$$
\log_2\bigl|Z \alpha^{T - 1} R(\alpha)\bigr|
> M\left(\frac{64 D - 1}{8} - 3 d\right)
\ge M\left(8 D - \frac{1}{8} - 3 D + 3\right)
= M\left(5 D + \frac{23}{8}\right) > M(D + 5),
$$

because $D \ge 6$. Meanwhile, the error contribution satisfies
$|(R(S) E)_{T - 1}| \le \|R\|_1 \cdot 2^{4M} \le 2^{M(D + 1) + 4M} = 2^{M(D + 5)}$.
Thus $|K_{T - 1}| > 0$, contradicting $K_{T - 1} = 0$.

## Proof of Clause (b): Effective gap above the Dubickas radius

Assume for contradiction that $\theta > 0$ and $N \ge 65{,}536 = 2^{16}$ satisfy
$4 \le 16 \theta \lambda^N$ and $16 \theta \le \lambda^N$, while
$\|\theta \lambda^i\| \le B_D + \delta_N$ for every integer $i \in [N, U]$,
where $M = 2^k$ is the least power of two with $2^M \ge 1024 N$,
$B = \lceil N (7/6)^k \rceil + 5M + 10$, $U = 256(B + 4M)$, and
$\delta_N = P(r) r^{3M} / 288$. Note $1024 N \ge 2^{26} > 2^{16}$, so $M \ge 32$
and $k \ge 5$.

### Step 1. Finite-interval signed rounding recurrence

Observe that $B_D + \delta_N = \frac{1}{16} - \frac{P(r)}{144}(1 - r^{3M}/2) < \frac{1}{16}$.
For each $i \in [N, U]$, let $m_i \in \mathbb{Z}$ be the unique nearest integer
to $\theta \lambda^i$, put $e_i := \theta \lambda^i - m_i \in (-1/16, 1/16)$,
$d_i := \mathbf{1}_{e_i < 0} \in \{0, 1\}$, and $a_i := 1 - 2 d_i \in \{-1, 1\}$.
For every $N \le i < U$, $9 e_i - 8 e_{i + 1} = 8 m_{i + 1} - 9 m_i \in \mathbb{Z}$:

- if $e_i$ and $e_{i + 1}$ have the same sign (or both are $0$), then
  $|9 e_i - 8 e_{i + 1}| < \frac{9}{16} < 1$, forcing $9 e_i - 8 e_{i + 1} = 0$;
- if one of $e_i, e_{i + 1}$ is $0$, the strict bound $|9 e_i - 8 e_{i + 1}| < 1$
  forces the integer to be $0$, hence both errors vanish;
- if $e_i$ and $e_{i + 1}$ have opposite nonzero signs, then $9 e_i - 8 e_{i + 1}$
  has the strict sign of $e_i$ and magnitude $< 17/16 < 2$, forcing it to equal
  $\operatorname{sgn}(e_i) = d_{i + 1} - d_i$.

In all cases $8 m_{i + 1} - 9 m_i = d_{i + 1} - d_i$. Defining
$H_i := 16 m_i + a_i = 16 m_i - 2 d_i + 1$ and $E_i := H_i - 16 \theta \lambda^i = a_i - 16 e_i$,
we obtain for every $N \le i < U$:

$$
8 H_{i + 1} = 9 H_i - a_i, \qquad |E_i| \le 1, \qquad a_i E_i = 1 - 16 |e_i| \ge \frac{P(r)}{9}\left(1 - \frac{r^{3M}}{2}\right).
$$

From $16 \theta \lambda^N \ge 4$ and $|E_i| \le 1$, we have $H_i \ge 3$ for all
$i \in [N, U]$, so $H_{i + 1} - H_i = (H_i - a_i)/8 > 0$ (strict growth). From
$16 \theta \le \lambda^N \le \lambda^j$ and $\lambda^5 < 2$ (as $9^5 < 2 \cdot 8^5$),
for all $j \ge N \ge 10$ we have $H_j \le 1 + \lambda^{2 j} \le 2^{j/2}$.

### Step 2. Blockwise Thue–Morse desubstitution and forbidden patterns

Let $t_h := (-1)^{s_2(h)}$ ($s_2$ the binary digit sum) be the Thue–Morse signs.
For any $m = 2^j$ ($0 \le j \le k$), put $x := r^m$ and
$c_m := \sum_{h = 0}^{m - 1} t_h r^h = \prod_{h = 0}^{j - 1} (1 - r^{2^h})$,
noting $P(r) = c_m P(x)$. On any complete aligned $m$-block starting at $i$
whose underlying signs equal $b_i(t_0, \dots, t_{m - 1})$ ($b_i \in \{-1, 1\}$),
iterating $9 E_u = a_u + 8 E_{u + 1}$ across $m$ steps and setting
$W_i := 9 E_i / c_m$ yields

$$
W_i = b_i + x W_{i + m}, \qquad b_i W_i = \frac{9 a_i E_i}{c_m} \ge (1 - \eta) P(x),
\qquad \eta := \frac{r^{3M}}{2},
$$

using $b_i = a_i$ at the start of the block.

For the Thue–Morse suffix sums $F_h(x) := t_h \sum_{q \ge 0} t_{h + q} x^q$:

- at even starts, $t_{2 h + 2 q} = t_{h + q}$ and $t_{2 h + 2 q + 1} = -t_{h + q}$
  give $F_{2 h}(x) = (1 - x) F_h(x^2)$;
- at odd starts, pairing $(2 q + 1, 2 q + 2)$ after the leading $1$ pairs
  opposite signs, so $|F_{2 h + 1}(x) - 1| \le (1 - x) \sum_{q \ge 0} x^{2 q + 1} = x / (1 + x)$,
  hence $F_{2 h + 1}(x) \ge 1/(1 + x) > 1 - x > P(x)$.

Induction on $v_2(h)$ proves $F_h(x) \ge P(x)$ for all $h \ge 0$ (with equality
$F_0(x) = P(x)$).

Now assume $m \le M / 2$, so $x^6 = r^{6 m} \ge r^{3 M} = 2 \eta > \eta$.
Suppose a normalized sequence of complete $m$-block signs starting at $i$
agrees with $(t_0, \dots, t_{h - 1})$ and has $-1$ where $t_h = +1$ for some
$h \le 6$ (with all $h$ blocks inside the supplied interval). Unfolding both
$P(x) = \sum_{q = 0}^{h - 1} t_q x^q + x^h F_h(x)$ and
$b_i W_i = \sum_{q = 0}^{h - 1} t_q x^q - x^h (b_{i + h m} W_{i + h m})$ gives

$$
P(x) - b_i W_i = x^h \bigl(F_h(x) + b_{i + h m} W_{i + h m}\bigr)
\ge x^h (2 - \eta) P(x) > \eta P(x),
$$

contradicting $b_i W_i \ge (1 - \eta) P(x)$. Taking the mismatch indices
$h = 3, 5, 6$ (where $t_0 \dots t_6 = +--+-++$) forbids the three patterns
$+---$, $+--+--$, and $+--+-+-$ and their sign reversals wherever the entire
pattern lies within the supplied complete blocks.

### Step 3. Run cap, parity locking, and doubling stages

Suppose $[v, R)$ is tiled by complete aligned $m$-blocks ($m = 2^j \le M/2$).
Let $l \ge 1$ be the length of the initial constant block-sign run starting at
$v$. Then the $H$-recurrences starting at $v$ and $v + m$ share $(l - 1) m$
identical underlying signs $a_u$, so subtracting them across those steps yields
$8^{(l - 1) m} \mid H_{v + m} - H_v$. By Step 1,
$0 < H_{v + m} - H_v < H_{v + m} \le 2^{(v + m)/2}$, whence
$3(l - 1) m \le (v + m)/2$, i.e., $l m \le v/6 + 7 m / 6$. Whenever
$R - v > v/6 + 3 m$, another sign follows the initial run.

Discard the initial run of $l$ blocks. If the remaining block-sign word has an
equal adjacent pair, its first occurrence is preceded by the opposite sign (the
last block of the initial run or an alternating prefix). Beginning at a
normalized $+--$:

- the next sign must be $+$ (forbidding $+---$);
- if followed by $+$, the next equal pair starts $2$ positions after the old pair
  (preceded by its opposite);
- if followed by $-$, the continuation must be $+--+-++$ (forbidding $+--+--$
  and $+--+-+-$), so the next equal pair starts $4$ positions after the old pair
  (again preceded by its opposite).

By induction, every equal adjacent pair starting before the final $8$ blocks
has the SAME starting parity! Pairing at the opposite parity (dropping at most
$1$ block after the initial run, at most $8$ terminal blocks, and at most $1$
incomplete final pair) groups every retained pair of opposite-signed $m$-blocks
into a single signed $2 m$-block (if there is no equal pair, either parity
works). Thus the next stage $[v', R')$ of complete $2 m$-blocks satisfies

$$
v' \le v + (l + 1) m \le \frac{7}{6} v + 3 m, \qquad R' \ge R - 10 m.
$$

Starting from $v_0 = N$, $R_0 = U$, induction on $0 \le j \le k$ using
$4(7/6) + 3 = 23/3 < 8$ gives $v_j \le N(7/6)^j + 4 \cdot 2^j \le B$ and
$R_j \ge U - 10(2^j - 1) > U - 10 M$. At every stage,
$R_j - v_j \ge U - 10 M - B = 255 B + 1014 M \ge 128(B + 3 M) > v_j/6 + 3 m$,
so all $k$ doubling stages succeed.

### Step 4. Application of Clause (a) and frequency/waiting-time bounds

After $k$ stages we hold complete aligned $M$-blocks on $[s, R_k)$ with
$N \le s = v_k \le B$. Since $N \ge 2^{16}$ and $2^{M/2} < 1024 N$, we have
$M < 2 \log_2(1024 N)$ and $s \ge N \ge 4 M$. With $D = \lceil s/M \rceil + 2$
and $T = 64 D$, we have $2 T M \le 128(s + 3 M) \le 128(B + 3 M) \le U - 10 M - B \le R_k - s$,
so at least $2 T$ complete aligned $M$-blocks fit inside $[s, R_k)$. Moreover,
$B/M \le N + 7$ and $M \ge 32$ with $2^M \ge 1024 N$ give
$T = 64(\lceil s/M \rceil + 2) \le 64(N + 9) \le 2^{2M}$. Blocking the
$8 H_{i + 1} = 9 H_i - a_i$ recurrence over $M$-blocks produces
$Q \widetilde{H}_{j + 1} = L \widetilde{H}_j + C b_j$ ($0 \le j < 2 T$) with
odd integer $C := -\sum_{h = 0}^{M - 1} 9^{M - 1 - h} 8^h t_h$, entrance
$Z := 16 \theta \lambda^s \in [1, \lambda^{2 s}] \subseteq [1, 2^s]$,
$\widetilde{H}_0 = H_s \ge 3 \ne 0$, and $|\widetilde{H}_j - Z \alpha^j| \le 1 \le 2^{4M}$.
Clause `(a)` gives a contradiction, proving the exceedance in $[N, U]$.

Since $7^{1000} < 2^{223} 6^{1000}$, we have $\log_2(7/6) < 223/1000 = 0.223$,
giving $U = O(N(\log N)^{0.223})$ and
$\delta_N = (P(r)/288) r^{3M} \ge (P(r)/288) (1024 N)^{-6 \log_2 \lambda}$.
Setting $N_0$ large enough for $\theta$ and recursively setting
$N_{t + 1} := U(N_t) + 1$ increases $\log N_t$ by $O(\log \log X)$ per step
while $N_t \le X$, yielding $\gg_\theta \log X / \log \log X$ distinct
exceedances in $[1, X]$.

Finally, for the dense-$G_\delta$ barrier, fix $0 < c < 1/2$ and
$0 < \rho < \log \lambda / \log 8$. For each integer $j \ge 1$ and
$l := \lfloor \rho j \rfloor$, the centers $\theta_{j, k} := k \, 8^l \lambda^{-j}$
($k \ge 1$) have spacing $8^l \lambda^{-j} \to 0$ as $j \to \infty$ (since
$\rho < \log \lambda / \log 8$) and satisfy
$\theta_{j, k} \lambda^{j + u} = k \, 9^u 8^{l - u} \in \mathbb{Z}$ for every
$0 \le u \le l$. Hence each center has an open neighborhood on which
$\|\theta \lambda^i\| < c$ for all $i \in [j, j + l]$. Taking the union over
all $j \ge J$ produces an open dense subset $V_J \subset (0, \infty)$; by the
Baire category theorem, $\bigcap_{J \ge 1} V_J$ is a dense $G_\delta$.

## Proof of Clause (c): Two-word macro tilings, complexity, and centered $3/2$ bound

### Proof of (c1): Two-word aligned macro tiling exclusion

In the three-step macro language $\{110, 101\}$ of
[[theory/g2_divergence/L10265_ordinary_rational_power_bridge/_index|L10265]],
composing three shortcut steps gives $X' = (9 X + 5)/8$ for $110$ ($e = 0$) and
$X' = (9 X + 7)/8$ for $101$ ($e = 1$). At odd boundaries $X_i$,
$y_i := (X_i + 5)/2 \in \mathbb{Z}_{\ge 1}$ satisfies $8 y_{i + 1} = 9 y_i + e_i$,
so $y_i \le (y_0 + 1) \lambda^i$. For any binary word $u \in \{0, 1\}^M$,
iterating $M$ macros gives $Q y' = L y + c_u$ where
$c_u := \sum_{h = 0}^{M - 1} 9^{M - 1 - h} 8^h u_h$ satisfies
$0 \le c_u \le \sum_{h = 0}^{M - 1} 9^{M - 1 - h} 8^h = L - Q$ and
$c_u \equiv u_0 \pmod 2$.

Suppose for macro index $N$, the next $\lceil 300 N / M \rceil$ consecutive
aligned length-$M$ blocks ($M = 2^k$ minimal with $2^M \ge 1024 N$) are drawn
from at most two binary words $u, v \in \{0, 1\}^M$.

- If only one word occurs, adjoin any second word differing at bit $0$.
- If $u \ne v$, let $0 \le t < M$ be the length of their longest common prefix.
  Shift the block boundary right by $t$ macros to $s := N + t \in [N, N + M)$,
  replacing each block by its length-$(M - t)$ suffix followed by the shared
  length-$t$ prefix of the next block. This preserves two block types
  $\tilde{u}, \tilde{v}$ with distinct first bits (so $c_{\tilde{u}} - c_{\tilde{v}}$
  is odd) and retains at least $\lceil 300 N / M \rceil - 1$ complete blocks.

Define $G_j := 2(L - Q) y_{s + j M} + c_{\tilde{u}} + c_{\tilde{v}} \in \mathbb{Z}_{\ge 1}$
and odd integer $C := (L - Q)(c_{\tilde{u}} - c_{\tilde{v}})$. Then
$Q G_{j + 1} = L G_j + C b_j$ ($b_j \in \{-1, 1\}$) across all retained blocks.
Extending $(b_j)$ arbitrarily past the finite window and setting
$Z := G_0 + (C/L) \sum_{j \ge 0} b_j \alpha^{-j}$, summing the geometric tail
gives $|G_j - Z \alpha^j| \le |C|/(L - Q) = |c_{\tilde{u}} - c_{\tilde{v}}| \le L - Q < 9^M < 2^{4M}$.
Furthermore, $Z \ge G_0 - (L - Q) = (L - Q)(2 y_s - 1) + c_{\tilde{u}} + c_{\tilde{v}} \ge 1$,
and for all sufficiently large $N$ (uniformly in $u, v$, since $M = O(\log N)$
and $\lambda < 2$):
$Z \le (L - Q)(2(y_0 + 1) \lambda^s + 3) \le 2^s$, $s \ge 4 M$,
$T = 64(\lceil s/M \rceil + 2) \le 2^{2M}$, and
$M(\lceil 300 N / M \rceil - 1) \ge 300 N - 2 M \ge 128(s + 3 M) \ge 2 T M$.
Clause `(a)` yields a contradiction.

For any fixed odd denominator $q \ge 1$, multiplying states, errors, $Z$, and
$C$ by $q$ preserves integrality and oddness of $q C$, while the error bound
$q(L - Q) < q 9^M \le 2^{4M}$ and entrance bound $q Z \le 2^s$ still hold for
all sufficiently large $N$.

### Proof of (c2): Maximal-complexity tapes evading `L9971` and fair-tape control

Choose $j_0$ large enough that the windows
$I_j := [N_j, N_j + M_j \lceil 300 N_j / M_j \rceil)$ for $N_j := 2^{2^j}$
($j \ge j_0$) are pairwise disjoint with intervening free gaps of unbounded
lengths. Fix one arbitrary template word $w_j \in \{0, 1\}^{M_j}$ for each
$j \ge j_0$. Define a random binary tape by choosing, independently and
uniformly at random:

- on each aligned length-$M_j$ tile inside $I_j$, either $w_j$ or its bitwise
  complement $\overline{w}_j$;
- on every index outside $\bigcup_{j \ge j_0} I_j$, an independent fair bit.

Every realization satisfies the two-word tiling hypothesis of `(c1)` at every
$N_j$ ($j \ge j_0$). Because the free gaps contain infinitely many disjoint
blocks of every finite length $\ell$, each binary word of length $\ell$ occurs
with probability $1$; intersecting over all countably many finite words gives
factor complexity $2^\ell$ for every $\ell \ge 1$ almost surely.

For evasion of
[[theory/models_computation/burst_compression/L9971_repeated_complementary_macro_exclusion/_index|L9971]],
fix any second start $b$ and earlier start $a = b - h$ ($0 \le a < b$, $h > 0$),
and put $m := \lceil b/20 \rceil$. Partition the tape into its independent
random units (tiles of length $M_j$ inside $I_j$ and singletons outside). Every
tile intersecting $[b, b + m)$ has length at most $O(\log b)$ (since $M_j = O(\log N_j)$
and $N_j \le b + m$ for any tile overlapping $[b, b + m)$). Hence after
discarding at most one partial tile at each end, $[b, b + m)$ contains at least
$r(b) = \Omega(b / \log b)$ distinct tile start positions $t$. Whenever a tile
starts at $t$, its compared position $t - h$ lies in a strictly earlier tile
(as $h > 0$). Revealing the random tile choices sequentially from left to right,
each tile start $t$ matches (or complements) the already-determined bit at
$t - h$ with conditional probability exactly $1/2$ (even if $h < m$ causes
overlaps). Thus the probability of an equal or complementary match of length
$m$ at $(a, b)$ is at most $2 \cdot 2^{-r(b)}$, and summing over $0 \le a < b$
gives $\sum_{b \ge 1} 2 b \cdot 2^{-\Omega(b / \log b)} < \infty$. By the first
Borel–Cantelli lemma, almost surely no such match occurs for all sufficiently
large $b$. Because $(9/8)^{20} > 8$, $\log_2(9/8)/\log_2 8 > 1/20$, so the
required match length of `L9971` ($m \log_2 8 - b \log_2(9/8) \to +\infty$,
with $b = j + m$ the second start) exceeds $\lceil b/20 \rceil$ eventually.
Therefore almost every tape in this ensemble satisfies `(c2)`.

Conversely, for an unconstrained fair binary tape, at scale $N$ with
$h := \lceil 300 N / M \rceil$ aligned length-$M$ blocks, choosing the two
allowed words costs at most $2^{2M}$ options and choosing one of the two words
for each block costs at most $2^h$ options, so the probability of a two-word
tiling is at most $2^{2M + h - M h}$. Since $M \ge 32$ and $h \ge 300 N / M$,
$\sum_N 2^{2M + h - M h} < \infty$, so Borel–Cantelli shows a fair tape
eventually avoids the test almost surely.

### Proof of (c3): Centered $3/2$ bound at radius $1/5$

Let $\beta := 3/2$, $\theta > 0$, $z := \theta \beta^N \ge 1$, and suppose
$\|\theta \beta^j\| \le 1/5$ for all $j \in [N, N + l]$. Write $m_j \in \mathbb{Z}$
for the nearest integer to $\theta \beta^j$ and $e_j := \theta \beta^j - m_j \in [-1/5, 1/5]$.
For every $N \le j < N + l$, the integer
$d_j := 2 m_{j + 1} - 3 m_j = 3 e_j - 2 e_{j + 1}$ satisfies
$|d_j| \le 3(1/5) + 2(1/5) = 1$, hence $d_j \in \{-1, 0, 1\}$.

- **Strict radius $\rho < 1/5$ (or all $d_j = 0$):** Here $|d_j| \le 5 \rho < 1$
  forces $d_j = 0$ for every $j$, so $2 m_{j + 1} = 3 m_j$ across all $l$ steps.
  Since $\gcd(2, 3) = 1$, $2^l \mid m_N$. Because $z \ge 1$ and $|e_N| \le 1/5$,
  $1 \le m_N \le z + 1/5$, giving $2^l \le z + 1/5$, i.e.,
  $l \le \log_2(z + 1/5)$.
- **Radius $1/5$ with some $d_j \ne 0$:** Let $t = N + h$ ($0 \le h < l$) be
  the first index with $d_t \ne 0$. On $[N, t]$, $2 m_{j + 1} = 3 m_j$ gives
  $2^h \mid m_N$, so $h \le \log_2(z + 1/5)$. Equality $|3 e_t - 2 e_{t + 1}| = 1$
  in the triangle inequality forces $e_t = \pm 1/5$ and $e_{t + 1} = -e_t$.
  Once $|e_j| = 1/5$, if $j < N + l$ then $d_j = 0$ is impossible (since
  $3 e_j = 2 e_{j + 1}$ would force $|e_{j + 1}| = 3/10 > 1/5$), so every
  subsequent step alternates between $+1/5$ and $-1/5$. In particular both
  $5 \theta \beta^t = 5 m_t \pm 1$ and $5 \theta \beta^{N + l} = 5 m_{N + l} \pm 1$
  are positive integers, and
  $2^{l - h} (5 \theta \beta^{N + l}) = 3^{l - h} (5 \theta \beta^t)$.
  By $\gcd(2, 3) = 1$, $2^{l - h} \mid 5 \theta \beta^t = 5 z \beta^h$, so

  $$
  l - h \le \log_2(5 z \beta^h) = \log_2(5 z) + h \log_2(3/2).
  $$

  Adding $h \le \log_2(z + 1/5)$ gives
  $l \le \log_2(5 z) + (1 + \log_2(3/2)) \log_2(z + 1/5)$ (which also covers
  the all-zero case, $h = 0$, and $h = l - 1$).
