---
name: research/g1_tower/u2_collar_l381/leads/fiber_condition_is_the_telescope_error
desc: |
  Open lead (candidate proof): the exceptional-fiber condition IS the
  telescope error — for any anchor pair, ‖O·L3 − β_u‖ = ‖ε‖ with ε the
  L579(vi) telescope error, so every pair with least anchor value
  X > 41.2·ℓ² is ON its ratio's fiber and L381's COROLLARY K5 cannot
  apply to it. Reproduces L376's threshold within a factor 2.001;
  walls the off-fiber selection route on high-value windows; passes an
  adversarial consistency test of L381 on 622,620 pairs.
tags: []
sources: []
research_state: candidate
review_status: unreviewed
created: 2026-07-29T17:50:00Z
updated: 2026-10-07T20:50:55Z
---

# research/g1_tower/u2_collar_l381/leads/fiber_condition_is_the_telescope_error

[[research/g1_tower/u2_collar_l381/leads/_index|..]]

[[research/g1_tower/u2_collar_l381/leads/fiber_condition_is_the_telescope_error/evidence/_index|evidence/]]: The pair ledger and its identification with L580's bridge hop sum on
622,620 anchor pairs, the exact one-sided on-fiber certificate, the
escape census against K5's value hypothesis, and the exact Fraction
decision of every boundary pair — with ledger mutation controls and
a sensitivity control on the certificate's constant.

***

**Status: open — a lead, not a claim: one line from a filed ledger plus a
filed bracket. A mint would over-claim.** Tier language: everything here
is author-recorded (tier 0); L376/L381/L579 tiers read live.

## The identity

Setting: [[theory/g1_tower/L381_u2_collar/_index|L381]]'s window coordinates,
carried verbatim. Positive shortcut-T orbit; anchor pair `A → B` spanning
`N` steps with `O` odd and `E = N − O ≥ 1` even, `H` consecutive-anchor
hops; depths `d_A, d_B`, mantissas `m_A, m_B`; `ν = N + d_B − d_A`; ratio
`u = m_B/m_A`, `β_u = log2 u`; `L3 = log2 3`. Put

```
Φ := 2^ν·m_B / (3^O·m_A),      ε := log2 Φ,
X := min { x_r : r an anchor in (A, B] }.
```

**(i)** `β_u − O·L3 = ε − ν`, hence `‖O·L3 − β_u‖ = ‖ε‖` (`‖·‖` distance
to the nearest integer).
**(ii)** `Φ = Π_{h<H} f_h` and
`0 < ε < Σ_{h<H} log2(1 + 1/x_{r_{h+1}}) ≤ H·log2(1 + 1/X) < 1.4427·H/X`.
**(iii)** If `H ≤ X/3` and `X > 164.5·O·H` then `O·‖O·L3 − β_u‖ < 1/114`:
the pair lies in `EXC(β_u)` and **L381's COROLLARY K5 does not apply to
it.**
**(iv)** `O·H ≤ ℓ²/4` with `ℓ = O + E`, so (iii)'s hypothesis holds as
soon as **`X > 41.2·ℓ²`** — the least anchor value in the window exceeds
41.2 × (window length)².
**(v)** K5 additionally demands every even-step value `≥ Y ≥ 114·O·E/ln 2`;
every anchor in `(A, B]` is entered by a halving, so `X ≥ Y/2 ≥ 82.2·O·E`.
With (iii), K5's two hypotheses coexist on an actual anchor pair only when
`E < 2.001·H` **and** `X` lies in the factor-2 band
`[82.2·O·E, 164.5·O·H]`.

*Proof.* (i) L381 LEMMA LOCK's pair ledger `2^ν m_B = 3^O m_A + c'` (`c'`
odd, `> 0`) gives `Φ = 1 + c'/(3^O m_A) > 1` and
`ε = ν + log2 m_B − O·L3 − log2 m_A`, with `ν ∈ Z`. (ii) is
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](vi) with
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]]'s f-bracket,
verbatim. (iii) `‖ε‖ = ε` when `ε ≤ 1/2`; `log2(1+t) < t·log2 e <
1.4427·t`; `114 × 1.4427 = 164.5`. (iv) AM–GM. (v) `x_{r−1} = 2·x_r` for
every anchor `r` entered by a halving, and `x_{r−1}` is an even-step value
of the window. ∎

## Why this is the mechanism behind L376/L381, not a rival

At `u = 1` PW-2's exceptional set is EMPTY, so off-fiber-ness is free and
(ii)+(iii) run backwards to give `X ≤ 164.5·O·H ≤ 164.5·O·E`.
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376]]'s filed threshold is
`X_f < 57·2^{0.53}·O·E ≈ 82.3·O·E`. The identity reproduces the tier-1
row's headline threshold within a factor 2.001 — the factor being exactly
L376's dedicated constant 57 against PW-2's 114 (and `H` against `E`).

## What it walls (a dead route, with its brick)

The route "*select the anchor pairs the H1 witness map produces and kill
them with L381's off-fiber COROLLARY K5*" is **dead** wherever
`X > 41.2·ℓ²`, which is the expected regime on any high-value orbit.
Off-fiber-ness there is not an open condition to be established — it is
FALSE, because `‖O·L3 − β_u‖` **is** the telescope error and the telescope
error is `O(H/X)`. The walling brick is a theorem chain, not prose
judgment: **L381 LEMMA LOCK's pair ledger + L579(vi)/L379's f-bracket.**

Consequence for instrument choice on the `u ≠ 1` face: a kill there must
supply an **arithmetic** lower bound on `‖O·L3 − β_u‖` — the
Matveev-class three-log table L381's own significance section prices
(thresholds `≈ 2^{3.71e12}` at ratio height 3, degradation linear in the
mantissa bits) — never an off-fiber hypothesis. This is the precise form
of the fiber-threading residual L381 mints; the archimedean composition
is the
[[research/g1_tower/shared_break_ledger_l428/routes/pd_pair_three_log_exclusion/_index|pd_pair_three_log_exclusion
route]].

## What it opens

The surviving corners are exactly: (1) the `u = 1` diagonal, where L376
fires for free; (2) windows with `X ≤ 41.2·ℓ²`, i.e. values polynomially
small in the window length — where the finite/structural schedules live,
including the rank-1 door's `g ≡ 1` sanity schedule. An attack aimed at the
fiber face must be aimed at (1) and (2), never at the general witness
stream. On the H1 witness stream specifically, the companion lead
[[research/g1_tower/u2_collar_l381/leads/witness_stream_eventually_on_fiber/_index|witness_stream_eventually_on_fiber]]
closes this page's open question: the late witness stream satisfies
`X > 41.2·ℓ²` eventually always, so corner (2) empties there.

## Runnable check

`evidence/main.py`: the pair ledger and its identification with
[[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]]'s bridge hop
sum (`c'` = the explicit hop sum, `A_W = ν`, `D_0 = O`, `c'` odd) exact on
622,620 anchor pairs (`H ≤ 12`), 0 failures; two ledger mutation controls
fire; the one-sided on-fiber certificate `171·O·c' < 3^O·m_A` certifies
428,223 pairs, and inflating its constant by `2^40` moves the escape
count 194,397 → 397,529 (sensitivity control); the 35 pairs that escape
the certificate AND meet K5's value hypothesis are decided exactly
(`‖ε‖ < 1/(114·O) ⟺ 1/2 < (Φ/2^k)^{114·O} < 2`, exact Fractions): all 35
ON fiber, 0 OFF fiber — they are the single pair `113 → 85`
(`O = E = H = 1`, `m_A = 57`, `m_B = 43`) reached from 35 seeds, at the
certificate's boundary. The run doubles as an adversarial consistency
test of the tier-0 row L381: no existing anchor pair is declared
impossible by K5.
