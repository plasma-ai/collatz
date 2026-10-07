---
name: research/spine_potential/g1_tower_kill_l527/leads/record_drop_is_free
desc: |
  Closed (refuted): walled route; "exclude sustained record DROP on a divergent H1
  orbit" is dead — the suffix-record score S = 3δ − 2p drops at linear rate c = 5 −
  3·log2 3 on EVERY divergent orbit, by the Archimedean growth cap and the LOCK
  alone, no H1 input. DROP is universal, not one horn of a fork; any candidate that
  spends the record-drop account is spending an account the Archimedean cap already
  guarantees is unbounded.
tags: []
sources: []
research_state: closed
review_status: unreviewed
created: 2026-07-29T17:54:00Z
updated: 2026-10-07T20:44:58Z
---

# research/spine_potential/g1_tower_kill_l527/leads/record_drop_is_free

[[research/spine_potential/g1_tower_kill_l527/leads/_index|..]]

***

**Status: closed (refuted; a walled route of record — the wall is a theorem; the
reopening condition is stated at the end).**

## The statement (tier 0, author-recorded)

**(The drop law.)** On every divergent positive T-orbit, for any two
anchors `a < b` with scores `S_r = 3δ_r − 2p_r` (L578(e)'s absolute
suffix-record scores) and `M_a = log2 m_a`:

```
S_b < S_a + 3·M_a − c·(p_b − p_a),      c = 5 − 3·log2 3 > 0,
```

so `S_r → −∞` at linear rate `c` in elapsed T-time along anchors. No H1
hypothesis; a fortiori along the pd stream under H1.

**(The wall.)** Therefore the route "*exclude sustained record DROP on a
divergent H1 orbit*" — derive a contradiction from `S_n → −∞` — is
**dead**: DROP is not one horn of a fork, it is universal.

## Two derivations, and the second is why this is a WALL, not a result

**Via the composed ledger.** Immediate from the exact increment ledger on
the rank-1 door's price display
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]]):
`S_a − S_b − 3(M_b − M_a) > c·(p_b − p_a)` with `M_b ≥ 0`.

**Elementary (the walling brick — it names no anchor arithmetic at
all).** `δ_r ≤ log2(x_{p_r} + 1)` (the LOCK primitive,
`2^{δ_r} | x_{p_r} + 1`) and the archimedean growth cap
`log2(x_p + 1) ≤ log2(x_0 + 1) + p·log2(3/2)` (every odd step multiplies
`x + 1` by exactly `3/2`, every even step by at most `1`) give

```
S_r = 3δ_r − 2p_r ≤ 3·log2(x_0 + 1) + (3·log2(3/2) − 2)·p_r,
```

and `3·log2(3/2) − 2 = 3·log2 3 − 5 = −c`. Same constant, two lines, no
THEOREM U, no Mersenne carry, no telescope error.

**Filing discipline this implies.** The drop law is the
ledger-coordinate form of an elementary bound. It must never be filed as
a new mechanism or as consuming a sign-site: the sign-site appears in its
ledger derivation but is not needed for its conclusion. Its true content
is the wall: **any candidate that "spends" the record-drop account is
spending an account the archimedean cap already guarantees is
unbounded** — the door's accounting-only pre-kill (W3), now with a rate.

## The bookkeeping split that survives (exhaustive, near-tautological)

With `H = {n : M_n ≥ (c_6/6)·ℓ_n}` (the high-bank pd indices), either `H`
has lower pd-density `≥ 1/2` (and then `M_n ≥ (c_6/6)·δ_n → ∞` on that
substream), or infinitely many prefix lengths `N` have `> N/2` low-bank
indices and then `S_0 − S_N ≥ (c_6/16)·N·h(⌊N/4⌋)` with
`h(t) = min_{j ≥ t} ℓ_j → ∞`. The split is exhaustive by the definition
of `liminf`; the low-bank payment needs `ℓ_n ≥ 12/c_6 ≈ 1081`, so it is a
genuinely late-anchor statement. Given the wall above, the DROP horn is
not a contradiction, so this split is a bookkeeping tool, never a
dichotomy that can be closed by killing one side.

## The wall extends to the pd chain's over-depth account

Via the pd-block chain dictionary
([[research/spine_potential/g1_tower_kill_l527/leads/undercut_clearance_dictionary/_index|undercut_clearance_dictionary]]),
`S(r) − S(r') = 5J + s` between consecutive pd anchors on
positive-demand terrain: the `J`-account (over-depth `J = D − ⌈Q_r/5⌉`,
equivalently pd-run length beyond the anchor, equivalently the
saturation slack `5D − Q`) is the drop account divided by 5. This
wall's free-supply verdict therefore transfers to
`J`/over-depth/saturation-slack verbatim; the rank-1 door's
wall-extension block
([[research/spine_potential/g1_tower_kill_l527/doors/break_ledger_rate/_index|break_ledger_rate]])
carries the consequence — over-depth is a closed cost column.

## Reopening condition

A candidate reopens this route only by bounding the record-drop account
RELATIVE to a resource the orbit cannot renew (never absolutely — the cap
above makes absolute exclusion false). No such relative bound is on the
board; the live demand content is entirely on the bank side (the rank-1
door's fragment ledger).

## Runnable check

The score-drop ledger and its telescope are checked exactly inside
[the clearance_rate_path map's evidence](../../routes/clearance_rate_path/evidence/main.py)
(the suffix-score drop ledger checks) and the drop law's strict form on
multi-pd windows inside
[the pd_pair_three_log_exclusion route's evidence](../../../../../theory/g1_tower/L595_pd_pair_three_log_exclusion/evidence/main.py)
(the budget-chain checks it composes with).
