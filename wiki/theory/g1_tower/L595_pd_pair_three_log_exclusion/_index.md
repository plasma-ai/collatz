---
name: theory/g1_tower/L595_pd_pair_three_log_exclusion
desc: |
  L595 (R2, the bounded-bank consecutive-pd-pair exclusion, three-log
  route; conditional on the L591 archimedean import for the u ≠ 1
  face): past an explicit depth δ*(M) no positive-clearance pd anchor
  of a divergent orbit has both pair mantissas ≤ M, and under H1,
  qualitatively, max(log2 m_n, log2 m_{n+1}) → ∞ along pd anchors —
  no explicit rate stated. Pair-max at density 1/2; levels, never
  increments. Map: T.
tags: []
sources: []
id: L595
statement: |
  THE BOUNDED-BANK CONSECUTIVE-PD-PAIR EXCLUSION (three-log route;
  conditional). Setting: L577's anchor-clearance vocabulary verbatim;
  divergent positive shortcut-T orbit past the initial segment; consecutive
  pd anchors p_n, depths δ_n, mantissas m_n, exits x_{e_n} = 3^{δ_n}m_n − 1,
  canonical witness lengths τ_n = O_n + E_n, clearance Q_n; pair-window
  coordinates (L381): O^w_n = δ_n + O_n, ν_n = τ_n + δ_{n+1},
  u_n = m_{n+1}/m_n = b/a lowest terms, H_n hops, X_n least anchor value in
  (p_n, p_{n+1}]. IMPORT (L591, interface C1/(I.1); archimedean leg:
  Matveev n = 3, D = 1): |b_1 ln3 − b_2 ln2 − ln(b/a)| >
  exp(−C·ln3·ln2·max(ln max(a,b), 0.16)·ln(e·max(b_1, b_2))) when nonzero,
  C absolute and explicit. Write C_M := C·ln3·ln2·max(ln M, 0.16).
  (0) [the per-anchor witness identity, unconditional] At every
  positive-clearance pd anchor the attaining witness is the next pd anchor,
  so Q_n = 3δ_{n+1} − 2τ_n and L578(c)/(d) price the pair window; L578(a)
  gives Q_n ≤ 5δ_n, hence 3δ_{n+1} ≤ 5δ_n + 2τ_n.
  (1) COEFFICIENT CAPS: B_n := max(O^w_n, ν_n) ≤ (5/3)(δ_n + τ_n) <
  240·δ_n + 150·log2 M + 284 when m_n ≤ M (via L578(d) and
  t_n := log2 x_{e_n} + 1 < 1.585·δ_n + log2 M + 1). (2) THE FORM IS THE
  TELESCOPE ERROR (L381 LEMMA LOCK's pair ledger + THEOREM U's hop
  product): O^w_n·ln3 − ν_n·ln2 − ln u_n = −ε_n·ln2 ≠ 0 with
  ε_n = log2 Φ_n, Φ_n = 2^{ν_n}m_{n+1}/(3^{O^w_n}m_n) > 1. (3) THE ERROR IS
  EXPONENTIALLY SMALL IN DEPTH (L579(vi)'s f-bracket + L578(c) +
  tail-halving): ε_n < (1/ln2)·H_n/X_n < 1.74·t_n·2^{−0.4·t_n},
  t_n ≥ δ_n·L3 > (19/12)·δ_n (certificate 2^19 < 3^12). (4) THE PAIRWISE
  ENGINE (divergence only, NO H1): for every M ≥ 1 there is an explicit
  δ*(M) — the least δ ≥ 1 beyond which, for ALL δ' ≥ δ,
  (19/30)·δ' ≥
  log2(1.74·(1.585δ' + log2 M + 1)) + C_M·log2(e·(240δ' + 150·log2 M + 284))
  (it exists, and the two sides cross exactly once: the right side is
  concave in δ' and the left linear, so their difference is convex,
  negative at δ' = 1 and unbounded above, hence crosses zero once and
  stays positive past it; shape δ*(M) = Θ(C·ln M·ln(C ln M))) — such that NO
  positive-clearance pd anchor past the value-floor index with
  δ_n ≥ δ*(M) has both m_n ≤ M and m_{n+1} ≤ M. (For u_n = 1 the import is
  not consumed: L328's measure gives ε_n > 1/(360·(O^w_n)^{13.3}) — tier
  read live.) (5) THE H1 COROLLARY (Conditional, like the engine it
  applies; TENDING consumed at L577(E) exactly — QUALITATIVE, no rate):
  under H1, for every M the low-bank pd anchors eventually have no two
  consecutive members — eventually always along pd anchors,
  max(log2 m_n, log2 m_{n+1}) → ∞, and the sub-stream {n : m_n > M} has
  gaps ≤ 2. NO explicit lower rate is stated: a displayed φ(Q) would need
  the inverse of the monotone δ*(M) with a named positive constant and an
  explicit onset — deriving that inverse is owed work on the roadmap, not
  a statement here. (6) SCOPE, LOUD: pair-max at density 1/2,
  never per-anchor; bank LEVEL, never increments; no bar clause of
  break_ledger_rate cleared; the pairwise engine survives deleting H1
  (shared/L528-side credit, like every fragment); the corollary breaks at
  merely-unbounded Q (the mechanical H2 check, run — the eventually-always
  proof breaks exactly at L577(E)'s TENDING consumption); single-sided low
  returns (m_n ≤ M, m_{n+1} > M) fully open; onset δ*(M) astronomically
  large (the import's C) — truth is eventual, effectivity explicit but not
  small. Sign-sites consumed: c'_n > 0 odd (accumulated Mersenne carries),
  the f-bracket's +1, LOCK's 2^δ | x+1. [map: T]
status: proved
tier: 0
depends_on: [L591, L328, L379, L381, L577, L578, L579]
created: 2026-07-30T02:32:00Z
updated: 2026-10-07T22:39:12Z
---

# theory/g1_tower/L595_pd_pair_three_log_exclusion

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L595_pd_pair_three_log_exclusion/_proof|_proof]]: Proof of L595: the per-anchor witness identity, the coefficient
caps, the fiber-condition identity making the linear form the
telescope error, the exponential smallness of the error in depth,
the pairwise collision engine against the imported three-log bound
(L328 on the u = 1 face), and the H1 corollary consuming TENDING
at L577(E) exactly.

[[theory/g1_tower/L595_pd_pair_three_log_exclusion/evidence/_index|evidence/]]: Exact-integer checks of every budget leg the route composes — the
canonical-witness identity, the pd cap, the depth step, the pair
ledger, the epsilon-bracket, the even-step and tau budgets, the
coefficient cap, and the on-fiber criterion — plus the door-harness
schedules, with mutation controls. The imported linear-forms bound
itself is not probed.

***

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames the tower
program whose bounded-bank pd-pair corner this claim closes conditionally]].

## Significance

The bounded-bank consecutive-pd-pair kill on the anchor stream, Conditional
on the archimedean import (L591, interface C1) on its `u ≠ 1` face: past the
explicit depth δ*(M), a divergent orbit's positive-clearance pd anchors never
carry two consecutive mantissas ≤ M, and under H1 the pair-max bank level
max(log2 m_n, log2 m_{n+1}) → ∞ eventually always along pd anchors —
qualitative, no explicit rate. This is exactly the corner
[[theory/g1_tower/L580_bounded_bank_sunit_exclusion/_index|L580]](a) leaves open on
the pd substream (consecutive low pairs), addressed archimedean-ly on the
fiber-condition identity with no gap hypothesis. The residue between this
claim and the rank-1 door's bar is named on the source route
([[research/g1_tower/shared_break_ledger_l428/routes/pd_pair_three_log_exclusion/_index|pd_pair_three_log_exclusion]]):
single-sided low returns, pair-max/density-1/2 localization, and bank
levels → increments.

## How to verify

[_proof.md](_proof.md) assembles the chain — steps 1–10, each step's
carrying row named. Consumed rows: [[theory/g1_tower/L591_linear_forms_import_row/_index|L591]] (the import row, interface C1),
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328]] (tier 1; the
u = 1 face),
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]] THEOREM U +
f-bracket (tier 1, fenced),
[[theory/g1_tower/L381_u2_collar/_index|L381]] LEMMA LOCK's pair ledger (tier 0,
author-recorded),
[[theory/g1_tower/L577_anchor_clearance_reduction/_index|L577]](B)(E) (tier 1,
repaired), [[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](a)–(d)
(read live), and
[[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](vi) (read live).
`evidence/main.py` checks every budget leg the claim composes in exact
integers, plus one escape schedule (d_n = n + 2, g = 1, 72 blocks: pair
ledger, structural clearance, visible bank growth), with mutation
controls; the imported bound itself is NOT probed — that is the import
discipline, and nothing on convergent orbits reaches δ*(M).

## Current standing

Proved, tier 0 — author-recorded, at rung Conditional: the `u ≠ 1` face is
conditional on the archimedean three-log import (L591, interface C1/(I.1));
the `u = 1` face runs on L328 (tier 1) and is import-free. An independent
fresh-context adversarial pass, charged to refute and reading only
the card, proof and evidence as they stood on 2026-07-30, verified every
C1/Matveev hypothesis under the actual instantiation, certified the δ*(M)
crossing on a disjoint exact-rational route
(δ*(1) = 35,951,313,184,772, δ*(3) = 259,805,692,301,158,
δ*(9) = 528,922,733,917,028, the all-later quantifier certified at each),
and failed to refute the pairwise engine or the qualitative corollary; the
refuted surface was a former explicit rate display
φ(Q) = c''·(Q/5)/(C·log2(Q/5)) — its c'' was never defined and the
load-bearing inversion of δ*(M) was never derived — so the statement
carries the surviving qualitative corollary only, with the inversion
recorded as owed work below. No record of that pass is retained under
`evidence/`, so it warrants no tier. Tier stays 0 on this row's own
gate — the `u ≠ 1` face rides the L591 import at rung Conditional and no
booking is asserted here; of the consumed L577/L578/L579 rows L577 and
L579 read tier 1 in the ledger (L579 on the retained review of its
card), while L578 reads tier 0 for want of a retained record of its own.
The statement records its rung honestly; nothing here promotes. On
2026-10-07 the statement's single-crossing reason in (4) was corrected
from "the crossing past δ ≈ C_M where the slope has fallen under
1/(ln C_M · ln 2)" (at δ ≈ C_M the right side's slope is about
1/ln 2 > 19/30) to "the right side is concave in δ' and the left linear,
so their difference is convex … crosses zero once" (the right side
displayed in (4) is a sum of logarithms of increasing affine functions);
the conclusion, one crossing, is unchanged.

## Priority: UNCHECKED, and blocking

Linear forms in logarithms applied to 3x+1 structures are classical on
the cycle side (Steiner; Simons–de Weger). Whether the divergent-side
pd/witness application appears in print is UNCHECKED — the primary-source
pass has not run. Until it lands, this card asserts nothing about
priority, in any wording.

## Roadmap

- [x] Statement, proof, and runnable evidence filed; the source route on
  L428's ladder points here.
- [x] Independent fresh-context adversarial pass (run on 2026-07-30, no
  record retained; the engine and the qualitative corollary survived; the
  undefined-rate display excised from the statement).
- [ ] The owed quantitative form: derive an explicit φ by inverting the
  monotone δ*(M) — a named positive constant, an explicit onset, and the
  inequality δ*(2^{φ(Q)}) ≤ Q/5 past it. Owed work; no rate display
  returns to this card before it lands, with its own evidence leg.
- [ ] Primary-source priority pass (blocking — the card
  asserts nothing about priority until it lands).
- [ ] The named residue toward the rank-1 door's bar: single-sided low
  returns, pair-max localization, levels → increments (the source route's
  open items).

**Next:**

1. The batch dependency-ordered verify pass over the consumed spine rows.
2. The primary-source literature pass on the divergent-side application.
