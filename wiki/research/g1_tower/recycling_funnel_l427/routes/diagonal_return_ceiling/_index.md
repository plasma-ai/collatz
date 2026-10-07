---
name: research/g1_tower/recycling_funnel_l427/routes/diagonal_return_ceiling
desc: |
  The equal-endpoint (exact mantissa return) face of the endpoint-bank
  window ceiling is import-free: L579(vi)'s telescope against L328's
  two-sided effective measure alone gives a fence-free polynomial-force
  depth ceiling for mantissa returns at altitude, plus an integer-pinned
  return ledger transporting the cycle-side dagger pinning to open
  returns. No linear-forms import row anywhere in the chain.
tags: []
sources: []
status: open
created: 2026-07-30T06:20:00Z
updated: 2026-10-07T21:03:22Z
---

# research/g1_tower/recycling_funnel_l427/routes/diagonal_return_ceiling

[[research/g1_tower/recycling_funnel_l427/routes/_index|..]]

***

**Status: open route (tier-0 throughout). Serves gap g2's bounded face
(L427(b)); the import-free fragment of
[[research/g1_tower/recycling_funnel_l427/routes/bounded_type_hop_ceiling/_index|the
hop-ceiling route]]'s window display — strictly weaker in scope (exact
mantissa returns only), strictly stronger in warrant (no L591 gate:
consumes L579(vi), L328 and L29(i), all at tier 1, tiers read live).**

## The mechanism

Over any `W` consecutive anchor hops of a positive T-orbit with
pairwise-distinct values whose endpoint mantissas agree (`m_W = m_0` —
any bank size: the banks cancel), L579(vi)'s exact telescope reduces to
the two-log form

```
0 < Λ_W = A_W·ln2 − D_0·ln3 = Σ_{n<W} ln f_n < W/x_min,
```

with `x_min` the window's least anchor value (strict positivity is
carry positivity — the sign-site; the ghost has `f_n ≡ 1` and dies
here). Against L328's two-sided EIM(14.3, 360, 1) measure — all
integers `p`, all `q >= 1`, no exceptional `q`, applied at
`q = D_0, p = A_W` — the pinch closes import-free:

- **the diagonal ceiling** `x_min < W·360·D_0^{13.3}/ln2`,
  equivalently `D_0 > (x_min·ln2/(360·W))^{10/133}`: every exact
  mantissa return at altitude pays depth budget polynomial in altitude.
  The force region is REACHABLE — the ceiling bites once
  `x_min > 360·W^{14.3}/ln2` (at `W = 1`: `x_min >= 520`; `W = 2`:
  `> 1.05·10^7`) — the fence-free effective cell of the standing
  matrix that L376 covers only below its fence and L580(b) only
  ineffectively: the m-cycle frontier crossed with L328 alone, no
  Matveev.
- **the integer-pinned return ledger:** with the index identity
  `A_W = D_0 − d_0 + d_W + W + X`, the window value rewrites as
  `(d_W − d_0) + W + X = D_0(L3 − 1) + Λ_W/ln2` with INTEGER left
  side; once `W/(x_min·ln2) < 1 − frac(D_0(L3 − 1))` the whole budget
  word is FORCED: `(d_W − d_0) + W + X = ⌈D_0(L3 − 1)⌉` — the
  cycle-side dagger pinning transported to open returns, closure
  replaced by altitude; with the L328 floor it two-sidedly pins
  `Λ_W/ln2 ∈ (1/(360·D_0^{13.3}), W/(x_min·ln2))`.

## Evidence (exact integers; the certificate forms inline)

The 10th-power certificate form consumes L328's statement exactly:
`(2^{A_W} − 3^{D_0})^{10}·360^{10}·D_0^{133} > 3^{10·D_0}` certifies
the floor, and `(7·x_min)^{10} < (10·W·360)^{10}·D_0^{133}` (with
`ln2 < 7/10`) the ceiling. Zero violations on 150 equal-face windows
of a 2,844-window exact sweep (26,439 anchors, `W <= 62`); the
equal-face `D_0` spectrum reached `{2, 3, 5, …, 162}`. The sweep's
program and output are not retained in this tree, so these counts are
author-recorded; the witness arithmetic below re-derives by hand. The
four mantissa-return witnesses of the cycle-side dagger record (test inputs
only; the daggers' fence stands): `x_0 = 3, 23, 39, 5631` — telescope,
positivity, bracket, floor all exact; the pinned integers are
`2, 2, 3, 17` respectively (e.g. `x_0 = 5631`: `W = 8`, `A_W = 46`,
`D_0 = 29`, `2^{46} − 3^{29} = 1,738,366,812,781`, pinning
`17 = 16.9639… + 0.0361…` exact). Mutations fire on the face: the
`3x−1` twin lane flips the sign (`Λ_W < 0`); the ghost dies by parity;
the planted `3x+q` creature's periodic window (`q = 5077565`, word
`(1023, 17, 10)`) is HELD by the carry-honest form, not excluded —
the carry enters this instrument at exactly one site, the bracket
numerator's magnitude, so the q-scaled bracket rides any mint.
The reachable bite cells probed (`D_0 <= 2` at
`x_min > 5.2·10^6`) are empty exactly as the algebra forces.

## Posed sub-problem

1. **The one-page mint** against L328's printed interface: the
   diagonal ceiling + the integer-pinned return ledger as one claim,
   the certificate forms above as its evidence harness, with the
   window display's wording repairs carried (nonvanishing = carry
   NONvanishing with positivity picking the side; the force region
   printed). No import gate — mintable whatever L591's standing (tier
   0; its described fidelity audit left no retained record).
2. **The falsifier extension:** hunt an equal-face window at altitude
   `x_min > 10^6` with `D_0 <= 3` — the algebra says the reachable
   bite cells are empty; a single inhabitant breaks the route.
3. **The composition probe:** state the diagonal ceiling for the
   demand wall's flat family — decreasing-bank returns (`m' < m`) are
   NOT on the diagonal; name exactly where they escape it. That escape
   statement is the gap the churn conversion (the hop-ceiling route's
   link 7) needs.

## Lens

Completion pair: R (the telescope ones-side, L579(vi)) against Z_2
(the `A_W` valuation word), collapsing on this face to the two-log
pinch at L328. The `+1` enters at carry positivity (`Λ_W > 0`; the
ghost admits no window form at all) and, quantitatively, at the
bracket numerator's carry magnitude — the floor side is carry-blind,
so the kill content of any consumer must source its sign here or
outside. H2 honesty: per-window SIZE statements, never TENDING; a
horn-side consumer must add the demand structure. Fragment class: no
H1/H2 quantifier; the walled lanes are untouched (this is one form
per WINDOW against L328 — never per-hop L328 deficit summing; the
per-hop lane's wall stands).
