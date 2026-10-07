---
name: research/g1_tower/u2_collar_l381/leads/witness_stream_eventually_on_fiber
desc: |
  Open lead (candidate proof): on a divergent orbit, every
  positive-clearance consecutive-pd witness pair with
  log2 x_e >= 99 satisfies X > 41.2·ℓ², so it is ON its ratio's
  exceptional fiber and L381's COROLLARY K5 cannot apply; under H1,
  eventually always along the witness stream. Completes the
  fiber-condition lead: the off-fiber/K5 route is dead on the ENTIRE
  late H1 witness stream, not just outside a band.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T17:52:00Z
updated: 2026-10-07T20:50:55Z
---

# research/g1_tower/u2_collar_l381/leads/witness_stream_eventually_on_fiber

[[research/g1_tower/u2_collar_l381/leads/_index|..]]

***

**Status: open — a lead (a composition of L578's recorded budget
inequalities), candidate proof awaiting adversarial audit; tier 0,
author-recorded.** It closes the open sub-item of
[[research/g1_tower/u2_collar_l381/leads/fiber_condition_is_the_telescope_error/_index|the
fiber-condition lead]] (window length against the window's own least
anchor value).

## Statement (pairwise; divergence only)

On a divergent positive T-orbit, at every positive-clearance pd anchor
`p_n` past L578(c)/(d)'s value-floor index whose exit satisfies
`log2 x_{e_n} ≥ 99`:

```
X_n > 41.2·ℓ_n²,
```

with `ℓ_n = δ_n + τ_n` the pair-window length and `X_n` the least anchor
value in `(p_n, p_{n+1}]`. Hence (the fiber-condition lead, (iv) → (iii)):
the pair `(p_n, p_{n+1})` is ON its ratio's exceptional fiber and
**COROLLARY K5 does not apply to it**, whatever the ratio, whatever the
height.

**H1 form (TENDING consumed).** Under H1, `Q_n → ∞` along pd anchors
(L577(E)) makes every late pd anchor positive-clearance, and values → ∞
(L29(i)) discharges the floor and size conditions: EVENTUALLY ALWAYS,
every consecutive-pd witness pair of the H1 stream is on-fiber and
K5-immune. The fiber-condition lead's wall is thereby total on the late
witness stream: its surviving corner (2) (windows with `X ≤ 41.2·ℓ²`) is
eventually EMPTY along the witness stream; only the `u = 1` diagonal
([[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]'s, fenced) and the
below-threshold initial segment remain anywhere.

## Derivation (every step's carrying row named)

1. Every anchor in `(p_n, p_{n+1}]` lies in the tail `[e_n + 1, p_{n+1}]`,
   and every tail value is `≥ x_{e_n}·2^{−E_n}` (T halves at even steps,
   increases at odd steps; at most `E_n` halvings in the window —
   definitions only). Hence `X_n ≥ x_{e_n}·2^{−E_n}`.
2. `E_n < (3/5)·t_n`, `t_n := log2 x_{e_n} + 1` —
   [[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](c) (divergent
   orbit, past the value-floor index; the priced window IS the
   consecutive-pd window by the per-anchor witness identity on L578's
   card).
3. From 1 and 2: `X_n > x_{e_n}·2^{−(3/5)t_n} = 2^{0.4·t_n − 1}`.
4. `δ_n ≤ t_n` (LOCK `2^δ | x+1`; `x_{p_n} ≤ x_{e_n}`).
5. `τ_n < 90·t_n + 80` — L578(d) (divergent orbit; window = the pair).
6. From 4 and 5: `ℓ_n = δ_n + τ_n < 91·t_n + 80`.
7. Numeric closure: for `t_n ≥ 100`,
   `2^{0.4·t_n − 1} > 41.2·(91·t_n + 80)²`. At `t_n = 100`:
   `2^39 = 549,755,813,888 > 41.2·9180² = 3,472,022,880` (ratio ≈ 158);
   for `t ≥ 100` the left side grows by `2^{0.4} > 1.31` per unit `t`
   while the right grows by `< (9271/9180)² < 1.02`. So `t_n ≥ 100`
   (i.e. `log2 x_{e_n} ≥ 99`) suffices. ∎

## What this settles for fiber-face programs

Any fiber-face program aimed at the H1 witness stream: the horn "a
bounded mantissa ratio/class recurs along a subsequence large enough for
an off-fiber (K5) kill" is walled not just outside the fiber-condition
lead's band but on the ENTIRE late H1 witness stream — no subsequence of
late witness pairs is ever K5-killable, at any height, any ratio, any
density. The only fiber-side instruments that survive on the late stream
are (a) the `u = 1` diagonal (L376, fence `q_217`), and (b) ARITHMETIC
lower bounds on `‖O·L3 − β_u‖` — which is exactly what the
[[research/g1_tower/shared_break_ledger_l428/routes/pd_pair_three_log_exclusion/_index|pd_pair_three_log_exclusion
route]] consumes. H2-overlap of the pairwise form: survives deleting H1
(it is a wall, not a kill — nothing to overlap).

## Runnable check

The criterion is checked exactly (as `5X > 206·ℓ²` and
`100X > 16447·O^w·H` in integers) on all 29,662 windows with
`log2 x_e ≥ 100` of a 2,104-case battery including the saturation
skeletons to N = 200, zero failures, inside the
[pd_pair_three_log_exclusion route's evidence](../../../../../theory/g1_tower/L595_pd_pair_three_log_exclusion/evidence/main.py)
(check `R1_criterion`), alongside the budget legs (2), (5) it consumes.
