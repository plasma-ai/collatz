---
name: theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_proof
desc: |
  Complete proof of L13755: multi-hop {2, 3, inf} Subspace Theorem exclusion
  for d_(i+1)/d_i >= r > 1, attained-maxima H1 corollary, whole-box H1 iff
  and dimension formula, guarded and unguarded dim-3/5 families; zero-import
  raw-row core, Pade forced v_3(X/G) = J and diagonal dominance, two-sided
  TM valuations at end+1, multi-row K_l(w+1) = o(i) obstruction + i = 4
  18-bit witness, Gauss 2-cut witnesses, and slow-growth long-gap H1.
tags: []
sources:
  - "P. Corvaja and U. Zannier, On the length of the continued fraction for values of quotients of power sums, J. Théor. Nombres Bordeaux 17 (2005), no. 3, 737-748, Subspace Theorem, p. 741 (library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem)."
created: 2026-12-10T01:21:08Z
updated: 2026-12-10T01:21:08Z
---

# theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_proof

[[theory/g1_tower/L13755_full_dim_three_fifths_exponential_h1_and_pade_v3_exclusions/_index|..]]

***

This page gives the complete proof of `L13755`. Clause (b), the whole-box `H1`
characterization, and the Hausdorff dimension proofs in Clause (a3) are
completely zero-import; Clauses (a1)–(a2) and the irrationality conclusions in
(a3) invoke the finite-place rational Subspace Theorem of
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja–Zannier (2005)]]
(read status: claims checked).

Throughout, $\alpha := \log_2 3 = 1.5849625007...$ and
$u := \log_2(3/2) = \alpha - 1 = 0.5849625007...$. On shifted states
$U = x + 1$, an odd step (`1`) sends $U \mapsto 3U/2$ and an even step (`0`)
sends $U \mapsto (U + 1)/2$. Along a block tape $1^{d_0} g_0 1^{d_1} g_1 \dots$
(starting at the first main run; any fixed finite prefix acts by an invertible
rational affine map), let $c_i$ start run $i$, $e_i = c_i + d_i$, and let gap
$g_i$ have length $G_i \ge 1$, odd count $o_i$, and first and last letter `0`.
Write $F_i(U) = a_i U + C_i$ ($a_i = 3^{D_i}$, $C_i \ge 0$, $H_i = \max(a_i, C_i)$)
so $F_i(U)/2^{c_i}$ is the shifted state at $c_i$. On an odd-denominator
rational $P/q$ ($q > 0$ odd, signed $P$), put $M_i := (a_i P + C_i q)/2^{e_i}$,
which is an odd integer on every follower through exit $e_i$. With
$B_i := B(g_i) = \sum_{z : g_{i, z} = 0} 2^z 3^{\#\{h > z : g_{i, h} = 1\}}$
(positive odd, since $g_{i, 0} = 0$), $s_i := d_i + o_i$, and
$\delta_i := G_i + d_{i+1}$, composing across block $i$ gives

$$
2^{\delta_i} M_{i+1} = 3^{s_i} M_i + B_i q,
\qquad
(a_{i+1}, C_{i+1}) = 3^{s_i}(a_i, C_i) + (0, 2^{e_i} B_i).
$$

**Carry bound.** Replacing an adjacent pair `10` ($W \mapsto 3W/4 + 1/2$) by
`01` ($W \mapsto 3W/4 + 3/4$) strictly increases $B(g)$. Fixing the final `0`,
moving all other zeros before all ones yields the exact maximum
$B(g) \le 3^o(2^{G - o - 1} - 1) + 2^{G - 1}$. Allowing the final zero to move
gives $B(g) \le 3^o(2^{G - o} - 1) < 2^G (3/2)^o$.

---

## Proof of (a1)–(a2): Multi-hop Subspace Theorem exclusion and formal `H1` corollary

**1. Block theorem (a1).** Suppose eventually $d_{i+1} \ge r d_i$ ($r > 1$),
$G_i \le A d_{i+1}$ (finite $A$), and $u o_i \le (1 - \eta) d_{i+1}$
($\eta > 0$), and assume for contradiction that a fixed odd-denominator
rational $P/q$ ($q > 0$ odd, signed $P$) follows the tape. Since
$\sum_{j < i} d_j \le \frac{1}{r - 1} d_i + O(1)$ and
$\sum_{j < i} G_j \le A \sum_{j = 1}^i d_j \le \frac{A r}{r - 1} d_i + O(1)$,
we have $c_i \le \frac{1 + A r}{r - 1} d_i + O(1)$. At every shifted step
$|W'| + q \le 2(|W| + q)$ (for either sign of $P$), so
$\log_2 |M_i| \le C_0 d_i + O_{P, q}(1)$ for a constant $C_0 = C_0(r, A)$ (in
fact $C_0 = 1 + \frac{1 + A r}{r - 1}$).

Fix a positive integer $k$ once so that $C_0 r^{-k} < \eta / 2$. For each
large $i$, set $S_j := \sum_{h = i}^j s_h$ and define the $k + 1$ coordinates

$$
x_0 := M_i,
\qquad
x_{j - i + 1} := \frac{q B_j 2^{e_j - e_i}}{3^{S_j}}
\quad (i \le j < i + k).
$$

Telescoping $2^{\delta_j} M_{j+1} = 3^{s_j} M_j + B_j q$ gives
$\sum_{m=0}^k x_m = 2^{e_{i+k} - e_i} M_{i+k} / 3^{S_{i+k-1}}$. Clear
denominators by setting $\mathbf{y}^{(i)} := 3^{S_{i+k-1}}(x_0, \dots, x_k) \in \mathbb{Z}^{k+1} \setminus \{\mathbf{0}\}$.
On $S := \{\infty, 2, 3\}$, take the fixed linearly independent rational forms
$L_{m, \infty}(\mathbf{y}) = y_m$ ($0 \le m \le k$),
$L_{m, 3}(\mathbf{y}) = y_m$ ($0 \le m \le k$), and at $v = 2$ take
$L_{0, 2}(\mathbf{y}) = \sum_{m=0}^k y_m$ and $L_{m, 2}(\mathbf{y}) = y_m$
($1 \le m \le k$). Since $|3^{S_{i+k-1}}|_\infty |3^{S_{i+k-1}}|_2 |3^{S_{i+k-1}}|_3 = 1$,
all $M_j, B_j, q$ are odd, and $|2^{e_{i+k} - e_i}|_2 = 2^{-(e_{i+k} - e_i)}$,
the product over $S$ is (writing $|n|_{S'}$ for the part of $|n|$ prime to $6$)

$$
\Pi_i
:= \prod_{v \in S} \prod_{m=0}^k |L_{m, v}(\mathbf{y}^{(i)})|_v
= 2^{-(e_{i+k} - e_i)} |M_i|_{S'} \prod_{j = i}^{i + k - 1} |q B_j|_{S'}
\le |M_i| q^k \prod_{j = i}^{i + k - 1} \frac{2^{G_j} (3/2)^{o_j}}{2^{G_j + d_{j+1}}}
= |M_i| q^k 2^{-\sum_{j = i}^{i + k - 1} (d_{j+1} - u o_j)}.
$$

Using $d_{j+1} - u o_j \ge \eta d_{j+1}$ for $j = i + k - 1$ (and $\ge 0$ for
earlier $j$), together with $d_i \le r^{-k} d_{i+k}$ and $C_0 r^{-k} < \eta/2$,
we get $\Pi_i \le 2^{-(\eta/2) d_{i+k} + O_{P, q, k}(1)}$. Meanwhile
$\|\mathbf{y}^{(i)}\|_\infty \le 2^{C_1 d_{i+k} + O_{P, q, k}(1)}$ for a
constant $C_1 = C_1(r, A, k)$ by the length and carry bounds. Therefore
$\Pi_i \le \|\mathbf{y}^{(i)}\|_\infty^{-\delta}$ for a fixed $\delta > 0$ at
all sufficiently large $i$. By the finite-place rational Subspace Theorem of
[[../library/corvaja_zannier_2005_continued_fractions_power_sums/subspace_theorem|Corvaja–Zannier (2005)]]
(dimension $k + 1$ fixed; no primitivity hypothesis required), all late vectors
$\mathbf{y}^{(i)}$ lie in finitely many proper rational hyperplanes, so some
fixed nonzero integer relation $a x_0 + \sum_{m=1}^k b_m x_m = 0$ holds for
infinitely many $i$.

Rewriting this relation as

$$
a \sum_{m=0}^k x_m + \sum_{m=1}^k (b_m - a) x_m = 0,
$$

the unweighted $2$-adic valuations of the $k + 1$ terms are, in strictly
increasing order, $e_{i+k} - e_i$ (for $\sum_{m=0}^k x_m$) and
$e_{i+m-1} - e_i$ ($1 \le m \le k$), i.e.,
$0, e_{i+1} - e_i, \dots, e_{i+k} - e_i$! Consecutive valuation spacings are
$e_{i+m} - e_{i+m-1} = G_{i+m-1} + d_{i+m} \ge d_{i+m} \to \infty$. Hence for
any fixed nonzero $(a, b_1 - a, \dots, b_k - a)$ there is a unique strictly
minimal $2$-adic valuation at all sufficiently large $i$, contradicting the
vanishing sum. Therefore $a = 0$ and $b_m = a = 0$ for all $m$, contradiction!

When $G_i \le \frac{3}{2} d_{i+1}$, $o_i \le G_i$ gives
$u o_i \le \frac{3}{2} u d_{i+1}$ with $\frac{3}{2} u = 0.87744375... < 1$
(since $27 < 32$ and even $27^5 < 8^5 \cdot 2^9 \implies \frac{3}{2} u < 9/10$).
For $(r, A, \rho) = (21/20, 3/2, 1)$: $1 + \frac{1 + (3/2)(21/20)}{1/20} = 1 + 20 + 63/2 = 103/2 = C_0$,
$\eta = 1/10$, and $21^{16} > 2 \cdot 20^{16} \implies r^{176} > 2^{11} = 2048$,
so $C_0 r^{-176} < 103/4096 = 0.0251464... < 0.05 = \eta/2$, validating
$k = 176$.

**2. Formal `H1` corollary (a2).** Let $w$ be a formal `H1` parity word **with
attained future discounted maxima** (preventing collision with `L601`'s pd-free
vacuity stratum). By [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]],
$w$ has infinitely many present-dominated (pd) run starts $c_0 < c_1 < \dots$
with depths $d_i$ and clearances $Q_i \to \infty$. Between consecutive pd run
starts $c_i$ and $c_{i+1}$ ($G_i := c_{i+1} - e_i$), because the maximum of
$B_t = 3 a_t - 2 t$ over $t \ge e_i$ is attained and no earlier point in
$[e_i, c_{i+1})$ is pd, the earliest maximizer after $e_i$ is $c_{i+1}$ itself,
giving $Q_i = 3 d_{i+1} - 2 G_i \to \infty$. In particular
$G_i < \frac{3}{2} d_{i+1}$ eventually, so whenever $d_{i+1} \ge r d_i$
eventually for some $r > 1$ (regardless of upper ratio or gap interiors), the
hypotheses of (a1) hold with $A = 3/2$ and $\eta = 1/10$, proving irrationality
of the entrance.

---

## Proof of (a3): Whole-box `H1` iff, exact Hausdorff dimension, and full dimension $3/5$

**1. Whole-box `H1` criterion.** Consider a nondegenerate box
($1 < r < R \le \infty$, $r d_i \le d_{i+1} \le R d_i$, $G_i \le \gamma d_i$,
$o_i \le \rho G_i$, large $d_0$).

- *Sufficiency:* Assume $R \le 5/3$, $2 \gamma < 3 r$, and
  $3 \rho \gamma \le 2 R / (R - 1)$. Using $d_{j+1} \le R d_j$ and $G_j \ge 1$
  gives $c_i = \sum_{j<i}(d_j + G_j) \ge \frac{d_i - d_0}{R - 1} + i$. Thus the
  main score satisfies
  $B(c_i) = 3 d_i - 2 c_i \le \bigl(3 - \frac{2}{R - 1}\bigr) d_i - 2 i + O(1) \le -2 i + O(1) \to -\infty$
  (still diverging to $-\infty$ at the exact boundary $R = 5/3$ via $-2 i$).
  Inside gap $g_i$, any odd run has length $\le o_i \le \rho \gamma d_i$, so
  its score is at most
  $3 \rho \gamma d_i - 2(c_i + d_i) \le \bigl(3 \rho \gamma - \frac{2 R}{R - 1}\bigr) d_i - 2 i + O(1) \le -2 i + O(1) \to -\infty$
  (again holding at equality $3 \rho \gamma = 2 R / (R - 1)$ via $-2 i$). Hence
  $B_t \to -\infty$, so every future discounted maximum is attained! Moreover,
  $3 d_{i+1} - 2 G_i \ge (3 r - 2 \gamma) d_i \to +\infty$, so any point of
  bounded depth $a \le V$ inside gap $g_i$ has
  $B(e_i + t) - B(c_{i+1}) \le 3 V - (3 d_{i+1} - 2 G_i) < 0$ eventually, and
  any point of bounded remaining depth $a \le V$ inside run $i$ has
  $B(e_i - a) - B(c_{i+1}) = 5 a - (3 d_{i+1} - 2 G_i) < 0$ eventually; hence
  every late pd time has depth $> V$, proving `H1`.
- *Necessity:* (i) If $R > 5/3$, choose $d_{i+1} = \lfloor s d_i \rfloor$ with
  $5/3 < s < R$ and unit gaps $G_i = 1$: then $c_i \sim d_i/(s - 1)$ and
  $B(c_i) \sim (3 - 2/(s - 1)) d_i \to +\infty$, so no future maximum is
  attained. (ii) If $2 \gamma \ge 3 r$ and $R \le 5/3$, take
  $d_{i+1} = \lceil r d_i \rceil$ and all-zero gaps $G_i = \lfloor \gamma d_i \rfloor$:
  then $3 d_{i+1} - 2 G_i \le 5$ is bounded above while main scores decrease,
  so the exit $e_i$ (depth $0$) or a bounded-depth point immediately before
  $e_i$ is pd on every block, violating `H1`. (iii) If
  $3 \rho \gamma > 2 R / (R - 1)$, run $d_{i+1} = \lfloor R d_i \rfloor$ with
  unit gaps between sparse exceptional gaps $g_{i_k}$ (so $c_{i_k}/d_{i_k} \to 1/(R - 1)$)
  and place all $\lfloor \rho G_{i_k} \rfloor$ ones together immediately after
  the initial `0`: its score is
  $(3 \rho \gamma - 2 R / (R - 1) - o(1)) d_{i_k} \to +\infty$, defeating
  attained future maxima.

**2. Exact prefix-metric Hausdorff dimension.** In the metric
$2^{-\inf\{t : x_t \ne y_t\}}$ on $\{0, 1\}^{\mathbb{N}}$, first fix ceiling
growth $d_{i+1} = \lceil r d_i \rceil$ and $G_i = \lfloor \gamma d_i \rfloor$.
At exit $e_i = \sum_{k=0}^i d_k + \sum_{k=0}^{i-1} G_k$, we have
$\sum_{k=0}^i d_k \sim \frac{r}{r - 1} d_i$ and
$\sum_{k=0}^{i-1} G_k \sim \frac{\gamma}{r - 1} d_i$, so the cumulative gap
fraction $\sum_{k=0}^{i-1} G_k / e_i$ tends to $\frac{\gamma}{r + \gamma}$,
which is the lower limit over all $N$ (since gap fraction increases during
gaps and drops to local minima at exits $e_i$). Covering the set at exit
lengths $e_i$ using the standard binomial bound
$\sum_{o \le \rho G} \binom{G}{o} \le 2^{h_2(\min(\rho, 1/2)) G}$ gives upper
dimension $\le h_2(\min(\rho, 1/2)) \frac{\gamma}{r + \gamma}$. For the lower
bound, reserve gap endpoints as `0`, partition each interior into subblocks of
length $L_k = \lfloor \sqrt{G_k} \rfloor$, assign the uniform distribution on
length-$L_k$ binary words of weight $\lfloor \min(\rho, 1/2) L_k \rfloor$
independently per subblock (padding remainders with `0`), and apply
Billingsley's lemma: Stirling's estimate gives uniform local lower dimension
$\liminf_{N \to \infty} (-\log_2 \mu(C_N(\omega))) / N = h_2(\min(\rho, 1/2)) \frac{\gamma}{r + \gamma}$
at every point $\omega$. For the full variable-length box, at any exit $e_i$
the past depth sum is at most $\frac{r}{r - 1} d_i$, the gap-to-exit ratio is
still bounded by $\frac{\gamma}{r + \gamma} + o(1)$ (because $d_{k+1} \ge r d_k$
forces $d_i$ to dominate past depths at ratio at least $r - 1$), and at total
length $N$ there are $O(\log N)$ blocks and at most $N^{O(\log N)} = \exp(O(\log^2 N))$
admissible length lists $(d_0, G_0, \dots, d_i)$, which adds $o(1)$ to the
covering exponent, giving the exact same upper dimension.

**3. Full Hausdorff dimension $3/5$ families (with forced-`0` guard).** Set
$d_0 \ge 64$, $d_{i+1} = \lceil 21 d_i / 20 \rceil$,
$m_i := \lceil \sqrt{d_i} \rceil$, and
$G_i := \lfloor 3 d_{i+1} / 2 \rfloor - 2 m_i$ (so $G_0 \ge 86$). Inside each
gap $g_i$ ($0 \le j < G_i$), force letter `0` at $j = 0$, $j = G_i - 1$, and
every multiple of $m_i$, leaving all other letters completely free in $\{0, 1\}$.

- *Exact pd run starts = $\{c_0, c_1, \dots\}$:* Every internal odd run in
  $g_i$ has length $a \le m_i - 1$, while
  $3 d_{i+1} - 2 G_i \in \{4 m_i, 4 m_i + 1\}$. Thus for every internal time
  $e_i + t$ ($1 \le t \le G_i - 1$),
  $B(e_i + t) - B(c_{i+1}) = 3 a - 2 t - (3 d_{i+1} - 2 G_i) \le 3(m_i - 1) - 2 - 4 m_i = -m_i - 5 < 0$.
  Meanwhile $B(c_{i+1}) - B(c_i) = 3(d_{i+1} - d_i) - 2(d_i + G_i) \le -5 d_i + 4 m_i + 1 < 0$
  for all $d_i \ge 2$. Therefore $B(c_0) > B(c_1) > \dots \to -\infty$
  (attained future maxima), every $c_i$ is a strict global future maximizer
  (hence pd), NO internal gap run start is pd, and every block clearance is
  $Q_i = 3 d_{i+1} - 2 G_i \ge 4 m_i \to \infty$ (hence formal `H1` by `L577`).
  Thus the consecutive pd run starts are literally $c_0, c_1, \dots$ with
  $d_{i+1}/d_i \ge 21/20 > 1$, so Corollary (a2) applies **verbatim** to every
  tape in the family.
- *Exact Hausdorff dimension $3/5$:* The forced `0`s occupy at most
  $2 + G_i / m_i = O(G_i d_i^{-1/2})$ positions in $g_i$, so the number of free
  bits in $g_i$ is $F_i = G_i(1 - O(d_i^{-1/2}))$, while
  $G_i / d_i = \frac{3}{2} \cdot \frac{21}{20} + O(d_i^{-1/2}) \to \gamma = \frac{3}{2} r$.
  Putting the uniform Bernoulli$(1/2)$ measure on all free bits gives
  $\liminf_{N \to \infty} F(N)/N = \lim_{i \to \infty} F(e_i)/e_i = \frac{\gamma}{r + \gamma} = \frac{3/2}{1 + 3/2} = 3/5$
  at every point, matching the exit-cover upper bound $3/5$.

Without the forced-`0` guard, setting
$G_i = \lfloor 3 d_{i+1}/2 \rfloor - m_i$ with completely unrestricted
interiors also gives $\gamma = \frac{3}{2} r$, exact Hausdorff dimension $3/5$,
formal `H1` (every internal pd point in $g_i$ must beat $B(c_{i+1})$, forcing
depth $a \ge (3 d_{i+1} - 2 G_i)/3 \ge \frac{2}{3} m_i \to \infty$), and
irrational entrance directly via the **block theorem** (a1) (since
$G_i \le \frac{3}{2} d_{i+1}$); however, an all-ones interior $0 1^{G_i - 2} 0$
has $B(e_i + 1) - B(c_{i+1}) = 3(G_i - 2) - 2 - (3 d_{i+1} - 2 G_i) = 5 G_i - 3 d_{i+1} - 8 > 0$,
creating internal pd run starts inside gaps, which is why the guarded family
is used for Corollary (a2).

---

## Proof of (b1): Zero-import raw-row threshold core

Every follower of exit $e_i$ obeys $2^{e_i} \le |a_i P + C_i q| \le H_i(|P| + q)$.
Putting $V_i := 2^{-e_i}(a_i, C_i)$, the block recursion becomes
$V_{i+1} = f_i V_i + (0, h_i)$ with
$f_i = 3^{d_i + o_i} / 2^{d_{i+1} + G_i}$ and
$h_i = B_i / 2^{d_{i+1} + G_i}$. Using $B_i < 2^{G_i} (3/2)^{o_i}$ gives

$$
\log_2 f_i = u d_i + (\alpha o_i - G_i) - (d_{i+1} - d_i)
\le -(r - 1 - K) d_i,
\qquad
\log_2 h_i < u o_i - d_{i+1} \le -(r - L) d_i.
$$

- *Strict interior ($r - 1 > K$ and $r > L$):* Both $f_i \le 2^{-c_1 d_i}$ and
  $h_i \le 2^{-c_2 d_i}$ decay super-exponentially, so $V_i \to (0, 0)$ and
  $e_i - \log_2 H_i = -\log_2 \max(V_i) \to +\infty$.
- *Boundary $\alpha \rho < 1$ ($r - 1 = K, r > L, \alpha \rho < 1$):* Here
  $K = u$, $f_i \le 1$, and $\sum_{i \ge 0} h_i < \infty$. Because $G_i \ge 1$
  and $o_i \le \rho G_i$, each step satisfies
  $-\log_2 f_i = (d_{i+1} - r d_i) + (1 - \alpha \rho) G_i + \alpha(\rho G_i - o_i) \ge 1 - \alpha \rho > 0$.
  Hence $\prod_{j = m}^{i - 1} f_j \to 0$ as $i \to \infty$ for every fixed
  $m$. Splitting $V_i = (\prod_{j=0}^{i-1} f_j) V_0 + \sum_{k=0}^{i-1} (\prod_{j=k+1}^{i-1} f_j)(0, h_k)$
  at $k < m$ vs $k \ge m$ and sending $i \to \infty$ then $m \to \infty$ proves
  $V_i \to (0, 0)$.
- *Sharpness on both failing sides:* Take $d_{i+1} = \lceil r d_i \rceil$. If
  $r - 1 < K$, set $G_i = 1$ (if $\alpha \rho \le 1$) or
  $G_i = \lfloor \gamma d_i \rfloor, o_i = \min(G_i - 2, \lfloor \rho G_i \rfloor)$
  (if $\alpha \rho > 1$): then $\log_2 f_i \ge (K - r + 1) d_i - O(1)$, so
  $a_i / 2^{e_i} \to +\infty$. If $r \le L$, place all allowed zeros except the
  final zero first in $G_i = \lfloor \gamma d_i \rfloor$: its carry is at least
  $3^{o_i} 2^{G_i - o_i - 2}$, giving $\log_2 h_i \ge (L - r) d_i - O(1) \ge -O(1)$,
  so $C_{i+1}/2^{e_{i+1}} \ge h_i$ stays bounded below by a positive constant
  and $e_i - \log_2 H_i$ is bounded above at every late cut.

---

## Proof of (b2): Adapted Padé forced $v_3(X/G) = J$ and diagonal dominance

Recall $z = 2/3$, $y = 8 z^{131}$, $h_t = 1 + 2 z t$, $\gamma_0 = 2 z^2$,
$H_j = h_{t_j} + 2 z^{64 + 2j} \gamma_0^{t_j} h_{1 - t_j}$,
$c_j = z^{2j(j-1)} H_j$, $S(Y) = \sum_{j \ge 0} c_j Y^j$, and
$\sigma(j) = 2j(j - 1)$, $\tau(j) = -2 j^2 - 65 - t_j$. For $R \ge m \ge 1$,
$\Delta_j$ are signed maximal minors of $[c_{R + i - j}]_{1 \le i \le m, 0 \le j \le m}$,
$A_* = \sum_{j=0}^m \Delta_j y^j$,
$B_* = \sum_{j=0}^m \Delta_j y^j \sum_{0 \le \ell \le R - j} c_\ell y^\ell$,
$E_2 = 1 + m \sigma(R)$,
$E_3 = 131 R - \tau(R - m) - \sum_{i=1}^m \tau(R + 2i - m)$, and
$(X, Y) = 3^{E_3} 2^{-E_2}(2 A_*, A_* - B_*)$.

**1. Exact forced valuation $v_3(X/G) = J$.** Because $v_3(c_n) = \tau(n)$
satisfies strict concavity $\tau(n + 1) - 2\tau(n) + \tau(n - 1) \le -2$, in
every minor $\Delta_j$ the anti-diagonal / opposite-order permutation uniquely
minimizes $v_3$, and across $0 \le j \le m$ the unique strictly minimal $3$-adic
term of $A_*$ is $\Delta_m y^m$ with
$v_3(\Delta_m) = \sum_{i=1}^m \tau(R + 2i - m)$ and $v_3(y^m) = -131 m$. Hence
$v_3(X) = E_3 + v_3(\Delta_m) - 131 m = 131(R - m) - \tau(R - m) = 131(R - m) + 2(R - m)^2 + 65 + t_{R - m} = J$.
Since $Y$ is a $3$-adic unit (so $3 \nmid G = \gcd(X, Y)$), $v_3(X/G) = J$
unconditionally! Thus $H_{\mathrm{prim}} \ge 3^J$ and
$V - \log_2 H_{\mathrm{prim}} \le V - \alpha J$. Writing $\lambda = m/R$,
the leading $R^2$ coefficient is $2(1 + 2\lambda - \alpha(1 - \lambda)^2)$,
which is strictly negative precisely for
$\lambda < (\alpha + 1 - \sqrt{3\alpha + 1})/\alpha = 0.11737049... > 1/10$.
For $1 \le m \le 4$ and $R \ge 32$, bounding $V(R, m) \le V(R, 4)$ and
$J(R, m) \ge J_{\mathrm{lo}}(R, 4) := 131(R - 4) + 2(R - 4)^2 + 65$ with
$\alpha > 3/2$ gives
$V(R, 4) - \frac{3}{2} J_{\mathrm{lo}}(R, 4) = -R^2 - \frac{41}{2} R + \frac{2619}{2} \le -370.5 < 0$;
the remaining finite range $1 \le m \le 4, m \le R \le 31$ is verified
exhaustively in [the evidence script](evidence/main.py) (maximum primitive
floor $\le -21$).

**2. Diagonal-dominance real lower bound for $t_R = 1$ or $t_{R+1} = 1$.** Put
$f_N := z^{\sigma(N)}$, $k_N := z^{4N - 2}$, and $g_a := z^{2 a^2}$, so
$c_{N + i - j} = f_N k_N^{i - j} g_{i - j} H_{N + i - j}$. Uniformly
$h_{t_j} \le H_j < h_{t_j} + 1/100$ (as $2 z^{64}(7/3) < 1/100$). In any row
centered at $N$ with $t_N = 1$, the diagonal entry is $\ge 7/3$, and because
no three consecutive Thue–Morse bits are equal, at most one immediate neighbor
has bit $1$, bounding the absolute off-diagonal sum by

$$
\frac{4}{9}\left(\frac{10}{3} + \frac{2}{100}\right) + 2\left(\frac{7}{3} + \frac{1}{100}\right)\frac{(4/9)^4}{1 - (4/9)^5} = 1.67646395... < \frac{7}{3} - \frac{1}{2}.
$$

Any $M \times M$ matrix with row-wise diagonal dominance gap $\ge 1/3$ has
every eigenvalue of modulus $\ge 1/3$ (by evaluating at a maximal-coordinate
eigenvector), hence $|\det| \ge 3^{-M}$.

- If $t_R = 1$: prepend the row $(1, y, \dots, y^m)$ above $[c_{R+i-j}]$ (whose
  determinant is $\pm A_*$). Factoring $f_R$ and $k_R^{i - j}$ gives exact
  prefactor $f_R^m$ and top row $(k_R y)^j$ with dominance gap $> 1/2$, hence
  $|A_*| \ge f_R^m 3^{-(m+1)}$.
- If $t_{R+1} = 1$: set $N = R + 1$ and append the tail row
  $\sum_{\ell \ge 0} y^\ell c_{N + m + \ell - j}$ below rows $0, \dots, m - 1$
  relative to $N$. Because the $m$ Padé convolution coefficients vanish, this
  determinant equals $\pm y^{-(R+m+1)}(A_* S_\infty - B_*)$. After factoring
  $f_N^{m+1}$ and $k_N^{i - j}$, the $\ell \ge 1$ perturbations in the bottom
  row have row sum $< (7/3 + 1/100) \sum_{a \in \mathbb{Z}} g_a \frac{k_N y}{1 - k_N y} < 1/6$,
  leaving dominance gap $> 1/3$ and giving
  $|A_* S_\infty - B_*| \ge y^{R+m+1} f_{R+1}^{m+1} 3^{-(m+1)}$.

In either case, $|X|$ or $|Y|$ dominates the real combination up to a fixed
constant, and multiplying by $3^{E_3} 2^{-E_2}$ cancels $2^{-E_2} \cdot 2 \cdot 2^{m \sigma(R)} = 1$
at $2$ while the identity
$\sum_{i=1}^m (R + 2i - m)^2 = m(R + 1)^2 + m(m^2 - 1)/3$ gives
$E_3 - m \sigma(R) = \frac{2}{3} m^3 + O(R^2)$, yielding
$\log_2 \max(|X|, |Y|) \ge \frac{2}{3}\alpha m^3 - O(R^2)$ (since $m > R/10$).

---

## Proof of (b3)–(b6): Two-sided TM valuations, multi-row obstruction, Gauss $2$-cut witnesses, and slow-growth `H1`

**1. Two-sided Thue–Morse determinant valuations (b3).** Prepending one dummy
`0` ($Y_0 = 2P - q$) and indexing $Y_j$ immediately before the stretch
preceding run $2j$, each single inverse stage is
$W \mapsto 2 z^{64 + i} \gamma_0^{t_i} W - h_{t_i} q$. Composing two stages
gives $Y_j = 8 z^{131 + 4j} Y_{j+1} - H_j q$ with
$(T_j, A_j) = (2 j^2 + 132 j, 2 j^2 + 129 j)$ (forward slope
$3^{131 + 4j} / 2^{134 + 4j}$). Reducing modulo $8$ yields
$Y_j \equiv -h_{t_j} q \pmod 8$ directly from $8 z^{131+4j}$ and
$H_j \equiv h_{t_j} \pmod 8$. At $3$, the preceding main run gives
$Y_j = 3^{63 + 2j + t_{2j - 1}} M_{2j - 1}$, while the hop bridge gives
$2^{64 + 2j + 3 t_{2j - 1}} M_{2j - 1} \equiv (1 + 6 t_{2j - 1}) q \equiv q \pmod 3$,
and using $t_{2j - 1} = 1 - t_{j - 1}$ gives
$Y_j / 3^{63 + 2j} \equiv 3^{1 - t_{j-1}} \cdot 2^{-(64 + 2j + 3 t_{2j - 1})} q \equiv t_{j - 1} q \pmod 3$!
Factoring $3^{63 + 2(D + pi + j)}$ across rows and columns of
$\mathcal{D} = \det[Y_{D + p i + j}]_{0 \le i,j < n}$ immediately gives
$v_3(\mathcal{D}) \ge \sum_{i=0}^{n-1}(63 + 2(D + (p+1)i)) = n(63 + 2D) + (p + 1) n(n - 1)$,
with equality iff $3 \nmid q \det[t_{D + p i + j - 1}]$.

At $p = 1$ with $2^h \mid D$ and $2^h \ge 2n - 1$, $t_{D + i + j} = t_D \oplus t_{i + j}$
for all $0 \le i, j < n$, so $Y_{D + i + j} \equiv -q(1 + 4 t_{D + i + j}) \pmod 8$
(since $2 z = 4/3 \equiv 4 \pmod 8$). Subtracting row $0$ from rows
$1, \dots, n - 1$ clears the constant $-q$ and makes every entry in rows
$1, \dots, n - 1$ divisible by $4$, proving $v_2(\mathcal{D}) \ge 2(n - 1)$
unconditionally; dividing rows $1, \dots, n - 1$ by $4$ reduces the matrix
modulo $2$ to first row $(1, \dots, 1)$ and lower rows
$(t_{i + j} - t_j) \bmod 2$ (invariant under complementation $t \mapsto 1 - t$),
which is identically the mod-$2$ reduction of $[(-1)^{t_{i+j}}]_{0 \le i,j < n}$
after subtracting row $0$ and dividing rows $1, \dots, n - 1$ by $2$. Thus
$v_2(\mathcal{D}) = 2(n - 1)$ for every odd-denominator follower iff
$\det[(-1)^{t_{i+j}}]/2^{n-1}$ is odd — verified explicitly at $(4, 1, 2)$,
$(8, 1, 3)$, $(8, 1, 4)$, $(16, 1, 6)$, $(16, 1, 8)$ and $(8, 8, 2)$ (aligned
to `end+1` bit lengths $1021, 2053, 2429, 3023$) in
[the evidence script](evidence/main.py).

**2. Multi-row growing-cardinality obstruction and $i = 4$ gain (b4).** On
the single-run Thue–Morse tape ($s_j = 64 + j + t_j + t_{j+1}$,
$\delta_j = 66 + j + 3 t_{j+1}$, $B_j = 1 + 6 t_{j+1}$), expanding the $k$-th
future inverse toll $T_{b, k}$ (at $2$) and $k$-th past forward toll $V_{b, k}$
(at $3$) across offsets $b = i + h$ and normalizing by the $h = 0$ entry yields
$3^{-h}(2/3)^{k h} u_{h, k}$ (future) and $2^{-h}(3/2)^{k h} v_{h, k}$ (past).
Because any length-$m$ Thue–Morse interval has $m/2 + O(1)$ ones with error at
most $1$, the difference of two equal-length counts takes at most $5$ values,
the sum of two such differences at most $9$ values, and the toll ratio in
$\{1, 7\}$ takes at most $3$ values, capping the profile factor count per
non-base column at $5 \cdot 9 \cdot 3 = 135$. Thus among the first
$K_l = l \cdot 135^{l - 1}$ layers at either prime, $l$ layers share a joint
profile across all $l$ columns. After absorbing nonzero column scalars, those
$l$ rows form a generalized Vandermonde matrix $[x_h^{k_r}]$ with distinct
positive nodes $x_h = (2/3)^h$ (or $(3/2)^h$), which is nonsingular by
Descartes' rule of signs. Therefore some layer $k < K_l$ has nonzero linear
combination at each prime.

For the first nonzero layer $k < K_l$, clearing the common $2, 3, 7$-denominator
gives a nonzero numerator of bit length at most
$i/2 + O((k + 1)(w + 1) + \log l)$, delaying valuation by at most $i/2 + o(i)$
(since $K_l(w + 1) = o(i)$). Meanwhile the remainder after layer $k$ exceeds
layer $k$'s base valuation by at least $i - O(1)$ at $2$ and $i - k - O(1)$ at
$3$, locking both exact valuations:
$v_2(L_i(U)) \le E + O(k(i + k + w)) = E + o(i^2)$ and
$v_3(\text{intercept}) = o(i^2)$. Because successive slope terms have $3$-orders
separated by $\ge i + O(1) > i/(2\alpha) \ge v_3(c_h)$, the slope is nonzero
and retains ternary factor $3^{D_i - o(i^2)}$ after full gcd division; since
$D_i = i^2/2 + O(i)$ and $E = i^2/2 + o(i^2)$, the primitive surplus is at most
$E - \alpha D_i + o(i^2) = -(\alpha - 1) i^2/2 + o(i^2)$. At $i = 4$, rows
$4, 5, 6$ with multipliers $(-10, 31, -27)$ annihilate both $k = 0$ layers
($(9, 9, 7)$ and $(7, 4, 2)$), leaving second future layer valuation $73$
($E = 484 \implies$ raw order $557$) and unique second past layer ternary order
$68$, with post-$3^{68}$ height
$10 \cdot 2^{141} 3^{199} + 31 \cdot 2^{71} 3^{268} + 27 \cdot 3^{337} < 2^{539}$,
yielding net positive gain $> 18$ bits.

**3. Constructive positive $2$-cut next-bit witnesses (b5).** Let $r_N$ be the
shifted residue of an irrational tape, and let
$\Lambda_N := \{(a, c) \in \mathbb{Z}^2 : a r_N + c \equiv 0 \pmod{2^N}\}$.
Its shortest Euclidean vector length $\lambda_N \to \infty$ (any bounded vector
repeating infinitely often would give a rational entrance). A Gauss-reduced
basis $\{v_1, v_2\}$ of $\Lambda_N$ satisfies
$\|v_1\|, \|v_2\| \le \frac{2}{\sqrt{3}} 2^N / \lambda_N$ (by determinant
$2^N$ and angle $\ge \pi/3$). On $\Lambda_N / 2\Lambda_N$, the two
$\mathbb{F}_2$-linear characters $\chi_1(a, c) = a \bmod 2$ and
$\chi_2(a, c) = ((a r_{N+1} + c)/2^N) \bmod 2$ are independent regardless of
the parity of $r_N$ because $\chi_1(0, 2^N) = 0, \chi_2(0, 2^N) = 1$ and
$\chi_1(1, -r_N) = 1$. Selecting the coset with $(\chi_1, \chi_2) = (1, 1)$
and rounding basis coordinates in $2\Lambda_N$ about $(R_0, R_0)$ with
$R_0 := 1 + 2(\|v_1\|_1 + \|v_2\|_1)$ yields a vector $(a, c)$ with $a, c > 0$,
$a$ odd, $v_2(a r_{N+1} + c) = N$ exactly (so $v_2(a U + c) = N$ and the form
breaks at the very next bit), and $\max(a, c) = O(2^N / \lambda_N)$, giving
diverging gain $\log_2(2^N / \max(a, c)) \to \infty$. Because
$\det[F_0, F_1] = I = 2^{d_0} B_0 \ne 0$, the adjugate gives
$I \mathbb{Z}^2 \subseteq \mathbb{Z} F_0 + \mathbb{Z} F_1$, realizing
$I(a U + c)$ inside $\mathbb{Z} F_0 + \mathbb{Z} F_1$ with only a fixed
constant factor loss. Conversely, if a tape has rational entrance $P/q$, then
every nonroot form $a U + c$ obeys $2^N \le |a P + c q| \le \max(|a|, |c|)(|P| + q)$,
bounding the gain by $\log_2(|P| + q)$.

**4. Slow-growth linear/polynomial long-gap `H1` exclusion (b6).** For
$d_i = 64 + i$ or $d_i = (8 + i)^2$ with $G_i = d_i$ and $o_i \le d_i / 4$, we
have $c_i / d_i \to \infty$, $3 d_{i+1} - 2 G_i \ge d_i \to \infty$, and
internal gap scores $\le \frac{3}{4} d_i - 2 e_i \to -\infty$, certifying
attained future maxima and formal `H1` (`L577`). The raw-row recursion gives
$f_i \le 3^{(5/4) d_i} / 2^{2 d_i} = (3^{5/4}/4)^{d_i}$ ($3^5 = 243 < 256 = 4^4$)
and $h_i < (3/2)^{d_i/4} / 2^{d_i} = ((3/2)^{1/4}/2)^{d_i}$ ($3 < 32$), so both
bases are strictly below $1$, forcing $V_i \to (0, 0)$ and
$e_i - \log_2 H_i \to +\infty$, excluding every fixed odd-denominator rational
entrance (all-even first-hop gains: $65$ for linear and $81$ for polynomial).
By contrast, for unit gaps $G_i = 1$, $e_i - \log_2 a_i = d_i - u \sum_{h < i} d_h + i \to -\infty$,
so raw exclusion fails without long gaps. All six hostile cycle controls
(`-5`, `-17`, `23/5`, `187/5`, `3811/29`, and `L13737`, including native exit
determinants $v_2 = 0, v_3 = 1, 3, 1, 6, 8, 64$ and Padé transplants
$2, 4, 2, 6, 8, 65$) are verified in [the evidence script](evidence/main.py).
$\blacksquare$
