---
name: theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds
desc: |
  Master barrier-predecessor duality turning barrier survival bounds E(X, B)
  or e_log(B) into no divergence and finitely many positive cycles:
  zero-import gamma > 1; L5432 equivalence at 21/32; annular floor [a, X] with
  liminf B e_log(B) = 0 => no divergence (relative to Vandehey-free
  entropy_route); and tilted dyadic-shell thresholds Delta_(2,L) <
  0.0219245066151..., Delta_(20,L) < 0.0008894562333..., bar_pi_L <
  0.5292389043..., p_c = 0.5662380382...
tags: []
sources: []
id: L13709
statement: |
  Let C be the ordinary Collatz map on positive integers (C(n) = n/2 for even
  n, C(n) = 3n + 1 for odd n), T the shortcut map (T(n) = n/2 for even n,
  T(n) = (3n + 1)/2 for odd n), and S(n) = (3n + 1)/2^(v_2(3n + 1)) on odd
  positive integers. For real X, B >= 1, define the fixed-barrier survival
  count and lower logarithmic survival density
    E(X, B) := #{1 <= n <= X : min_(r >= 0) C^r(n) > B},
    e_log(B) := liminf_(X -> infinity) (1 / ln X) * sum_(1 <= n <= X, min_(r >= 0) C^r(n) > B) (1 / n).
  Set p := 1 / log_2 3, eta := 1 - H_2(p) = 0.050044472811669..., where
  H_2(x) = -x log_2 x - (1 - x) log_2(1 - x). Then:
  (a) ENDPOINT-UNIFORM THRESHOLD gamma > 1 (zero-import): If there exist
  constants K > 0 (not necessarily effective) and gamma > 1 such that
  E(X, B) <= K X B^(-gamma) for all X >= 1 and B >= 1, then every positive
  C-orbit enters [1, B_0] where B_0 := max(2, ceil((2 K)^(1 / (gamma - 1))) + 1);
  in particular, no positive orbit diverges and C has at most
  1 + floor((B_0 + 1) / 4) positive cycles. Likewise, if
  E(2^(L + 1) - 1, 2^L) <= C_1 2^L (L + 1)^2 exp(-c_B L) for some C_1 > 0
  and c_B > ln 2 for all sufficiently large L (say all L >= L_0 where the
  right-hand side is < 1), then every positive C-orbit enters [1, B'_0] where
  B'_0 := 2^(L_0), with no divergent positive orbit and at most
  1 + floor((B'_0 + 1) / 4) positive cycles.
  (b) EXACT SINGLE-BARRIER EQUIVALENCE (via L5432): For every fixed integer
  B >= 1,
    every positive C-orbit visits [1, B]  <=>  liminf_(X -> infinity) E(X, B) / X^(21/32) = 0.
  In particular, liminf_(X -> infinity) E(X, B) / X^(21/32) = 0 at a single
  fixed barrier B implies no divergent positive orbit and at most
  1 + floor((B + 1) / 4) positive cycles.
  (c) ANNULAR BOXED FLOOR, ADDITIVE UNIONS, AND liminf B e_log(B) = 0 (relative
  to author-recorded Vandehey-free entropy_route sections s02, s04, s08, and
  s14 Sections 14.1-14.3, equations (74) and (79)-(83); Sections 14.4-14.8 and
  Theorem 9.1 / L13549 / Vandehey are NOT used):
  Write A(a, X) := {1 <= n <= X : n reaches a with its entire C-path in [a, X]}.
  (c1) There exists an absolute constant c_ann > 0 such that for every integer
  a >= 1 with 3 not dividing a and every X >= a,
    #A(a, X) >= c_ann * (X / a).
  (c2) For any finite set S of pairwise orbit-disjoint fertile targets (3 nmid a)
  or chronologically increasing fertile targets along a single nonrepeating
  orbit, with X >= max S (or truncating the sum to a in S with a <= X),
    #Union_(a in S) A(a, X) >= c_ann * X * sum_(a in S, a <= X) (1 / a).
  For arbitrary-order fertile odd targets (3 nmid a) along a single nonrepeating
  orbit, selecting an off-orbit fertile odd parent p_a = (2^e a - 1)/3 >= a
  with 2 <= e <= 7 (so p_a < 43 a < 64 a and connecting peak 2^e a <= 128 a)
  gives #Union_(a in S) A(a, X) >= (c_ann / 64) * X * sum_(a in S, a <= X/128) (1 / a);
  widening to 2 <= e <= 13 for fertile odd targets on an orbit that may enter
  a cycle (so p_a < 2731 a < 4096 a and connecting peak 2^e a <= 8192 a) gives
  #Union_(a in S) A(a, X) >= (c_ann / 4096) * X * sum_(a in S, a <= X/8192) (1 / a).
  (c3) For every B >= 1, e_log(B) >= c_ann * sum_(a > B, a fertile weak
  permanent root) (1 / a). Along any divergent orbit, successive strict tail
  minima r < r' satisfy r' + 1 <= (3/2)(r + 1), forcing
  e_log(B) >= 2 c_ann / (B + 1) for all sufficiently large B. Hence
  liminf_(B -> infinity) B e_log(B) = 0 implies no divergent positive orbit.
  (d) MULTI-WINDOW CRITICALLY-TILTED DYADIC-SHELL INEQUALITIES (zero-import;
  comparison with L13632): For L >= 1, B = 2^L, I = [B, 2 B) intersect Z,
  let s_t(n) be the odd-step count among n, T(n), ..., T^(t - 1)(n),
  F_t(n) := (2 p)^(s_t(n)) (2 (1 - p))^(t - s_t(n)),
  Delta_(k, L) := (1 / L) log_2((1 / B) sum_(n in I) F_(k L)(n)),
  and N_(k, L) := #{n in I : T^t(n) > B for all 0 <= t <= k L}. Then:
  (d1) For every integer k >= 1 and every L with k L <= B,
    N_(k, L) <= (p / (1 - p)) * exp((k L / (3 B)) log_2(p / (1 - p))) * 2^((1 - k eta + Delta_(k, L)) L).
  In particular, limsup_(L -> infinity) Delta_(2, L) < 2 eta - (1 - 5761472256199/6250000000000)
  = 0.0219245066151... yields an upper bound on the two-window dyadic-shell
  count N_(2, L) with exponent strictly smaller than L13632's nu =
  5761472256199/6250000000000, and
  limsup_(L -> infinity) Delta_(20, L) < 20 eta - 1 = 0.0008894562333... forces
  N_(20, L) = 0 for all sufficiently large L, implying no divergent positive
  orbit and finitely many positive cycles.
  (d2) For each j in Z / B Z, writing
  2^(L Delta_(2, L)^(j)) := (1 / B) sum_(r = 0)^(B - 1) F_L(r) F_L(T^L(r) + j * 3^(s_L(r))),
  the average over j in Z / B Z equals 1 identically.
  (d3) Setting Z_t := (1 / B) sum_(n in I) F_t(n),
  pi_t := (sum_(n in I) F_t(n) 1_(T^t(n) odd)) / (sum_(n in I) F_t(n)),
  and bar_pi_L := (1 / L) sum_(t = L)^(2 L - 1) pi_t, we have
  Delta_(2, L) <= log_2(2 (1 - p) + (4 p - 2) bar_pi_L); hence
  limsup_(L -> infinity) bar_pi_L < 0.5292389043... forces the N_(2, L)
  exponent strictly below L13632's nu.
  (d4) At the exact critical odd density
  p_c := (-log_2(2 (1 - p))) / log_2(p / (1 - p)) = 0.5662380382...,
  we have (2 p)^(p_c) (2 (1 - p))^(1 - p_c) = 1. Hence F_(k L)(n) decays
  exponentially along the trivial cycle 1 <-> 2 (odd density 1/2 < p_c), while
  it grows exponentially on any cycle of odd density > p_c (including every
  nontrivial positive 3x + 1 cycle since K/N >= 1/log_2(10/3) = 0.5757166...
  > p_c, the 3x - 1 fixed point 1 -> 1 where Delta_(20, L) >= log_2(1 - p) +
  19 log_2(2 p) = 4.93744189... for all L >= 1, and the 3x + 5 cycle of odd
  density 3/5 > p_c).
  [map: ordinary C and shortcut T]
status: proved
tier: 0
depends_on:
  - L30
  - L118
  - L5432
  - L13632
created: 2026-12-08T14:34:51Z
updated: 2026-12-10T20:15:39Z
---

# theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/_proof|_proof]]: Proof of L13709: endpoint-uniform barrier descent at X = B + 1, single-barrier
equivalence via L5432 and fertile sibling-parent selection, Vandehey-free
four-zone annular boxed floor and liminf B e_log(B) = 0 exclusion of
divergence via entropy_route s02/s04/s08/s14.1-14.3, and multi-window
critically-tilted dyadic-shell bounds.

[[theory/g2_divergence/L13709_master_barrier_predecessor_duality_and_tilted_shell_thresholds/evidence/_index|evidence/]]: Exact Fraction and 100-dps mpmath.iv verification suite for L13709: tilted
shell thresholds (Delta_(2,L), Delta_(20,L), bar_pi_L, p_c, 1/log_2(10/3),
3x - 1 floor), exact j-averaged lift identity = 1 at L = 7, exhaustive L = 14
shell audit across 3x + 1, 3x - 1, and 3x + 5, basin-minimum congruence,
fertile odd parent bounds for e in [2, 7] and [2, 13], Zone-4 slope check,
and Cramer-Lundberg martingale exponent 1.

***

**This card establishes exact quantitative barrier-predecessor dualities
turning fixed-barrier survival decay into full exclusion of divergent orbits
and finiteness of positive cycles — with no imports for endpoint-uniform
exponents `gamma > 1`, via `L5432` at a single fixed barrier `B`, via a
Vandehey-free four-zone annular boxed floor down to `liminf B e_log(B) = 0`,
and via critically-tilted multi-window dyadic-shell moments.**

## Statement

Let $C$ be the ordinary Collatz map, $T$ the shortcut map, and
$S(n) = (3n + 1)/2^{v_2(3n + 1)}$ on odd positive integers. Define
$E(X, B) := \#\{1 \le n \le X : \min_{r \ge 0} C^r(n) > B\}$ and
$e_{\log}(B) := \liminf_{X \to \infty} (\ln X)^{-1} \sum_{1 \le n \le X,\, \min_r C^r(n) > B} 1/n$.
Put $p := 1/\log_2 3$ and $\eta := 1 - H_2(p) = 0.050044472811669\dots$.

- **(a) Endpoint-uniform threshold $\gamma > 1$ (zero-import).** If
  $E(X, B) \le K X B^{-\gamma}$ holds for all $X, B \ge 1$ with some
  $K > 0$ (not necessarily effective) and $\gamma > 1$, then every positive
  $C$-orbit enters $[1, B_0]$ for
  $B_0 := \max(2, \lceil (2 K)^{1/(\gamma - 1)} \rceil + 1)$; hence no
  positive orbit diverges and $C$ has at most $1 + \lfloor (B_0 + 1)/4 \rfloor$
  positive cycles. Likewise, if
  $E(2^{L+1} - 1, 2^L) \le C_1 2^L (L + 1)^2 e^{-c_B L}$ with $c_B > \ln 2$
  for all sufficiently large $L$ (specifically all $L \ge L_0$ where the
  right-hand side is $< 1$), then every positive orbit enters $[1, B'_0]$
  with $B'_0 := 2^{L_0}$, giving no divergent orbit and at most
  $1 + \lfloor (B'_0 + 1)/4 \rfloor$ positive cycles.
- **(b) Exact single-barrier equivalence (via `L5432`).** For every fixed
  integer $B \ge 1$, every positive $C$-orbit visits $[1, B]$ if and only if
  $\liminf_{X \to \infty} E(X, B) / X^{21/32} = 0$. In particular,
  $E(X, B) = o(X^{21/32})$ along one subsequence $X_j \to \infty$ at one fixed
  barrier $B$ excludes all divergent orbits and bounds the number of positive
  cycles by $1 + \lfloor (B + 1)/4 \rfloor$.
- **(c) Annular boxed floor, additive unions, and $\liminf B e_{\log}(B) = 0$.**
  Relative to the author-recorded Vandehey-free `entropy_route` sections
  [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
  and
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
  Sections 14.1–14.3 (equations (74) and (79)–(83); Sections 14.4–14.8 and
  Theorem 9.1 / `L13549` / Vandehey are **not** used). Write
  $A(a, X) := \{1 \le n \le X : n \text{ reaches } a \text{ with entire } C\text{-path in } [a, X]\}$.
  1. There exists an absolute constant $c_{\mathrm{ann}} > 0$ such that for
     every $a \ge 1$ with $3 \nmid a$ and every $X \ge a$,
     $\#A(a, X) \ge c_{\mathrm{ann}} X / a$.
  2. For pairwise orbit-disjoint fertile targets $S$ or chronologically
     increasing fertile targets on a nonrepeating orbit,
     $\#\bigcup_{a \in S} A(a, X) \ge c_{\mathrm{ann}} X \sum_{a \in S,\, a \le X} 1/a$.
     For arbitrary-order fertile odd targets ($3 \nmid a$) on a nonrepeating
     orbit (resp. general orbit), selecting an off-orbit fertile odd parent
     $p_a = (2^e a - 1)/3 \ge a$ with $2 \le e \le 7$ (resp. $2 \le e \le 13$)
     gives $\#\bigcup_{a \in S} A(a, X) \ge \frac{c_{\mathrm{ann}}}{64} X \sum_{a \in S,\, a \le X/128} 1/a$
     (resp. $\frac{c_{\mathrm{ann}}}{4096} X \sum_{a \in S,\, a \le X/8192} 1/a$).
  3. For every $B \ge 1$,
     $e_{\log}(B) \ge c_{\mathrm{ann}} \sum_{a > B,\; a\text{ fertile weak perm. root}} 1/a$.
     Because successive strict tail minima on a divergent orbit satisfy
     $r' + 1 \le \frac{3}{2}(r + 1)$, divergence forces
     $e_{\log}(B) \ge 2 c_{\mathrm{ann}} / (B + 1)$ for all large $B$. Thus
     $\liminf_{B \to \infty} B e_{\log}(B) = 0$ excludes all divergent orbits.
- **(d) Multi-window critically-tilted dyadic-shell inequalities (zero-import;
  comparison with `L13632`).** For $B = 2^L$, $I = [B, 2B) \cap \mathbb{Z}$,
  $F_t(n) := (2p)^{s_t(n)} (2(1-p))^{t - s_t(n)}$,
  $\Delta_{k, L} := L^{-1} \log_2(B^{-1} \sum_{n \in I} F_{kL}(n))$, and
  $N_{k, L} := \#\{n \in I : T^t(n) > B \text{ for all } 0 \le t \le kL\}$:
  1. $N_{k, L} \le \frac{p}{1-p} \exp\!\bigl(\frac{k L}{3 B}\log_2\frac{p}{1-p}\bigr) 2^{(1 - k\eta + \Delta_{k, L}) L}$
     for $k L \le B$. In particular,
     $\limsup_L \Delta_{2, L} < 2\eta - (1 - 5761472256199/6250000000000) = 0.0219245066151\dots$
     drives the exponent of $N_{2, L}$ strictly below `L13632`'s
     $\nu = 5761472256199/6250000000000$, and
     $\limsup_L \Delta_{20, L} < 20\eta - 1 = 0.0008894562333\dots$ forces
     $N_{20, L} = 0$ for all large $L$ (no divergence and finitely many cycles).
  2. Averaging the shifted-shell moment
     $2^{L \Delta_{2, L}^{(j)}} := B^{-1} \sum_{r=0}^{B-1} F_L(r) F_L(T^L(r) + j \cdot 3^{s_L(r)})$
     over $j \in \mathbb{Z}/B\mathbb{Z}$ gives identically $1$.
  3. With weighted odd-step bias $\pi_t$ and
     $\bar\pi_L := L^{-1}\sum_{t=L}^{2L-1} \pi_t$, we have
     $\Delta_{2, L} \le \log_2(2(1-p) + (4p - 2)\bar\pi_L)$, so
     $\limsup_L \bar\pi_L < 0.5292389043\dots$ drives the $N_{2, L}$ exponent
     strictly below `L13632`'s $\nu$.
  4. At $p_c := -\log_2(2(1-p)) / \log_2(p/(1-p)) = 0.5662380382\dots$,
     $(2p)^{p_c}(2(1-p))^{1-p_c} = 1$, so $F_{kL}$ decays exponentially on
     $1 \leftrightarrow 2$ ($1/2 < p_c$) and explodes exponentially on any cycle
     with odd density $> p_c$ (including every nontrivial positive $3x + 1$
     cycle, since $K/N \ge 1/\log_2(10/3) = 0.5757166\dots > p_c$; the $3x - 1$
     fixed point $1 \to 1$, forcing $\Delta_{20, L} \ge 4.93744189\dots$ for
     all $L \ge 1$; and the $3x + 5$ cycle of odd density $3/5 > p_c$).

The complete proof is on [the proof page](_proof.md).

## What it says and why it matters

Crossing $\gamma = 1$ in $E(X, B) \le K X B^{-\gamma}$ is the exact
Cramér–Lundberg martingale transition for the i.i.d. Collatz walk: both
$\frac{1}{2}(3/2)^{\theta_*} + \frac{1}{2}(1/2)^{\theta_*} = 1$ and
$3^{\theta_*}/(2^{\theta_*+1} - 1) = 1$ have unique positive root
$\theta_* = 1$. Clause (a) shows that any endpoint-uniform exponent strictly
above $1$ turns directly into an integrality contradiction $E(B + 1, B) < 1$
that resolves divergence and cycle finiteness simultaneously. Clause (b)
reduces the same global conclusion to sub-$X^{21/32}$ survival at a single
barrier $B$ using only the in-tree boxed floor
[[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]].
Clause (c) lowers the logarithmic-density threshold for excluding divergence
to the optimal scale $\liminf_{B \to \infty} B e_{\log}(B) = 0$ by keeping
predecessor paths inside the annulus $[a, X]$ via a four-zone upper ceiling
and two-parent routing (free of Vandehey). Clause (d) turns multi-window
dyadic-shell descent into explicit analytic targets on $\Delta_{k, L}$ and
$\bar\pi_L$ for $N_{k, L}$, and shows that the $3x - 1$ fixed point violates
the $k = 20$ target ($\Delta_{20, L} \ge 4.93744189\dots$ for every $L$). The
value $p_c = 0.5662380382\dots$ only marks where $F_{kL}$ starts to grow along
a cycle: Clause (d4) proves no lower bound on $\Delta_{20, L}$ for $3x + 5$,
and any nontrivial positive $3x + 1$ cycle would also have odd density above
$p_c$.

*Remark on cycle counts.* The cycle bound counts distinct **basin minima**
$m_Z := \min(\mathrm{Basin}(Z))$, not cycle minima $\min(Z)$: on the twin map
$3x + 5$, the cycle $\{19, 31, 49, 76, 38\}$ has $\min(Z) = 19$ yet
$m_Z = 3 < 19$ since $3 \mapsto 14 \mapsto 7 \mapsto 26 \mapsto 13 \mapsto 44 \mapsto 22 \mapsto 11 \mapsto 38$.

## Dependency roles

- [[theory/wall/foundations/L30_golden_mean_conjugacy/_index|L30]] and
  [[theory/g0_cycles/L118_joint_local_blindness/_index|L118]]: supply the
  Terras parity bijection on $\mathbb{Z}/2^L\mathbb{Z}$ underlying the
  $j$-averaged lift identity and single-window Terras ballot ceiling.
- [[theory/models_computation/moving_scale_hubs/L5432_boxed_floor_mod243/_index|L5432]]:
  supplies the boxed predecessor floor $2^{-46}(X/v)^{21/32}$ for fertile odd
  $v$ used in Clause (b).
- [[theory/g2_divergence/L13632_dual_spectral_occupation_exponent_9219/_index|L13632]]:
  supplies the comparison benchmark $\nu = 5761472256199/6250000000000$ in
  Clause (d1) and (d3).
- Author-recorded Vandehey-free `entropy_route` sections
  [[research/g2_divergence/positive_density_constant/entropy_route/s02_offset_law_information|s02]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s04_adaptive_entropy_tail|s04]],
  [[research/g2_divergence/positive_density_constant/entropy_route/s08_fixed_length_prefixes|s08]],
  and
  [[research/g2_divergence/positive_density_constant/entropy_route/s14_joint_information_density|s14]]
  Sections 14.1–14.3 (equations (74) and (79)–(83) only; Sections 14.4–14.8
  and Theorem 9.1 / `L13549` / Vandehey are **not** used): supply the selected
  cylinder and joint $L^1$ mixing inputs for Clause (c).

## What it does not give

- **No unconditional proof of divergence exclusion or cycle finiteness.** Each
  clause converts a hypothetical survival bound or moment threshold into
  global conclusions; current unconditional bounds on $E(X, B)$ sit well below
  $\gamma = 1$.
- **Clause (d1)/(d3) compare against $N_{2, L}$ only.** Beating `L13632`'s
  numerical exponent $\nu$ on the dyadic-shell survivor count $N_{2, L}$ does
  not by itself improve `L13632`'s global pairwise-distinct occupation exponent
  without an additional relaxed-floor shell induction.
- **No exclusion of nontrivial cycles from $\liminf B e_{\log}(B) = 0$ alone.**
  A sparse subsequence of barriers cannot by itself rule out infinitely many
  cycles with super-exponentially spaced basin minima.
- **No unrefereed-preprint dependencies.** Predecessor-density thresholds
  conditional on unrefereed literature are omitted from the formal statement.

## Standing

Proved, tier 0: author-recorded. Clauses (a), (b), and (d) are self-contained
given `L30`, `L118`, `L5432`, and `L13632`; Clause (c) is relative to the
Vandehey-free author-recorded `entropy_route` sections `s02`, `s04`, `s08`,
and `s14` Sections 14.1–14.3 (not Sections 14.4–14.8 / `L13549`). No
tier-granting review record is filed under the verification contract, and no
Lean declaration covers this claim.

## Roadmap

- [ ] Independent adversarial verification under `docs/verification.md` for tier-1 promotion (including the Vandehey-free `entropy_route` sections consumed by Clause (c)).
- [ ] Supply an unconditional barrier survival decay bound $E(X, B)$ or critically-tilted shell moment bound crossing the thresholds established here toward divergence exclusion.
