---
name: mint_stage/drift_carry_identity_and_p1
desc: |
  CONVERGE 21.3 mint-grade candidate: the drift/carry defect identity (I), lemma P1 + C1 (P+ closed on the e >= 1 side), the epoch corridor (K), and addenda (L) offset-is-log-ratio (a division of the door's published identity), (V) valuation-1 rigidity, (B) the valuation budget. Body verbatim from tmp/converge/promote/. NOTE (REVIEW 21.3): the (L)/(V)/(B) sqrt-composition is a REFUTED route form (audits 21.3); file (L), (V), (B) as stated, never the composition.
created: 2026-07-30T04:31:25Z
updated: 2026-07-30T04:31:25Z
---

21.3

# mint_stage/drift_carry_identity_and_p1


**Tier 0 throughout** (verifier-recorded on this chain; this pass earns no
tier; this leaf holds no mint ids — mint-grade content radios to the parent
with this artifact staged).

- **Proposed tracked home:** the door page's obligation section plus one new
  sibling claim beside L247's ladder,
  `math/wall/wallb/d2_d3/L247_shallow_chain_kill/` (statement + `_proof.md`),
  alongside the staged drift-threshold and spine/window lemmas. If REVIEW
  prefers one claim per lemma, the natural split is
  (A) the identity + P1, (B) the epoch corridor.
- **Runnable checks** (both copied beside this draft; both all-assert,
  exit 0 only if every stated case fires):
  `p1_lemma.py --bits 14` (~25 s; exact `Fraction` arithmetic; asserts the
  identity, the `η ≥ ζ/2` conclusion, P1 and C1 at every first mismatch) and
  `independent_l1.py --bits 18` (~60 s; asserts the closed identity, the
  bit-length ledger, the window law and the carry cap at all 630 plus first
  mismatches and 589 twin ones).

## Objects (fixed exactly as the door page fixes them)

Steered backstep `3x_{i+1} = 2^(a_i+1)x_i − 1`, `a_i` the least `a ≥ 0` with
`(x_i << a) mod 9 ∈ {2,8}`; `β_i = bitlen(x_i)`; margin
`m_i = x_i − 3·2^(β_i−2)`; **deep ⟺ `m_i ≤ 0`**; companion `y_0 = 4^l h`,
`e_i = bitlen(y_i) − bitlen(x_i)`, `Y_i = y_i 2^(−e_i)`, `η_i = Y_i − x_i`.
`S_j = Σ_{i<j}a_i`, `A_j = j + S_j`, `D_j = #{i<j : deep(x_i)}`,
`b = bitlen(h)`, `t = β_j − 2`. Carries `c_{i+1} = 2^(a_i+1)c_i + 3^i`,
`c'_{i+1} = 2^(ã_i+1)c'_i + 3^i`, `c_0 = c'_0 = 0`; `ζ_j = c_j/3^j`,
`ζ'_j = c'_j/3^j`. A *margin event at epoch `j`* is the first
`deep(x_j) ≠ deep(y_j)`; the level-`l` window law (staged W, and on the door
page) is `A_j ≤ β_j + 2l − 2`. Offset `d_j := A_j − β_j + 2`, so
`l=1`-in-window ⟺ `d_j ≤ 2`, and `d_j = j + D_j − b + 2`.

## Statement

**(I — defect identity).** For every `j ≥ 1` along an agreed itinerary,

    η_j = ζ_j − ζ'_j·2^(−e_j)
        = Σ_{k=0}^{j−1} (1 − 2^(−e_{k+1}))·2^(A_j−A_{k+1})/3^(j−k),

while `ζ_j = Σ_{k=0}^{j−1} 2^(A_j−A_{k+1})/3^(j−k)`. In particular
`η_j < ζ_j` unconditionally, with exact defect `ζ'_j 2^(−e_j)`.

**(P1 — the P+ arm on the `e ≥ 1` side).** If `e_k ≥ 1` for every
`1 ≤ k ≤ j`, then `η_j ≥ ζ_j/2 > 0` and hence `m_j < 0`. Equivalently: every
positive-margin margin event has `e_k ≤ 0` for some `1 ≤ k ≤ j` — the
companion's `2l`-bit lead must be spent before the event.

**(C1).** `e_j ≤ 0` forces `S_j ≥ S'_j + 2l ≥ 2l`; so every positive-margin
event at level `l` has `S_j ≥ 2l`, and `S_j ≥ 2l+1` if `e_j < 0`.

**(K — the epoch corridor).** With the supercritical price
`3^(j+1) < 2^(j+D_j+2)` (H2, an inherited candidate proof re-verified in the
convergence record) and `D_j ≤ j`:

    d_j > (j+1)·log₂3 − b        and        2j ≥ b + 2 − d_j.

Hence an in-window `l=1` margin event requires

    b/2 ≤ j < (b+2)/log₂3 − 1     and     D_j/j ∈ [log₂3 − 1, 1],

a band of relative width `≈ 0.13·b` in the first-mismatch epoch.

## Proofs

**(I).** The deep/shallow patterns agree for epochs `< j`, so the two chains
take the same bit-length drops and `e_j = 2l + S'_j − S_j`, i.e.
`A'_j = A_j + e_j − 2l`. The companion carry identity
`3^j y_j = 2^(A'_j)·4^l h − c'_j` then gives
`Y_j = y_j2^(−e_j) = (2^(A_j)h − c'_j2^(−e_j))/3^j`, and subtracting
`x_j = (2^(A_j)h − c_j)/3^j` gives the closed form. Unrolling both carries and
using `2^(−e_j)2^(A'_j−A'_{k+1}) = 2^(A_j−A_{k+1})2^(−e_{k+1})` gives the
term-by-term form. `ζ'_j > 0` for `j ≥ 1`, so `η_j < ζ_j`. ∎

**(P1, C1).** In the term-by-term form every geometric weight is positive and
`1 − 2^(−e) ≥ 1/2` when `e ≥ 1`, so `η_j ≥ ζ_j/2 > 0`. A margin event has
`m(y_j) = 2^(e_j)(m_j + η_j)` (door page) with `m_j` and `m_j + η_j` of
opposite sign and `m_j ≠ 0` (`3 | 3·2^(β−2)` on legal unit states), so
`η_j > 0` forces `m_j < 0`. Note `j ≥ 1` always: deep is invariant under
`x ↦ 4x`, so epoch 0 can never disagree. C1 is `e_j = 2l + S'_j − S_j` with
`S'_j ≥ 0`. ∎

**(K).** H2 gives `j + D_j + 2 > (j+1)log₂3`; substituting
`d_j = j + D_j − b + 2` gives the first display. `D_j ≤ j` with
`D_j = b − j + 2 − d_j` gives the second. Setting `d_j ≤ 2` in both and
combining with `D_j ≥ b − j` yields the corridor and the density interval. ∎

## Verification record

    p1_lemma.py --bits 14
      309 first mismatches (plus sign, l in {1,2})
      identity (I) asserted term by term at every one: PASS
      221 events with e_k >= 1 throughout: eta >= zeta/2 asserted, ALL have m < 0
      6 positive-margin events: min_k e_k in {-8,-16,-16,-20,-20,-14}; P1, C1 asserted
      min epoch/bitlen(head) over all events = 0.7143; zero events with j/b in [0.58,0.64]
      exit 0
    independent_l1.py --bits 18
      plus: 630 events, min offset 4, in-window l=1 = 0, degenerate head = {2}
      twin: 589 events, min offset 3, in-window l=1 = 0
      closed identity (I), bit-length ledger, window law W, carry cap all asserted
      exit 0
    scan_ext.c (exhaustive, exact, unit heads < 2^30 plus / < 2^28 twin)
      zero in-window l=1 events either sign; no plus first mismatch with d <= 3
      below 2^30 the only events with d < 6 are m = -1 (minimum 4, head 137)
      class minima (l=1, <2^28): m=-1 -> 4 (h=137); m<=-5 -> 7 (h=37367); m>0 -> >=8
      min epoch/bitlen(head): 0.7143 (<2^18), 0.7000 (<2^22), 0.6923 (<2^26),
                              0.6667 (<2^30, low-offset slice)

## Wall-custody pricing

- **L260/L261 (tier 2).** (K) is a word-and-ledger condition, not a CF-ladder
  decision: it prices the supercritical corridor these separators govern
  (`D_j/j ∈ [log₂3 − 1, 1]`), and claims nothing about the ladder itself.
- **L321 (tier 1).** The sign enters at the carry `c_{i+1} = 2^(a_i+1)c_i + 3^i`
  and the backstep numerator `−1`. (I) and P1 are stated at `s = +1`; the
  identity's *form* is sign-generic (a fence lemma whose sign consumption is
  carried upstream by the backward-window datum), and the executed twin family
  `(9^(k+2)−1)/8` shows the *offset floor* is not sign-generic. Said plainly,
  not hidden.
- **L34 (tier 1) ghost.** The constant-stride ghost has no steered-backstep
  state, hence no `a_i, c_j, e_j, d_j`; nothing here is a divergence-only
  claim and no no-divergence conclusion is drawn. Twin-cycles falsification
  does not apply (no all-orbits-home conclusion).
- **L584 (tier 0, outside this subtree).** No canonical-word / band-narrow /
  near-Sturmian form is derived; (K) is a ledger inequality on `(j, D_j, b)`.
  Dock respected.
- **L328 (tier 1).** Not consumed.

## What is explicitly NOT claimed

- **No door closure.** P+ is closed only on the `e_k ≥ 1` side; the
  `e_k ≤ 0` side and the whole `|m| ≥ 5` arm remain open.
- **No unbounded offset floor.** (K) is a necessary condition on in-window
  events, not a proof that none exist.
- No tier above 0; no mint id; nothing here has survived adversarial audit.
- The `j/b` minima and the class minima are **finite-domain** facts
  (`< 2^30` plus, `< 2^28` twin), stated as `Computational evidence`. The
  `min j/b` figure is *decreasing* with the domain and is **not** a floor — and
  by N8 its minimisers are family members, so the decrease is the family walking
  to its own limit `1/log₂3`, not drift toward a counterexample.

---

## Addendum staged with this package (same tier, same fences)

**(L — the offset is the log-ratio).** Dividing the door page's published
event-center identity by `2^t`:

    2^(d_j)·h − 3^(j+1) = 3^j(ζ_j + m_j)/2^t,
    so  d_j = log₂(3^(j+1)/h) + log₂(1+δ),   |δ| < 2ζ_j/(3·2^t).

The offset is the binary logarithm of `3^(j+1)/h`, pinned to an integer. Both
known families read off: `+1` in-window-at-`l=2` family `h = (3^(j+1)+5)/16`
(`d = 4`); `3n−1` twin family `h = (3^(j+1)−1)/8` (`d = 3`). The in-window
`l=1` obligation therefore reads: *no legal unit head within a factor 4 of
`3^(j+1)` carries a margin event at epoch `j`*.
**This is a division of a published identity, not a new theorem** — it is
staged for its usefulness (it turns the obligation into a sweepable algebraic
locus), and must be filed with that attribution.
Check: `offset_is_logratio.py --bits 13` (identity asserted at all 243 events);
locus probe clean at `|r| ≤ 4000, j ≤ 50` and `|r| ≤ 800, j ≤ 85` (heads to 136
bits), 0 hits at `d ≤ 2`.

**(V — valuation-1 run rigidity), `Proved`.** For odd `m` of either sign with
`m_{k+1} = (3m_k+1)/2^(v_k)`, `v_k = v₂(3m_k+1)`:
`v_0 = … = v_{r−1} = 1 ⟺ m ≡ −1 (mod 2^(r+1))`. Hence every `m ≠ −1` sustains
at most `r ≤ log₂(|m|+1) − 1` consecutive valuation-1 steps, attained exactly at
`m = 2^(r+1) − 1`. Proof: `v₂(3m+1) = 1 ⟺ m ≡ −1 (mod 4)`; and
`m = −1 + c2^(s+1) ⟹ m' = −1 + 3c2^s ≡ −1 (mod 2^s)`, read in both directions.
Check: `val1_rigidity.py 40000 18`, both directions plus sharpness, exit 0.

**(B — the valuation budget), `Proved`.** `Σ_{k<j}(v₂(3z_k+1) − 1) = A_j − j =
S_j`, so at most `S_j` of the `j` event-chain steps have valuation `≥ 2`, and by
pigeonhole the chain carries a consecutive run of
`r ≥ ⌈(j − S_j)/(S_j + 1)⌉` valuation-1 steps.

**What (L), (V), (B) do NOT give.** They do not close the door. Composing them
into "an in-window `l=1` event with `m ≠ −1` needs `S_j ≳ √j`" requires two
unproved steps, both named in `CONVERGENCE.md`'s lead route: placing the
pigeonhole run pre-gate (so `z_k ≡ m_k mod 2^(r+1)`), and handling margins whose
orbit enters the `(−1)` cycle (`m = −11 ↦ −1`). File (L), (V), (B) as stated;
file the composition as a route, not a lemma.
