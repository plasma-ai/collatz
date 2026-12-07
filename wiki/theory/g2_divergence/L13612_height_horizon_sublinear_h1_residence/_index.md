---
name: theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence
desc: |
  Shift-invariance horizon extension of the height hypothesis and b = 16
  joint-projection residence exponents on arbitrary sublinear-run rows:
  5603/10000 at a = 2/5 (below the four-piece lower limit 0.56913423...),
  4996/10000 < 1/2 at a = 109/250, and 4835/10000 at a = 89/200. Non-effective.
tags: []
sources: []
id: L13612
statement: |
  Use the shortcut map T and row conventions of L13611, with alpha = log2 3,
  p_0 = 1/alpha, and s* = (3/5) H2((p_0 - 2/5)/(3/5)). For a row (B, N)
  with L_0 = B + floor(B/3), the height hypothesis states that for every
  fixed eps > 0, choosing u uniformly in [b, b + N - L_0),
  P_u(max_(0 <= k <= L_0) |log2 x_(u+k) - log2 x_u| > eps B) -> 0 as
  i -> infinity.
  (a) Horizon extension by shift invariance: if a sequence of rows (B_i, N_i)
  with liminf_(i -> infinity) (log2 N_i)/B_i > 0 satisfies the height
  hypothesis at horizon L_(0,i) = B_i + floor(B_i/3), then for every fixed
  real L > 0 and every fixed eps > 0, putting q_i = floor(L B_i) and choosing
  u uniformly in [b_i, b_i + N_i - q_i),
  P_u(max_(0 <= k <= q_i) |log2 x_(u+k) - log2 x_u| > eps B_i) -> 0 as
  i -> infinity.
  (b) Height-hypothesis arbitrary-sublinear-run residence exponents: let
  (B_i, N_i) be any sequence of rows satisfying the height hypothesis and the
  depth condition at a_0 in (0, p_0) with liminf_(i -> infinity) (log2 N_i)/B_i
  > 0 (no macroscopic-run hypothesis assumed). Then via the b = 16
  joint-projection engine of L13611:
  (1) at a_0 = 2/5 (horizon L = 46/25),
      limsup_(i -> infinity) (log2 N_i)/B_i <= 5603/10000 < (4 s* - 3/5)/3,
      where (4 s* - 3/5)/3 lies in (0.56913423, 0.56913424);
  (2) at a_0 = 109/250 (horizon L = 7/4),
      limsup_(i -> infinity) (log2 N_i)/B_i <= 4996/10000 < 1/2;
  (3) at a_0 = 89/200 (horizon L = 7/4),
      limsup_(i -> infinity) (log2 N_i)/B_i <= 4835/10000.
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13533
  - L13495
  - L13611
created: 2026-12-07T10:15:00Z
updated: 2026-12-07T10:15:00Z
---

# theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_proof|_proof]]: Complete proof of L13612: overlapping-segment shift-invariance horizon
extension of the height hypothesis, block-density flatness, and the
b = 16 dual reduction for a_0 in {2/5, 109/250, 89/200}.

[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/evidence/_index|evidence/]]: Exact Python and 133-bit flint.arb certification for L13612: overlap
interval checks for clause (a), exact b = 16 nmod_poly moment table
cross-checked against L13537, and continuous 1D arb certificates for
5603/10000, 4996/10000, and 4835/10000.

***

**Under the height hypothesis alone — with arbitrary sublinear `1^r` runs —
the `L13611` joint-projection engine pushes `H1` residence at $a_0 = 2/5$
down to `5603/10000` (breaking the four-piece lower limit `0.56913423...`)
and cuts the sub-$1/2$ depth threshold from `89/200 = 0.445` to
`109/250 = 0.436` (`4996/10000 < 1/2`).**

## Statement

Keep the shortcut map $T$, row conventions, and depth condition of
[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]],
with $\alpha = \log_2 3$, $p_0 = 1/\alpha$, and
$s^* = \frac{3}{5} H_2\bigl((p_0 - 2/5)/(3/5)\bigr)$. For a row $(B, N)$
with $L_0 = B + \lfloor B/3 \rfloor$, the **height hypothesis** states that
for every fixed $\varepsilon > 0$, choosing $u$ uniformly in
$[b, b + N - L_0)$,

$$
\mathbb{P}_u\!\left(\max_{0 \le k \le L_0}
|\log_2 x_{u+k} - \log_2 x_u| > \varepsilon B\right) \to 0
\qquad (i \to \infty).
$$

**Claim.**

- **(a) Horizon extension by shift invariance.** Let $(B_i, N_i)$ be a
  sequence of rows with $\liminf_{i \to \infty} (\log_2 N_i)/B_i > 0$ (so
  $B_i = o(N_i)$) satisfying the height hypothesis at horizon
  $L_{0,i} = B_i + \lfloor B_i/3 \rfloor$. Then for every fixed real $L > 0$
  and every fixed $\varepsilon > 0$, putting $q_i = \lfloor L B_i \rfloor$
  and choosing $u$ uniformly in $[b_i, b_i + N_i - q_i)$,

  $$
  \mathbb{P}_u\!\left(\max_{0 \le k \le q_i}
  |\log_2 x_{u+k} - \log_2 x_u| > \varepsilon B_i\right) \to 0
  \qquad (i \to \infty).
  $$

- **(b) Height-hypothesis arbitrary-sublinear-run residence exponents.** Let
  $(B_i, N_i)$ be any sequence of rows satisfying the height hypothesis and
  the depth condition at $a_0 \in (0, p_0)$ with
  $\liminf_{i \to \infty} (\log_2 N_i)/B_i > 0$ (no macroscopic-run
  hypothesis is assumed; runs of ones may have arbitrary sublinear length
  $o(B)$). Using the $b = 16$ joint-projection engine of `L13611`:
  1. At $a_0 = 2/5$ (horizon $L = 46/25$),
     $\limsup_{i \to \infty} (\log_2 N_i)/B_i \le 5603/10000 < (4 s^* - 3/5)/3$,
     where $(4 s^* - 3/5)/3 \in (0.56913423, 0.56913424)$.
  2. At $a_0 = 109/250$ (horizon $L = 7/4$),
     $\limsup_{i \to \infty} (\log_2 N_i)/B_i \le 4996/10000 < 1/2$.
  3. At $a_0 = 89/200$ (horizon $L = 7/4$),
     $\limsup_{i \to \infty} (\log_2 N_i)/B_i \le 4835/10000$.

## What it says

**Breaking the four-piece limit on sublinear runs.**
[[research/g2_divergence/band_residence/strict_saving_under_h1|The strict-saving report]]
showed in clause (d) that the four-piece separate-moment count at horizon
$\lfloor 4 B / 3 \rfloor$ cannot pass below
$(4 s^* - 3/5)/3 \in (0.56913423, 0.56913424)$ at `H1`'s depth fraction
$a_0 = 2/5$, and reached below $1/2$ in clause (c) only at $a_0 = 89/200$.
Clause (a) observes that the height hypothesis at $\lfloor 4 B / 3 \rfloor$
automatically propagates to every fixed linear horizon $q_i = \lfloor L B_i \rfloor$
via overlapping translated segments, pinning every level-$l$ block's ones
density $p_B$ within $\tau_0$ of $p_0$ in `L13611` clause (b). This reduces
the 2D dual certificate to a 1D slice $a \in [0, p_0]$ at $p = p_0$,
pushing $a_0 = 2/5$ to `5603/10000` (more than $0.0088$ below the four-piece
lower limit) and lowering the sub-$1/2$ depth threshold from $89/200 = 0.445$
to $109/250 = 0.436$ (eliminating 20% of the gap to $2/5 = 0.400$).

## What it does not give

- **Still conditional on the height hypothesis.** Neither `H1` nor `L13495`
  currently supplies the height hypothesis for arbitrary divergent orbits.
- **Does not reach $1/2$ at $a_0 = 2/5$ on purely sublinear runs.** The
  remaining depth interval where sublinear-run height-flat rows are not yet
  pushed below $1/2$ is $[2/5, 109/250) = [0.400, 0.436)$.
- **Not effective.** Inherits the ineffective Subspace Theorem threshold
  from `L13533` via `L13611`.

## What was on file and what is new

- **On file:** `strict_saving_under_h1` clause (c) gave `0.56994384...` at
  $a_0 = 2/5$ and `0.49891778... < 1/2` at $a_0 = 89/200$; clause (d) gave
  the four-piece lower limit `0.56913423...`;
  [[theory/g2_divergence/L13588_multiblock_l2_h1_start_count/_index|L13588 (tier 0)]]
  broke $1/2$ on fixed-$K$ macroscopic-run profile families.
- **New here:** elementary horizon extension (clause (a)) and $b = 16$
  joint-projection bounds breaking `0.56913423...` down to `5603/10000` on
  arbitrary sublinear runs, slashing the sub-$1/2$ depth threshold to
  `109/250` (`4996/10000 < 1/2`), and tightening `89/200` to `4835/10000`.

## Standing

**Proved, tier 0 (author-recorded).** No tier-granting review record is filed
in the corpus, and no Lean proof covers this claim. An independent second
reader audited every step and re-certified all three 1D continuous bounds in
40-digit interval arithmetic (`refutation-failed`).

**Dependency roles.**
[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611 (tier 0)]]
supplies the two-parameter local estimate, profile duality, and row-average
bounds (consuming
[[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533 (tier 0)]]
and
[[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495 (tier 0)]]).
Clause (a) is self-contained.

## How to verify

Read [_proof.md](_proof.md), then run the evidence from the repository root:

    uv run --no-sync python \
        wiki/theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/evidence/main.py

## Roadmap

- [ ] File an independent verification record under `docs/verification.md`.
- [ ] Investigate whether height-flat rows at $a_0 \in [2/5, 109/250)$ admit
  tighter joint projections or higher-order moment bounds below $1/2$.
