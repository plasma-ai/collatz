---
name: theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity
desc: |
  Affine-line obstruction to unconstrained fixed-W Collatz anchor morphisms,
  unconditional wild-prime W-hop equal-bank and moving small-ratio return
  finiteness (c_0 < 2 - log_2 3 = 0.4150374992..., upgrading L580(b) to
  arbitrary unbounded wild primes via T = {2, 3} only), and uniform-in-k
  two-sided H1 rigidity (<= 49.8235426128...) with vanishing unsigned
  log-height variation and upper Banach density zero of macroscopic hops.
tags: []
sources: []
id: L13725
statement: |
  Use the shortcut map T(x) = x/2 (x even), (3x + 1)/2 (x odd) on Z_(>= 1),
  and put alpha = log_2 3. An anchor starts a maximal odd run of depth
  d = v_2(x + 1) >= 1 and odd bank m = (x + 1)/2^d >= 1; consecutive anchors
  satisfy 2^(g + d') m' = 3^d m + 2^g - 1 with g = v_2(3^d m - 1) >= 1.
  (a) AFFINE-LINE OBSTRUCTION: For every integer W >= 1 and every sequence
  of positive integers (d_0, g_0, ..., g_(W-1), d_W), setting a_i = g_i + d_(i+1)
  and A_W = sum_(i=0)^(W-1) a_i, the exact parity cylinder of the W-hop
  anchor word fixes m_0 mod 2^(A_W + 1) uniquely (least positive odd residue
  m_0^min), and for every integer t >= 0 the seed
  m_0(t) = m_0^min + 2^(A_W + 1) t, x_0(t) = 2^(d_0) m_0(t) - 1 realizes the
  exact W-hop chain with affine-linear banks
  m_i(t) = m_i^min + 3^(d_0 + ... + d_(i-1)) 2^(A_W + 1 - A_i) t (0 <= i <= W).
  Consequently any algebraic morphism from the moduli of unconstrained
  fixed-W anchor chains into a target admitting no nonconstant algebraic
  morphism from A^1 (in particular, any smooth proper curve of genus >= 1,
  abelian variety, Brody-hyperbolic variety, or neat/torsion-free Shimura
  variety) collapses the rational curve A^1_t.
  (b) WILD-PRIME W-HOP RETURN FINITENESS: Fix an integer W >= 1 and any real
  c_0 in [0, 2 - alpha) = [0, 0.4150374992...). There are only finitely many
  positive integer W-hop consecutive-anchor chains
  (d_0, g_0, m_0) -> ... -> (d_W, g_W, m_W) (allowing arbitrary unbounded
  wild banks m_0, ..., m_W, with no H1, divergence, or cycle hypothesis)
  satisfying u m_W = v m_0 for coprime odd positive integers u, v with
  log_2(u v) <= c_0 d_0 (the equal-bank case m_W = m_0 is u = v = 1, c_0 = 0).
  (c) TWO-SIDED H1 ABSOLUTE-VARIATION RIGIDITY: Let x_t = T^t(x_0) be any
  divergent positive integer orbit satisfying H1, with successive
  present-dominated (pd) anchors c_0 < c_1 < ..., depths d_r -> infinity,
  banks m_r, stretches G_r, hop lengths K_r = G_r + d_(r+1), and heights
  h_r = log_2(x_(c_r) + 1) = d_r + log_2 m_r. Suppose
  limsup_(r -> infinity) G_r / K_r <= 1 - a_0 for some a_0 in [2/5, 1/alpha)
  (a_0 = 2/5 holds unconditionally on every H1 orbit). Put
  f_0(a_0) = 1 - alpha(1 - a_0) > 0, q_0(a_0) = (alpha + 1) a_0 - 1 > 0, and
  C_rig(a_0) = 1/q_0(a_0) + 1/f_0(a_0) (at a_0 = 2/5,
  C_rig(2/5) = 49.8235426128... < 49.823543). Then for every fixed integer
  k >= 1,
      limsup_(r -> infinity) (d_r + sum_(i=r)^(r+k-1) K_i) / (min_(r <= j <= r+k) h_j) <= C_rig(a_0).
  Consequently, for every fixed k >= 1, sum_(i=r)^(r+k-1) K_i / h_i,
  sum_(i=r)^(r+k) d_i / h_i, and the unsigned total variation
  sum_(i=r)^(r+k-1) |ln(h_(i+1) / h_i)| all have limsup <= C_rig(a_0);
  in particular lim_(k -> infinity) limsup_(r -> infinity) (1/k)
  sum_(i=r)^(r+k-1) |ln(h_(i+1)/h_i)| = 0, and for every xi > 0 both
  {i : K_i >= xi h_i} and {i : d_i >= xi h_i} have upper Banach density zero.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L328
  - L577
  - L580
  - L1452
  - L13499
created: 2026-12-08T14:35:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/_proof|_proof]]: Complete proof of L13725: exact affine-line parameterization of unconstrained W-hop anchor chains, two-way place-3 Subspace descent on T = {2, 3} with L13499 feedback closure for wild-prime W-hop returns, and backward-endpoint toll cancellation plus minimum-height window splitting for two-sided H1 rigidity.

[[theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/evidence/_index|evidence/]]: Pure-Python 60-digit mpmath.iv and exact integer verification for L13725 checking affine-line realizers for W = 1, 2, 3, equal-bank return enumerations, c_0 < 2 - alpha threshold, live L1452 toll cancellation, and C_rig(2/5) = 49.8235426128....

***

**Establishes the exact $\mathbb{A}^1_t$ affine-line obstruction to
unconstrained fixed-$W$ anchor morphisms, upgrades `L580(b)` unconditionally
to complete wild-prime $W$-hop equal-bank and moving small-ratio return
finiteness ($c_0 < 2 - \log_2 3 = 0.4150374992...$, using only places
$T = \{2, 3\}$), and proves uniform-in-$k$ two-sided `H1` absolute-variation
rigidity ($\le 49.8235426128...$) with vanishing unsigned log-height
variation.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $(3x + 1)/2$ ($x$ odd) on
$\mathbb{Z}_{\ge 1}$, and put $\alpha = \log_2 3 = 1.584962500721...$. An
anchor begins a maximal odd run of depth $d = v_2(x + 1) \ge 1$ and odd bank
$m = (x + 1)/2^d \ge 1$; consecutive anchors obey
$2^{g + d'} m' = 3^d m + 2^g - 1$ with $g = v_2(3^d m - 1) \ge 1$.

- **(a) Affine-line obstruction.** Fix any integer $W \ge 1$ and positive
  integers $(d_0, g_0, d_1, g_1, \dots, g_{W-1}, d_W)$. Set
  $a_i = g_i + d_{i+1}$ and $A_W = \sum_{i=0}^{W-1} a_i$. The exact parity
  cylinder fixes $m_0 \bmod 2^{A_W + 1}$ uniquely (least positive odd residue
  $m_0^{\min}$), and for every integer $t \ge 0$,

  $$
  m_0(t) := m_0^{\min} + 2^{A_W + 1} t, \qquad x_0(t) := 2^{d_0} m_0(t) - 1
  $$

  realizes the exact $W$-hop anchor chain with affine-linear banks
  $m_i(t) = m_i^{\min} + 3^{d_0 + \dots + d_{i-1}} 2^{A_W + 1 - A_i} t$
  ($0 \le i \le W$). Any algebraic morphism from unconstrained fixed-$W$
  anchor realizations into a target admitting no nonconstant morphism from
  $\mathbb{A}^1$ (in particular, any smooth proper curve of genus $\ge 1$,
  abelian variety, Brody-hyperbolic variety, or neat/torsion-free Shimura
  variety) must contract $\mathbb{A}^1_t$.

- **(b) Complete wild-prime $W$-hop return finiteness.** Fix $W \ge 1$ and
  any real $c_0 \in [0, 2 - \alpha) = [0, 0.4150374992...)$. There are only
  finitely many positive integer $W$-hop consecutive-anchor chains
  $(d_0, g_0, m_0) \to \dots \to (d_W, g_W, m_W)$ (allowing arbitrary
  unbounded wild primes in $m_0, \dots, m_W$, with no `H1`, divergence, or
  cycle assumption) obeying $u m_W = v m_0$ for coprime odd positive integers
  $u, v$ with $\log_2(u v) \le c_0 d_0$. In particular ($u = v = 1$,
  $c_0 = 0$), only finitely many $W$-hop chains satisfy $m_W = m_0$.

- **(c) Uniform-in-$k$ two-sided `H1` absolute-variation rigidity.** Let
  $x_t = T^t(x_0)$ be any divergent positive integer orbit satisfying `H1`,
  with successive present-dominated (pd) anchors $c_0 < c_1 < \dots$, depths
  $d_r \to \infty$, banks $m_r$, stretches $G_r$, hop lengths
  $K_r = G_r + d_{r+1}$, and heights $h_r = \log_2(x_{c_r} + 1) = d_r + \log_2 m_r$.
  Suppose $\limsup_{r \to \infty} G_r / K_r \le 1 - a_0$ for some
  $a_0 \in [2/5, 1/\alpha)$ ($a_0 = 2/5$ holds unconditionally on every `H1`
  orbit). Put $f_0(a_0) = 1 - \alpha(1 - a_0) > 0$,
  $q_0(a_0) = (\alpha + 1) a_0 - 1 > 0$, and
  $C_{\mathrm{rig}}(a_0) = 1/q_0(a_0) + 1/f_0(a_0)$
  ($C_{\mathrm{rig}}(2/5) = 49.8235426128... < 49.823543$). Then for every
  fixed integer $k \ge 1$,

  $$
  \limsup_{r \to \infty} \frac{d_r + \sum_{i=r}^{r+k-1} K_i}{\min_{r \le j \le r+k} h_j}
  \le C_{\mathrm{rig}}(a_0).
  $$

  Consequently, for every fixed $k \ge 1$, $\sum_{i=r}^{r+k-1} K_i / h_i$,
  $\sum_{i=r}^{r+k} d_i / h_i$, and the unsigned total variation
  $\sum_{i=r}^{r+k-1} |\ln(h_{i+1} / h_i)|$ all have
  $\limsup_{r \to \infty} \le C_{\mathrm{rig}}(a_0)$. Hence
  $\lim_{k \to \infty} \limsup_{r \to \infty} \frac{1}{k} \sum_{i=r}^{r+k-1} |\ln(h_{i+1}/h_i)| = 0$,
  and for every $\xi > 0$ both $\{i : K_i \ge \xi h_i\}$ and
  $\{i : d_i \ge \xi h_i\}$ have upper Banach density zero.

The complete proof is on [the proof page](_proof.md).

## What it says

Clause (a) explains why fixed-dimension hyperbolic geometry cannot directly
eliminate unconstrained fixed-$W$ anchor words without an arithmetic boundary
condition locking the affine parameter $t$. Once a return relation
$u m_W = v m_0$ with $\log_2(u v) \le c_0 d_0$ ($c_0 < 2 - \alpha$) locks
the endpoints, Clause (b) eliminates wild-prime $|S|$-explosion completely:
place-$3$ substitution on $T = \{2, 3\}$ pays only a single archimedean
factor $m_W$, which feedback closure with
[[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]]
forces strictly below $3^{d_0}$.

Clause (c) upgrades forward-only `H1` window bounds to two-sided rigidity.
Retaining [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]]'s
sharp stretch-toll inequality $\sum \log_2 A_l \le G + (\alpha - 1) O$
cancels $-\alpha O$ in the backward substitution, charging the entire window
to its minimum-height anchor $h_t$ with a constant independent of $k$.

## What it does not give

- **Non-effective thresholds.** Clauses (b) and (c) inherit the qualitative
  finiteness thresholds of the Subspace Theorem and Evertse (1984) Theorem 2.
- **Sharp threshold $c_0 < 2 - \alpha$.** At $c_0 = \alpha$, the $W = 1$
  family $m = 1, u = 1, g_0 = 1, d_1 = 1, v = (3^{d_0} + 1)/4$ is infinite.
- **Unbounded hop distance $W$ or full `L527`.** Both Clause (b) (fixed $W$)
  and Clause (c) (fixed $k$) remain compatible with sub-geometric divergent
  ramps such as $d_i = d_0 + i$ where $K_i / h_i = O(1/i)$.

## What was on file and what is new

- **On file:**
  [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580 (b)]]
  proved finiteness of $W$-hop returns only for bounded banks
  $m_0, m_W \le M$; `L1452` proved forward-only run concentration on `H1`.
- **New here:** exact $\mathbb{A}^1_t$ affine-line obstruction for
  unconstrained $W$-hop chains; complete wild-prime $W$-hop equal-bank and
  moving small-ratio return finiteness across all $c_0 \in [0, 2 - \alpha)$
  using only $T = \{2, 3\}$; and uniform-in-$k$ two-sided `H1`
  absolute-variation rigidity ($\le 49.8235426128...$) with vanishing
  unsigned log-height variation.

## Standing

Proved, tier 0 (author-recorded). Zero provisional premises.

**External literature and dependency roles.**

- [[../library/evertse_1984_sums_of_s_units/_index|Evertse (1984), Theorem 2]]
  (carded in `library/`): supplies the $S$-unit sum lower bound used in
  Clauses (b) and (c).
- **Schlickewei (1977, *Arch. Math.* 29, 267–270)** (*The $p$-adic
  Thue–Siegel–Roth–Schmidt theorem*): published peer-reviewed journal
  citation (no dedicated `library/` card yet; subsumed by carded
  [[../library/evertse_schlickewei_2002_quantitative_absolute_subspace/_index|Evertse–Schlickewei (2002)]]),
  used for the finite-branching place-$3$ hyperplane descent on $T = \{2, 3\}$
  in Clause (b).
- [[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]]: supplies an
  effective $2^{A_W} - 3^{D_0}$ lower bound in the equal-bank case $u = v = 1$.
- [[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]]: Parts (B)
  and (E) supply $3 d_{r+1} - 2 G_r = Q_{c_r} \to \infty$, proving
  $G_r / K_r < 3/5$ ($a_0 = 2/5$) unconditionally on every `H1` orbit.
- [[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]]: supplies
  the exact $W$-hop bridge identity (2.1).
- [[theory/g0_cycles/L13499_few_circuit_cycle_finiteness/_index|L13499]]:
  Clause (i) supplies the $W$-run feedback bound closing Step 2 of Clause (b).
- [[theory/g1_tower/L1452_fixed_term_run_concentration/_index|L1452]]:
  supplies the composed anchor identity and sharp stretch-toll inequality
  $\sum \log_2 A_l \le G + (\alpha - 1) O$ in Clause (c).

## How to verify

Read [the proof page](_proof.md), then run the verification suite from the
repository root:

```sh
uv run --no-sync python -O \
  wiki/theory/g1_tower/L13725_wild_prime_whop_returns_and_two_sided_h1_rigidity/evidence/main.py
```

## Roadmap

- [ ] Independent adversarial verification for tier-1 promotion.
- [ ] Extend wild-prime return finiteness or two-sided rigidity to growing
  hop counts via dimension-free composed-loss estimates.
