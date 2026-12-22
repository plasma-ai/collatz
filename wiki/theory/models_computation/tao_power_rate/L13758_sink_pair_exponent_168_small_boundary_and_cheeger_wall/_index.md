---
name: theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall
desc: |
  Sink-pair and small-hit no-divergence gates across L5432 (21/32),
  KL/L13757 (0.84/1.68; deep test c < 2.979492999... < 2.98), and L13709
  (linear) tiers plus fixed-anchor equivalence (5); zero-import power-saving
  small-boundary localization and shallow-load c < 5.8974232...; clocked
  0.087k and strict 0.14k o(X^1.04) square-sum bounds (AL Table 2.2); Haar
  beta = 0.633971..., zero-cut witnesses, and internal Cheeger wall
  Theta(1/X) via 13 -> 5.
tags: []
sources:
  - D. Applegate and J. C. Lagarias, Density bounds for the 3x+1 problem. I.
    Tree-search method, Math. Comp. 64 (1995), 411-426, Theorem 2.1 and Table
    2.2 (library/applegate_lagarias_1995_density_bounds_1).
  - I. Krasikov and J. C. Lagarias, Bounds for the 3x+1 problem using
    difference inequalities, Acta Arith. 109 (2003), 237-258, Theorems 2.2 and
    6.1 (library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2,
    library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1).
id: L13758
statement: |
  Let X = 2^k, V_X = {1, 3, ..., X - 1} (N = X/2), Y = floor(X^eta)
  (0 < eta < 1), I = V_X cap [1, Y], T(x) = x/2 (x even), (a x + b)/2 (x odd)
  for (a, b) in {(3, 1), (3, -1), (3, 5), (5, 1)}, and F the compressed run
  map performing a positive block of odd shortcuts followed by all consecutive
  even shortcuts (with F(1) = 1 on 3x - 1). In the strict one-edge graph on
  V_X, retain z -> F(z) iff F(z) in V_X; in the clocked graph (B >= k
  shortcuts before exit, e.g. B = 3 k paid runs plus pure-bank fringe), pay
  the first B runs from each source. Follow paid edges until a sink or cycle;
  sink paths carry last in-box odd vertex l_X(u), exit load
  J_X(e) := #{u in V_X : l_X(u) = e}, M_X := max_e J_X(e), sink-pair moment
  P_sink = P_X := sum_e J_X(e)^2 (ordered pairs including diagonal), small
  first-entry mass q_X(t) at t in I (small sources enter at time 0),
  small-hit load W_X(e) = J_hit(e) := sum_(t in I : l_X(t) = e) q_X(t), and
  paid ancestor count A_X(v) := #{u in V_X : u reaches v on paid edges}. Set
  sigma = log_2 3, a_0 = sigma - 1, b_* = 1/sigma, lambda = 1 - sigma/2,
  K_* = 1/lambda = 4.818841679306..., and gamma_30 = log_2(9788)/30
  = 0.4418932795... (Applegate-Lagarias 1995 Table 2.2 pruned depth-30 max
  width).
  (a) FLOOR-TIERED SINK-PAIR AND SMALL-HIT NO-DIVERGENCE GATES AND EQUIVALENCE (5):
  For 3x + 1, in the strict graph:
  (a1) Floor-tiered sufficiency gates: if any positive T-orbit diverges, then
  for every sufficiently large dyadic X = 2^k (with Y >= y for a fixed fertile
  odd run boundary y on that orbit),
    W_X(l_X(y)) >= c_y X^beta,   M_X >= c_y X^beta,   P_sink >= c_y^2 X^(2 beta),
  across three explicit floor tiers:
    (i) Zero-import corpus tier (via L5432): beta = 21/32, so cofinal
        max W = o(X^(21/32)), M_X = o(X^(21/32)), or P_sink = o(X^(21/16))
        implies no divergent positive T-orbit;
    (ii) 0.84 / 1.68 tier (via published Krasikov-Lagarias 2003 Theorems 2.2
         and 6.1 / L83, or via zero-float exact-rational L13757(b2) at 3^13
         giving 0.863 > 0.84): beta = 0.84, so cofinal max W = o(X^0.84),
         M_X = o(X^0.84), or P_sink = o(X^1.68) implies no divergent positive
         T-orbit;
    (iii) Linear tier (via L13709(c1), relative to the author-recorded
          entropy_route sections on which L13709(c1) rests): beta = 1, so
          cofinal max W = o(X), M_X = o(X), or P_sink = o(X^2) (with
          M_X = o(X) <=> P_sink = o(X^2)) implies no divergent positive
          T-orbit.
  (a2) Deep published-input arrival test: using Applegate-Lagarias (1995)
  Table 2.2 (gamma_30 = log_2(9788)/30) and the 0.84 tier (KL 2003 / L83 or
  L13757(b2)), for every fixed
    c < 0.84 / gamma_30 + b_* / a_0 = 2.979492999...   (< 2.98, e.g. c = 2.97),
  cofinal o(X^0.84) growth of small-hit loads arriving at their exit after
  c k shortcuts (or o(X^1.68) for their sum of squares) implies no divergent
  positive T-orbit.
  (a3) Last-small-vertex decomposition (4) and fixed-anchor equivalence (5):
  Calling v in I a last small vertex if its strict path ends at a sink with no
  later in-box boundary in I,
    W_X(e) = sum_(v in I last small, l_X(v) = e) A_X(v)                         (4)
  with disjoint boxed predecessor sets; cofinal max_(v last small) A_X(v) =
  o(X^beta) suffices on each floor tier. For each fixed fertile odd y, setting
  G_X(y) := A_X(v_X(y)) when y <= Y has a strict sink label (0 otherwise), on
  the 0.84 tier (KL 2003 / L83 or L13757(b2)),
    no divergent positive T-orbit  <=>  forall fixed fertile odd y,
      liminf_(k -> infinity) 2^(-0.84 k) G_(2^k)(y) = 0                         (5).
  (b) SMALL-BOUNDARY LOCALIZATION, SHALLOW LOADS, AND CLOCKED VS STRICT o(X^1.04) BOUNDS:
  (b1) Zero-import short-block parity estimate, sparse-set bound (1), and
  upgraded localization: for all three ternary maps (3x+1, 3x-1, 3x+5) and
  fixed 0 < delta <= eta < 1, there exist C, d > 0 such that for every
  A subset I with |A| <= X^(eta - delta),
    sum_(t in A) q_X(t) <= C X^(1 - d)                                          (1),
  giving max_t q_X(t) = O(X^(1 - d_eta)) and sum_t q_X(t)^2 = O(X^(2 - d_eta));
  for 3x+1 in both strict and clocked graphs,
    max_e (J_X(e) - J_hit(e)) = O_eta(X^(1 - d_eta)).
  (b2) Zero-import shallow-load theorem (3), suffix-time bound, common limit p,
  and 5x+1 drift control: on strict 3x+1, every exit satisfies e + 1 > X^(b_*),
  and for every fixed c < K_* + b_*/a_0 = 5.8974232... (or c < K_* + 1/a_0
  = 6.5283529... for e > X/2 or crossing time),
    max_(F(e) > X) J_(<= c k)(e) = O_c(X^(1 - d(c)))                            (3).
  For 0 < eta < b_* and zeta > 0, the total q_X(t) over sink-labelled entries
  with paid suffix <= (K_* eta + b_*/a_0 - zeta) k shortcuts is
  O_(eta, zeta)(X^(1 - d)). For all three ternary carries and 0 < eta < 1,
  (X/2)^(-1) sum_(t in I) q_X(t) -> p = E[1 / max(1, sup_r 3^(m_r)/2^r)] in
  (0, 1), with exact atom q_X(t) = 1 at odd multiples of a and
  liminf |I| sum (q_X(t)/X)^2 >= 3 p^2 / 8. For 5x+1 and 0 < eta < 1,
  sum_(t in I) q_X(t) = O_eta(X^(1 - d)) and strict max_e J_X(e) = O(X^(1 - d')).
  (b3) Shallow o(X^1.04) square-sum bounds (clocked 0.087 k vs strict 0.14 k):
  - Clocked graph (B >= k shortcuts before exit, zero-import): using exact
    unpruned depth-14 width B_14 = max_v b_14(v) = 149 (at v = 996452) and
    the clocked active-exit count O(X^(H_2(1/sigma))) (H_2(1/sigma) =
    0.949955...), for h = floor(0.087 k) (and any fixed c < 0.08731079...,
    exponent 1.03967947... < 1.04), sum_e J_(<= h)(e)^2 = o(X^1.04) in the
    clocked graph (the O(X^(H_2(1/sigma))) exit bound does not hold in the
    strict graph, which has Theta(X) active exits).
  - Strict graph (via Applegate-Lagarias 1995 Theorem 2.1 and Table 2.2
    w^+(30)): with A(x) = sum_(i=0)^30 w_i^+ x^i (A(1) = 9788,
    2^30 A(3/2) = 2,015,098,045,331,155 < 2^51, (9/4)^(a_0/sigma) < 2),
    xi = (1/30) log_2 A(3/2) + log_2(5/4) - log_2(9/4)/sigma = 0.27844665...
    < 0.285 and 1 + 0.14 xi = 1.0389825... < 1.04, giving
    sum_e J_(<= floor(0.14 k))(e)^2 = o(X^1.04) directly on the strict graph.
  (c) HAAR MULTIPLICATIVE RATE, ARITHMETIC ZERO CUTS, AND INTERNAL CHEEGER WALL:
  (c1) Exact Haar rate (zero-import): for Y_i = a_0 d_i - g_i with
  d_i, g_i i.i.d. Geom(1/2) and S_r = sum_(i <= r) Y_i,
  Pr(S_(3 k) >= 0) = 2^(-beta k + o(k)) with unique minimizer
  t_* = 0.52420506921751075412..., m(t_*) = 0.86374428122430567770..., and
  beta = -3 log_2 m(t_*) = 0.63397152393935861369... (whereas for 5x+1 the
  mean increment is 2 log_2 5 - 4 = +0.64385618977... > 0 and the rate is 0).
  (c2) Zero-cut witnesses (zero-import) and internal Cheeger wall: on the
  strict 3x+1 graph, z = 39 mod 96 in (16 X/27, X) gives (11/2592) X + O(1)
  isolated vertices, and r = 103 mod 288 in (16 X/27, X) with odd child
  p = (8 r - 5)/9 = 11 mod 16 (F(p) = r) gives (11/7776) X + O(1) disjoint
  sink components with positive edge volume and conductance 0. Inside the
  component C_1(X) of 1, the fixed bridge 13 -> 5 separates directed boxed
  predecessors of 13 from those of 85, giving h(C_1(X)) = O(X^(-21/32)) via
  L5432, O(X^(-0.84)) via KL/L83 or L13757(b2), and sharp h(C_1(X)) =
  Theta(1/X) via L13709(c1) (relative to the same entropy_route sections).
  [map: shortcut T and compressed run map F]
status: proved
tier: 0
depends_on:
  - L83
  - L5432
  - L13709
  - L13757
created: 2026-12-10T01:28:00Z
updated: 2026-12-19T22:09:17Z
---

# theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_proof|_proof]]: Proof of L13758: run-aligned floor-tiered sink-pair/small-hit gates, deep arrival threshold 2.979492999..., last-small-vertex decomposition (4), and fixed-anchor equivalence (5); self-contained short-block parity estimate, sparse-set bound (1), upgraded localization, shallow loads (3), suffix-time bound, common limit p, and 5x+1 drift; clocked 0.087k and strict 0.14k o(X^1.04) square sums; Haar rate beta, arithmetic zero cuts, and 13 -> 5 Cheeger wall.

[[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/evidence/_index|evidence/]]: Zero-assert flint.arb and exact int/Fraction verification suite for L13758 certifying all analytic thresholds (2.979492999..., 5.8974232..., 6.5283529..., Haar beta = 0.633971523939...), exact inverse-tree DP through depth 14 (B_14 = 149 at 996452, mean squares 6/3..1066/81), AL Table 2.2 w^+(30) tilting (2^30 A(3/2) < 2^51, 1 + 0.14*xi < 1.04), arithmetic zero cuts, 5x+1 13-vertex giant chain, and live strict k=14 4-map graph census.

***

**Establishes floor-tiered sink-pair and small-hit no-divergence gates
($P_{\mathrm{sink}} = o(X^{1.68})$ / $\max W = o(X^{0.84})$ on KL/`L13757`,
with deep arrival threshold $c < 0.84/\gamma_{30} + b_*/a_0 = 2.979492999... < 2.98$,
alongside `L5432` $21/32$ and `L13709` linear tiers) and fixed-anchor
equivalence `(5)`, proves zero-import power-saving small-boundary localization
and shallow-load bounds through $c < 5.8974232...$, separates clocked
$0.087 k$ and strict $0.14 k$ $o(X^{1.04})$ square-sum horizons (via
Applegate–Lagarias Table 2.2), and pins the Haar multiplicative rate
$\beta = 0.633971523939...$, arithmetic zero-cut witnesses, and the sharp
internal Cheeger wall $h(C_1(X)) = \Theta(1/X)$ via $13 \to 5$.**

## Statement

Let $X = 2^k$, $V_X = \{1, 3, \dots, X - 1\}$ ($N = X/2$),
$Y = \lfloor X^\eta \rfloor$ ($0 < \eta < 1$), $I = V_X \cap [1, Y]$,
$T(x) = x/2$ ($x$ even) and $(a x + b)/2$ ($x$ odd) for
$(a, b) \in \{(3, 1), (3, -1), (3, 5), (5, 1)\}$, and $F$ the compressed run
map (a positive block of odd shortcuts followed by all consecutive even
shortcuts, with $F(1) = 1$ on $3x - 1$). In the **strict** one-edge graph on
$V_X$, retain $z \to F(z)$ iff $F(z) \in V_X$; in the **clocked** graph
($B \ge k$ shortcuts before exit, e.g. $B = 3 k$ paid runs plus the pure-bank
fringe), pay the first $B$ runs from each source. Sink paths receive their last
in-box odd vertex $\ell_X(u)$; define $J_X(e) := \#\{u \in V_X : \ell_X(u) = e\}$,
$M_X := \max_e J_X(e)$, $P_{\mathrm{sink}} = P_X := \sum_e J_X(e)^2$ (ordered
pairs including diagonal), first-entry mass $q_X(t)$ at $t \in I$ (small
sources enter at time $0$), small-hit load
$W_X(e) = J_{\mathrm{hit}}(e) := \sum_{t \in I : \ell_X(t) = e} q_X(t)$, and
paid ancestor count $A_X(v) := \#\{u \in V_X : u \text{ reaches } v \text{ on paid edges}\}$.
Set $\sigma = \log_2 3$, $a_0 = \sigma - 1$, $b_* = 1/\sigma$,
$\lambda = 1 - \sigma/2$, $K_* = 1/\lambda = 4.818841679306...$, and
$\gamma_{30} = \log_2(9788)/30 = 0.4418932795...$ (from Applegate–Lagarias 1995
Table 2.2).

- **(a) Floor-tiered sink-pair and small-hit no-divergence gates and fixed-anchor equivalence.**
  For $3x + 1$, in the strict graph:
  - *(a1) Floor-tiered sufficiency gates:* If any positive $T$-orbit diverges,
    then for all sufficiently large dyadic $X = 2^k$ (once $Y \ge y$ for a
    fixed fertile odd run boundary $y$ on that orbit),

    $$
    W_X(\ell_X(y)) \ge c_y X^\beta, \qquad M_X \ge c_y X^\beta, \qquad P_{\mathrm{sink}} \ge c_y^2 X^{2\beta},
    $$

    across three explicit floor tiers:
    1. *Zero-import corpus tier (`L5432`):* $\beta = 21/32$ (cofinal
       $\max W = o(X^{21/32})$, $M_X = o(X^{21/32})$, or
       $P_{\mathrm{sink}} = o(X^{21/16})$ implies no divergent positive
       $T$-orbit).
    2. *$0.84 / 1.68$ tier (published Krasikov–Lagarias 2003 Theorems 2.2 &
       6.1 / `L83`, or zero-float exact-rational `L13757(b2)` at $3^{13}$
       giving $\beta = 0.863 > 0.84$):* $\beta = 0.84$ (cofinal
       $\max W = o(X^{0.84})$, $M_X = o(X^{0.84})$, or
       $P_{\mathrm{sink}} = o(X^{1.68})$ implies no divergent positive
       $T$-orbit).
    3. *Linear tier (`L13709(c1)`, relative to the author-recorded
       `entropy_route` sections on which `L13709(c1)` rests):* $\beta = 1$
       (cofinal $\max W = o(X)$, $M_X = o(X)$, or $P_{\mathrm{sink}} = o(X^2)$
       implies no divergent positive $T$-orbit; at exponent $1$,
       $M^2 \le P \le (X/2) M$ makes $M_X = o(X) \iff P_{\mathrm{sink}} = o(X^2)$).

  - *(a2) Deep published-input arrival test:* Using Applegate–Lagarias (1995)
    Table 2.2 ($\gamma_{30} = \log_2(9788)/30$) and the $0.84$ tier (`L83` /
    KL 2003 or `L13757(b2)`), for every fixed

    $$
    c < \frac{0.84}{\gamma_{30}} + \frac{b_*}{a_0} = 2.979492999... \qquad (< 2.98,\text{ e.g. } c = 2.97),
    $$

    cofinal $o(X^{0.84})$ growth of small-hit loads arriving at their exit
    **after** $c k$ shortcuts (or $o(X^{1.68})$ for their sum of squares)
    implies no divergent positive $T$-orbit.

  - *(a3) Last-small-vertex decomposition and fixed-anchor equivalence:* Call
    $v \in I$ a **last small vertex** if its strict path ends at a sink and no
    later in-box boundary lies in $I$. Then

    $$
    W_X(e) = \sum_{\substack{v \in I\text{ last small} \\ \ell_X(v) = e}} A_X(v) \tag{4}
    $$

    with disjoint boxed predecessor sets, so cofinal
    $\max_{v\text{ last small}} A_X(v) = o(X^\beta)$ suffices on each floor
    tier. For each fixed fertile odd $y$, set $G_X(y) := A_X(v_X(y))$ when
    $y \le Y$ has a strict sink label ($v_X(y)$ its unique last small vertex)
    and $0$ otherwise; on the $0.84$ tier (`L83` / KL 2003 or `L13757(b2)`),

    $$
    \text{no divergent positive } T\text{-orbit}
    \;\Longleftrightarrow\;
    \forall\text{ fixed fertile odd } y,\quad
    \liminf_{k \to \infty} 2^{-0.84 k} G_{2^k}(y) = 0. \tag{5}
    $$

- **(b) Small-boundary localization, shallow loads, and clocked vs strict $o(X^{1.04})$ square sums.**
  - *(b1) Zero-import sparse-set bound and upgraded localization:* For all
    three ternary maps ($3x+1, 3x-1, 3x+5$) and fixed
    $0 < \delta \le \eta < 1$, there exist $C, d > 0$ such that for every
    $A \subseteq I$ with $|A| \le X^{\eta - \delta}$,

    $$
    \sum_{t \in A} q_X(t) \le C X^{1 - d}, \tag{1}
    $$

    yielding $\max_t q_X(t) = O(X^{1 - d_\eta})$ and
    $\sum_t q_X(t)^2 = O(X^{2 - d_\eta})$. For $3x + 1$ in both strict and
    clocked graphs,

    $$
    \max_e \bigl(J_X(e) - J_{\mathrm{hit}}(e)\bigr) = O_\eta(X^{1 - d_\eta}).
    $$

  - *(b2) Zero-import shallow-load theorem, suffix-time bound, common limit
    $p$, and $5x+1$ drift control:* On strict $3x + 1$, every exit satisfies
    $e + 1 > X^{b_*}$, and for every fixed
    $c < K_* + b_*/a_0 = 5.8974232...$ (or $c < K_* + 1/a_0 = 6.5283529...$
    for $e > X/2$ or crossing time),

    $$
    \max_{F(e) > X} J_{\le c k}(e) = O_c(X^{1 - d(c)}). \tag{3}
    $$

    For fixed $0 < \eta < b_*$ and $\zeta > 0$, the total $q_X(t)$ over
    sink-labelled entries with paid suffix
    $\le (K_* \eta + b_*/a_0 - \zeta) k$ shortcuts is $O_{\eta, \zeta}(X^{1 - d})$.
    For all three ternary carries and $0 < \eta < 1$,
    $(X/2)^{-1}\sum_{t \in I} q_X(t) \to p := \mathbb{E}[1/\max(1, \sup_r 3^{m_r}/2^r)] \in (0, 1)$,
    with exact atom $q_X(t) = 1$ on odd multiples of $a$ and
    $\liminf |I|\sum (q_X(t)/X)^2 \ge 3 p^2 / 8$. For $5x + 1$ and every fixed
    $0 < \eta < 1$, $\sum_{t \in I} q_X(t) = O_\eta(X^{1 - d})$ and strict
    $\max_e J_X(e) = O(X^{1 - d'})$.

  - *(b3) Shallow $o(X^{1.04})$ square-sum bounds (clocked vs strict):*
    - **Clocked graph ($B \ge k$ shortcuts before exit, zero-import):** Using
      exact depth-14 unpruned inverse width $B_{14} = \max_v b_{14}(v) = 149$
      (attained at $v = 996452$; first four mean squares
      $6/3, 32/9, 192/27, 1066/81$) and the clocked active-exit bound
      $O(X^{H_2(1/\sigma)})$ ($H_2(1/\sigma) = 0.949955...$), for
      $h = \lfloor 0.087 k \rfloor$ (and any fixed $c < 0.08731079...$,
      exponent $1.03967947... < 1.04$), $\sum_e J_{\le h}(e)^2 = o(X^{1.04})$
      in the **clocked** graph. (The $O(X^{H_2(1/\sigma)})$ exit bound does
      not hold in the strict graph, which has $\Theta(X)$ active exits.)
    - **Strict graph (via Applegate–Lagarias 1995 Theorem 2.1 & Table 2.2
      $\mathbf{w}^+(30)$):** With $A(x) = \sum_{i = 0}^{30} w_i^+ x^i$
      ($A(1) = 9788$, $2^{30} A(3/2) = 2{,}015{,}098{,}045{,}331{,}155 < 2^{51}$,
      $(9/4)^{a_0/\sigma} < 2$), tilting at $x = u = 3/2$ gives
      $\xi = \frac{1}{30}\log_2 A(3/2) + \log_2(5/4) - \log_2(9/4)/\sigma = 0.27844665... < 0.285$
      and $1 + 0.14 \xi = 1.0389825... < 1.04$, proving
      $\sum_e J_{\le \lfloor 0.14 k \rfloor}(e)^2 = o(X^{1.04})$ directly on
      the **strict** graph.

- **(c) Haar multiplicative rate, arithmetic zero cuts, and internal Cheeger wall.**
  - *(c1) Exact Haar multiplicative rate (zero-import):* For
    $Y_i = a_0 d_i - g_i$ ($d_i, g_i \stackrel{\mathrm{i.i.d.}}{\sim} \operatorname{Geom}(1/2)$)
    and $S_r = \sum_{i \le r} Y_i$,
    $\Pr(S_{3 k} \ge 0) = 2^{-\beta k + o(k)}$ with unique minimizer
    $t_* = 0.52420506921751075412...$,
    $m(t_*) = 0.86374428122430567770...$, and
    $\beta = -3\log_2 m(t_*) = 0.63397152393935861369...$ (for $5x + 1$, the
    mean increment is $2\log_2 5 - 4 = +0.64385618977... > 0$ and the rate is
    $0$).
  - *(c2) Zero-cut witnesses (zero-import) and internal Cheeger wall:* On the
    strict $3x + 1$ graph, $z \equiv 39 \pmod{96}$ in $(16 X/27, X)$ gives
    $(11/2592) X + O(1)$ isolated vertices, and $r \equiv 103 \pmod{288}$ in
    $(16 X/27, X)$ with odd child $p = (8 r - 5)/9 \equiv 11 \pmod{16}$
    ($F(p) = r$) gives $(11/7776) X + O(1)$ disjoint sink components of
    positive edge volume and conductance $0$. Inside the component $C_1(X)$ of
    $1$, deleting the fixed bridge $13 \to 5$ separates all directed boxed
    predecessors of $13$ from those of $85$ (via $13 \to 5 \to 1$ and
    $85 \to 1$), proving $h(C_1(X)) = O(X^{-21/32})$ via `L5432`,
    $O(X^{-0.84})$ via `L83` / `L13757(b2)`, and sharp
    $h(C_1(X)) = \Theta(1/X)$ via `L13709(c1)` (relative to the same
    `entropy_route` sections).

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) establishes clean sufficiency gates for ruling out divergent positive
$T$-orbits (the target of
[[theory/spine_potential/L529_no_divergent_orbit/_index|L529]]) using only
cofinal sub-$X^{1.68}$ sink-pair moments or sub-$X^{0.84}$ small-hit maxima
(and even lower exponents $21/32$ via `L5432`, or linear $1$ via `L13709(c1)`),
along with the deep arrival cutoff $c < 2.979492999...$ and the two-way
fixed-anchor equivalence `(5)`, which restates `L529` anchor by anchor: its
right side holds at $y$ exactly when the orbit of $y$ is bounded, for every
exponent from $0$ to $0.84$. Clause (b) replaces external near-critical path
imports with a completely self-contained short-block parity estimate that upgrades
small-boundary localization from $o(X)$ to a power saving $O_\eta(X^{1 - d_\eta})$,
proves uniform shallow loads through $c < 5.8974232...$, and separates the
clocked ($0.087 k$) and strict ($0.14 k$) $o(X^{1.04})$ square-sum horizons.
Clause (c) rules out global or internal Cheeger-expansion approaches to
connectedness of the boxed $3x + 1$ graph by constructing explicit arithmetic
zero cuts and the fixed $13 \to 5$ bottleneck inside $C_1(X)$ (splitting
$C_1(2^{22})$ into $789{,}647$ and $871{,}757$ vertices).

On completed exact strict-graph censuses at $Y = \lfloor \sqrt{X} \rfloor$ for
$k = 14, 16, 18, 20, 22$, the pairs $(\max J, \max W)$ are:
$3x + 1$: `(106, 0), (113, 0), (270, 0), (1212, 0), (920, 0)`;
$3x - 1$: `(142, 0), (99, 0), (134, 0), (416, 0), (1679, 0)`;
$3x + 5$: `(49, 0), (171, 0), (272, 0), (1069, 0), (5145, 1)`;
$5x + 1$: `(210, 185), (500, 468), (1367, 1285), (3306, 3232), (8247, 8143)`.
For $5x + 1$, the 13-vertex genuine run chain
`1849 -> 5779 -> 903 -> 1129 -> 3529 -> 11029 -> 673177 -> 2103679 -> 2629599 -> 3286999 -> 4108749 -> 8024901 -> 78368177`
demonstrates how $\ge 75$ distinct small entries feed the $k = 24$ giant exit
$8{,}024{,}901$ (while asymptotically strict $\max_e J_X(e) = O(X^{1 - d'})$).

## What it does not give

- Does not prove `L529` (no divergent orbit) or rule out bounded nontrivial
  cycles (`L526`): neither cofinal $\max W = o(X^{0.84})$ nor the late-arrival
  common-suffix mass at a single last small vertex in `(4)` is established.
- Does not establish a converse `L529 => M_X = o(X)` for moving exits (which
  would require an external short-clock natural-density-one input). Clause
  (a3) `(5)` does not replace it: `(5)` is `L529` restated anchor by anchor.

## What was on file and what is new

- **On file:**
  [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]]
  supplied the Lean-checked $21/32$ boxed floor;
  [[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]] and
  [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Krasikov–Lagarias (2003), Theorems 2.2]]
  and
  [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|6.1]]
  supplied the published $0.84$ boxed floor (and `L13757(b2)` gives a
  zero-float exact-rational $0.863$ replacement);
  [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]]
  supplied the Vandehey-free linear boxed floor;
  [[../library/applegate_lagarias_1995_density_bounds_1/_index|Applegate–Lagarias (1995), Theorem 2.1 & Table 2.2]]
  supplied the majorizing depth-30 weight vector $\mathbf{w}^+(30)$.
- **New here:** floor-tiered sink-pair / small-hit gates, exact deep-arrival
  cutoff $c < 2.979492999...$, last-small-vertex decomposition `(4)`, and
  two-way fixed-anchor equivalence `(5)`; self-contained zero-import
  short-block parity estimate, uniform sparse-set bound `(1)`, power-saving
  localization, shallow-load bound `(3)` through $5.8974232...$, suffix-time
  bound, common ternary limit $p$, and $5x+1$ drift bounds; clocked $0.087 k$
  and strict $0.14 k$ $o(X^{1.04})$ square-sum bounds; Haar rate $\beta$,
  arithmetic zero cuts, and the internal $13 \to 5$ Cheeger wall $\Theta(1/X)$.

## Standing

Proved, tier 0 (author-recorded). Clauses (b1), (b2), (b3) clocked $0.087 k$,
(c1), and the arithmetic zero-cut half of (c2) are **zero-import**. Zero
Inselmann, Lau, Vandehey, or Allikvere inputs are consumed anywhere.

**Dependency roles.**

- [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]]
  (proved, tier 0, Lean-checked): supplies the zero-import $\beta = 21/32$
  boxed predecessor floor in Clauses (a1)(i) and (c2) ($h(C_1(X)) = O(X^{-21/32})$).
- [[theory/g2_divergence/b1/L83_asymptotic_size_floor/_index|L83]] /
  [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_2_2|Krasikov–Lagarias (2003), Theorems 2.2]]
  and
  [[../library/krasikov_lagarias_2003_bounds_difference_inequalities/theorem_6_1|6.1]],
  and independently
  [[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757(b2)]]
  (proved, tier 0, zero-float exact rational at $3^{13}$, $\beta = 0.863 > 0.84$):
  either independently supplies the $\beta = 0.84$ boxed predecessor floor for
  Clauses (a1)(ii), (a2), (a3) `(5)`, and (c2) ($O(X^{-0.84})$), with
  `L13757(b2)` eliminating KL's numeric-LP / printed `(L4)` caveat.
- [[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_index|L13709(c1)]]
  (proved, tier 0, relative to author-recorded Vandehey-free `entropy_route`
  sections s02, s04, s08 and s14.1-14.3): supplies the linear
  $\beta = 1$ boxed predecessor floor for Clause (a1)(iii) and the sharp
  internal Cheeger constant $h(C_1(X)) = \Theta(1/X)$ in Clause (c2).
- [[../library/applegate_lagarias_1995_density_bounds_1/_index|Applegate–Lagarias (1995), Theorem 2.1 & Table 2.2]]:
  supplies the published pruned depth-30 majorizing weight vector
  $\mathbf{w}^+(30)$ (sum $9788$) for the deep arrival threshold
  $0.84/\gamma_{30} + b_*/a_0$ in Clause (a2) and the strict-graph $0.14 k$
  square-sum bound in Clause (b3).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root (both default full mode and `--quick` mode):

```sh
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/evidence/main.py
uv run --no-sync python -O \
  wiki/theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/evidence/main.py --quick
```

## Roadmap

- [ ] Clarify the clock in (b3) before using its exit count.
  The counting argument needs the next $k$ shortcuts **after**
  the last in-box site to stay above $X$. A budget of $B$ runs
  measured from the source does not itself provide that window.
  For a path charged through its last paid run, prove the
  required bound on exits near the end of the budget or specify
  a separate observation window at the exit. Clause (a) uses
  only the strict graph.
- [ ] Commission independent adversarial verification of Clauses (a)–(c) for
  tier-1 promotion.
- [ ] Bound the common-suffix mass $A_X(v)$ at a single last small vertex in
  `(4)` beyond the shallow horizon $c k$ to attack
  [[theory/spine_potential/L529_no_divergent_orbit/_index|L529]] via Clause (a).
