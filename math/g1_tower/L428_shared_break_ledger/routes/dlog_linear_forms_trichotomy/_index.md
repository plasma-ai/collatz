---
name: g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy
desc: |
  The pay-or-certify trichotomy: the published 2-adic linear-forms
  cap on the coset demand, composed with the bank telescope, forces
  every hop of a deep g ≡ 1 tail to pay bank churn at rate ~L3·d,
  or even steps, or certify bank level >= c·d/polylog(d) — shrinking
  the demand rate law's missing object to a burst-localization
  question. Serves gap g1. Posed sub-problem: the burst gap — the
  per-window quantifier localization; gated on the linear-forms
  import row.
tags: []
sources: []
status: open
created: 2026-07-29T17:20:00Z
updated: 2026-07-29T16:16:57Z
---

# g1_tower/L428_shared_break_ledger/routes/dlog_linear_forms_trichotomy

[[g1_tower/L428_shared_break_ledger/routes/_index|..]]

***

**Status: open route (tier-0 throughout). Serves gap g1 of
[[spine_potential/L527_g1_tower_kill/routes/clearance_rate_path/_index|the
map of record]]. Gated on a source-carried import row (below); nothing
here is usable before that row exists.**

## The mechanism

Through the dictionary of
[[g1_tower/L428_shared_break_ledger/routes/depth_dlog_ruler/_index|the
depth–dlog ruler]], the `g ≡ 1` demand
`v_2(3^{d_n} m_n + 1) = d_{n+1} + 1` is 2-adic smallness of the linear
form `d·log 3 − log(−1/m)` in two 2-adic logarithms. Published, effective,
unconditional bounds (Yu's p-adic linear forms; the two-log 2-adic form of
Bugeaud–Laurent) cap it:

```
v_2(3^d·m + (2^g − 1)) <= C·(1 + log m)·(1 + g)·(1 + log d)^κ
```

(multiplicatively degenerate `m = 3^k` cases elementary and better). The
cap beats the trivial bound exactly when `log2 m ≪ d/(log d)^κ` — the
face L579 leaves open. Composed with the bank telescope
([[g1_tower/L579_bounded_recycling_exclusion/_index|L579]](vi)): at every
hop of a deep tail, EITHER bank churn `>= ~L3·d_n` is paid (reset), OR
even steps `>= 5·g_n` with `g_n` large
([[g1_tower/L578_clearance_financing_cap/_index|L578]](b)'s currency), OR
the hop certifies bank level `>= c·d_n/(log d_n)^κ`. Since level is the
integral of past increments, the certificate converts to cost:

- **Fragment A (cumulative; H2-OVERLAP FLAGGED).** On any divergent
  `g`-bounded tail, cumulative witness-window cost up to hop `n` is
  `>= c·d_n/(log d_n)^κ − O(1)`. As stated this survives weakening to
  merely-unbounded clearance — it registers on the cross-horn side and
  does NOT open this front's door; it files as shared credit only.
- **Target B (per-block ratchet; H2-clean).** Under the TENDING form the
  required bank level ratchets geometrically along cheap stretches
  (depth multiplies by `L3` per cheap window while level is static), so
  a cheap stretch from level `B` has length `<= log_{L3}(B·polylog/d) +
  O(1)`; eventually always, every block of `O(log log x_e)` consecutive
  canonical witness windows pays amortized `>= c·Q/(log Q)^κ`. The
  mechanical H2 check passes: with `Q` merely unbounded, low-`Q` epochs
  recur and the ratchet never engages.

**The residual — the posed sub-problem — is the burst gap:** localize the
quantifier from per-block to per-window (`φ(Q) → ∞` on EVERY late window,
the rank-1 door's bar). Named instrument: at a bank-crash hop the depth
OVERSHOOTS (`d_{n+1} + g_n >= L3·d_n + |Δ_n|`), feeding `Q` and the next
window's demand — a ratchet the score telescope (L578(e)) can meter. On
the escape schedule the paid cost `≈ 0.195·Q` sits below the naive
`(3/5)·Q` budget line, so the kill composition must consume the
burst/overshoot structure, not raw magnitude.

The burst gap's CUMULATIVE face is surveyed and closed onto one named
object at
[[g1_tower/L428_shared_break_ledger/routes/burst_energy_floor/_index|burst_energy_floor]]:
a published count pigeonhole yields a quadratic-in-N min-mass floor
`Σ F(D_n) ≥ ln2·N(N−1)/(8(a_max+2)X)` on any N distinct depths ≤ X —
the only instrument shape surviving adversarial ramps — with two walls
recorded there (the convergent-rung ramp carries under half a nat of
TOTAL cumulative F-mass, so no floor on arbitrary infinite ramps can
exist; sub-Legendre-cheap depths are exact rung multiples). The two
cumulative fragments have complementary failure modes: Fragment A
(2-adic cap, polylog loss, g-bounded tails) vs the energy floor (no gap
hypothesis, dies on sparse ramps); the uncovered face is the
sqrt-occupancy law named on that route.

## Evidence and its honest limit

Exact-integer scan over 163,540 + 34,650 anchor hops (odd seeds to
20,000 and 5,001 with skeletons to `N = 200`): the demanded valuation
never exceeded `0.61·(1 + log2 m)(1 + g)(1 + log2 d)` — the cap's SHAPE
with room.

The two-log constants now stand transcribed at report level (import row
still owed; the transcription is carried second-hand until the source
pass): Bugeaud–Laurent 1996 Corollaire 1, quoted verbatim in
Pink–Ziegler arXiv:1604.04720 Theorem 2 (their eq. (8) is the published
log isometry `ν_p(log_p ξ) = ν_p(ξ − 1)` that makes the cap literally a
pole-repulsion radius), specializes at `p = 2` to prefactor
`24·2/(log 2)^4 = 207.941` with `B = max{log b' + 0.0335, 10}`; the
`B = 10` floor is active for ALL `d <= 21,300·ln m` (exact crossover
`b' = e^{9.96651}`), where the cap is LINEAR in `log m` with NO log-d
factor: `v_2(3^d·m + 1) <= 22,845·ln m = 15,835·log2 m` (`m ≠ ±3^k`;
the degenerate corner is elementary and bounded by 2). So on that whole
regime every deep `g ≡ 1` arrival certifies a bank floor
`log2(m_n) >= (d_{n+1} + 1)/15,835` — the certify branch with all
constants displayed. Brute calibration: max demand over `d < 3000`, odd
`m < 1000` is 24 at `(1589, 773)` vs cap 151,923 — realized maxima sit
four orders below the cap, which is why the cap feeds the certify
branch, never a direct kill. Yu's n-log form (via Palojärvi–Seppälä
arXiv:2107.00971 Thm A.2) is four orders worse at two logs and is the
only tool past two constants.

The burst regime gains a second, exponential floor: the Ellison bound
`|2^j − 3^q| > 2.56^q/2` for `q > 12` (Rozier–Terracol arXiv:2502.00948
v5 Lemma B.1; primary now fetched and transcribed — W. J. Ellison, "On
a Theorem of S. Sivasankaranarayana Pillai", Sém. Théorie des Nombres
de Bordeaux 1970–71, printed exposé n° 12, Numdam id
STNB_1970-1971____A10_0, PDF SHA-256 `a9281e49…`; the finite patch
independently re-verified exactly for `q = 13..3000`, tightest margin
1.165752 at `q = 17`). Primary-fidelity facts the citation must carry:
TWO theorems in the paper share the printed label "THEOREM 3" — cite
the `|2^x − 3^y| > 2^x·e^{−x/10}` statement on p. 12-05 (its own proof
closes "of theorem 2" [sic]; the p. 12-08 Theorem 3 is a Fel'dman-based
`ω(x) ≥ m^x·x^{−K}` law with an unspecified absolute constant,
superseded by L328); the printed theorem is conditioned on a 16-element
exceptional set S (max element 27) — the inhabited pole
`2^27 − 3^17 = 5077565` sits INSIDE S (printed in Ellison's own Remark
(a) as the largest exceptional value), and a constant-chase from the
printed theorem alone reaches Lemma B.1 only from `q ≥ 920`, so the
finite patch is LOAD-BEARING on `13 <= q <= 919`, never
belt-and-braces; Rozier–Terracol's derivation is sound as printed
(Ellison applied only at `j >= 28 ∉ S`; the band `13 <= q <= 18`
handled numerically); the printed S is non-minimal at exactly `x = 9`.
Do not consume Knight's intermediate form (Discrete Math. 349 (2026)
114812, Lemma 3.3) directly: it is context-conditioned by the
surrounding cycle argument, one-sided, and its printed chain closes
only with the unrounded constant — B.1 is the clean citable form. As a
per-block ledger floor `B + W/X >= F(D) = ln2·||D·log2 3||` with
envelope `F(D) > max(ln2/(360·D^{13.3}), ln(1 + (2.56/3)^D/2))`: the
Ellison leg dominates for `13 <= D <= 566` (computed crossover; 18.3
orders above the polynomial floor at `D = 20`) — exactly this route's
recorded burst regime — and forces exact-recycling block depth
`D > ln(X/(4W))/0.1586` there, rising to `(X·ln2/(360·W))^{1/13.3}`
beyond, fence-free and alive above the `κ = 57` horizon where the
sqrt-recycling laws die. Carry positivity makes the floor one-sided
(recycling blocks sit on the positive side; the twin lane on the
negative) — sign-consuming, not sign-blind. The polynomial leg needs no
import at all: the corpus's L328 (tier 1) IS Rhin 1987's proposition
with the sharper packaging.

**The certified-CF floor (posed instrument upgrade; makes the Ellison
import optional for the floor).** Ellison's own proof template (his
Lemma 4(b) best-approximation inequality plus the computed
continued-fraction certificate of `log 2/log 3` — partial quotients
`<= 700` to denominators `10^160` printed; extended to `10^550` per his
Remark (b), whose appendix is lost from the only located scan) applies
to `F(D)` directly: for `q_n <= D < q_{n+1}` below a computed horizon,
`||D·log2 3|| >= 1/(q_n + q_{n+1}) >= 1/(2·(a_max + 2)·D)`, so a
certified CF of `log2 3` with max partial quotient `a_max` gives
`F(D) >= ln2/(2·(a_max + 2)·D)` for ALL `D` below the horizon —
polynomial (`1/D`) across the whole burst window instead of
exponentially decaying: at `D = 566` the certificate floor
(`≈ 1.7·10^{−6}` at `a_max <= 700`) sits ~33 orders above both envelope
legs, and the exact-recycling depth display upgrades from logarithmic
to the linear product floor `W·D >= X·ln2/(2·(a_max + 2))`. Posed
sub-problem: extend the L328 evidence harness (it already certifies 14
CF terms of `log2 3` by an exact integer Gauss map) to certified terms
at denominators `>= 10^100` recording `a_max`, mint the one-line
best-approximation lemma, and re-derive the recycling display. Beyond
the computed horizon the theorem legs (L328 unconditionally; the
Ellison leg where its constants win) still cover all `D`. Wall honesty
unchanged: Ellison's second printed theorem, part (1), makes "`F(D)`
dips like `1/D` infinitely often" a published wall — no floor of this
family can be flattened to a constant, so the instrument funds
rigidity, never `φ(Q)` growth.

**Published-slice boundary (novelty perimeter of the floor).** The
floor's `B = 0` (paradox/recycling) slice is published: Rozier–Terracol
state and consume a per-block linear-form-vs-value pinch with exactly
these two envelope legs on the Syracuse clock (their Thm 4.2 with the
harmonic-mean bank ceiling Cor 4.3–4.4; near-cycles at defect 1 in
their Lemma B.2), including paradoxical blocks harvested from a
divergent orbit via padded restarts `{2^k·n}` (their Thm 3.2/Cor 3.3).
Not found published under any coordinate substitution: the bank term
`B` making the floor hypothesis-free per block, cross-block COMPOSITION
(the L579(vi) telescope), the anchor clock, and consumption inside a
divergence demand-rate frame — the floor's novelty rests exactly there.
Honest limits: every such floor DECAYS in the block parameters — this
machinery funds rigidity (nonzero per-block cost, resonance exclusion,
recycling depth floors), never the GROWTH of `φ(Q)`, which must come
from the demand structure (Target B's ratchet); and archimedean measures
are blind to residues of dlogs mod the torus period — the dlog-residue
rigidity stays the named missing mathematics. Sanity-harness expectations: the record-margin separation
schedules must not fire (their `Q` stays bounded); the escape schedule
pays visibly (`Δ_n ≈ (L3−1)·n ≈ 0.195·Q_n`), as only integrality kills it.

## Bridge price (in order)

1. **The import row (gates everything):** a source-carried claim stating
   the two-log and n-log 2-adic caps with explicit constants and the
   degenerate-case ledger (Bugeaud–Laurent; Yu 1987, with Yu 1989's
   removal of the independence condition), the pattern L328 set with
   Rhin. Verbatim carriers with constants located: Matveev's theorem as
   quoted in arXiv 1707.07229 §2 (archimedean) and Yu's lemma with
   constant table in de Weger, CWI Tract 65, Lemma 2.6 (2-adic,
   `C_1(2,2) = 768523`, `C_1(2,3) = 476217`); the two-log specialization
   now transcribed above at report level via Pink–Ziegler's verbatim
   quote — the row must still fetch the Bugeaud–Laurent original (or the
   Bugeaud 2018 book restatement) per the quotation-at-minting law.
1b. **The Ellison import (the burst leg's one new source):** the
   primary is fetched, hashed, and transcribed (facts above); what
   remains for a mint is the row itself carrying the two-Theorem-3
   disambiguation and the load-bearing patch, with the three-schedule
   evidence harness (silent on both record-margin separation schedules,
   visibly charging the escape schedule `d_n = n + 2`). The
   certified-CF floor above, once minted, makes this import OPTIONAL
   for the floor.
2. The dictionary mint (the ruler route's business).
3. The composition lemma (cap + telescope ⟹ trichotomy, Fragment A
   flagged, Target B) — claim-sized.
4. The burst gap — the door-opening work; owner: the rank-1 door's
   executor with the adaptive-coset lane.

## Lens

Baker's theorem IS the two-completion pinch: Z_2 depth is impossible
without R height. The `+1` is the carry in `3^d m + (2^g − 1)` — the
nonvanishing hypothesis is exactly carry positivity; the bank telescope
converts the R side into the door's churn currency. Ghost input: coset
representatives WITH heights and the cross-hop conditioning
`m_{n+1} = (3^{d_n}m_n + 1)/2^{ℓ_n}` — all absent on L34's ghost. Not the
walled type-(19) shape (no cut sequence, no archimedean-deficit
hypothesis); not accounting-only (consumes mantissa arithmetic); the
forced costs GROW along geometric depths — they do not sum convergently.
No published per-hop 2-adic Baker application to Collatz divergence
structure exists — confirmed by the completed divergent-side sweep (the
2-adic leg is absent from the entire indexed literature). The
archimedean side is NOT wholly cycle-side: Rozier–Terracol apply Rhin's
two-log bound to divergence structure (padded-restart paradoxical
blocks), conditionally on their global stopping-time conjecture — the
nearest published object, separated from this route by the four deltas
of the published-slice boundary above (no bank term, no cross-block
composition, no anchor clock, no demand-rate frame).
