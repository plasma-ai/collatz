---
name: theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_proof
desc: |
  Proof of L13709: endpoint-uniform barrier descent at X = B + 1, single-barrier
  equivalence via L5432 and fertile sibling-parent selection, Vandehey-free
  four-zone annular boxed floor and liminf B e_log(B) = 0 exclusion of
  divergence via entropy_route s02/s04/s08/s14.1-14.3, and multi-window
  critically-tilted dyadic-shell bounds.
tags: []
sources: []
created: 2026-12-08T14:34:51Z
updated: 2026-12-08T21:50:00Z
---

# theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_proof

[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|..]]

***

## Proof of Clause (a): Endpoint-uniform threshold $\gamma > 1$

Assume $E(X, B) \le K X B^{-\gamma}$ for all $X \ge 1$ and $B \ge 1$, with
$K > 0$ and $\gamma > 1$. Set
$B_0 := \max\!\bigl(2, \lceil (2 K)^{1/(\gamma - 1)} \rceil + 1\bigr)$.
For every integer $B \ge B_0$, we have $B + 1 \le 2 B$ and
$B^{\gamma - 1} > 2 K$, so evaluating at $X = B + 1$ gives

$$
E(B + 1, B) \le K (B + 1) B^{-\gamma} \le 2 K B^{-(\gamma - 1)} < 1.
$$

Because $E(B + 1, B)$ is a nonnegative integer, $E(B + 1, B) = 0$. Therefore
every integer $n = B + 1 > B_0$ satisfies $\min_{r \ge 0} C^r(n) \le B = n - 1$.
By strong induction on $n$, every positive integer orbit eventually enters
$[1, B_0]$. Consequently no positive orbit diverges, and every positive cycle
$Z$ has basin minimum $m_Z := \min(\mathrm{Basin}(Z)) \le B_0$.

For any integer $m > 1$:

- if $m$ is even, then $C(m) = m/2 < m$;
- if $m \equiv 1 \pmod 4$, then $4 \mid (3m + 1)$, so
  $S(m) \le (3m + 1)/4 < m$.

Hence every basin minimum $m_Z > 1$ satisfies $m_Z \equiv 3 \pmod 4$. Since
distinct cycles have disjoint basins, their basin minima are pairwise distinct
elements of $\{1\} \cup \{m \in [2, B_0] : m \equiv 3 \pmod 4\}$, whose
cardinality is $1 + \lfloor (B_0 + 1)/4 \rfloor$.

For the dyadic-shell bound $E(2^{L+1} - 1, 2^L) \le C_1 2^L (L + 1)^2 e^{-c_B L}$
with $c_B > \ln 2$, the right-hand side tends to $0$ as $L \to \infty$ and is
strictly less than $1$ for all $L \ge L_0$. Thus $E(2^{L+1} - 1, 2^L) = 0$ for
all $L \ge L_0$, so every $n \in [2^L, 2^{L+1})$ drops to $[1, 2^L]$; by
induction on $L$, every positive orbit enters $[1, B'_0]$ where
$B'_0 := 2^{L_0}$, giving no divergent orbit and at most
$1 + \lfloor (B'_0 + 1)/4 \rfloor$ positive cycles.

## Proof of Clause (b): Exact single-barrier equivalence via `L5432`

Fix an integer $B \ge 1$.

**($\Rightarrow$)** If every positive $C$-orbit visits $[1, B]$, then
$E(X, B) = 0$ for every $X \ge 1$, so $\liminf_{X \to \infty} E(X, B)/X^{21/32} = 0$.

**($\Leftarrow$)** Suppose toward a contradiction that some positive orbit
satisfies $\min_{r \ge 0} C^r(n_0) > B$. Passing to the first odd term after
an odd step along this orbit gives an odd integer $q > B$ with $3 \nmid q$
such that $\min_{r \ge 0} C^r(q) > B$.

Let $a_0 \in \{1, 2\}$ satisfy $2^{a_0} q \equiv 1 \pmod 3$, and for $m \ge 1$
define $v_m := (2^{a_0 + 2m} q - 1)/3$. Since $a_0 + 2m \ge 3$, every $v_m$ is
odd, $v_m > q > B$, and $S(v_m) = q$. Because $\operatorname{ord}_9(2) = 6$,
two of every three consecutive indices $m \ge 1$ satisfy $3 \nmid v_m$ (fertile
odd parents of $q$).

At most one $v_m$ can be periodic, because $q$ lies on at most one cycle and a
cycle contains at most one odd predecessor of $q$. Moreover, each low start
$u \in [1, B]$ can visit at most one non-periodic parent $v_m$: if
$C^{r_1}(u) = v_{m_1}$ and $C^{r_2}(u) = v_{m_2}$ with $r_1 < r_2$, then
$C^{r_1 + 1 + j}(u) = 2^{a_1 - j} q$ is even for $0 \le j < a_1$ and equals $q$
at $j = a_1$. Because $v_{m_2}$ is odd, $r_2 \ge r_1 + 1 + a_1$, which forces
$C^{r_2 + 1 + a_2}(u) = q = C^{r_1 + 1 + a_1}(u)$ and places $v_{m_2}$ on the
cycle of $q$, contradicting non-periodicity.

Since there are infinitely many fertile odd parents $v_m$ and only $B$ integers
in $[1, B]$, there exists a fertile odd parent $v > B$ ($3 \nmid v$) that is
not reached from any $u \in [1, B]$. Every predecessor $n$ of $v$ therefore
stays strictly above $B$ prior to hitting $v$, and stays strictly above $B$
thereafter because $S(v) = q$ and $\min_{r \ge 0} C^r(q) > B$. Applying
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]]
to fertile odd $v$ gives

$$
E(X, B) \ge \#\{1 \le n \le X : n \text{ reaches } v\} \ge 2^{-46} (X / v)^{21/32}
\qquad \text{for all } X \ge 64 v,
$$

contradicting $\liminf_{X \to \infty} E(X, B)/X^{21/32} = 0$. Hence every
positive orbit enters $[1, B]$, and the basin-minimum congruence from Clause
(a) bounds the number of positive cycles by $1 + \lfloor (B + 1)/4 \rfloor$.

## Proof of Clause (c): Annular boxed floor and $\liminf B e_{\log}(B) = 0$

### Part (c1): Annular floor $[a, X]$ (Vandehey-free four-zone boxed proof)

Let $y \pmod{3^{q_0}}$ ($q_0 = 3{,}561{,}250$) be the fixed favorable cylinder
of the Vandehey-free `entropy_route` sections
[[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
[[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
[[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]]
(eq. (27)–(41), initial block length $p_0 = 3{,}176{,}250$), and
[[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
Sections 14.1–14.3 (equations (74) and (79)–(83) only; Section 14.4 / Theorem
9.1 / `L13549` / Vandehey are not used). Write $\sigma := \log_2 3$.

1. **Conditioning on the last $R = \lceil C \log n \rceil$ inverse gaps at a
   nonperiodic target $t_0 \equiv y \pmod{3^{q_0}}$.** For depth $n$ and
   central total $s = 2 n + O(\sqrt{n})$, let $j = j(n)$ be the largest index
   with $S_j + \delta_j \le n$ and $t := n - S_j \in [\delta_j, \delta_j + \delta_{j+1})$
   ($n < 13 \delta_j$). By `s14` (83), the selected final density satisfies
   $G_{\mathrm{fin}}^{n, s}(t_0 \bmod 3^n) \ge \kappa \pi_n(s) \asymp n^{-1/2}$,
   and by `s08` (32)–(34) the fixed-degree packing functional obeys
   $K_{j, \deg w} f \le \frac{97}{128} \operatorname{av}(f)$ at precision
   $\le \delta_j + \delta_{j+1}$. For any terminal $R$-gap word $b$ of total
   $g \le 3 R$, let $G_{\mathrm{fin}}^{n, s}(\cdot \mid b)$ be the density
   conditioned on the last $R$ letters equaling $b$.
   - *Coarse comparison at precision $H := \lfloor t/2 \rfloor$ ($M := t - H$):*
     $Y_{ub} \bmod 3^H$ depends only on the first $H$ letters of $u$; exact
     falling-factorial ratios give
     $\pi_{M - R}(v - g)/\pi_M(v) = 1 + O(R / M^{2/5})$ uniformly on
     $|v - 2 M| \le M^{3/5}$ ($R \le g \le 3 R$), while Chernoff and
     fixed-degree packing (`97/128`) bound the tail error by
     $e^{-\Omega(M^{1/5})} = o(n^{-1/2})$.
   - *Inverse telescoping lift from $H$ to $t$:* Putting
     $\nu_{\ell, h}(x, l) := \Pr(Y_\ell \equiv x \bmod 3^h,\, L_\ell = l)$ and
     $J_{\ell, h} := \|(I - P_h)\nu_{\ell, h}\|_1$, appending one gap gives
     $\nu_{\ell, h}(x, l) = 2 B(x, l + 1) - B(x, l)$ where
     $B(x, l) := \nu_{\ell+1, h}(x + 3^\ell 2^{-l}, l)$, whence
     $J_{\ell, h} \le 3 J_{\ell+1, h}$ and $J_{\ell, h} \le 3^{h - \ell} J_{h, h}$
     ($h > \ell$). By `s14` (74), $J_{h, h} = O_B(h^{-B})$ for every $B > 0$,
     so lifting from $H \asymp n$ to $t$ costs at most
     $t \cdot 3^R \sup_{h > H} J_{h, h} = O_A(n^{-A}) = o(n^{-1/2})$. Hence
     uniformly in $b$ ($g \le 3 R$),
     $G_{\mathrm{fin}}^{n, s}(t_0 \bmod 3^n \mid b) \ge (1 - o(1)) G_{\mathrm{fin}}^{n, s}(t_0 \bmod 3^n) - o(n^{-1/2})$.

2. **Two-sided control of every intermediate vertex.** For any selected word
   of length $n$ and total valuation $s$, write $A_i = g_1 + \dots + g_i$ and
   $L_l = s - A_{n - l}$ ($l = n - i$). By `s08` (initial block offset
   $\le 3/4$, regular suffix $\le 2^{-8}$, terminal suffix exponentially small),
   $0 \le Y_i \le Y_{\mathrm{full}} < 1 \le t_0$, so every intermediate odd
   vertex $x_i = (t_0 - Y_i) 2^{A_i}/3^i$ is positive and obeys both:
   - *Lower bound:* As in `s08`, every prefix $i \ge p_0$ obeys
     $A_i / i \ge 1.76 > \sigma$, hence $2^{A_i}/3^i > 1$, while for $i < p_0$,
     $A_i \ge i \implies 2^{A_i}/3^i > 2^{-p_0}$. Thus every odd vertex satisfies
     $x_i > (t_0 - 1) 2^{-p_0}$, and every intermediate even vertex exceeds its
     following odd vertex.
   - *Upper bound ($x_i \le D_0 Y$ whenever $t_0 2^s / 3^n \le Y$, fixed $D_0 > 2$):*
     Since $x_i < (t_0 2^s / 3^n) \cdot 3^{n - i} 2^{-(s - A_i)}$, we enforce
     $3^{n - i} 2^{-(s - A_i)} \le D_0$ across four zones:
     - *Zone 1 ($1 \le l \le R$):* $3^l 2^{-L_l}$ is a mean-$1$ martingale;
       Doob's maximal inequality and Chernoff give fair mass $\ge 1 - 1/D_0 - o(1) > 1/2 - o(1)$
       to $R$-words with $\max_{l \le R} 3^l 2^{-L_l} \le D_0$ and $L_R \le 3 R$,
       preserving density $\ge \kappa_1 \pi_n(s)$ after averaging Step 1.
     - *Zone 2 ($R < l \le t$):* Deleting words with $L_l < \sigma l$ for some
       $R < l \le t$ has fair probability $O(e^{-c R}) = o(n^{-1/2})$ (for
       $C > 1/(2 c)$), transferring via the $j$-th fixed-degree packing gate to
       $o(n^{-1/2})$ pointwise loss.
     - *Zone 3 ($S_{j-1} \le i < S_j$, length $z := \delta_{j-1}$):* Deleting
       words whose trailing segment of length $l_1 = S_j - i$ has total
       $< \sigma l_1 - z^{2/3}$ has fair probability $\le z 2^{-z^{2/3}}$,
       charged at the $(j - 1)$-st gate; on survivors, the terminal suffix
       surplus $(2 - \sigma) t - O(\sqrt{n \log n})$ absorbs $z^{2/3}$, giving
       $(s - A_i) - \sigma(n - i) > 0$.
     - *Zone 4 ($0 \le i < S_{j-1}$):* For any earlier block ending at
       $b = S_m$ ($m \le j - 1$, length $\delta_{m-1}$), every gap is $\ge 1$,
       giving $(s - A_i) - \sigma(n - i) \ge (2 - \sigma)(n - b) - (\sigma - 1)(b - i) - o(\delta_m) > 0$
       because $\frac{n - b}{\delta_{m-1}} \ge \frac{\delta_j + \delta_{j-1}}{\delta_{j-2}} > \frac{21}{11} = 1.90909\dots > \frac{\sigma - 1}{2 - \sigma} = 1.40942\dots$
       (and the initial block has fixed length $p_0 = O(1) \ll n$).
     Thus every odd vertex on surviving inverse paths is $\le D_0 Y$, and every
     ordinary Collatz vertex on the path is $\le 3 D_0 Y + 1$.

3. **Counting and elementary two-parent routing from any fertile $a \ge 1$ ($3 \nmid a$).**
   Over $\asymp \sqrt{U}$ consecutive depths $n$ around $U/\ln(4/3)$
   ($U := \ln(Y/t_0)$) with $s(n) := \lfloor \log_2(Y/t_0) + \sigma n \rfloor$,
   each depth lies in $|s(n) - 2 n| = O(\sqrt{n})$ with
   $t_0 2^{s(n)}/3^n \in (Y/2, Y]$ and produces
   $\gg 2^{s(n)} 3^{-n} \pi_n(s(n)) \gg Y / (t_0 \sqrt{U})$ valid words.
   Because $t_0$ is nonperiodic, distinct depths yield distinct odd starts,
   giving $\gg Y / t_0$ starts whose entire ordinary path to $t_0$ stays inside
   $((t_0 - 1) 2^{-p_0},\, 3 D_0 Y + 1]$.

   Given any fertile $a \ge 1$ ($3 \nmid a$), the six exponents $2 \le e_1 \le 7$
   hit all units mod $9$ ($\operatorname{ord}_9(2) = 6$), producing two
   distinct fertile odd parents $p_i = (2^{e_i} a - 1)/3 \ge a$ (since
   $(4 a - 1)/3 \ge a$), at most one of which can lie on a cycle through $a$.
   Pick a nonperiodic $p \in \{p_1, p_2\}$ ($a \le p < 43 a$, connecting peak
   $2^{e_1} a \le 128 a$). Because $2$ generates $(\mathbb{Z}/3^{q_0+1}\mathbb{Z})^\times$,
   choose $e' \ge 1$ solving $2^{e'} p \equiv 1 + 3 y \pmod{3^{q_0+1}}$, and
   add a fixed multiple of $\phi(3^{q_0+1}) = 2 \cdot 3^{q_0}$ so that
   $t_0 := (2^{e'} p - 1)/3 \equiv y \pmod{3^{q_0}}$ is odd, nonperiodic, and
   satisfies $t_0 - 1 > 2^{p_0 + 1} a$ while $t_0 \le C_1 a$ and
   $2^{e'} p \le C_2 a$ (absolute constants $C_1, C_2$ depending only on
   $q_0, p_0$). Then $(t_0 - 1) 2^{-p_0} > 2 a > a$, and the connecting steps
   $t_0 \to 2^{e'} p \to \dots \to p \to 2^{e_1} a \to \dots \to a$ stay in
   $[a, C_2 a]$. For $X \ge C_3 a$ (choosing $Y := (X - 1)/(3 D_0)$ with
   $C_3 := \max(C_2, 6 D_0 C_1 e^{U_0})$), every counted start has its entire
   ordinary Collatz path to $a$ inside $[a, X]$ and yields $\ge c_1 X / a$
   starts. For $a \le X < C_3 a$, the time-$0$ start $n = a \in A(a, X)$ gives
   $\#A(a, X) \ge 1 \ge C_3^{-1} (X / a)$. Setting
   $c_{\mathrm{ann}} := \min(c_1, C_3^{-1})$ proves (c1) for all $X \ge a$.

### Part (c2): Additive unions

Let $A(a, X) := \{1 \le n \le X : n \text{ reaches } a \text{ with entire } C\text{-path in } [a, X]\}$.

- If $S$ consists of pairwise orbit-disjoint fertile targets ($3 \nmid a$),
  the sets $A(a, X)$ ($a \in S, a \le X$) are pairwise disjoint, giving
  $\#\bigcup_{a \in S} A(a, X) \ge c_{\mathrm{ann}} X \sum_{a \in S,\, a \le X} 1/a$.
- If $a_1 < a_2 < \dots < a_m$ are fertile targets appearing in chronological
  order along a single nonrepeating orbit, any $n \in A(a_i, X) \cap A(a_j, X)$
  with $i < j$ must reach $a_i$ before $a_j$ (since the orbit is nonrepeating),
  contradicting that the path to $a_j$ stays $\ge a_j > a_i$. Thus the sets
  $A(a_i, X)$ ($a_i \le X$) are pairwise disjoint.
- For arbitrary-order **fertile odd** targets ($3 \nmid a$) along a single
  nonrepeating orbit, the exponents $2 \le e \le 7$ supply two fertile odd
  parents $p_a = (2^e a - 1)/3 \ge a$ (since $\operatorname{ord}_9(2) = 6$ and
  $(4 a - 1)/3 \ge a$; note $e = 1$ would fail for $a = 11$ since $p_{11} = 7 < 11$,
  and $3 \mid a$ has no odd parent at all). At most one lies on the
  nonrepeating orbit; choosing an off-orbit fertile odd parent $p_a$ gives
  $a \le p_a < 43 a < 64 a$, and for $a \le X / 128$ the connecting step
  $p_a \to 2^e a \to \dots \to a$ stays in $[a, 128 a] \subseteq [a, X]$, so
  $A(p_a, X) \subseteq A(a, X)$ are pairwise disjoint and sum to at least
  $(c_{\mathrm{ann}}/64) X \sum_{a \in S,\, a \le X/128} 1/a$. If the orbit
  may enter a cycle, widening to $2 \le e \le 13$ yields $4$ fertile odd
  parents $\ge a$ of which at most $2$ can be orbit predecessors (one on the
  cycle and one off-cycle entry), so an off-orbit fertile odd parent
  $p_a < 2731 a < 4096 a$ exists with connecting peak $2^e a \le 8192 a \le X$
  for $a \le X / 8192$, giving coefficient $c_{\mathrm{ann}}/4096$.

### Part (c3): Weak permanent roots and $\liminf B e_{\log}(B) = 0$

A positive integer $a$ is a weak permanent root if $\min_{r \ge 0} C^r(a) = a$.
For any start $n \in A(a, X)$ of a fertile weak permanent root $a > B$, the
path stays $\ge a$ until hitting $a$ and stays $\ge a$ thereafter, so
$\min_{r \ge 0} C^r(n) = a$ exactly. Hence the sets $A(a, X)$ are pairwise
disjoint across all distinct fertile weak permanent roots $a > B$, even those
on the same orbit. Summing (c1) over any finite subset of such roots and using
Abel summation ($\underline{d}_{\log} \ge \underline{d}$) yields

$$
e_{\log}(B) \ge c_{\mathrm{ann}} \sum_{\substack{a > B \\ a\text{ fertile weak perm. root}}} \frac{1}{a}.
$$

Now suppose $x_0, x_1, \dots \to \infty$ is a divergent $C$-orbit. After the
first odd step, every odd term $(3x + 1)/2^g$ is coprime to $3$ (fertile).
Every strict tail minimum $r_j := \min\{x_t : t \ge t_j\}$ is odd (otherwise
$r_j/2$ would be a smaller tail term), so all sufficiently large tail minima
$r_1 < r_2 < \dots$ are fertile weak permanent roots. Moreover, if $r_j = x_t$
is a strict tail minimum, then $x_{t+1} = 3 r_j + 1$ and $x_{t+2} = (3 r_j + 1)/2$,
so the next strict tail minimum $r_{j+1}$ satisfies
$r_{j+1} \le (3 r_j + 1)/2$, i.e., $r_{j+1} + 1 \le \frac{3}{2}(r_j + 1)$.

For any $B$ larger than the first fertile tail minimum, let $r_m$ be the
smallest tail minimum $> B$. Then $r_{m-1} \le B$ gives
$r_m + 1 \le \frac{3}{2}(B + 1)$, and by induction
$r_{m+k} + 1 \le (\frac{3}{2})^{k+1}(B + 1)$ for all $k \ge 0$. Hence

$$
\sum_{r_j > B} \frac{1}{r_j}
> \sum_{k=0}^{\infty} \frac{1}{(3/2)^{k+1}(B + 1)}
= \frac{2}{B + 1},
$$

so $e_{\log}(B) \ge 2 c_{\mathrm{ann}} / (B + 1)$ for all sufficiently large
$B$, contradicting $\liminf_{B \to \infty} B e_{\log}(B) = 0$.

## Proof of Clause (d): Multi-window critically-tilted dyadic-shell inequalities

Set $B = 2^L$, $I = [B, 2B) \cap \mathbb{Z}$, $p = 1/\log_2 3$, and
$\eta = 1 - H_2(p) = 0.050044472811669\dots$. Note that $p/(1 - p) > 1$ and

$$
\log_2 F_t(n)
= s_t(n)\log_2(2p) + (t - s_t(n))\log_2(2(1 - p))
= \eta t + (s_t(n) - p t)\log_2\!\left(\frac{p}{1 - p}\right),
$$

because $p \log_2(2p) + (1 - p)\log_2(2(1 - p)) = 1 - H_2(p) = \eta$.

### Part (d1): Survivor bound and $k = 2, 20$ thresholds

Let $n \in I$ stay strictly above $B$ through step $k L$, with $k L \le B$. At
each odd step $x_t > B$ we have $T(x_t) = \frac{3}{2} x_t (1 + \frac{1}{3 x_t}) < \frac{3}{2} x_t \exp(\frac{1}{3 B})$,
while each even step multiplies by $1/2$. Multiplying over $0 \le t < k L$
gives

$$
B < x_{k L} < 2 B \cdot 3^{s_{k L}(n)} 2^{-k L} \exp\!\left(\frac{k L}{3 B}\right).
$$

Taking base-$2$ logarithms and dividing by $\log_2 3 = 1/p$ yields

$$
s_{k L}(n) > p k L - p - \frac{p k L}{3 B \ln 2} > p k L - 1 - \frac{k L}{3 B \ln 2}.
$$

Substituting into $\log_2 F_{k L}(n)$ (using $p/(1-p) > 1$) gives, for every
survivor $n$,

$$
F_{k L}(n) \ge \frac{1 - p}{p} \exp\!\left(-\frac{k L}{3 B}\log_2\frac{p}{1 - p}\right) 2^{k \eta L}.
$$

Applying Markov's inequality over $n \in I$ (where
$B^{-1}\sum_{n \in I} F_{k L}(n) = 2^{L \Delta_{k, L}}$) gives the stated
bound on $N_{k, L}$.

For $k = 2$, `L13632`'s numerical benchmark exponent is
$\nu = 5761472256199/6250000000000$ ($1 - \nu = 0.07816443900816$), so
$1 - 2\eta + \Delta_{2, L} < \nu$ holds for all large $L$ whenever
$\limsup_L \Delta_{2, L} < 2\eta - (1 - \nu) = 0.0219245066151\dots$,
driving the $N_{2, L}$ exponent strictly below $\nu$.
For $k = 20$, $20\eta = 1.0008894562333\dots > 1$, so
$\limsup_L \Delta_{20, L} < 20\eta - 1 = 0.0008894562333\dots$ makes
$1 - 20\eta + \Delta_{20, L} < -\delta < 0$ for all large $L$, forcing
$N_{20, L} < 1$, hence $N_{20, L} = 0$, for all sufficiently large $L$. Every
start in $[2^L, 2^{L+1})$ then drops to $[1, 2^L]$ within $20 L$ steps, which
by induction excludes divergent orbits and leaves finitely many cycles.

### Part (d2): Exact $j$-averaged lift identity

Write $n = j B + r$ with $0 \le r < B$. By the Terras parity bijection
([[theory/g0_cycles/L118_joint_local_blindness/_index|L118]],
[[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]]), the first $L$
shortcut parities depend only on $r = n \bmod 2^L$, and
$T^L(j B + r) = T^L(r) + j \cdot 3^{s_L(r)}$. Hence
$F_{2 L}(j B + r) = F_L(r) F_L(T^L(r) + j \cdot 3^{s_L(r)})$. For each fixed
$r$, $3^{s_L(r)}$ is odd and thus invertible modulo $B = 2^L$, so as $j$ runs
over $\mathbb{Z}/B\mathbb{Z}$ the residue $(T^L(r) + j \cdot 3^{s_L(r)}) \bmod B$
runs uniformly over $\mathbb{Z}/B\mathbb{Z}$. Using the Terras bijection again,
$\frac{1}{B}\sum_{x \bmod B} F_L(x) = (p + (1 - p))^L = 1$, and therefore

$$
\frac{1}{B}\sum_{j \in \mathbb{Z}/B\mathbb{Z}} 2^{L \Delta_{2, L}^{(j)}}
= \frac{1}{B}\sum_{r = 0}^{B - 1} F_L(r) \cdot 1
= 1.
$$

### Part (d3): Weighted parity-bias criterion

For each $t \ge L$, splitting $F_{t+1}(n) = F_t(n) \cdot (2p)$ when $T^t(n)$ is
odd and $F_t(n) \cdot 2(1 - p)$ when $T^t(n)$ is even gives

$$
\frac{Z_{t+1}}{Z_t} = 2(1 - p) + (4p - 2)\pi_t.
$$

Because $Z_L = \frac{1}{B}\sum_{r=0}^{B-1} F_L(r) = 1$, telescoping from
$t = L$ to $2L - 1$ and applying Jensen's inequality to the concave function
$\log_2$ yields

$$
\Delta_{2, L}
= \frac{1}{L}\sum_{t = L}^{2 L - 1} \log_2\!\bigl(2(1 - p) + (4p - 2)\pi_t\bigr)
\le \log_2\!\bigl(2(1 - p) + (4p - 2)\bar\pi_L\bigr).
$$

Solving $2(1 - p) + (4p - 2)\bar\pi < 2^{2\eta - (1 - \nu)}$ gives
$\bar\pi < 0.5292389043\dots$, forcing the $N_{2, L}$ exponent strictly below
`L13632`'s $\nu$.

### Part (d4): Cycle-density separation at $p_c$

Solving $(2p)^{p_c} (2(1 - p))^{1 - p_c} = 1$ gives
$p_c = -\log_2(2(1 - p)) / \log_2(p/(1 - p)) = 0.5662380382\dots$. Along any
cycle of shortcut period $N$ with $K$ odd steps, $F_{kL}(n)$ scales as
$((2p)^{K/N}(2(1 - p))^{1 - K/N})^{kL}$, which decays exponentially when
$K/N < p_c$ (e.g. $1 \leftrightarrow 2$ has $K/N = 1/2 < p_c$) and grows
exponentially when $K/N > p_c$ (e.g. the $3x + 5$ cycle has $K/N = 3/5 = 0.6 > p_c$).
On any positive $3x + 1$ cycle, the exact product identity gives
$2^N = \prod_{x \text{ odd}} (3 + 1/x) > 3^K$, so $K/N < 1/\log_2 3$; for any
**nontrivial** positive $3x + 1$ cycle, every odd vertex satisfies $x \ge 3$,
whence $2^N \le (10/3)^K$ and therefore
$K/N \ge 1/\log_2(10/3) = 0.5757166\dots > p_c = 0.5662380\dots$.
On $3x - 1$, the single start $n = 2^L \in I$ takes $L$ even steps to $1$ and
then stays at the fixed point $1 \mapsto 1$ for the remaining $19 L$ steps,
contributing

$$
\Delta_{20, L}
\ge \frac{1}{L}\log_2\!\left(\frac{1}{2^L} (2(1 - p))^L (2p)^{19 L}\right)
= \log_2(1 - p) + 19\log_2(2p)
= 4.93744189\dots
$$

for every $L \ge 1$. $\blacksquare$
