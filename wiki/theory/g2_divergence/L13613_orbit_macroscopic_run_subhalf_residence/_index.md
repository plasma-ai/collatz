---
name: theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence
desc: |
  Orbit-level sub-1/2 residence theorem on arbitrary height-flat rows with
  macroscopic runs of ones: <= g(beta)/(1 + beta) without H1 for beta > beta_0
  in (0.32999539, 0.32999540), and <= s*/(1 + beta) under H1 / depth 2/5 for
  beta > 2 s* - 1 in (0.1537013559, 0.1537013560), reaching (5/7) s* at
  beta = 2/5. Conditional on L13588 (Subspace Theorem in dimension <= K + 2).
  Non-effective.
tags: []
sources: []
id: L13613
statement: |
  Use the shortcut map T (T(x) = x/2 for even x, (3x + 1)/2 for odd x),
  alpha = log2 3, p_0 = 1/alpha, H2(x) = -x log2 x - (1 - x) log2(1 - x),
  g(rho) = (1 - rho) H2((p_0 - rho)/(1 - rho)), and s* = g(2/5). A row (B, N)
  consists of B >= 1 and N consecutive pairwise distinct iterates
  x_b, ..., x_(b+N-1) in [1, 2^B) of one T-orbit. For L >= 1 and a row start
  x_u, W(x_u) denotes the length-L parity word (T^k(x_u) mod 2)_(k=0)^(L-1).
  Fix an integer K >= 1 and a real beta in (0, p_0), and put
  L_i = floor(2 B_i / (1 + beta)). Let (B_i, N_i) be any sequence of rows
  with B_i -> infinity and liminf_(i -> infinity) (log2 N_i)/B_i > 0
  satisfying the height hypothesis at horizon L_(0,i) = B_i + floor(B_i/3):
  for every fixed eps > 0, choosing u uniformly in [b_i, b_i + N_i - L_(0,i)),
  P_u(max_(0 <= k <= L_(0,i)) |log2 x_(u+k) - log2 x_u| > eps B_i) -> 0.
  Assuming L13588 (a) at parameter K' = K + 1 (the finite-place rational
  Subspace Theorem in dimension at most K + 2 at S = {infinity, 2, 3}):
  (a) Macroscopic runs without H1: if there exists c_0 > 0 such that for all
  sufficiently large i, at least a share c_0 of times u in [b_i, b_i + N_i - L_i)
  have W(x_u) containing at most K disjoint runs of ones of total length
  >= beta L_i, then
      limsup_(i -> infinity) (log2 N_i)/B_i <= g(beta)/(1 + beta).
  In particular, this is strictly below 1/2 for every beta in (beta_0, p_0),
  where beta_0 in (0.32999539, 0.32999540) is the unique root of
  g(beta)/(1 + beta) = 1/2, and reaches (5/7) s* in (0.4120361985,
  0.4120361986) at beta = 2/5.
  (b) Macroscopic runs under H1 / depth 2/5: if for every fixed zeta > 0 there
  exists c_0(zeta) > 0 such that for every fixed integer r >= 1 and all
  sufficiently large i, at least a share c_0(zeta) of times u in
  [b_i, b_i + N_i - L_i) simultaneously have W(x_u) containing at most K
  disjoint runs of ones of total length >= beta L_i and at least (2/5 - zeta) L_i
  positions belonging to aligned all-one blocks 1^r among the floor(L_i/r)
  blocks [m r, (m + 1) r) subset [0, L_i) (which holds automatically whenever
  the rows satisfy the L13495 depth condition at 2/5 and a share 1 - o(1) of
  times u satisfies the macroscopic-run condition), then
      limsup_(i -> infinity) (log2 N_i)/B_i <= s*/(1 + beta).
  This is strictly below 1/2 for every beta in (2 s* - 1, p_0), where
  2 s* - 1 lies in (0.1537013559, 0.1537013560), and reaches (5/7) s* at
  beta = 2/5.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13588
  - L13495
created: 2026-12-07T10:30:00Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_proof|_proof]]: Complete proof of L13613: inline shift-invariance horizon extension and
height-to-one-count bound, diagonalized block scale r_i, profile family
construction with boundary trims and r_i-grid alignment, verification of
L13588 (a) hypotheses (1)-(2), and W_max entropy bound via strict decrease
of g.

[[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/evidence/_index|evidence/]]: Exact Python and 133-bit flint.arb checks for L13613: certified values of
s*, 2 s* - 1, (5/7) s*, and beta_0; strict decrease of g; exact trajectory
height-to-one-count identity; and combinatorial checks of Step 1-2 trim,
alignment, and margin bounds.

***

**Upgrading `L13588` from rigid sawtooth profiles to arbitrary height-flat
orbit rows yields sub-$1/2$ residence whenever at most $K$ macroscopic runs of
ones cover a share $\beta > 2 s^* - 1 \approx 0.153701$ under `H1` (or
$\beta > \beta_0 \approx 0.329995$ even without `H1`), reaching
$\frac{5}{7} s^* \in (0.4120361985, 0.4120361986)$ at $\beta = 2/5$.**

## Statement

Use the shortcut map $T(x) = x/2$ ($x$ even), $T(x) = (3x + 1)/2$ ($x$ odd)
on $\mathbb{Z}_{\ge 1}$. Put $\alpha = \log_2 3$, $p_0 = 1/\alpha$,
$H_2(x) = -x\log_2 x - (1 - x)\log_2(1 - x)$,
$g(\rho) = (1 - \rho) H_2\bigl((p_0 - \rho)/(1 - \rho)\bigr)$ for
$\rho \in [0, p_0)$, and $s^* = g(2/5)$. A **row** $(B, N)$ consists of
$B \ge 1$ and $N$ consecutive pairwise distinct iterates
$x_b, \dots, x_{b+N-1} \in [1, 2^B)$ of one $T$-orbit. For $L \ge 1$,
$W(x_u) = (T^k(x_u) \bmod 2)_{k=0}^{L-1}$ denotes the length-$L$ parity word
of $x_u$.

Fix an integer $K \ge 1$ and a real $\beta \in (0, p_0)$, and put
$L_i = \lfloor 2 B_i / (1 + \beta) \rfloor$. Let $(B_i, N_i)$ be any sequence
of rows with $B_i \to \infty$ and
$\liminf_{i \to \infty} (\log_2 N_i)/B_i > 0$ satisfying the **height
hypothesis** at horizon $L_{0,i} = B_i + \lfloor B_i/3 \rfloor$: for every
fixed $\varepsilon > 0$, choosing $u$ uniformly in $[b_i, b_i + N_i - L_{0,i})$,

$$
\mathbb{P}_u\!\left(\max_{0 \le k \le L_{0,i}}
|\log_2 x_{u+k} - \log_2 x_u| > \varepsilon B_i\right) \to 0
\qquad (i \to \infty).
$$

**Claim.** Assuming
[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588 (a)]]
at parameter $K' = K + 1$ (the finite-place rational Subspace Theorem in
dimension at most $K + 2$ at $S = \{\infty, 2, 3\}$):

- **(a) Macroscopic runs without `H1`.** Suppose there exists $c_0 > 0$ such
  that for all sufficiently large $i$, at least a share $c_0$ of times
  $u \in [b_i, b_i + N_i - L_i)$ have the property that $W(x_u)$ contains at
  most $K$ disjoint runs of ones of total length at least $\beta L_i$. Then

  $$
  \limsup_{i \to \infty} \frac{\log_2 N_i}{B_i}
  \le \frac{g(\beta)}{1 + \beta}
  = \frac{1 - \beta}{1 + \beta}
    H_2\!\left(\frac{p_0 - \beta}{1 - \beta}\right).
  $$

  In particular, for every $\beta \in (\beta_0, p_0)$ — where
  $\beta_0 \in (0.32999539, 0.32999540)$ is the unique root of
  $g(\beta)/(1 + \beta) = 1/2$ — the upper limit is strictly below $1/2$,
  reaching $\frac{5}{7} s^* \in (0.4120361985, 0.4120361986)$ at $\beta = 2/5$.

- **(b) Macroscopic runs under `H1` / depth $2/5$.** Suppose that for every
  fixed $\zeta > 0$ there exists $c_0(\zeta) > 0$ such that for every fixed
  integer $r \ge 1$ and all sufficiently large $i$, at least a share
  $c_0(\zeta)$ of times $u \in [b_i, b_i + N_i - L_i)$ simultaneously satisfy:
  1. $W(x_u)$ contains at most $K$ disjoint runs of ones of total length at
     least $\beta L_i$, and
  2. among the $\lfloor L_i/r \rfloor$ aligned blocks
     $[m r, (m + 1) r) \subset [0, L_i)$, at least $(2/5 - \zeta) L_i$
     positions belong to all-one blocks $1^r$.

  In particular, this holds automatically whenever the rows satisfy the
  [[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495]] depth
  condition at $2/5$ (for example, any divergent `H1` orbit) and a share
  $1 - o(1)$ of times $u \in [b_i, b_i + N_i - L_i)$ satisfies condition (1).
  Then

  $$
  \limsup_{i \to \infty} \frac{\log_2 N_i}{B_i} \le \frac{s^*}{1 + \beta},
  $$

  which is strictly below $1/2$ for every $\beta \in (2 s^* - 1, p_0)$, where
  $2 s^* - 1 \in (0.1537013559, 0.1537013560)$, and reaches $\frac{5}{7} s^*$
  at $\beta = 2/5$.

## What it says

**Eliminates the rigid sawtooth and $89/200$ depth assumptions on
macroscopic-run orbits.**
[[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588]]
obtained the two-half multi-block $L^2$ start count
$8 |\mathcal{F}_B| \sqrt{W_{\max}}$ on prescribed profile families, applied in
clause (b) to regular sawtooth cells. Here, shift-invariance horizon extension
propagates the height hypothesis from $\lfloor 4 B / 3 \rfloor$ to
$L_i = \lfloor 2 B_i / (1 + \beta) \rfloor$ automatically, pinning every
sub-interval's ones count within $O(\varepsilon_h B_i)$ of its length divided
by $\alpha$. Trimming $4 \varepsilon B_i$ from both ends, trimming excess free
positions from the right, and snapping each free interval's left endpoint to
the global $r_i$-grid builds a product profile family $\mathcal{F}_{B_i}$ of
size $2^{(40 \varepsilon + o(1)) B_i}$ meeting `L13588 (a)` hypotheses (1)–(2)
uniformly over all words in every profile.

Combined with
[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]]
and
[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]],
this completes a sharp structural dichotomy on the `H1` residence frontier:
under the height hypothesis, every row sequence with macroscopic runs
($\beta > 0.153701\dots$) or depth density $\ge 109/250$ already beats $1/2$,
isolating the sole remaining obstruction to $R_n(X) = o(X^{1/2})$ to
height-flat purely sublinear-run rows ($\ell = o(B)$, $K \to \infty$) with
depth density in $[2/5, 109/250)$.

## What it does not give

- **Vacuousness under `L13612` height-flatness (scope qualification).**
  The implication stated above holds *vacuously*: no sequence of
  positive-exponent rows $(B_i, N_i)$ can simultaneously satisfy
  [[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]]'s
  uniform height hypothesis ($\forall \varepsilon > 0$,
  $\mathbb{P}_u(\max_{0 \le k \le L_{0,i}} |\log_2 x_{u+k} - \log_2 x_u| > \varepsilon B_i) \to 0$)
  and the fixed-$K$ macroscopic-run hypothesis (a fixed share $c_0 > 0$ of
  starts $u$ containing at most $K$ odd runs of total length
  $\ge \beta L_i$). Indeed, horizon extension propagates height-flatness
  to $[0, L_i]$ with probability $1 - o(1)$, while by pigeonhole any
  macroscopic-run start has a single odd run $[k_0, k_0 + \ell)$ of length
  $\ell \ge \beta L_i / K$; along that run
  $x_{u+k_0+\ell} + 1 = (3/2)^\ell (x_{u+k_0} + 1)$ forces
  $\max_{0 \le k \le L_i} |\log_2 x_{u+k} - \log_2 x_u| \ge \frac{\beta \log_2(3/2)}{K(1+\beta)} B_i - O(1)$,
  contradicting height-flatness at
  $\varepsilon = \frac{\beta \log_2(3/2)}{2 K (1+\beta)} > 0$. The
  underlying profile-level theorem
  [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588]]
  remains non-vacuous, and
  [[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|L13731]]
  ($K(B) \to \infty$, achieving the same exponent
  $\frac{5}{7} s^* = 0.4120361985... < 1/2$) removes the fixed-$K$ height
  obstruction for this structured start count (an orbit-residence
  conclusion requires a separate positive-share hypothesis or theorem).
- **Fixed run count $K$.** Both `L13588 (a)` and this theorem require $K$ to
  stay fixed as $B_i \to \infty$. Purely sublinear runs ($\ell = o(B)$) need
  $K \asymp B / \ell \to \infty$, which outgrows any fixed-dimension Subspace
  Theorem.
- **Requires the height hypothesis.** Neither `H1` nor `L13495` currently
  supplies the height hypothesis on arbitrary divergent orbits.
- **Not effective.** Inherits the ineffective Subspace Theorem threshold from
  `L13588`.

## What was on file and what is new

- **On file:**
  [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588 (tier 0)]]
  established the profile-level bound $8 |\mathcal{F}_B| \sqrt{W_{\max}}$ and
  applied it to rigid sawtooth families; its roadmap left the extension to
  arbitrary height-flat orbit rows open.
- **New here:** full orbit-level theorem covering arbitrary height-flat rows
  with at most $K$ macroscopic runs of ones, via inline horizon extension,
  diagonalized block-scale selection $r_i \to \infty$, grid-aligned profile
  packaging, and strict-decrease $W_{\max}$ entropy bounds for both non-`H1` ($\beta > \beta_0$)
  and `H1` ($\beta > 2 s^* - 1$) regimes.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is filed
in the corpus, and no Lean proof covers this claim. An independent second
reader audited every step (including diagonalization of $r_i$, aligned-block
boundary accounting, and 40-digit interval checks of all constants,
`refutation-failed`).

**Dependency roles.**

- [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588 (tier 0)]]:
  clause (a) at $K' = K + 1$ supplies the start-count bound
  $8 |\mathcal{F}_{B_i}| \sqrt{W_{\max}}$ on the constructed profile family
  (conditional on the published finite-place rational Subspace Theorem in
  dimension at most $K + 2$ at $S = \{\infty, 2, 3\}$).
- [[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495 (tier 0)]]:
  supplies the `H1` depth condition at $2/5$ for the parenthetical
  specialization of clause (b).

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/evidence/main.py

## Roadmap

- [ ] File an independent verification record under `docs/verification.md`.
- [ ] Replace the vacuous fixed-$K$ height-flat hypothesis either by
  pairing the sublinear growing-$K(B) \to \infty$ structured start count of
  [[theory/g2_divergence/L13731_sublinear_sawtooth_fejer_band_residence_and_fixed_pattern_floor/_index|L13731]]
  with an orbit-level positive-share theorem, or by an endpoint /
  sub-interval average-slope condition permitting sawtooth excursions of
  amplitude $\Theta(B_i / K)$.
