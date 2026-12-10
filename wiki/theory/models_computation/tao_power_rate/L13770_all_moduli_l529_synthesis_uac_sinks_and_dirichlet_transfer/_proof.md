---
name: theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_proof
desc: |
  Proof of L13770: all-moduli L13707/L13757 density and O(V^(-0.056032))
  transfer; ballot-saved single-AP L13756 entrance UAC at identical (R, M, H, S);
  L13758 AP sink gates (1.726, 3.0315417658...), same-box o(X^2) equivalence
  with cycle-above-Y closure, clocked ballot endpoints, and AP Cheeger bridges;
  odd-level L13759 rank/lifting, all-AP balance via L13756(E3), and uniform 3^n
  phase decay; plus L13741 AP moments and CRT own-length escapes.
tags: []
sources:
  - "David Applegate and Jeffrey C. Lagarias, Density bounds for the 3x+1 problem. I. Tree-search method, Math. Comp. 64 (1995), no. 209, 411-426, Table 2.2 p. 417 (library/applegate_lagarias_1995_density_bounds_1/_index; depth-30 width 9788 clause only)."
created: 2026-12-10T07:17:00Z
updated: 2026-12-10T07:17:00Z
---

# theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_proof

[[theory/models_computation/tao_power_rate/L13770_all_moduli_l529_synthesis_uac_sinks_and_dirichlet_transfer/_index|..]]

***

This proof builds on
[[theory/g2_divergence/L13769_full_horizon_ballot_counting_and_all_moduli_physical_transport/_index|L13769]]
and lifts
[[theory/g2_divergence/L13707_tilted_head_four_density_equivalence_and_elementary_power_law/_index|L13707]],
[[theory/g2_divergence/L13741_uncut_physical_moment_and_post_handoff_obstructions/_index|L13741]],
[[theory/models_computation/tao_power_rate/L13756_uniform_absolute_continuity_physical_entrance_laws/_index|L13756]],
[[theory/models_computation/tao_power_rate/L13757_universal_odd_class_collatz_reduction_and_exact_ternary_lp/_index|L13757]],
[[theory/models_computation/tao_power_rate/L13758_sink_pair_exponent_168_small_boundary_and_cheeger_wall/_index|L13758]],
and
[[theory/models_computation/tao_power_rate/L13759_quadratic_multiplicative_syracuse_decay_and_dirichlet_balance/_index|L13759]]
to arbitrary eligible moduli. The depth-$30$ constants in Clauses (b), (c1),
and (c3) consume the integer `9788` from
[[../library/applegate_lagarias_1995_density_bounds_1/_index|Applegate–Lagarias (1995), Table 2.2, p. 417]].

Throughout, $T_d(x) = x/2$ ($x$ even), $(3 x + d)/2$ ($x$ odd) for
$d \in \{1, -1, 5\}$, $B \ge 1$ with $\gcd(B, d) = 1$, $A \bmod B$ arbitrary,
and $(T_*, D = 2^{T_*})$ denotes the clock and dilation of `L13769(b1)` for
$(A, B, d)$ (or for the odd subcylinder when odd sources are required).

## Proof of (a): All-moduli `L13707` and `L13757` transfer

### Part (a1): Uniform-in-$V$ four-density transfer

Fix $V \ge 1$ and $E_V = \{x \ge 1 : \min_{j \ge 0} T_d^j(x) > V\}$. Write any
$x \in E_V$ as $x = 2^j z$ with $z$ odd. Keep fertile $x$ ($3 \nmid z$) in
place; for sterile $x$ ($3 \mid z$, so $z \ge 3$), replace $x$ by
$x' := 2^j (4 z + d)$. On all three carries $d \in \{1, -1, 5\}$, we have
$3 \nmid (4 z + d)$, $4 z + d \ge 4 z - 1 > z$, $x' \le 9 x$, and
$T_d(4 z + d) = 4 T_d(z) > 2 T_d(z) > T_d(z) > V$; hence every state from $x'$
down to $T_d(z)$ stays strictly above $V$ and $x' \in E_V$ is fertile. Since
$j = v_2(x')$ is recovered from $x'$, the combined map $x \mapsto x'$ (keeping
fertile $x$ and replacing sterile $x$) has multiplicity at most $2$.

Apply `L13769(b1)` to every resulting fertile $x' \in E_V$ to obtain an
ancestor $n \equiv A \pmod B$ reaching $x'$ within $T_*$ shortcuts with
$n \le D x' \le 9 D x$ and multiplicity $\le T_* + 1$. Because
$T_d(m) \le 4 m$ on all three carries $d \in \{1, -1, 5\}$, every state along
the prepended path $n \to \dots \to x'$ is at least $x'/4^{T_*}$. Discarding
the finitely many $x' \le 4^{T_*} V$ ensures $n \in E_V \cap A$, giving for
all $X \ge 1$

$$
\#(E_V \cap A \cap [1, X]) \;\ge\; \frac{\#(E_V \cap [1, X/(9 D)]) - 4^{T_*} V}{2(T_* + 1)}.
$$

Dividing by $N_A(X) = X/B + O(1)$ and letting $X \to \infty$, the finite
discarded term vanishes, yielding
$\underline{d}_A(V) \ge \frac{B}{18 D(T_* + 1)} \underline{d}(V)$ with
comparison constant completely independent of $V$. In the reverse direction,
for every cutoff $X \ge R \in [1, B]$, we have $X / N_A(X) < 2 B$: if
$X < 2 B$ then $N_A(X) \ge 1$, while if $X \ge 2 B$ then
$N_A(X) > X/B - 1 \ge X/(2 B)$. Hence inclusion gives
$\#(E_V \cap A \cap [1, X])/N_A(X) \le 2 B \cdot \#(E_V \cap [1, X])/X$, so
$D_A(V) \le 2 B D(V)$ uniformly in $V$. Partial summation sandwiches
$\underline{e}_{\log, A}(V)$ and $\overline{e}_{\log, A}(V)$ between
$\underline{d}_A(V)$ and $\overline{d}_A(V)$. Combining with `L13707(a)`
($\underline{d}(V) \asymp D(V) \asymp S_c(V)$ uniformly in $V$) proves that
all four relative densities and $D_A(V)$ are comparable to $D(V)$ and $S_c(V)$
uniformly in $V \ge 1$, transferring `L13707(b)`'s $O(V^{-0.056032})$ bound.

### Part (a2): All-moduli upgrades of `L13757(a1)`–`(a3)`, `(b1)` and band equivalence

1. *Untimed equivalence (`L13757(a1)`):* If some positive $3x + 1$ orbit
   misses $1$, then $E_1$ contains a fertile integer $y$ (after at most one
   odd step), so $S_c(1) > 0$ and Part (a1) forces $\underline{d}_A(1) > 0$,
   so upper relative natural and logarithmic densities of $B(1)$ in $A \bmod B$
   are both strictly $< 1$. The identical argument on the complement of the
   bounded-orbit set (using a fertile anchor on a divergent orbit) gives the
   single-AP boundedness equivalence for `L529`.
2. *Fixed-target linear floor (`L13757(a2)`):* Fix fertile odd $y$ and
   $c_0 > \kappa$, and pick $\kappa < c' < c_0$. Apply `L13757(a2)` at scale
   $X/(9 D)$ and clock constant $c'$. Replace any sterile odd witness $z$ by
   $4 z + d$ (fertile, $\le 9 z$, reaching $S_d(z)$ in one odd step,
   multiplicity $\le 2$; $z \neq y$ since $3 \mid z$ while $3 \nmid y$). Apply
   `L13769(b1)` for the odd subcylinder of $A \bmod B$: this adds at most $T_*$
   odd steps (absorbed by $(c_0 - c')\log_2(X/y)$ for large $X/y$) and loses at
   most a factor $18 D(T_* + 1)$, yielding explicit constant
   $2^{-22}/[18 D(T_* + 1) B_{\mathrm{ent}} y]$.
3. *Clocked late-hit equivalence (`L13757(a3)`):* By inclusion, `L13757(a3)`'s
   global $o(X)$ count of odd starts with $c\log_2 X < \tau_1(x) < \infty$
   bounds its AP restriction directly. To extend from odd starts to all
   positive integers (clock started at the odd part $z$ of $x = 2^j z$),
   truncate at fixed $J$: for each $0 \le j < J$, applying the odd estimate at
   scale $X/2^j$ (noting $\log_2 X \ge \log_2(X/2^j)$) contributes $o_J(X)$,
   while $j \ge J$ has density $\le 2^{-J}$; letting $J \to \infty$ gives
   $o(X)$ late eventual hits among all integers, proving the clocked
   equivalence.
4. *LP floor (`L13757(b1)`):* The physical frontier of `L13757(b1)` on the
   fertile odd class $1 \bmod 3$ consists solely of fertile integers $\le X/D$
   (stopped at first threshold exceedance). Applying `L13769(b1)` directly to
   this fertile frontier transports all $\gg X^{s_0}$ witnesses into $A \bmod B$
   with multiplicity $\le T_* + 1$, avoiding any power-of-$2$ stripping and
   incurring zero $\log X$ loss.
5. *Proportional-band equivalence:* On any missed orbit, choose a fertile odd
   $y$. By item 2 above (on a fertile odd class), there are $\ge c_y X / C_0$
   fertile missed starts up to $X / C_0$ (with $C_0 = C_0(A, B, d, \lambda)$
   from `L13769(b2)`). Discarding starts below $X/C_1$ with $C_1 > 2 C_0 / c_y$
   leaves $\ge \frac{1}{2} c_y X / C_0$ fertile missed starts in
   $[X/C_1, X/C_0]$. Applying `L13769(b2)` maps them with bounded multiplicity
   into $(\lambda X, X] \cap A$, proving a positive relative missed fraction in
   every sufficiently large band. The timed implication follows by inclusion,
   and the half-band $\lambda = 1/2$ converse on $3x + 1$ follows from
   `L13756(c3)` because the AP occupies a fixed positive proportion of
   $(X/2, X]$.

## Proof of (b): Quantitative single-AP physical entrance theorem (`L13756`)

First note the qualitative equivalence at fixed $(R, M, H, S)$: for fixed
$1/2 < p_0 < p = \log_3 2$ and large fixed $J \ge T_*$ with
$(3^{p_0}/2)^J < 1/(2 D)$, Chebyshev's inequality leaves all but a fraction
$<\varepsilon + O_J(1/R)$ of starts $n \in [1, R)$ with at least one odd step
and odd count $v \le p_0 J$, making $x = T_d^J(n)$ fertile with $D x < R$;
discarding $n \le 2^J 4^{T_*} M$ (mass $o(1)$ as $M = o(R)$) keeps both
prefixes above $M$, giving $\mu_A(S) \le \mu(S) \le \varepsilon + o(1) + 2^J(T_* + 1)\mu_A(S)$.

For the sharp quantitative ballot-saved bound, fix an integer $K \ge T_*$ with
$2^K > 6 D$, and let $J \ge K$ be an optimization parameter. For each
$n \in [1, R)$, inspect its shortcut parity prefix at times $i = K, K + 1, \dots, J$
and **stop** at the first time $i \in [K, J]$ where the odd count $v_i$
satisfies both $v_i \ge 1$ and $2 D \cdot 3^{v_i} \le 2^i$.

1. *Ballot bound on unstopped words:* If a word's first odd step occurs at
   some $i_1 \in (K, J]$, then $2 D \cdot 3^1 = 6 D < 2^K < 2^{i_1}$, so the
   word stops immediately at $i_1$. Consequently, every unstopped word of
   length $J$ except the all-even word $0^J$ satisfies $v_i \ge 1$ and
   $3^{v_i}/2^i > 1/(2 D)$ for all $i \in [K, J]$, and $3^{v_i}/2^i \ge 2^{-K}$
   for $1 \le i < K$. Choose fixed $b \ge 1$ with $(3/2)^b > \max(2^K, 2 D)$.
   Prepending $b$ ones injects every nonzero unstopped word into the ordinary
   full-horizon ballot language counted by $W_{J + b}$. By `L13769(a1)`, the
   number of unstopped length-$J$ parity words is at most
   $1 + W_{J + b} \ll_{A, B, d} 2^{\alpha J} (1 + J)^{-3/2}$. Because each
   length-$J$ parity word occurs once per period $2^J$ in $[1, R)$, the total
   mass of unstopped starts is
   $\le (1 + W_{J + b})(2^{-J} + R^{-1}) \ll_{A, B, d} 2^{-\delta J}(1 + J)^{-3/2} + 2^J / R$.
2. *Affine height bound, exact entrance preservation, and inverse width:* At a
   stopped start $n < R$ stopping at time $i \in [K, J]$, iterating the affine
   shortcut bound $|T_d(z) - \frac{3^{b}}{2} z| \le 5/2$ gives endpoint
   $x = T_d^i(n) \le 3^{v_i} 2^{-i} n + \sum_{t = 0}^{i - 1} \frac{5}{2}(3/2)^t < R/(2 D) + 5(3/2)^J$.
   If $2^J M/R \ge 1/(10 D)$, then $\mu(S) \le 1 \le 10 D \cdot 2^J M/R$ holds
   trivially; otherwise $2^J/R \le 2^J M/R < 1/(10 D)$ gives
   $5 D(3/2)^J < 5 D \cdot 2^J < R/2$, so $D x < R/2 + R/2 = R$. Since
   $v_i \ge 1$, $x$ is fertile. Discard starts $n \le 4^{T_*} 2^J M$ (mass
   $\le 4^{T_*} 2^J M/R$). On every remaining stopped start,
   $T_d^r(n) \ge n/2^J > 4^{T_*} M > M$ for $0 \le r \le i$, so $x > 4^{T_*} M$
   and `L13769(b1)` supplies an AP ancestor $a \equiv A \pmod B$ with
   $a \le D x < R$ reaching $x$ in $t \le T_* \le K \le i$ steps while staying
   $\ge x/4^{T_*} > M$ throughout. Thus $a$ and $n$ enter $I_M$ at the exact
   same point with $1 \le \sigma_M(a) = t + \sigma_M(x) \le i + \sigma_M(x) = \sigma_M(n) \le H$.
   By `L13758(b3)` (unpruned depth-14 width $B_{14} = 149$, carry-conjugated
   to $d \in \{-1, 5\}$) or Applegate–Lagarias Table 2.2 (pruned depth-30 width
   $9788$ plus geometric sum over first sterile step), every endpoint $x$ has
   at most $\sum_{j \le J} b_j(x) \ll 2^{g J}$ stopped preimages, and each AP
   ancestor $a$ serves at most $T_* + 1$ endpoints. Hence for every $J \ge K$,

   $$
   \mu(S) \;\ll_{A, B, d}\; 2^{-\delta J}(1 + J)^{-3/2} + 2^{g J}\mu_A(S) + 2^J M / R.
   $$

3. *Optimal balancing:* For $z \in (0, 1]$, put
   $J_g(z) := \lfloor (\log_2(1/z) - \frac{3}{2}\log_2(1 + \log_2(1/z)))/(g + \delta) \rfloor$
   (and $J_g(0) := +\infty$). Whenever $J_g(z) \ge 1$, direct substitution gives
   $2^{g J_g(z)} z \le F_g(z)$ and
   $2^{-\delta J_g(z)}(1 + J_g(z))^{-3/2} \ll_g F_g(z)$. Choosing
   $J := \min(J_g(\mu_A(S)), J_1(M/R))$ bounds both increasing terms by their
   respective $F$-values and the decreasing term by the larger of the two. If
   $J < K$, at least one of $\mu_A(S), M/R$ is bounded below by a positive
   constant depending on $(K, g)$, making $F_g(\mu_A(S)) + F_1(M/R) \gg 1 \ge \mu(S)$.
   Evaluating the certified exponents in 256-bit `flint.arb` gives the listed
   decimals, and letting $\mu_A(S) \to 0$ with $M/R \to 0$ proves bidirectional
   transfer of both UAC and vanishing maximal atom at identical $(R, M, H, S)$.

## Proof of (c): All-moduli `L13758` sink loads and clocked ballot saving

### Part (c1): Anchored AP gates, mirror linear tier, and deep-arrival cutoff

Let $y$ be a fixed fertile odd run boundary on a divergent orbit. Since
$\operatorname{ord}_9(2) = 6$, pick $e \in \{4, \dots, 9\}$ so that
$z := (2^e y - d)/3$ is a positive fertile odd integer; its forward segment to
$y$ ends with an even halving, making $y$ a genuine run boundary for every path
through $z$. Apply the boxed predecessor floor of `L13758(a1)` at scale
$X / C_2$ ($C_2$ sufficiently large) and transport the fertile witnesses directly
into the eligible odd AP $A \bmod B$ via `L13769(b1)`:

- On the $21/32$ tier (`L5432` via `L13758(a1)`), the witnesses are fertile and
  boxed;
- On the $0.863$ tier (`L13757(b1)`–`(b2)`), the physical frontier consists
  wholly of fertile boxed integers (stopped at first threshold exceedance) and
  transports directly by `L13769(b1)` with multiplicity $\le T_* + 1$, giving
  $W_A(\ell_X(y)) \gg X^{0.863}$ and $P_A \gg X^{1.726}$ with zero $\log X$ loss
  across all three carries $d \in \{1, -1, 5\}$ ($\gcd(B, d) = 1$) by carry
  conjugacy;
- On the linear tier (`L13709(c1)` via `L13758(a1)`), sterile boxed starts are
  first replaced by $2^j(4 u + d)$ as in Part (a1) before applying `L13769(b1)`.
  On the mirrors $d \in \{-1, 5\}$, pick a nonperiodic fertile odd parent
  $t_0 = (2^e z - d)/3 > 10$ with $d^{-1} t_0 \bmod 3^{q_0}$ in the favorable
  unit class (via $\operatorname{ord}_{3^{q_0 + 1}}(2)$): Steps 1–3 of
  `L13709(c1)`'s four-zone word estimate depend only on the carry-independent
  gap-word offset $Y_i = \sum_{j \le i} 3^{j - 1} 2^{-A_j} \in [0, 1)$, so
  $x_i = (t_0 - d Y_i) 2^{A_i}/3^i$ is positive odd (since $t_0 > 10$) with
  intermediate peaks $\le 6 D_0 Y + 5$, summing over $\asymp \sqrt{\log Y}$
  central depths to $\gg_{t_0} Y$ boxed starts before AP transport.

Forward determinism routes all transported odd AP sources through $z \to y$ to
the identical last small vertex $v_X(y)$ and sink label $\ell_X(y)$, giving the
anchored gates; conversely, any bounded orbit closes inside $V_X$ for large $X$
and has $G_{A, X}(y) = 0$. For the deep-arrival cutoff on $\beta = 0.863$ with
AL Table 2.2 ($\gamma_{30} = \log_2(9788)/30 = 0.4418932795...$), at most
$O(2^{\gamma_{30} h}) = o(X^{0.863})$ starts reach $y$ within
$h = \lfloor (0.863/\gamma_{30} - \varepsilon) k \rfloor$ shortcuts (carry
conjugacy extends the pruned depth-$30$ upper bound to $d \in \{-1, 5\}$). At
every large strict exit $e$ ($e + d = 2^t m$, $m$ odd), the peak
$3^t m - d \le (e + d)^\sigma + |d| > X$ forces $e + d > X^{1/\sigma} - O(1)$,
and $T_d(w) + 5 \le \frac{3}{2}(w + 5)$ forces at least
$k/[\sigma(\sigma - 1)] - O_y(1)$ shortcuts from $y$ to $e$, yielding cutoff
$c < 0.863/\gamma_{30} + 1/[\sigma(\sigma - 1)] = 3.0315417658...$.

### Part (c2): Same-box linear equivalences and all-carry localization

Fix large $J$ and $1/2 < p_0 < p$. By Chernoff's bound
$\Pr(v_t > p_0 t) \le [(1 + e^\theta) e^{-p_0 \theta}/2]^t$ summed over
$t \in [J, 2 J]$ (multiplied by $2$ for odd conditioning), outside a fraction
exponentially small in $J$ every slope on $[J, 2 J]$ is $< 1/(2 D)$; testing
disjoint bit pairs `01` on $[J, 2 J]$ misses an even-to-odd boundary on a
fraction at most $(3/4)^{\lfloor (J - 1)/2 \rfloor}$. Every such boundary $y$
is fertile (the odd start has already taken an odd step). Discard
$O_J(4^{T_*} X^\eta)$ small sources so that all points on the original prefix
up to $y$ and all points on `L13769(b1)`'s odd-AP prefix $a \to \dots \to y$
lie strictly in $(Y, X)$. If the original path is still paid to $y$, attaching
the AP prefix $a \to \dots \to y$ preserves the exact first small visit (if
any) and sink suffix (if any) with multiplicity at most
$(T_* + 1)\sum_{j \le 2 J} 2^j$; note that every point on $a \to \dots \to y$
lies strictly in $(Y, X)$, so if $a \to \dots \to y$ closed a cycle before $y$
and still reached $y$, then $y$ itself would lie on a cycle wholly inside
$(Y, X)$, contributing $0$ to $q(S_X)$, $W(e)$, and $J(e)$. Paths already
stopped before $y$ contribute $0$ to $q(S_X)$ and at most
$\sum_{j \le 2 J} 2^j = O_J(1)$ sources per exit label $e$. Thus each statistic
$C_X \in \{\max J, \max W, q(S_X)\}$ satisfies
$C_X \le \varepsilon X + O_\varepsilon(1) + K_\varepsilon C_{A, X}$, and
$(\max J)^2 \le P \le (X/2)\max J$ yields
$P_A = o(X^2) \iff P_{\mathrm{sink}} = o(X^2)$.

For all-carry upgraded localization, Steps 1–2 of `L13758(b1)` already hold for
all $d \in \{1, -1, 5\}$: on a good start, all heights from $\lfloor k/4 \rfloor$
through the first small run boundary stay strictly below $X$ (if that boundary
occurs after $\lfloor k/4 \rfloor$; if earlier, any exit missing it already
occurs before $\lfloor k/4 \rfloor$), so every paid sink path missing $I$ must
exit before $\lfloor k/4 \rfloor$, bounding $\max_e (J_A(e) - W_A(e))$ by
$2^{\lfloor k/4 \rfloor + 1} + O_\eta(X^{1 - D}) = O_\eta(X^{1 - d_\eta})$.

### Part (c3)–(c4): Clocked ballot saving, endpoints, and obstructions

In the clocked graph (full completed paid runs covering $\ge k$ shortcuts
before exit), the paid outward excursion of any active last exit $e < X = 2^k$
never returns to an in-box run boundary before its paid runs pass $k$
shortcuts. Because every completed run rises monotonically on odd steps
($d \in \{1, -1, 5\}, z \ge 1$) and falls monotonically on even steps, it
attains its minimum at one of its endpoints ($\ge e$ or $\ge X > e$), so
$T_d^i(e) \ge e$ for all $0 \le i \le L(e) \le k$. Thus every clocked active
exit is full-horizon live. By `L13769(a1)` and `(a3)` (including the mirror
3-step padding for $d = 5$), the number of active exits is
$O(X^\alpha k^{-3/2})$ on all three carries. Multiplying by the square of the
depth-$h$ inverse-width bound $O(2^{g h})$ ($g = \gamma_{14}$ zero-import, or
$g = \gamma_{30}$ from AL Table 2.2) gives
$\sum_e J_{A, \le h}(e)^2 \ll X^\alpha k^{-3/2} 2^{2 g h}$. At
$h = \lfloor \frac{1.04 - \alpha}{2 g} k + c\log_2 k \rfloor$, this is
$O(X^{1.04} k^{2 g c - 3/2}) = o(X^{1.04})$ for every $c < 3/(4 g)$, including
$c = 0$.

For obstructions: every proper run image is coprime to $3$, so any sterile exit
has load $\le 1$; the strict graph has $\Theta(X)$ active exits by
`L13758(b3)`; and applying Part (c1)'s boxed linear AP transport to the
nonperiodic anchor pairs $(13, 85)$ ($13 \to 5 \to 1$, $85 \to 1$ on $3x + 1$),
$(11, 43)$ ($11 \to 1$, $43 \to 1$ on $3x - 1$), and $(65, 425)$
($65 \to 25 \to 5$, $425 \to 5$ on $3x + 5$ inside $C_5(X) = 5 C_1^{(+1)}(X/5)$,
where $5 \nmid B$ allows CRT/transport into every class mod $B$ while keeping
multiples of $5$ intact) puts $\gg_A X$ AP sources on each side of the bridge.

## Proof of (d): Odd-moduli `L13759` transfer, balance, and mixed-conductor phases

### Part (d1): Exact transfer, full row rank, coherent lifting, and no-positive-dual

For any odd $N \ge 1$ and fully invariant odd set $\mathcal{M}$, the bijection
$x \leftrightarrow (n, j) = (S_d(x), v_2(3 x + d))$ identifies
$x = (2^j n - d)/3 \equiv r \pmod N$ with
$n \equiv b_j(r) := (3 r + d) 2^{-j} \pmod{3 N}$, yielding
$v_N(s) = Q v_{3 N}(s) = P_N(s) v_{3 N}(s) + e_N(s)$ (with the single
nonpositive integral child $x = -1$ at $n = j = 1, d = 5$ subtracting $(3/2)^s$
in row $-1$ iff $1 \in \mathcal{M}$; for even $B$, the bijection uses the
congruence $2^j n \equiv 3 r + d \pmod{3 B}$).

Suppose $w^T (Q - P_N(s)) = 0$ for $s > 0$. Define $h$ on $\mathbb{Z}/3 N\mathbb{Z}$
by $h(b) := w((b - d)/3)$ when $b \equiv d \pmod 3$ and $h(b) := 0$ otherwise,
and set $F(b) := \sum_{j \ge 1} 2^{-j s} h(2^j b)$. The left-kernel equation
reads $3^s F(b) = w(b \bmod N)$, so both $F$ and $h(b) = 2^s F(b/2) - F(b)$
descend modulo $N$. If $3 \nmid N$, every fiber $\{b, b + N, b + 2 N\}$
contains two residues outside $d \bmod 3$ where $h$ vanishes, forcing $h \equiv 0$
and $w = 0$. If $3 \mid N$, evaluating $h(3 r + d)$ shows $w$ descends modulo
$N/3$ and satisfies the same equation at level $N/3$; induction on $v_3(N)$
forces $w = 0$. Hence $Q - P_N(s)$ has full row rank $N$. By the same
inversion and its converse, $P_N(s)^T w$ descends mod $N$ iff $w$ descends
mod $N/3$ ($3 \mid N$) or $w = 0$ ($3 \nmid N$); taking annihilators gives
$P_N(\ker Q_N) = \ker Q_{N/3}$ ($3 \mid N$) and $P_N(\ker Q_N) = \mathbb{R}^N$
($3 \nmid N$), lifting every coherent signed forcing across the tower $N = 3^k m$.

For no-positive-dual whenever $\gcd(N, d) = 1$ (including $3 \nmid N$): on
$G_m = \mathbb{Z}/m\mathbb{Z}$ ($N = 3^k m, \gcd(m, 6 d) = 1$), the
permutations $F_j(x) = (3 x + d) 2^{-j}$ generate doubling
$F_1 F_2^{-1}(x) = 2 x$ and translation $F_1(2 F_1^{-1}(x)) = 2 x - d/2$ (unit
shift $-d/2$) with fixed point $F_1(-d) = -d$, so every $r \bmod N$ reaches
$-d \bmod N$ by steering mod $m$ and then taking $k$ fixed-point edges $F_1$.
If $w \ge 0$ satisfies $Q^T w \ge P_N(s)^T w$ ($s > 0$), the $j = 1$ self-loop
at $-d$ has weight $(3/2)^s > 1$, forcing $w(-d) = 0$ and propagating zeros
backward to all $r \bmod N$. For $P_N(s)^T w \ge Q^T w$ ($s > 1$), conjugating
residues by $d^{-1} \bmod 3 N$ reduces to carry $1$, where testing against the
all-odds column (strictly positive error in every row) forces $w = 0$.

### Part (d2): All-AP component balance and order-one row laws via `L13756(a1)` `(E3)`

First take odd $N = 3^k m$ ($\gcd(m, 6 d) = 1$) and work on
$G = \mathbb{Z}_3 \times \mathbb{Z}/m\mathbb{Z}$ with probability Haar measure
$U$. Along any sequence $t \downarrow 0$ or $X \to \infty$, pass to a diagonal
subsequence along which normalized residue masses
$t D_{3^j m, r}(1 + t)$ (or $H_{3^j m, r}(X)/\log X$) converge for all $j, r$.
Each limit is bounded by $1/(2 \cdot 3^j m)$, yielding a coherent measure
$f\, dU$ ($0 \le f \le 1/2$). Both the Abel ($P_N(1 + t) = P_N(1) + O_N(t)$)
and cutoff (replacing $(3 X + d)/2^j$ by $X$ costs $O_d(1 + j)$ per $j$,
summable against $2^{-j}$) limits solve the homogeneous transfer
$f = K f := \sum_{j \ge 1} 2^{-j} f((3 x + d) 2^{-j})$ $U$-a.e., hence
$f = K^n f$ for all $n$. On $\mathbb{Z}/m\mathbb{Z}$, the Markov chain of
$F_j$ is irreducible and aperiodic ($F_1(-d) = -d$) and therefore mixes to
uniform. On $G$, conditioned on any cylinder $C$, the $n$-step law is
dominated by $U(C)^{-1} g_n\, dU$ (uniformly integrable by `L13756(a1)` `(E3)`),
and at fixed level $3^j m$ the last $j$ gaps erase the previous ternary
coordinate mod $3^j$ while acting by an independent random permutation on the
converging finite coordinate. Approximating $f$ by bounded cylinder functions
in $L^1(U)$ forces $U(C)^{-1}\int_C f\, dU = \int f g\, dU$ independent of $C$,
making $f$ constant $U$-a.e. This proves balance at all odd levels $N$.

For even $B = 2^a N$ ($a \ge 1, N$ odd, $\gcd(N, d) = 1$), partition odd starts
by their first $a$ Syracuse gaps $(g_1, \dots, g_a)$ of total $h \ge a$. Each
tuple determines a unique odd residue mod $2^{h + 1}$ (wholly inside or
disjoint from $A \bmod 2^a$) and maps via $S_d^a$ bijectively onto a tail of
one odd class mod $3^a N$ with slope $3^a/2^h$. By odd-level balance, each
compatible word receives relative share $(3^a/2^h)/(3^a N) = 2^{-h}/N$. Summing
disjoint compatible odd cylinders in $\mathbb{Z}_2^\times$ totals
$2^{1 - a}/N = 2/\operatorname{lcm}(2, B) = \nu_B$, with tail truncation
justified by bounding omitted words by all odd integers outside the finite
union of cylinders. Expanding $P_N(1 + t)$ at $s = 1$ (derivative row sum
$\sum_{j \ge 1} 3 \cdot 2^{-j} \log(3/2^j) = 3\log(3/4)$) gives the Abel row
law with constant $+\frac{\log(4/3)}{N}$; integrating the exact cutoff transfer
against $du/u$ (substituting $v = 3 u/2^j$, with $O_d(1 + j)$ uniform
majorant) gives the matching log-averaged row law.

### Part (d3): Uniform mixed-modulus phase decay and obstructions

Split $Z_n = x + 3^k 2^{-H_k} y$ with $r = \lfloor n/2 \rfloor$, $k = n - r$
($2 k \ge n$), independent head $x$ and suffix $y$ of length $r$. Modulo $3^n$,
$\psi(Z_n)$ equals a head phase times $e_{3^r}(\xi y)$ where
$\xi = 2^{-H_k}(2 u x + v)$ (quadratic) or $\xi = c_\chi 2^{-H_k} x^{-1}$
(primitive character). Because $\gcd(6, m) = 1$, conditioning on the head
$(x, H_k)$ forces $Z_n \equiv A \pmod m$ to select a unique suffix class
$b = b(x, H_k) \bmod m$. Set
$F_b(v) := \mathbb{E}[\mathbf{1}_{y \equiv b \pmod m} e_{3^r}(v y) e^{i t H'_r}]$.
Bounding $|F_{b(x, H_k)}(\xi)| \le (\sum_{b \bmod m} |F_b(\xi)|^2)^{1/2}$,
applying Cauchy–Schwarz over the head, Parseval in $v \bmod 3^r$, and
$\sum_b p_{z, b}^2 \le (\sum_b p_{z, b})^2$ gives

$$
\sum_{v \bmod 3^r} \sum_{b \bmod m} |F_b(v)|^2
\;\le\; 3^r \sum_{z \bmod 3^r} \sum_{b \bmod m} \Pr(y \equiv z \bmod 3^r,\; y \equiv b \bmod m)^2
\;\le\; 3^r \sum_{z \bmod 3^r} \Pr(y \equiv z \bmod 3^r)^2 =: D_r,
$$

whence the expectation is bounded by $\sqrt{\|\mathcal{L}(\xi)\|_\infty D_r} \ll (1 + n)^{3/2}(2/3)^{r/2} \ll (1 + n)^2 (2/3)^{r/2}$
using `L13759(a1)`'s native estimates $D_r \ll (1 + r)^2$ and
$\|\mathcal{L}(\xi)\|_\infty \ll (1 + n)(2/3)^r$, completely uniformly in
$A, m, t$ (and valid even when $5 \mid m, d = 5$). An arbitrary bounded weight
on $\mathbb{Z}/m\mathbb{Z}$ costs at most $\sqrt{m}$ by Cauchy–Schwarz over
$b \bmod m$. The quinary $5x + 1$ analogue replaces $D_r$ and
$\|\mathcal{L}(\xi)\|_\infty$ by `L13759(a1)`'s $(1 + r)(5/3)^r$ and
$(1 + n)(8/15)^r$, giving $(8/9)^{r/2}$.

For obstructions: on $3x + 5$, $\mathcal{M} = 5(2\mathbb{N} - 1)$ is fully
invariant and wholly supported at $0 \bmod 5$; at $m = 5, s = 1$ on $3x + 1$,
$F_j$ has $1$ fixed point when $j \not\equiv 3 \pmod 4$ and $0$ when
$j \equiv 3 \pmod 4$, giving trace $1 - 2/15 = 13/15 \neq 1$ (ruling out any
power equaling a rank-$1$ projection); and at pure auxiliary modulus $5$
without a native $3^n$ conductor, $Z_n \bmod 5$ converges to uniform for
$d = \pm 1$, sending $\mathbb{E}[e_5(Z_n^2)]$ to
$5^{-1}\sum_{x \bmod 5} e_5(x^2)$ of exact modulus $1/\sqrt{5}$ (and
identically $1$ for $d = 5$).

## Proof of (e): AP-restricted `L13741` moments and CRT own-length escapes

### Part (e1): AP tilted-moment transfer

Let $S_L \subseteq [2^L, 2^{L + 1})$ consist of fertile positive integers (if
$S_L$ consists of odd integers possibly divisible by $3$, first apply one
forward step $T_c$: it is injective on odd inputs, maps into fertile integers,
shifts the shell by $O(1)$, and changes weights by a bounded factor). Applying
`L13769(b1)` to every $x \in S_L$ produces an ancestor $a \equiv A \pmod B$
reaching $x$ in $j \le T_*$ steps with $a \le D x$ (and $a \ge x/4^{T_*}$ since
$T_c(z) \le 4 z$), placing $a$ into one of finitely many dyadic shells
$J = L + O_{A, B, c}(1)$ with multiplicity $\le T_* + 1$. Removing the first
$j \le T_*$ steps shifts the horizon $k J - j$ from $k L$ by $O(1)$, so fixed
positive odd/even weights give $F_{k J}(a) \ge c_1 F_{k L}(x)$ uniformly in
$L, x$. Pigeonholing the shell $J = L + O(1)$ with maximal AP sum and noting
that nonempty normalized log-sums are $O(L)$ (so dividing by $J$ vs $L$ alters
the ratio by $O(1/L) \to 0$) yields the displayed $\limsup$ inequality.
Inserting `L13741(a1)`–`(a2)`'s odd cycle-basin samples (and singleton $2^L$ on
$3x - 1$) directly preserves the lower exponents $> 0.2118046588...$ (for a
hypothetical nontrivial $3x + 1$ cycle), $> 0.1495763773...$ (for $3x + 5$,
$5 \nmid B$), and $> 4.9374418990...$ (unconditional on $3x - 1$) in every
eligible AP.

### Part (e2): Unconditional CRT own-length escaping singleton in every AP

Write $B = 2^d v$ ($v$ odd), $R = 2^k$, and $h = \lceil 3 k / \sigma \rceil$.
Prescribe the first $d$ shortcut parities of a positive representative of
$A \bmod 2^d$, followed by $h$ consecutive `1`s. By Terras's bijection, this
word corresponds to a unique residue $r \bmod Q$ ($Q = 2^{d + h}$) with
$r \equiv A \pmod{2^d}$. By CRT, there is a unique integer
$z \in [Q, (v + 1) Q)$ with $z \equiv r \pmod Q$ and $z \equiv A \pmod v$,
hence $z \equiv A \pmod B$. Then $\lfloor \log_2 z \rfloor \ge d + h$ and
$z = \Theta_B(2^h) = \Theta_B(R^{3/\sigma}) < R^3$ for large $k$. After $d$
steps, $y := T_1^d(z) \ge z/2^d \ge 2^h$; the subsequent $h$ odd steps yield
$T_1^{d + h}(z) = (3/2)^h(y + 1) - 1 > 3^h \ge R^3 = H$ inside the own-length
block of $z$. By determinism, the orbit cannot close a cycle below $H$ prior to
hitting $H$. Placing a packet of mass $m_0$ at $\{z\}$ gives zero common mass
on every multi-site arithmetic cell and exact quarter-power residual charge
$m_0(R^{3/4} - z^{1/4}) = m_0 R^{3/4}(1 - o_B(1))$ in `L13741(b)`.
