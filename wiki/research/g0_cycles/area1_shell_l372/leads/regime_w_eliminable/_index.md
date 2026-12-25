---
name: research/g0_cycles/area1_shell_l372/leads/regime_w_eliminable
desc: |
  L372's Regime W -- the quotient / mod-3^b argument that covers the window
  between Regime H and Regime T -- is eliminable. Replacing it with the
  H-shift in which the coordinatewise 2-minimum is attained by the Wronskian
  monomial rather than the defect closes every window position by a size bound
  plus a mod-3 witness, under L372's own Cond+(j). Verified exhaustively at
  every configuration of levels j = 5, 7, 8 for the area-1 family itself.
tags: []
sources: []
research_state: ready
review_status: unreviewed
created: 2026-07-29T19:48:53Z
updated: 2026-12-24T11:57:56Z
---

# research/g0_cycles/area1_shell_l372/leads/regime_w_eliminable

[[research/g0_cycles/area1_shell_l372/leads/_index|..]]

***

**Standing: computational evidence plus a walked argument; author-recorded, no
tier.**

## The observation

`L372/_proof.md` §3 covers the area-1 stratum in three regimes. Regime H
(`v_m <= p_{j-1} - 2`) and Regime T (`m >= q_{j-1} + log_3 q_{j+1} + 1.46`) are
each closed by a size bound plus a cheap nonvanishing witness. The window
between them — Regime W (`v_m >= p_{j-1} - 1` and `m < M_T`) — is closed by a
different and heavier device: assume `G = t D_j`, bound `|t| <= 2.46 q_{j+1}`,
then reduce mod `3^b` and derive `t 2^{p_j - a} + sigma = 0`, impossible by
parity.

Regime H's move is: multiply the defect monomial by `2^{p_j}3^{-q_j} == 1
(mod D_j)`, clear the 3-denominator, then divide out `2^{v_m + p_j}`, which
leaves `2^{a'}` on the other monomial, `a' = p_{j-1} - 2 - v_m`. It **requires
`a' >= 0`**, which is exactly the head condition `v_m <= p_{j-1} - 2`. When `a' < 0` L372 abandons
the shift and goes to the quotient argument.

But `a' < 0` does not obstruct the shift; it only says the *other* monomial
carries the smaller power of 2. Dividing out `2^{p_j + p_{j-1} - 2}` instead of
`2^{v_m + p_j}` leaves

```
X_0 = 3^{m+1},        X_1 = |D_{j-1}| 2^{v_m - p_{j-1} + 2},
```

with the defect the unique 3-minimal term (its raw 3-exponent is `-(m+1) < 0`),
so a mod-3 witness gives nonvanishing, and by (S)+(V) both terms are below
`|D_j|/2` whenever `m <= q_j - log_3 q_{j+1} - 5` — which covers the whole window,
since the window has `m < M_T ~ q_{j-1} + log_3 q_{j+1} + 1.46` and
`Cond+(j)` gives `q_j - q_{j-1} >= 3.2 log_3 q_{j+1} + 12`.

So the three regimes collapse to two shifts `t in {0,1}` and no quotient bound,
no `|t|` estimate, and no mod-`3^b` reduction anywhere in section 3.

## Why it is worth filing

- It shortens a tier-0 proof and removes section 3's one quotient argument
  (the wrap closure's Regime W' keeps its own 2-adic one). L372's
  Regime W is where the recorded constant audit is delicate
  (`2.46 q_{j+1}`, `49.2 q_{j+1}`, `122 q_{j+1}^2 < 3^b`); the replacement needs
  only (S), (V) and `alpha > 3/2`.
- The two-shift argument for [[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]] treats single changes
  up to the stated bound on $\mu$. The multiplier of $D_{j-1}$
  becomes $2^\mu-1$. A lowering uses $E_s-\mu$ in place of
  $E_s-1$. The test modulo three must take account of the power
  of three dividing the multiplier. The tier 0 proof via
  [[theory/g0_cycles/L15014_two_units_of_displacement/_index|L15014]] is separate. The quotient estimate in Regime W need not extend to
  larger magnitudes. For example, at $j=5$, raising $E_{11}=18$
  by seven gives
  \[
    127\cdot7153\cdot3^{29}+2^{64}
      >2.46\cdot53\,|D_5|.
  \]
  This violates the estimate. It gives no divisibility hit.

## Evidence

[[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]]'s
`evidence/main.py` runs the two-shift cover at `mu = 1` — i.e. **L372's own
area-1 family** — and reports every configuration closed at `j = 5` (82/82),
`j = 7` (612/612) and `j = 8` (1330/1330), with every fired certificate
asserted sound (`0 < |C_t| < |D_j|` and `C_t mod D_j != 0`) and cross-checked
against direct divisibility of the rebuilt word; its Lemma 5 proof text is the
walked argument, containing no Regime W at any magnitude, `mu = 1` included.
The observation's own content beyond that run is the window-coverage
arithmetic above (H-shift with the 2-minimum on the Wronskian monomial covers
L372's Regime-W window under `Cond+(j)`), walked in place here.

## What is NOT claimed

Nothing about L372's clause (i) statement changes — it stays at tier 0. This is
a proof simplification, not a new theorem, and it is not audited. The rotation
and wrap closure (L372 §4), Theorem U/K/S/CG/M, and the `j in {3,4,6}` finite
scans are untouched.

## Next step

Rewrite L372 §3 with the two-shift cover as a proposed proof replacement, price
the re-audit (the statement does not move, so the tier does not move; a
non-author read of the new §3 is the whole cost).
