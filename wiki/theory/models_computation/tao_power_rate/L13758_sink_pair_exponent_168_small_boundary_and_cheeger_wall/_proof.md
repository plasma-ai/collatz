---
name: theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_proof
desc: |
  Proof of L13758: run-aligned floor-tiered sink-pair/small-hit gates, deep
  arrival threshold 2.979492999..., last-small-vertex decomposition (4), and
  fixed-anchor equivalence (5); self-contained short-block parity estimate,
  sparse-set bound (1), upgraded localization, shallow loads (3), suffix-time
  bound, common limit p, and 5x+1 drift; clocked 0.087k and strict 0.14k
  o(X^1.04) square sums; Haar rate beta, arithmetic zero cuts, and 13 -> 5
  Cheeger wall.
tags: []
sources:
  - D. Applegate and J. C. Lagarias, Density bounds for the 3x+1 problem. I.
    Tree-search method, Math. Comp. 64 (1995), 411-426, Theorem 2.1 and Table
    2.2 (library/applegate_lagarias_1995_density_bounds_1).
  - I. Krasikov and J. C. Lagarias, Bounds for the 3x+1 problem using
    difference inequalities, Acta Arith. 109 (2003), 237-258, Theorems 2.2 and
    6.1 (library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2,
    library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1).
created: 2026-12-10T01:28:00Z
updated: 2026-12-10T20:15:39Z
---

# theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_proof

[[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_index|..]]

***

Clauses (b1), (b2), (b3) clocked $0.087 k$, (c1), and the zero-cut witnesses of
(c2) are completely self-contained (zero imports). Clause (a) and the internal
Cheeger bound of (c2) consume the three boxed predecessor floor tiers
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]]
($\beta = 21/32$),
[[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]] /
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Krasikov–Lagarias (2003), Theorems 2.2]]
and
[[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|6.1]]
(or independently zero-float exact-rational
[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757(b2)]]
at $3^{13}$, $\beta = 0.863 > 0.84$), and
[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]]
($\beta = 1$). Clause (a2) and the strict $0.14 k$ part of Clause (b3) use
[[../library/applegate_lagarias_1995_density_bounds_1/_index|Applegate–Lagarias (1995), Theorem 2.1 and Table 2.2]].

Throughout, $X = 2^k$, $V_X = \{1, 3, \dots, X - 1\}$, $Y = \lfloor X^\eta \rfloor$,
$I = V_X \cap [1, Y]$, $\sigma = \log_2 3$, $a_0 = \sigma - 1$,
$b_* = 1/\sigma$, $\lambda = 1 - \sigma/2$, $K_* = 1/\lambda = 4.818841679306...$,
and $\rho = 2^{-\lambda}$.

## Proof of (a): Floor-tiered sink-pair/small-hit gates, deep test, and equivalence `(5)`

### Part (a1): Run alignment and floor-tiered directed boxed counts

Let $y \ge 1$ be any fixed fertile odd integer ($3 \nmid y$) lying on a
nonperiodic forward $3x + 1$ orbit (for instance, any odd run boundary along a
divergent orbit, since every full run ends at an odd unit modulo $3$). Because
$\operatorname{ord}_9(2) = 6$, among $l \in \{2, \dots, 7\}$ there is a unique
$l$ with $2^l y \equiv 7 \pmod 9$. Setting $w := (2^l y - 1)/3$ gives a
positive odd integer $w \equiv 2 \pmod 3$ ($w$ is nonperiodic since it reaches
$y$) whose first odd shortcut is $T(w) = 2^{l - 1} y$, which is **even** (as
$l \ge 2$). Consequently, every odd-started path reaching $w$ executes at least
one halving between $w$ and $y$, making $y$ a genuine compressed run boundary
of the path.

We obtain $\gg_y X^\beta$ distinct odd starts $u \in V_X$ reaching $y$ along a
directed path of paid run edges entirely inside $V_X$ (for all sufficiently large
dyadic $X$) at each of the three floor tiers:

1. *Zero-import tier (`L5432`, $\beta = 21/32$):* Applying `L5432` to the
   fertile odd target $w$ yields $\ge 2^{-46} (X / (2 w))^{21/32}$ fertile odd
   predecessors whose entire ordinary path to $w$ stays in $[1, X/2]$; appending
   the fixed segment $w \to y$ (peak $2^l y < X$) keeps all run boundaries in
   $V_X$ and preserves distinctness.
2. *$0.84$ tier (`L83` / KL 2003 Theorems 2.2 & 6.1, or `L13757(b2)`):*
   - *Via KL 2003:* In the proof of Theorem 2.2 and Theorem 6.1 (level 11,
     $\lambda = 1.7922310 > 2^{0.84}$), the boxed quantity $\pi_w^*(2^u w)$
     with $2^u w = X/2$ gives $\gg_w X^{\log_2(1.7922310)}$ positive starts
     whose entire shortcut path to $w$ lies in $[1, X/2]$. Stripping initial
     powers of $2$ loses at most a factor $k + 1$, absorbed by the strict
     headroom $\log_2(1.7922310) > 0.84$, leaving $\gg_y X^{0.84}$ distinct odd
     starts reaching $w$ inside $V_X$, and hence $y$ on paid run edges.
   - *Via zero-float `L13757(b2)`:* Using the exact-integer level-13 subsolution
     ($\alpha_3(13, 1) > 0.863$), the physical frontier proof of `L13757(b1)`
     produces $\gg_w X^{0.863}$ distinct boxed predecessors in $[1, X/2]$
     (every frontier expansion stops upon first exceeding $X/(2 C)$); stripping
     powers of $2$ with strict headroom $0.863 > 0.84$ yields $\gg_y X^{0.84}$
     distinct odd boxed starts reaching $y$ without relying on KL's numeric LP
     or printed `(L4)` indexing.
3. *Linear tier (`L13709(c1)`, $\beta = 1$):* By `L13709(c1)` applied to $w$ at
   scale $X/2$, at least $c_{\mathrm{ann}} X / (2 w)$ starts in $[1, X/2]$
   reach $w$ inside $[w, X/2]$. Taking $L$ fixed with $2^{-L} < c_{\mathrm{ann}}/(4 w)$,
   discarding multiples of $2^L$, and stripping powers of $2$ (multiplicity
   $\le L$) yields $\gg_y X$ distinct odd starts reaching $w$ (and hence $y$)
   on paid run edges entirely inside $V_X$. (These counts are claimed on the
   strict graph only: the clocked graph pays only the first $B$ runs from each
   source, and no tier bounds the runs from a source through $y$ to its exit.)

Now suppose a positive $3x + 1$ orbit diverges, and fix a fertile odd run
boundary $y$ on it. Because the orbit never repeats, its forward path in the
finite strict graph terminates at a unique sink with last
in-box odd vertex $e = \ell_X(y)$. Every counted boxed odd predecessor of $y$
reaches $y$ on paid edges and follows the identical suffix to $e$, so all
$\ge c_y X^\beta$ of them have $\ell_X(u) = e$. Once $Y = \lfloor X^\eta \rfloor \ge y$,
every such path visits $I$ (at or before $y$), so
$$
W_X(\ell_X(y)) \ge c_y X^\beta, \qquad M_X \ge c_y X^\beta, \qquad P_{\mathrm{sink}} \ge W_X(\ell_X(y))^2 \ge c_y^2 X^{2\beta}.
$$
Hence cofinal $o(X^\beta)$ for $\max W$ or $M_X$, or $o(X^{2\beta})$ for
$P_{\mathrm{sink}}$, contradicts the existence of a divergent orbit on each
respective tier. At $\beta = 1$, $M_X^2 \le P_{\mathrm{sink}} \le (X/2) M_X$
makes $M_X = o(X)$ and $P_{\mathrm{sink}} = o(X^2)$ equivalent.

### Part (a2): Deep arrival threshold $c < 0.84/\gamma_{30} + b_*/a_0 = 2.979492999...$

Let $b_j(v) := \#\{n > 0 : T^j(n) = v\}$ be the unpruned inverse-tree width at
shortcut depth $j$. In Applegate–Lagarias (1995) Theorem 2.1 and Table 2.2, the
pruned inverse tree (retaining only vertices coprime to $3$) has maximum
depth-$30$ width $9788$ over all roots. Any unpruned inverse path that first
hits a multiple of $3$ can subsequently only double; splitting into 30-step
pruned blocks and summing the geometric series of sterile entry times gives
$$
\sum_{i \le j} b_i(v) \ll 2^{\gamma_{30} j}, \qquad \gamma_{30} := \frac{\log_2 9788}{30} = 0.4418932795...
$$
uniformly in $v$. Now fix $c < 0.84/\gamma_{30} + b_*/a_0 = 2.979492999...$ and
pick $\epsilon > 0$ so that $h := \lfloor (0.84/\gamma_{30} - \epsilon) k \rfloor$
satisfies $h + (b_*/a_0) k > c k + \epsilon k$. Along a divergent orbit with
fixed fertile boundary $y$, at most $\sum_{i \le h} b_i(y) \ll 2^{\gamma_{30} h} = o(X^{0.84})$
starts can reach $y$ within $h$ shortcut steps. Every remaining counted boxed
predecessor of $y$ (at least $c_y X^{0.84} - o(X^{0.84})$ of them on the $0.84$
tier) takes $> h$ steps to reach $y$, and from $y$ to the strict exit
$e = \ell_X(y)$ (which satisfies $e + 1 > X^{b_*}$ by Part (b2) below), the
inequality $T(z) + 1 \le \frac{3}{2}(z + 1)$ forces at least
$\log_{3/2}((e + 1)/(y + 1)) \ge (b_*/a_0) k - O_y(1)$ additional shortcut steps.
Hence $\gg_y X^{0.84}$ small-hit sources arrive at $e$ after $> c k$ shortcuts,
proving Part (a2).

### Part (a3): Last-small-vertex decomposition `(4)` and fixed-anchor equivalence `(5)`

On the strict graph, every sink-bound odd path that visits $I$ attains a unique
**last small vertex** $v \in I$ (its last visit to $I$ before leaving the box
permanently at $\ell_X(v) = e$). Every odd source reaching $v$ on paid edges
follows the identical future after $v$ and therefore also has $v$ as its last
small vertex (even if it had earlier visits to $I$), and distinct last small
vertices have pairwise disjoint paid predecessor sets. Partitioning
$W_X(e) = J_{\mathrm{hit}}(e)$ by the last small vertex proves `(4)`. For any
fixed divergent fertile odd boundary $y$, once $Y \ge y$, $y$ lies in $I$ and
its strict path terminates at a sink, so $y$ determines a unique last small
vertex $v_X(y)$ shared by all its boxed predecessors, whence
$G_X(y) = A_X(v_X(y)) \ge c_y X^{0.84}$ for all large $X = 2^k$. Conversely,
if no positive $T$-orbit diverges, every fixed fertile odd $y$ has a finite
orbit (bounded by some $M(y) < \infty$); once $X > M(y)$, the entire forward
orbit of $y$ stays inside $V_X$ and closes into a cycle rather than a sink, so
$G_X(y) = 0$ identically for all sufficiently large $k$. This proves `(5)`.

## Proof of (b): Small-boundary localization, shallow loads, and $o(X^{1.04})$ square sums

### Part (b1): Self-contained short-block parity estimate, sparse-set bound `(1)`, and upgraded localization

Fix a ternary map $(3, b)$ with $b \in \{1, -1, 5\}$, $0 < b_0 < 1$, and
$\epsilon > 0$; put $S := \lfloor (1 - b_0) k / \lambda \rfloor$.

1. *Short-block parity estimate (zero-import):* Along any prefix of length
   $s \le S$ with odd-count discrepancy $|m_r - r/2| \le E k$ for all
   $r \le s$, affine iteration gives $T^s(n) = 2^{-s} 3^{m_s} n + R_s$ with
   $|R_s| \le C_b 3^{2 E k}$ (each suffix has discrepancy $\le 2 E k$, so the
   additive terms sum geometrically with ratio $\rho = 2^{-\lambda} < 1$).
   Hence every prescribed endpoint at time $s$ has at most
   $C(k + 1) 2^{\lambda s} 3^{3 E k}$ admissible starts, and all endpoints lie
   below $H := \lceil C X 2^{-\lambda s} 3^{2 E k} \rceil$ (with $H \ge X^{b_0}$).
   Partition $[0, S]$ into $M = O_{b_0}(1)$ blocks of length at most
   $\ell := \lfloor b_0 k / 4 \rfloor$. By parity periodicity on complete
   $2^l$-periods ($l \le \ell \le \log_2 H$) and Hoeffding's inequality, the
   number of integers in $[1, H]$ experiencing a block discrepancy $> v k$ is
   $O((k + 1) H \exp(-2 v^2 k^2 / \ell))$. Multiplying by the endpoint
   multiplicity bounds newly failing original starts on that block by
   $O(k^2 X 3^{5 E k} \exp(-2 v^2 k^2 / \ell))$. Choosing the finitely many
   block tolerances $v_1, \dots, v_M$ **backwards** ($v_M = \epsilon / 2$,
   $v_j = \frac{1}{2}\min(v_{j + 1}, v_{j + 1}^2 / (5 \ln 3))$ so that
   $\sum_{i < j} v_i < v_j$ and $5 E_j \ln 3 < v_j^2 < 2 v_j^2 k / \ell$ with
   $E_1 = 0$ and $\sum v_j < \epsilon$) keeps every block's loss at
   $O(X^{1 - D})$ for a fixed $D = D(b_0, \epsilon) > 0$.
2. *Uniform sparse-set bound `(1)`:* Fix $0 < \delta \le \eta < 1$. Discard
   $n < X^{1 - \epsilon}$ and run Step 1 with $b_0 = \eta / 2$ and small
   $\epsilon > 0$. On the retained starts, $\log_2 T^s(n) = k - \lambda s + O(\epsilon k + 1)$
   uniformly for $s \le S$, and every constant-parity subword has length at
   most $4\epsilon k + O(1)$. Hence every even-to-odd transition occurs within
   $O(\epsilon k + 1)$ steps: before $(1 - \eta) K_* k - O(\epsilon k + 1)$ all
   states exceed $Y$, and within $(1 - \eta) K_* k + O(\epsilon k + 1)$ a
   genuine run boundary lies in $I$. Any paid path entering $I$ therefore first
   enters at a time $s$ in this window; at each such $s$, Step 1 gives
   multiplicity $O(k X^{1 - \eta + O(\epsilon)})$ per target $t \in A$. Summing
   over $|A| \le X^{\eta - \delta}$ and $O(k)$ times with $O(\epsilon) < \delta/2$,
   and adding back the global $O(X^{1 - D})$ exceptions once, proves `(1)`.
3. *Upgraded power-saving localization:* For $3x + 1$ and fixed $0 < \eta < 1$,
   run Step 1 with $b_0 = \eta / 2$ and small $\epsilon$ (discarding
   $n < X^{1 - \epsilon}$). On every retained start, all shortcut values from
   $h := \lfloor k / 4 \rfloor$ through the first small run boundary
   $t \le X^\eta$ (around $(1 - \eta) K_* k$) lie strictly below $X$. Thus any
   retained start counted in $J_X(e) - J_{\mathrm{hit}}(e)$ must have reached
   its missing run edge $F(e) > X$ strictly before time $h$, so $T^j(n) = e$
   for some $j < h$. Because each of the $2^j$ length-$j$ affine words has at
   most one preimage of $e$, at most $2^h = X^{1/4}$ such sources contribute
   per exit $e$. Adding the global $O_\eta(X^{1 - D})$ exceptions proves
   $\max_e (J_X(e) - J_{\mathrm{hit}}(e)) = O_\eta(X^{1 - d_\eta})$.

### Part (b2): Shallow loads `(3)`, suffix-time bound, common limit $p$, and $5x+1$ drift

1. *Exit height floor and shallow-load theorem `(3)`:* On strict $3x + 1$, if
   $F(e) > X$ with $e + 1 = 2^d m$ ($m$ odd), then the outgoing odd run reaches
   peak $3^d m - 1 \le (e + 1)^\sigma - 1$, forcing $e + 1 > X^{b_*}$ where
   $b_* = 1/\sigma$. Fix $c < K_* + b_*/a_0 = 5.8974232...$, choose small
   $\theta > 0$, set $S = \lfloor K_* (1 - \theta) k \rfloor$, and run the
   short-block parity estimate of Part (b1) with $b_0 = \theta$ and small
   $\epsilon$. On retained starts, $T^S(n) \le X^{\theta + O(\epsilon)}$ and
   all heights on $[\lfloor k/4 \rfloor, S]$ are $< X$. An exit $e$ cannot be
   reached during $[\lfloor k/4 \rfloor, S]$ (if its outgoing peak occurs by
   $S$ it exceeds $X$; if later, monotonicity of the odd run forces
   $T^S(n) \ge e > X^{b_*} - 1$, impossible). Arrivals before $k/4$ number at
   most $O(2^{\gamma_{30} k/4}) = O(X^{0.111})$ per exit. Any arrival at
   $j > S$ must climb from $T^S(n)$ to $e > X^{b_*} - 1$ at rate at most $3/2$
   per step, forcing
   $j \ge S + (b_* - \theta - O(\epsilon)) k / a_0 - O(1) > c k$ for small
   $\theta, \epsilon$. Adding the global $O(X^{1 - D})$ exceptions proves `(3)`
   (and replacing $b_*$ by $1$ handles exits with $e > X/2$ or crossing time,
   giving threshold $K_* + 1/a_0 = 6.5283529...$).
2. *Post-entry suffix-time bound:* Fix $0 < \eta < b_*$ and $\zeta > 0$. Apply
   Part (b1) at scale $Y$ through time $K_* (1 - \theta)\log_2 Y + O(1)$: all
   but $O(Y^{1 - d_1})$ small starts stay below $Y^{1 + O(\epsilon)} < X^{b_*} - 1$
   and reach $\le Y^{\theta + O(\epsilon)}$ at the slice, forcing any subsequent
   arrival at a strict exit $e > X^{b_*} - 1$ to take at least
   $[K_* (1 - \theta)\eta + (b_* - \eta(\theta + O(\epsilon)))/a_0] k - O(1) > (K_* \eta + b_*/a_0 - \zeta) k$
   steps. The exceptional small starts form a set $A \subseteq I$ with
   $|A| = O(X^{\eta(1 - d_1)})$; applying `(1)` bounds their total original
   source weight $\sum_{t \in A} q_X(t) = O(X^{1 - d})$.
3. *Common ternary limit $p \in (0, 1)$ and exact weight-$1$ atoms:* For all
   three ternary carries $(3, b)$ and $0 < \eta < 1$, for fixed $L$, the joint
   law of $n/X$ and its first $L + 1$ parities converges to
   $\mathrm{Unif}[0, 1]$ independent of fair bits (initial bit $1$), with
   affine error $O_L(1/X)$, so the fraction staying in $[1, X)$ at all
   completed run boundaries $r \le L$ converges to
   $\mathbb{E}[1/\max(1, \sup_{r \le L} 3^{m_r}/2^r)]$. Exits in $[L, k/4]$
   force $m_s \ge s/\sigma - O(1)$ (costing $O(e^{-c L})$ by Chernoff since
   $1/\sigma > 1/2$), while Part (b1) keeps good paths below $X$ from $k/4$
   through first entry into $I$. Letting $L \to \infty$ gives
   $(X/2)^{-1}\sum_{t \in I} q_X(t) \to p \in (0, 1)$ (positive by negative
   drift; $< 1$ since three odds and one even have slope $27/16 > 1$). Because
   every proper run image is coprime to $a$, every odd multiple of $a$ in $I$
   has exact weight $q_X(t) = 1$ (no incoming run edges); Cauchy–Schwarz on the
   remaining $\approx \frac{2}{3} |I|$ targets yields
   $\liminf |I|\sum (q_X(t)/X)^2 \ge 3 p^2 / 8$.
4. *Quinary positive-drift control:* For $5x + 1$ and $0 < \eta < 1$, the first
   $k$ parities form one complete period, so outside $O(X^{1 - D})$ starts
   $|m_s - s/2| \le \epsilon k$ for all $s \le k$. On $n \ge X^{1 - v}$,
   positivity of $+1$ gives
   $T^s(n) \ge X^{1 - v - (\log_2 5)\epsilon} 2^{((\log_2 5)/2 - 1) s}$; for
   small $v, \epsilon$, all heights stay $> Y$, and heights on $[k/2, k]$
   exceed $X$ with an even-to-odd boundary inside $[k/2, k]$, so strict paths
   exit before entering $I$, giving $\sum_{t \in I} q_X(t) = O_\eta(X^{1 - d})$.
   Similarly using $[k/3, k/2]$ forces exit before $k/2$, and each prescribed
   early exit has $< 2^{k/2 + 1}$ preimages, giving strict
   $\max_e J_X(e) = O(X^{1 - d'})$.

### Part (b3): Clocked $0.087 k$ vs strict $0.14 k$ shallow $o(X^{1.04})$ square sums

1. *Clocked graph ($B \ge k$ shortcuts before exit, zero-import):* The unpruned
   inverse-tree width $b_j(v) = \#\{n > 0 : T^j(n) = v\}$ satisfies
   $b_0 = 1$ and $b_{j + 1}(v) = b_j(2 v) + \mathbf{1}_{v \equiv 2 \pmod 3} b_j((2 v - 1)/3)$,
   which is $3^j$-periodic in $v$. Exact enumeration through $j = 14$
   ($3^{14} = 4{,}782{,}969$ residues, verified in [evidence/main.py](evidence/main.py))
   gives $B_{14} = \max_v b_{14}(v) = 149$ at $v = 996452$, and submultiplicativity
   gives $\sum_{j \le h} b_j(v) \ll 2^{\gamma_{14} h}$ with
   $\gamma_{14} = (\log_2 149)/14 = 0.5156548943...$. In the **clocked** graph,
   every active last exit $e$ stays above $X$ through its first $k$ shortcuts,
   forcing odd count $\ge k/\sigma - O(1)$ on its $k$-bit parity period and
   hence $E_{\mathrm{active}} = O(X^{H_2(1/\sigma)})$ active exits
   ($H_2(1/\sigma) = 0.949955...$). Therefore
   $$
   \sum_e J_{\le h}(e)^2 \ll X^{H_2(1/\sigma)} 2^{2 \gamma_{14} h},
   $$
   which at $h = \lfloor 0.087 k \rfloor$ has exponent
   $H_2(1/\sigma) + 2(0.087)\gamma_{14} = 1.03967947... < 1.04$ (valid for
   every fixed $c < 0.08731079...$). By contrast, in the **strict** graph,
   truncating run lengths $(d, g)$ shows $\Theta(X)$ active exits (already from
   $d = 3, g = 1$), so the clocked exit count does not apply to the strict graph.
2. *Strict graph through $0.14 k$ via Applegate–Lagarias Table 2.2:* Let
   $L_j(e)$ count strict-graph sources arriving at exit $e$ at shortcut time
   $j \le h = \lfloor 0.14 k \rfloor$. By Cauchy–Schwarz,
   $\sum_e J_{\le h}(e)^2 \le (h + 1) \sum_{j = 0}^h \sum_e L_j(e)^2$. Write
   $d = v_2(e + 1)$ and $s = j + d$ for the outgoing peak time (peak $> X$).
   If $s \le k$, all pre-peak heights satisfy $z + 1 > (X + 1)/(3/2)^k$, so the
   carry product $\prod(1 + 1/(3 z)) = O(1)$ and the $j$-step prefix has odd
   count $m \ge (j - a_0 d)/\sigma - O(1)$. Using Applegate–Lagarias (1995)
   Table 2.2's majorizing depth-$30$ odd-weight vector $\mathbf{w}^+(30)$
   (31 entries summing to $9788$), set $A(x) := \sum_{i = 0}^{30} w_i^+ x^i$.
   Because upper tails of $\mathbf{w}^+(30)$ majorize every pruned root,
   summation by parts and 30-step block splitting (with sterile children
   contributing at most one factor $x$ and a weight-$1$ doubling chain) yield
   $L_j(e) \ll_x A(x)^{j/30} x^{-(j - a_0 d)/\sigma}$ for every $x \ge 1$.
   Independently, for fixed $(j, d)$ with $s = j + d \le k$, the $s$ parity
   bits have exact cylinder count in $[1, X]$, so Markov tilting at $u \ge 1$
   bounds the number of eligible sources by
   $O_u(X 2^{-d} ((1 + u)/2)^j u^{-(j - a_0 d)/\sigma})$. Choosing $x = u = 3/2$
   satisfies $(x u)^{a_0/\sigma} = (9/4)^{a_0/\sigma} < 2$, making the sum over
   $d$ converge; the tail $s > k$ has the final $k - j$ bits all odd (at most
   $X 2^{-(k - j)}$ sources, each with $O(2^{\gamma_{30} j})$ partners). Thus
   $$
   \sum_e L_j(e)^2 \ll X 2^{\xi j} + X 2^{-(k - j)} 2^{\gamma_{30} j}, \qquad
   \xi := \frac{1}{30}\log_2 A(3/2) + \log_2\!\left(\frac{5}{4}\right) - \frac{\log_2(9/4)}{\sigma}.
   $$
   Exact integer arithmetic gives
   $2^{30} A(3/2) = \sum_{i=0}^{30} w_i^+ 3^i 2^{30 - i} = 2{,}015{,}098{,}045{,}331{,}155 < 2^{51}$,
   whence $\xi = 0.27844665... < 0.285$ and $1 + 0.14\xi = 1.0389825... < 1.04$,
   proving $\sum_e J_{\le \lfloor 0.14 k \rfloor}(e)^2 = o(X^{1.04})$ on the
   strict graph.

## Proof of (c): Haar multiplicative rate, zero cuts, and internal Cheeger wall

### Part (c1): Exact Haar multiplicative rate $\beta$

Under Haar measure on odd $2$-adic integers, successive odd-run and even-run
lengths $d_i, g_i \ge 1$ are i.i.d. $\operatorname{Geom}(1/2)$, so
$Y_i = a_0 d_i - g_i$ has base-$2$ moment generating function
$$
m(t) = \mathbb{E}[2^{t Y_1}] = \frac{2^{a_0 t}}{2 - 2^{a_0 t}} \cdot \frac{2^{-t}}{2 - 2^{-t}}
\qquad (-1 < t < 1/a_0).
$$
Since $\log m(t)$ is strictly convex on $(-1, 1/a_0)$ with
$(\log_2 m)'(0) = \mathbb{E}[Y_1] = 2\log_2 3 - 4 = -0.83007499... < 0$ and
$m(t) \to +\infty$ as $t \uparrow 1/a_0$, $m$ attains a unique minimum on
$(0, 1/a_0)$ at the solution $t_* = 0.52420506921751075412...$ of
$a_0 / (1 - 2^{a_0 t_* - 1}) = 1 / (1 - 2^{-t_* - 1})$, where
$m(t_*) = 0.86374428122430567770...$ and
$\beta = -3\log_2 m(t_*) = 0.63397152393935861369...$. By Chernoff's upper
bound and Cramér's theorem, $\Pr(S_{3 k} \ge 0) = 2^{-\beta k + o(k)}$. For
$5x + 1$, replacing $3$ by $5$ yields mean increment
$2\log_2 5 - 4 = +0.64385618977... > 0$, so $\Pr(S_{3 k} \ge 0) \to 1$ and the
exponential rate is $0$.

### Part (c2): Zero-cut witnesses and internal Cheeger wall

1. *Isolated vertices ($z \equiv 39 \pmod{96}$):* Write $z = 96 q + 39$. Then
   $3 \mid z$ (so $z$ has no incoming run edge, since every run image is
   coprime to $3$), while $z + 1 = 96 q + 40 = 8(12 q + 5)$ gives odd run
   length $d = 3$, peak $27(12 q + 5) - 1 = 324 q + 134 = 2(162 q + 67)$, so
   $g = 1$ and $F(z) = (27 z + 19)/16$. Whenever $16 X / 27 < z < X$,
   $F(z) > X$, making $z$ an isolated vertex of the strict graph. There are
   $(1 - 16/27) X / 96 + O(1) = (11/2592) X + O(1)$ such isolated vertices.
2. *Zero-cut components with positive internal edge volume ($r \equiv 103 \pmod{288}$):*
   Write $r = 288 q + 103$. Again $r \equiv 7 \pmod{16}$, so $d = 3, g = 1$ and
   $F(r) = (27 r + 19)/16 > X$ on $(16 X/27, X)$, making $r$ a sink. Its odd
   integer child $p := (8 r - 5)/9 = 256 q + 91 < r$ satisfies
   $p \equiv 11 \pmod{16}$, giving $d = 2, g = 1$ and $F(p) = (9 p + 5)/8 = r$.
   There are $(1 - 16/27) X / 288 + O(1) = (11/7776) X + O(1)$ such sinks;
   distinct sinks have disjoint weak components, so placing half of these
   components on each side gives a zero-boundary cut with $\Theta(X)$ internal
   edges on both sides (conductance $0$).
3. *Internal Cheeger wall $h(C_1(X)) = \Theta(1/X)$ via $13 \to 5$:* On $3x + 1$,
   the compressed run paths $13 \to 5 \to 1$ ($13 \xrightarrow{T} 20 \to 10 \to 5$,
   $5 \xrightarrow{T} 8 \to 4 \to 2 \to 1$) and $85 \to 1$
   ($85 \xrightarrow{T} 128 \to \dots \to 1$) show that $13$ and $85$ are fertile
   odd vertices in $C_1(X)$ lying on opposite sides of the single bridge edge
   $13 \to 5$ (since $C_1(X)$ minus the self-loop at $1$ is a directed tree).
   Deleting $13 \to 5$ places all directed boxed predecessors of $13$ on one
   side and all directed boxed predecessors of $85$ on the other, with boundary
   size $|\partial A| = 1$. By Part (a1), each side has volume
   $\gg X^{21/32}$ via `L5432`, $\gg X^{0.84}$ via `L83` / `L13757(b2)`, and
   $\gg X$ via `L13709(c1)`, proving $h(C_1(X)) = O(X^{-21/32})$,
   $O(X^{-0.84})$, and $O(1/X)$ respectively. Conversely, since $C_1(X)$ is
   connected with at most $X/2$ edges, every nontrivial cut has
   $|\partial A| \ge 1$ and smaller volume $\le X/2$, yielding
   $h(C_1(X)) \ge 2/X$ and hence $h(C_1(X)) = \Theta(1/X)$ on `L13709(c1)`.
