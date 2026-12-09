---
name: theory/g2_divergence/L13633_spectral_h1_band_residence
desc: |
  Spectral H1 band-residence bounds via L13630 Base-2 transfer operators
  in L13611/L13612 (420 pairs, d in {7, 8, 9, 10}): unconditional H1
  residence <= 5711/10000 (raising window-maximum growth above 7/4);
  under the height hypothesis on arbitrary sublinear runs, 557/1000 at
  a_0 = 2/5, 4999/10000 < 1/2 at a_0 = 541/1250 = 0.4328 (1249/2500 at
  433/1000), and 4773/10000 at 89/200. Non-effective.
tags: []
sources: []
id: L13633
statement: |
  Use the shortcut map T, row conventions, depth condition at a_0, and
  height hypothesis of L13611 and L13612, with alpha = log_2 3,
  p_0 = 1/alpha, and s* = (3/5) H_2((p_0 - 2/5)/(3/5)).
  (a) SPECTRAL H1 FINITE-BLOCK PLUG-IN: let K_fin subset Z_(>=2) and
  Z subset Q_(>0) be finite menus, and for each (k, z) in K_fin x Z let
  L13630 clause (c) at coarse level d(k, z) >= 2 certify an upper bound
  F_bar_k(z) >= (1/2) log_2(p_R/(v^2 q_R)) + eps (eps > 0). Then there
  exists a single finite block length b_* >= max({1} union {d(k, z) : (k, z) in K_fin x Z})
  such that F_(k,b)(z) < F_bar_k(z) simultaneously for all (k, z) in K_fin x Z and
  all finite b >= b_*; hence replacing F_(k,b)(z) by F_bar_k(z) preserves
  L13611 clauses (a)-(b) and L13612 clause (b) verbatim.
  (b) UNCONDITIONAL SPECTRAL H1 RESIDENCE AND WINDOW MAXIMA: via the
  420-pair Base-2 spectral menu (15 finite orders in [2, 48] x 28 rational
  tilts in [1/5, 3/2], d in {7, 8, 9, 10}, eps = 10^(-8)), every sequence
  of rows (B_i, N_i) satisfying the depth condition at a_0 = 2/5 (with no
  height or macroscopic-run hypothesis) satisfies
  limsup_(i -> infinity) (log_2 N_i)/B_i <= 5711/10000. Consequently,
  every divergent T-orbit x_t = T^t(n) satisfying H1 obeys
  limsup_(X -> infinity) (log_2 R_n(X))/log_2 X <= 5711/10000, and for
  every eps > 0 there is an ineffective M_0 (depending on the orbit) such
  that max_(s <= t <= s + M) x_t >= (M + 1)^(1/(5711/10000 + eps)) for
  all M >= M_0 and s >= 0, with exponent
  10000/5711 = 1.7510068289... > 7/4 = 1.75.
  (c) HEIGHT-CONDITIONED ARBITRARY-SUBLINEAR-RUN SPECTRAL H1 BOUNDS: let
  (B_i, N_i) be any sequence of rows satisfying L13612's height hypothesis
  and depth condition at a_0 with liminf_(i -> infinity) (log_2 N_i)/B_i > 0
  (no macroscopic-run hypothesis). Then via the same 420-pair menu:
  (1) at a_0 = 2/5 (L = 187/100):
      limsup_(i -> infinity) (log_2 N_i)/B_i <= 557/1000 = 0.557;
  (2) at a_0 = 541/1250 = 0.4328 (L = 363/200):
      limsup_(i -> infinity) (log_2 N_i)/B_i <= 4999/10000 < 1/2;
      and at a_0 = 433/1000 = 0.433 (L = 363/200):
      limsup_(i -> infinity) (log_2 N_i)/B_i <= 1249/2500 = 0.4996 < 1/2;
  (3) at a_0 = 89/200 = 0.445 (L = 89/50):
      limsup_(i -> infinity) (log_2 N_i)/B_i <= 4773/10000 = 0.4773.
  All thresholds in (b)-(c) are non-effective (inheriting L13533's
  finite-place rational Subspace theorem via L13611 and L13612).
  [map: shortcut T]
status: proved
tier: 0
depends_on:
  - L13533
  - L13495
  - L13611
  - L13612
  - L13630
created: 2026-12-07T12:19:40Z
updated: 2026-12-08T22:53:40Z
---

# theory/g2_divergence/L13633_spectral_h1_band_residence

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L13633_spectral_h1_band_residence/_proof|_proof]]: Proof of L13633: finite-block plug-in lemma from L13630 into L13611/L13612
for all finite b >= b_*, zero-float 420-pair Base-2 spectral
menu (d in {7, 8, 9, 10}), continuous 256-bit flint.arb 2D certification of
5711/10000 (window max > 7/4), and continuous 1D certifications of 557/1000,
4999/10000 at 541/1250, 1249/2500 at 433/1000, and 4773/10000 at 89/200.

[[theory/g2_divergence/L13633_spectral_h1_band_residence/evidence/_index|evidence/]]: Zero-float exact integer and continuous 256-bit flint.arb certification
for L13633: 420 Base-2 spectral pairs (d in {7, 8, 9, 10}), retained summary
asset audit, live 1D continuous arb proof in --quick mode, and full 2D + 1D
continuous arb proofs in default mode.

***

**Feeding `L13630`'s Base-2 spectral transfer operator into the
`L13611`/`L13612` joint-projection engine lowers unconditional `H1`
residence to `5711/10000` (raising window-maximum growth above `7/4`),
pushes height-conditioned `a_0 = 2/5` residence on arbitrary sublinear
runs down to `557/1000` (within `0.00027` of `L13634`'s uniform Base-2
tilted lower bound), and slashes the sub-`1/2` depth threshold to
`541/1250 = 0.4328` (`4999/10000 < 1/2`), within `0.0003` of
`L13634`'s root `0.43250004...`.**

## Statement

Keep the shortcut map $T$, row conventions, depth condition at $a_0$, and
height hypothesis of
[[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611]]
and
[[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612]],
with $\alpha = \log_2 3$, $p_0 = 1/\alpha$, and
$s^* = \frac{3}{5} H_2\bigl((p_0 - 2/5)/(3/5)\bigr)$.

- **(a) Spectral `H1` finite-block plug-in.** Let
  $\mathcal{K}_{\mathrm{fin}} \subset \mathbb{Z}_{\ge 2}$ and
  $\mathcal{Z} \subset \mathbb{Q}_{>0}$ be finite menus, and for each
  $(k, z) \in \mathcal{K}_{\mathrm{fin}} \times \mathcal{Z}$ let
  [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630]]
  clause (c) at coarse level $d(k, z) \ge 2$ certify an upper bound
  $\overline{F}_k(z) \ge \frac{1}{2}\log_2\bigl(p_R/(v^2 q_R)\bigr) + \varepsilon$
  ($\varepsilon > 0$). Then there exists a single finite block length
  $b_* \ge \max\bigl(\{1\} \cup \{d(k, z) : (k, z) \in \mathcal{K}_{\mathrm{fin}} \times \mathcal{Z}\}\bigr)$
  such that $F_{k,b}(z) < \overline{F}_k(z)$
  holds simultaneously for all $(k, z) \in \mathcal{K}_{\mathrm{fin}} \times \mathcal{Z}$
  and every finite block length $b \ge b_*$ (in particular $b \ge d(k, z)$).
  Replacing $F_{k,b}(z)$ by $\overline{F}_k(z)$ in `L13611` clauses (a)–(b)
  and `L13612` clause (b) preserves every conclusion verbatim.

- **(b) Unconditional spectral `H1` residence and window maxima.** Via the
  $420$-pair Base-2 spectral menu ($\mathcal{K}_{\mathrm{fin}}$ of $15$
  orders in $[2, 48]$, $28$ rational tilts in $[1/5, 3/2]$,
  $d \in \{7, 8, 9, 10\}$, $\varepsilon = 10^{-8}$), every sequence of
  rows $(B_i, N_i)$ satisfying the depth condition at $a_0 = 2/5$ (with no
  height or macroscopic-run hypothesis) obeys

  $$
  \limsup_{i \to \infty} \frac{\log_2 N_i}{B_i} \le \frac{5711}{10000}.
  $$

  Consequently, every divergent $T$-orbit $x_t = T^t(n)$ satisfying `H1`
  obeys $\limsup_{X \to \infty} (\log_2 R_n(X))/\log_2 X \le 5711/10000$,
  and for every $\varepsilon > 0$ there is an ineffective $M_0$ (depending
  on the orbit) such that for all $M \ge M_0$ and $s \ge 0$,

  $$
  \max_{s \le t \le s + M} x_t \ge (M + 1)^{1/(5711/10000 + \varepsilon)},
  $$

  where the growth exponent satisfies
  `10000/5711 = 1.7510068289... > 7/4 = 1.75`.

- **(c) Height-conditioned arbitrary-sublinear-run spectral `H1` bounds.**
  Let $(B_i, N_i)$ be any sequence of rows satisfying `L13612`'s height
  hypothesis and the depth condition at $a_0$ with
  $\liminf_{i \to \infty} (\log_2 N_i)/B_i > 0$ (no macroscopic-run
  hypothesis). Using the same $420$-pair menu:
  1. *(Clause (c.1), `a_0 = 2/5`, `L = 187/100`):*
     $\limsup_{i \to \infty} (\log_2 N_i)/B_i \le 557/1000 = 0.557$.
  2. *(Clause (c.2), sub-`1/2` thresholds, `L = 363/200`):*
     at $a_0 = 541/1250 = 0.4328$,
     $\limsup_{i \to \infty} (\log_2 N_i)/B_i \le 4999/10000 < 1/2$;
     and at $a_0 = 433/1000 = 0.433$,
     $\limsup_{i \to \infty} (\log_2 N_i)/B_i \le 1249/2500 = 0.4996 < 1/2$.
  3. *(Clause (c.3), benchmark `a_0 = 89/200`, `L = 89/50`):*
     $\limsup_{i \to \infty} (\log_2 N_i)/B_i \le 4773/10000 = 0.4773$.

The complete proof is on [the proof page](_proof.md).

## What it says

| Regime | `L13611` / `L13612` ($b = 16$) | This claim (spectral `L13630`) | `L13634` uniform lower bound |
| --- | --- | --- | --- |
| Unconditional `H1` (clause (b)) | `5719/10000` (max `1.748557...`) | `5711/10000` (max `> 7/4`) | — |
| Height hyp., `a_0 = 2/5` (clause (c.1)) | `5603/10000` | `557/1000` | `0.55673219...` |
| Height hyp., sub-`1/2` threshold (clause (c.2)) | `109/250 = 0.436` (`4996/10000`) | `541/1250 = 0.4328` (`4999/10000`) | `0.43250004...` |
| Height hyp., `a_0 = 89/200` (clause (c.3)) | `4835/10000` | `4773/10000` | `0.47666934...` |

Substituting `L13630`'s finite-rank spectral operator for direct $b = 16$
moment tables covers $98.67\%$ of the gap from $s^*$ to `L13634`'s
continuous Base-2 tilted lower bound at $a_0 = 2/5$ (and hence at least
$98.66\%$ of the achievable Base-2 saving, closing the gap to `L13634`'s
uniform Base-2 tilted lower bound to `0.000268`) and pushes the sub-`1/2` depth threshold to
`0.4328`, within `0.0003` of `L13634`'s uniform Base-2 root
$a_{\mathrm{tilt}}^* \in (0.43250004, 0.43250005)$. Combined with
[[theory/g2_divergence/L13613_orbit_macroscopic_run_subhalf_residence/_index|L13613]],
the sole remaining height-flat obstruction to $R_n(X) = o(X^{1/2})$ under
`H1` shrinks to purely sublinear-run rows with depth fraction in
$[2/5, 541/1250) = [0.4000, 0.4328)$.

## What it does not give

- **Not effective.** Inherits `L13533`'s ineffective Subspace-theorem
  threshold through `L13611` and `L13612`.
- **Does not reach $1/2$ at $a_0 = 2/5$ on purely sublinear runs.** As
  [[theory/spine_potential/L13634_base2_tilted_h1_floor/_index|L13634]]
  proves, no Base-2 `L13533`-`H1` instantiation at any finite $b \ge 1$
  and any $L > 1$ can pass below `0.55673219` at $a_0 = 2/5$ or reach
  $1/2$ at any $a_0 \le 43250004/10^8$; reaching $1/2$ on purely
  sublinear runs requires a new input beyond Base-2 moments.
- **Clause (c) still requires the height hypothesis.** Neither `H1` nor
  `L13495` supplies the height hypothesis unconditionally.

## Standing

Proved, tier 0: author-recorded by Plasma AI. No tier-granting review
record is filed under the verification contract, and no Lean declaration
covers this claim.

**Dependency roles.**

- [[theory/spine_potential/L13630_base2_spectral_transfer_operator/_index|L13630 (tier 0)]]
  supplies clause (c)'s zero-float Base-2 spectral rate bounds and
  finite-block existence with strict slack.
- [[theory/g2_divergence/L13611_explicit_h1_joint_projection_exponent/_index|L13611 (tier 0)]]
  and
  [[theory/g2_divergence/L13612_height_horizon_sublinear_h1_residence/_index|L13612 (tier 0)]]
  supply the generalized fixed-`1` moment lifting, 2D local estimate,
  height-hypothesis horizon extension, and 2D/1D dual reductions
  (consuming
  [[theory/spine_potential/L13533_joint_projection_half_floor/_index|L13533]]
  and
  [[theory/g1_tower/L13495_h1_residence_exponent/_index|L13495]]).

## How to verify

Read [the proof page](_proof.md), then run the verification driver from
the repository root:

```sh
uv run --no-sync python \
    wiki/theory/g2_divergence/L13633_spectral_h1_band_residence/evidence/main.py --quick
```

Pass `--quick` (~9 seconds) to audit all `420` stored spectral records in
256-bit `flint.arb`, run live zero-float `d = 7` integer checks, and run a
live continuous 256-bit `flint.arb` 1D proof of clause (c.3) (`a_0 = 89/200`).
Omit `--quick` (~3 minutes) to recompute all `420` spectral pairs
(`d = 7..10`) and all five continuous 256-bit `flint.arb` 2D/1D proofs
from scratch.

## Roadmap

- [ ] Independent fresh-context verification record (tier 1)
- [ ] Break `L13634`'s Base-2 tilted floor on purely sublinear runs in
  $[2/5, 541/1250)$ using Base-3 or non-separated joint bounds
