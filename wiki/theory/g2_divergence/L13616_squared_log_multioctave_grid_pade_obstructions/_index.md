---
name: theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions
desc: |
  Three sharp obstructions to pushing the squared-logarithmic even-step floor
  (L13534 / L13557) past Theta((log2 t)^2): automatic vanishing of bad octaves
  plus an explicit singleton-gap model, the exact simultaneous-Dirichlet-grid
  volume barrier |S_m(N, w)| = g(1 + 2 floor(w N / g)), and gridless d = 1
  Pade (3X - 2) kernel flooding plus multi-octave double resonance and local
  rational twins. Effective.
tags: []
sources: []
id: L13616
statement: |
  Use the shortcut map T on positive integers, delta = log2(3/2), bit-length
  b(x) = floor(log2 x) + 1, even-step count E_t(n) on [0, t), and gap count
  rho(W) on a window W = [s, s + N).
  (a) All-good-octaves disappearance and singleton-gap model:
  (1) For any n >= 1, t >= 1, if E_t(n) <= B, then by L13557 (a) every window
  W = [s, s + N) subset [0, t) with
  N >= max(2^1000, 5(1 + b(T^s(n))), (10^7 B)^(5/4)) is automatically good
  (rho(W) > (log2 N)/100). On any hypothetical orbit with E_t(n) = O((log2 t)^A),
  all octaves above scale O((log2 t)^(5 A / 4)) are good.
  (2) For any c_1 in (0, 1/10), placing m_j = max(4, ceil(4 c_1 (j + 1)))
  zeros at 2^j + r floor(2^j / (m_j + 1)) (1 <= r <= m_j) in each dyadic shell
  [2^j, 2^(j + 1)) (j >= 10) and ones elsewhere yields a binary word w in
  {0, 1}^N whose gaps all have length 1, satisfying rho([a, b)) >= (c_1/2) log2 L
  on every window [a, b) with b >= 2^12 and L = b - a >= b/2 (covering all
  entrance-C windows with C >= 2 and all dyadic/geometric octaves), while
  E_t(w) = 2 c_1 (log2 t)^2 + O(log2 t). Analogously, for any c_1 in
  (1/400, 1/10), a closed cycle word of K ones with E' = 2 c_1 (log2 K)^2
  + O(log2 K) singleton gaps and one terminal gap G = ceil(delta K) - E'
  satisfies L13557 (c)-(d) and every multi-gap floor with m = E' + 1 =
  Theta((log2 K)^2).
  (b) Exact simultaneous-Dirichlet-grid volume barrier: for integers N >= 4,
  M_max >= 1, 1 <= E <= N and real w in (0, 1/2), put
  S_m(N, w) = {o in {0, ..., N - 1} : ||m o / N|| <= w} and g = gcd(m, N).
  Then:
  (1) |S_m(N, w)| = g (1 + 2 floor(w (N/g))) <= 2 w N + g;
  (2) with theta = 2 w + M_max / N, the fraction of strictly increasing
  E-subsets 0 <= o_1 < ... < o_E < N admitting any aligning multiplier
  1 <= m <= M_max with max_i ||m o_i / N|| <= w is at most M_max theta^E.
  Whenever theta < 1 and E > (log2 M_max) / log2(1/theta), there exists an
  E-subset admitting no aligning multiplier in [1, M_max], capping every
  simultaneous-grid reduction at O(log2 N) unconstrained even steps per octave.
  (c) Gridless d = 1 Pade (3X - 2) flooding and multi-octave resonance/twins:
  (1) For n >= 1, N >= 10, 1 <= D < M_0 <= N, Z = n + 1, and the exact d = 1
  orbit polynomial S(X) = sum_i 2^(e_i) (2^(g_i) - 1) X^(o_i) (so
  Z + S(2/3) in 2^N Z_(2)), put K_D(M_0) = {(P, A) in Q[X]^2 : deg P, deg A <= D,
  P(X) - S(X) A(X) = 0 (mod X^(M_0))} and K_0(D) = {(P, A) in K_D(M_0) :
  P(2/3) + Z A(2/3) = 0}. Every integer pair (P, A) in K_D(M_0) cap Z[X]^2 of
  height <= H with 3^(D + 1) H (n + 2) < 2^(M_0) is forced into K_0(D), and
  multiplication by (3 X - 2) embeds K_(D - 1)(M_0) injectively into K_0(D)
  with height inflation at most 5 and
  dim_Q((3 X - 2) K_(D - 1)(M_0)) = dim_Q K_(D - 1)(M_0) >= dim_Q K_D(M_0) - 2.
  (2) Across any sequence of octaves W_j with marked gaps
  G_1^(j) = floor(delta o_1^(j) / 2), G_2^(j) = floor(delta o_2^(j) / 2) and
  grid strides d_j aligning o_1^(j), o_2^(j) within d_j / Q_j,
  ||2 G_1^(j) / (delta d_j)|| <= 1/Q_j + 2/(delta d_j) and
  ||2(G_1^(j) + G_2^(j)) / (delta d_j)|| <= 2/Q_j + 4/(delta d_j) lock
  trivariate alignment into q_0 = 2 double resonance in every octave
  simultaneously; likewise, on each octave W_j of length N_j under local
  height bounds, a periodic rational twin O^(K_j) E^(G_j)
  (G_j = ceil(delta K_j), p_j = K_j + G_j, Z_(rat,j) = 2^(K_j)(2^(G_j) - 1) /
  (2^(p_j) - 3^(K_j))) satisfies the exact telescoping congruence
  Z_(rat,j) + S_(rat,j) = Z_(rat,j) (2^(p_j)/3^(K_j))^k in 2^(k p_j + K_j) Z_(2).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13557
created: 2026-12-07T10:45:00Z
updated: 2026-12-07T10:45:00Z
---

# theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/_proof|_proof]]: Complete proof of L13616: all-good-octaves vanishing from L13557 (a) and
singleton-gap subwindow lower bound, exact cyclic-group count for |S_m(N, w)|
and union bound on E-subsets, d = 1 Pade (3X - 2) kernel flooding with
codimension <= 2, and persistent multi-octave resonance and rational twins.

[[theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/evidence/_index|evidence/]]: Exact Python int, Fraction, and sympy verification for L13616: singleton-gap
word up to 2^18, 6560 brute-force checks of |S_m(N, w)| plus explicit
non-alignable 5-subset witness, exact sympy nullspaces for (3X - 2) flooding
on n in {27, 31, 63, 97}, and multi-octave resonance and rational-twin checks.

***

**Three exact obstructions show why neither multi-octave bad-window coupling,
nor simultaneous Dirichlet-grid alignment, nor gridless $d = 1$ Padé lifts
can push the squared-logarithmic even-step floor (`L13534`, `L13557`) past
$\Theta((\log_2 t)^2)$.**

## Statement

Use the shortcut map $T$ on $\mathbb{Z}_{\ge 1}$, $\delta = \log_2(3/2)$,
bit-length $b(x) = \lfloor \log_2 x \rfloor + 1$, even-step count $E_t(n)$ on
$[0, t)$, and gap count $\rho(W)$ on a window $W = [s, s + N)$.

**Claim.**

- **(a) All-good-octaves disappearance and singleton-gap model (via
  [[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557]]).**
  1. *(Automatic vanishing of bad octaves below polynomial $E_t$):* Let
     $n \ge 1$ and $t \ge 1$. If $E_t(n) \le B$, then by `L13557 (a)`, every
     window $W = [s, s + N) \subseteq [0, t)$ with
     $N \ge \max\bigl(2^{1000}, 5(1 + b(T^s(n))), (10^7 B)^{5/4}\bigr)$ is
     automatically a **good window** ($\rho(W) > (\log_2 N)/100$). In
     particular, on any hypothetical orbit with $E_t(n) = O((\log_2 t)^A)$,
     every octave above scale $O((\log_2 t)^{5 A / 4})$ is good, so no
     multi-octave bad-octave coupling scheme can refute
     $E_t(n) = O((\log_2 t)^2)$.
  2. *(Explicit singleton-gap sequence satisfying gap and multi-gap floors at
     $E_t = \Theta((\log_2 t)^2)$):* For any $c_1 \in (0, 1/10)$, define the
     infinite binary word $w \in \{0, 1\}^{\mathbb{N}}$ (`0` = even,
     `1` = odd) by placing $m_j := \max\bigl(4, \lceil 4 c_1(j + 1) \rceil\bigr)$
     zeros at $2^j + r \lfloor 2^j / (m_j + 1) \rfloor$ ($1 \le r \le m_j$)
     in each dyadic shell $[2^j, 2^{j+1})$ ($j \ge 10$), and `1` elsewhere.
     Then every gap of $w$ is a singleton (length $1$), every window $[a, b)$
     with $b \ge 2^{12}$ and $L = b - a \ge b/2$ (covering all entrance-$C$
     windows with $C \ge 2$ and all dyadic/geometric octaves) satisfies
     $\rho([a, b)) \ge \frac{c_1}{2} \log_2 L$, and yet
     $E_t(w) = 2 c_1 (\log_2 t)^2 + O(\log_2 t)$. Analogously, for any
     $c_1 \in (1/400, 1/10)$ (so $2 c_1 > 1/402$), a closed cycle word of
     $K$ ones with $E' = 2 c_1 (\log_2 K)^2 + O(\log_2 K)$ singleton gaps and
     one long terminal gap of length $G = \lceil \delta K \rceil - E'$
     satisfies the gap floor, multi-gap floors, `L13557 (c)`, and
     `L13557 (d)` with $m = E' + 1 = \Theta((\log_2 K)^2)$.

- **(b) Exact simultaneous-Dirichlet-grid volume barrier (self-contained).**
  Let $N \ge 4$, $M_{\max} \ge 1$, and $1 \le E \le N$ be integers and
  $w \in (0, 1/2)$. For each integer $m \ge 1$, put
  $S_m(N, w) := \{o \in \{0, \dots, N - 1\} : \|m o / N\| \le w\}$
  ($\|x\| := \min_{k \in \mathbb{Z}} |x - k|$) and $g := \gcd(m, N)$. Then:
  1. *(Exact residue count):*

     $$
     |S_m(N, w)| = g\bigl(1 + 2\lfloor w (N / g) \rfloor\bigr) \le 2 w N + g.
     $$

  2. *(Non-alignment threshold):* Put $\theta := 2 w + M_{\max}/N$. The
     fraction of strictly increasing $E$-subsets $0 \le o_1 < \dots < o_E < N$
     admitting any simultaneous grid multiplier $1 \le m \le M_{\max}$ with
     $\max_i \|m o_i / N\| \le w$ is at most $M_{\max} \theta^E$. In
     particular, whenever $\theta < 1$ and

     $$
     E > \frac{\log_2 M_{\max}}{\log_2(1 / \theta)},
     $$

     there exists a strictly increasing $E$-subset
     $0 \le o_1 < \dots < o_E < N$ admitting no simultaneous aligning
     multiplier $1 \le m \le M_{\max}$. At
     [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]] /
     [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]]
     scales ($M_{\max} \le N^{1 - \varepsilon}$ and $w \le (\log_2 N)^{-2}$,
     or any fixed $w \le 1/4$), every simultaneous-grid reduction is
     information-theoretically capped at $O(\log_2 N)$ unconstrained even
     steps per octave (hence $O((\log_2 t)^2)$ over $\log_2 t$ octaves).

- **(c) Gridless $d = 1$ Padé $(3 X - 2)$ flooding and persistent
  multi-octave double resonance / rational twins (self-contained).**
  1. *(Exact $d = 1$ kernel flooding):* Let $n \ge 1$, $N \ge 10$,
     $1 \le D < M_0 \le N$, and let
     $S(X) := \sum_i 2^{e_i}(2^{g_i} - 1) X^{o_i} \in \mathbb{Z}[X]$ be the
     exact $d = 1$ orbit polynomial of the first $N$ steps of $n$ (so
     $Z + S(2/3) \in 2^N \mathbb{Z}_{(2)}$ with $Z := n + 1$). Put
     $\mathcal{K}_D(M_0) := \{(P, A) \in \mathbb{Q}[X]^2 : \deg P, \deg A \le D,\; P(X) - S(X) A(X) \equiv 0 \pmod{X^{M_0}}\}$
     and
     $\mathcal{K}_0(D) := \{(P, A) \in \mathcal{K}_D(M_0) : P(2/3) + Z A(2/3) = 0\}$.
     Then:
     - every integer pair $(P, A) \in \mathcal{K}_D(M_0) \cap \mathbb{Z}[X]^2$
       of coefficient height $\|P\|_\infty, \|A\|_\infty \le H$ with
       $3^{D + 1} H (n + 2) < 2^{M_0}$ is forced into $\mathcal{K}_0(D)$;
     - multiplication by $(3 X - 2)$ embeds $\mathcal{K}_{D - 1}(M_0)$
       injectively into $\mathcal{K}_0(D)$ with height inflation at most $5$,
       satisfying

       $$
       (3 X - 2)\,\mathcal{K}_{D - 1}(M_0) \subseteq \mathcal{K}_0(D) \subseteq \mathcal{K}_D(M_0),
       \qquad
       \dim_{\mathbb{Q}}\bigl((3 X - 2)\mathcal{K}_{D - 1}(M_0)\bigr)
       = \dim_{\mathbb{Q}} \mathcal{K}_{D - 1}(M_0)
       \ge \dim_{\mathbb{Q}} \mathcal{K}_D(M_0) - 2.
       $$

  2. *(Multi-octave persistent double resonance and local-height rational
     twins):* Across any sequence of octaves $W_j$ with two marked gaps
     $G_1^{(j)} = \lfloor \frac{1}{2} \delta o_1^{(j)} \rfloor$,
     $G_2^{(j)} = \lfloor \frac{1}{2} \delta o_2^{(j)} \rfloor$ and any grid
     strides $d_j$ aligning $o_1^{(j)}, o_2^{(j)}$ within $d_j / Q_j$, both
     $\|2 G_1^{(j)} / (\delta d_j)\| \le 1/Q_j + 2/(\delta d_j)$ and
     $\|2(G_1^{(j)} + G_2^{(j)}) / (\delta d_j)\| \le 2/Q_j + 4/(\delta d_j)$
     lock trivariate alignment into $q_0 = 2$ double resonance in every
     octave simultaneously. Likewise, on any octave $W_j$ of length $N_j$
     where only local height $b(T^{s_j}(n)) \le \delta s_j + b(n)$ is
     enforced, a fresh periodic rational twin `O^{K_j} E^{G_j}`
     ($G_j = \lceil \delta K_j \rceil$, $p_j = K_j + G_j \approx N_j/k$,
     $Z_{\mathrm{rat}, j} = 2^{K_j}(2^{G_j} - 1)/(2^{p_j} - 3^{K_j})$)
     realizes $k$ gaps and $E' = 0$ at rational height $\approx N_j/k$ via
     the exact congruence
     $Z_{\mathrm{rat}, j} + S_{\mathrm{rat}, j} = Z_{\mathrm{rat}, j}(2^{p_j}/3^{K_j})^k \in 2^{k p_j + K_j} \mathbb{Z}_{(2)}$.

## What it says

**Diagnoses why three natural routes past $\Theta((\log_2 t)^2)$ hit hard
barriers.**
[[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]] and
[[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557]]
yield $\Omega(\log_2 N)$ gaps per octave and hence $\Omega((\log_2 t)^2)$
even steps over $\log_2 t$ octaves. Clause (a) shows that below any
polynomial $E_t = O((\log_2 t)^A)$, bad octaves vanish automatically above
scale $O((\log_2 t)^{5 A / 4})$ and an explicit singleton-gap sequence passes
every single-octave and multi-gap floor at $E_t = \Theta((\log_2 t)^2)$.
Clause (b) proves by an exact cyclic-group count that simultaneous Dirichlet
alignment of $E$ arbitrary even-step positions fails as soon as
$E > (\log_2 M_{\max}) / \log_2(1/\theta) = O(\log_2 N)$ per octave.
Clause (c) shows that dropping the coarse grid stride $d$ to $d = 1$ in Padé
approximation lets the height-$5$ polynomial $3 X - 2$ flood the annihilator
$\mathcal{K}_0(D)$ to codimension at most $2$ (whereas at coarse stride $d$,
the minimal polynomial $3^d X - 2^d$ has height $3^d \gg H$), while
persistent $q_0 = 2$ double resonance and fresh local rational twins block
multi-octave trivariate and local-height methods.

## What it does not give

- **Obstructions to methods, not to Collatz bounds.** These results rule out
  specific proof mechanisms (bad-octave coupling, simultaneous Dirichlet
  grids, gridless $d = 1$ Padé without factoring out $3 X - 2$, and
  local-height multi-octave lifts), not every conceivable route past
  $\Theta((\log_2 t)^2)$.
- **Structured vs. unstructured.** The singleton-gap word in clause (a) and
  non-alignable subset in clause (b) are combinatorial models; whether real
  Collatz orbits obey additional global rigidity beyond the cone clause
  remains open.

## What was on file and what is new

- **On file:**
  [[theory/g2_divergence/L13534_squared_log_even_step_floor/_index|L13534]],
  [[theory/g2_divergence/L13555_squared_log_floor_two_sided_walks_and_rationals/_index|L13555]],
  and
  [[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557]]
  established the $\Theta((\log_2 t)^2)$ even-step and cycle floors and the
  rational-twin obstructions for fixed windows.
- **New here:** all-good-octaves vanishing theorem and explicit singleton-gap
  sequence passing every entrance-$C$ ($C \ge 2$) window at
  $E_t = \Theta((\log_2 t)^2)$, exact cyclic-group formula and non-alignment
  threshold for simultaneous Dirichlet grids, and exact codimension-$\le 2$
  $(3 X - 2)$ kernel flooding for gridless $d = 1$ Padé approximation plus
  multi-octave persistent $q_0 = 2$ resonance and local rational twins.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is filed
in the corpus, and no Lean proof covers this claim. An independent second
reader audited every step (including $C \ge 2$, $c_1 \in (1/400, 1/10)$,
$1 \le E \le N$, exact `sympy` nullspaces, and 6,560 brute-force grid counts,
`refutation-failed`).

**Dependency roles.**

- [[theory/g0_cycles/L13557_cycle_even_steps_outside_longest_gap/_index|L13557 (tier 0)]]:
  clause (a) supplies the good-window dichotomy used in clause (a)(1) and the
  cycle comparison in clause (a)(2). Clauses (b) and (c) are completely
  self-contained (zero corpus imports).

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13616_squared_log_multioctave_grid_pade_obstructions/evidence/main.py

## Roadmap

- [ ] File an independent verification record under `docs/verification.md`.
- [ ] Explore non-grid methods (or Padé reductions quotienting by $3 X - 2$
  with controlled height) that genuinely bypass all three obstructions.
