---
name: research/g2_divergence/div/anchor_coordinate_boundedness_equivalence_l647/leads/bridge_nu_integrality/evidence/rung_shadow_PROOF_AUDIT
title: "LEMMA RS audit: literal deadline false, strict stratum lemma repairable"
desc: |
  Tier-0 lead record distinguishing the rung-shadow probe's falsified
  literal ceiling deadline from the repairable strict stratum lemma, with
  the exact falsifier of the formulation actually probed.
tags: []
sources: []
created: 2026-08-01T05:46:47Z
updated: 2026-09-17T15:18:18Z
---

# LEMMA RS audit: literal deadline false, strict stratum lemma repairable

***

Tier-0 lead record.  This note distinguishes the probe's falsified deadline
from the underlying rung-shadow idea.

## Exact falsifier of the formulation actually probed

Survey 06 P1 predicted a jump by

    ceil(log2(D_0 x + c_0)/p_0).

For `w_0=110`, `(p_0,D_0,c_0)=(3,1,5)`.  The bounded exhaustive search in
`deadline_edge.py` found 376 actual least-prefix anchors with
`x+5=2^{3r}`.  The first printed witness is the prefix

    (1,1),(1,1),(1,1),(1,2),(1,1),(1,1),(1,2),(2,4),

with `(D,N)=(9,22)`, `n_min=12545`, and anchor `x=59`.  Thus `x+5=64`,
so the literal deadline is `ceil(log2(64)/3)=2`.  But `59` realizes
`(110)^2` exactly, and appending two `(2,1)` blocks leaves the cylinder
minimum equal to `12545` after each block.  There is no jump by the claimed
deadline.  This is not an arbitrary-orbit mutation: it is an actual L647
least-prefix anchor.  The search is exhaustive over `1<=d,g<=4`, total prefix
clock `N<=24` (4,073,007 prefixes), and the driver independently recomputes
the appended ladder.

The error is strictness.  L261 Theorem B gives

    D_0 x + c_0 >= 2^{p_0 R}

under no jump.  It forces a jump only when `2^{p_0 R} > D_0 x+c_0`, not at
equality.  The correct first forced period is

    floor(log_{2^{p_0}}(D_0 x+c_0)) + 1,

or equivalently the least `R` satisfying the strict inequality.  At a
non-power this equals the report's ceil; at exact powers it is one larger.

## Second defect and correction

The report justified nonvacuity at `R>=2` by `c_{w_0}<3^{k_0}`.  This
inequality is false: for its rotated `(19,12)` profile the breadth driver gives
`c_{w_0}=2,218,391 > 3^12=531,441`.

The needed conclusion nevertheless has a uniform elementary repair.  For any
binary word of length `p`,

    c_w = sum_{i:w_i=1} 3^{#ones after i} 2^i
        <= sum_{i=0}^{p-1} 3^{p-1-i}2^i
         = 3^p-2^p < 3^p.

Hence for `R>=2`,

    1-c_w/2^{pR} >= 1-(3/4)^p >= 1/4.

(The displayed `1/4` is a coarse uniform constant; no sharpness is claimed.)
Thus the nonvacuity conclusion survives, but for a different reason.

## Corrected rung-shadow lemma

Let `w` be a corner word, and suppose it has aligned windows beginning at
block indices `j_l`, each equal to `u_l^{R_l}`, where `u_l` has length `p_l`,
`k_l` ones, `D_l=3^{k_l}-2^{p_l}>0`, and `R_l>=2`.  Put

    sigma_l = p_l R_l - log2(D_l) - rho_{j_l}.

If `limsup sigma_l=+infinity`, then `n_min(j)->infinity` and, under the
plus-lane storage identity, `Phi_j->infinity`.

**Candidate proof.**  If the nondecreasing integer ladder `n_min` were
bounded, it would eventually be a constant `n`.  On every sufficiently late
window, `n` realizes the whole window from the positive anchor

    x_j = 2^{rho_j}(n+Gamma_j).

L261 Theorem B then yields

    n+Gamma_j
      >= (2^{pR}-c_u)/(D 2^{rho_j})
       = 2^{sigma}(1-c_u/2^{pR})
      >= 2^{sigma-2}.

The corner ledger bounds `Gamma_j`, whereas the right side is unbounded, a
contradiction.  The n_min conclusion follows.  The storage identity then gives
`Phi=n_min+Gamma>=n_min` on the plus lane.

This corrected qualitative stratum lemma does not need the false literal
ceil deadline.  It also does not show that every corner word has such windows;
the orbit-global shadow-visit obligation remains exactly open.

## Verdict

- `lemma_rs_rung_shadow` **as probed** (literal deadline): falsified.
- Corrected strict deadline: survives the exhaustive battery and is dictated by
  L261's exact inequality.
- Qualitative unbounded-score stratum lemma: candidate proof above survives
  this audit after replacing the false carry bound.
- Global use: still missing a theorem forcing shadow visits.
