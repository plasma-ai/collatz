---
name: research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy
desc: |
  The pay-or-certify trichotomy: the minted 2-adic cap (L591) composed
  with the bank telescope forces every hop of a deep g ≡ 1 tail to pay
  bank churn ~L3·d, or even steps, or certify bank level >= v/15,835 —
  the absorption lemma (candidate) removes the cap's regime side
  condition on the continuation branch, so the certify branch carries
  no log-d factor. Serves gap g1. Posed: the burst gap; the composition
  lemma (bridge item 3) is claim-sized and fully displayable.
tags: []
sources: []
status: open
created: 2026-07-29T17:20:00Z
updated: 2026-11-25T08:44:18Z
---

# research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy

[[research/g1_tower/shared_break_ledger_l428/routes/_index|..]]

[[research/g1_tower/shared_break_ledger_l428/routes/dlog_linear_forms_trichotomy/evidence/_index|evidence/]]: Evidence packs for this route's displays: the certified brackets
behind the working constants and the absorption lemma's two decisive
margins, with the independent mutation audit.

***

**Status: open route (tier-0 throughout). Serves gap g1 of
[[research/spine_potential/g1_tower_kill_l527/routes/clearance_rate_path/_index|the
map of record]]. The gating import row is minted:
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591]] (tier read live)
carries the two-log and n-log 2-adic caps with explicit constants and
the degenerate-case ledger; its interface C2 ((I.3)–(I.4)) is this
route's exact consumption surface.**

## The mechanism

Through the dictionary of
[[research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler/_index|the
depth–dlog ruler]], the `g ≡ 1` demand
`v_2(3^{d_n} m_n + 1) = d_{n+1} + 1` is 2-adic smallness of the linear
form `d·log 3 − log(−1/m)` in two 2-adic logarithms. Published, effective,
unconditional bounds (Yu's p-adic linear forms,
[[../library/yu_1989_linear_forms_padic_logarithms/theorem_1|Theorem 1 of Acta Arith. 53 (1989)]]
as carried by L591 (B.2)–(B.3), under its printed Kummer and
coefficient-order hypotheses; the two-log 2-adic form of Bugeaud–Laurent,
free of them) cap it:

```
v_2(3^d·m + (2^g − 1)) <= C·(1 + log m)·(1 + g)·(1 + log d)^κ
```

(multiplicatively degenerate `m = 3^k` cases elementary and better). The
cap beats the trivial bound exactly when `log2 m ≪ d/(log d)^κ` — the
face L579 leaves open. Composed with the bank telescope
([[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](vi)): at every
hop of a deep tail, EITHER bank churn `>= ~L3·d_n` is paid (reset), OR
even steps `>= 5·g_n` with `g_n` large
([[theory/g1_tower/L578_clearance_financing_cap/_index|L578]](b)'s currency), OR
the hop certifies bank level `>= v_n/15,835` — linear, no log-d factor,
and (per the absorption lemma below) with no floor-activity side
condition anywhere on the trichotomy's continuation branch. Since level
is the integral of past increments, the certificate converts to cost:

- **Fragment A (cumulative; H2-OVERLAP CONFIRMED at the corrected
  constants).** On any divergent `g`-bounded tail, cumulative
  witness-window bank mass up to a depth-`d_n` arrival is
  `>= d_n/15,835 − O(1)` (no polylog on the absorbed regime; the O(1)
  is the start bank). It fires off a SINGLE deep arrival, so it
  survives merely-unbounded clearance verbatim — it registers on the
  cross-horn side and does NOT open this claim's demand_rate_law door;
  it files as shared credit only, never as door progress.
- **Target B (per-block ratchet; H2 flag riding, fully
  displayable).** Under the TENDING form the required bank level
  ratchets by `L3` per cheap hop (depth multiplies by `L3` per cheap
  window while level is static), so a cheap stretch entered at depth
  `d_0` from level `B` has length `<= log_{L3}(15,835·B/d_0) + O(1)` —
  the former "polylog" is the CONSTANT 15,835 on the whole absorbed
  regime (`κ = 0`; the absorption lemma below is what licenses the
  constant on the whole branch); eventually always, every block of
  `O(log log x_e)` consecutive canonical witness windows pays amortized
  `>= Q/15,835`. The mechanical H2 check passes at the corrected
  constants: with `Q` merely unbounded, low-`Q` epochs recur and the
  ratchet never engages — engagement consumes TENDING, and per the
  rank-1 door's clause-1 closure that consumption cannot be a
  local-currency per-window form.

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
[[research/g1_tower/shared_break_ledger_l428/routes/burst_energy_floor/_index|burst_energy_floor]]:
a published count pigeonhole yields a quadratic-in-N min-mass floor
`Σ F(D_n) ≥ ln2·N(N−1)/(8(a_max+2)X)` on any N distinct depths ≤ X —
the only instrument shape surviving adversarial ramps — with two walls
recorded there (the convergent-rung ramp carries under half a nat of
TOTAL cumulative F-mass, so no floor on arbitrary infinite ramps can
exist; sub-Legendre-cheap depths are exact rung multiples). The two
cumulative fragments have complementary failure modes: Fragment A
(2-adic cap, g-bounded tails, single-arrival credit) vs the energy
floor (no gap hypothesis, dies on sparse ramps); the uncovered face is
the sqrt-occupancy law named on that route.

## The absorption lemma (candidate — the certify branch without its regime hypothesis)

The floor-10 regime `d <= 21,300·ln H_m` looks self-referential — a bare
hop yields only the tautology `log H_m >= d/21300`, and the bare-hop seam
is real: a bank at its own certificate `v/15,835` sits BELOW the
floor-active threshold `d/(21300·ln 2)` by the factor
`15835/(21300·ln 2) = 1.072539`. The trichotomy never faces the seam,
because its churn alternative bounds `d`:

**Statement (candidate; tier asserted: none).** Let `m >= 1` odd,
`d, g >= 1`, `v := v_2(3^d m + 2^g − 1) >= 3`, `u = −m/(2^g−1)` in lowest
terms, and suppose `d <= (v + K)/L3` (implied by `Δ <= K` via the exact
hop ledger [[theory/g1_tower/L579_bounded_recycling_exclusion/_index|L579]](vi)
and `ε > 0`). If `v >= 2.1·K` then `log2 H(u) >= v/15,835`, hence
`max(log2 m, g) >= v/15,835` — no regime hypothesis, no log-d factor.

**Argument (from L591 (I.3)/(C.3) as filed; certified constants).**
`v >= 3` excludes every dependent face (the sign-split above), so (I.3)
applies. Suppose `t := log2 H(u) < v/15,835`, `s := v/t > 15,835`. The
branch coupling gives — exactly, by `L3·ln 2 = ln 3` —
`b' = d/ln H(u) + 1/ln 3 <= (s(1 + K/v) + 1)/ln 3`. If `b' <= b'*` the
floor-10 cap reads `v <= C_bit·t <= 15,835·t < v` — contradiction
(decisive bracket: `C_bit = 15834.6806 <= 15,835`). If `b' > b'*` then
`y := s(1 + K/v) > S* := e^{9.6}·ln 3/ln 2 − 1 = 23400.6251…`, the
squared bracket obeys `M <= μ(y) := ln(y+1) − ln ln 3 + ln ln 2 + 0.4`
with the EXACT symbolic endpoint identity `μ(S*) = 10`, and `y/μ(y)²` is
increasing on `y >= S*` (`2yμ′/μ <= 2/μ <= 1/5 < 1`), so the cap
`s <= (C_bit/100)·μ(y)²` forces `1 + K/v >= S*/15,835` — refuted by
`v >= 2.1·K`, since `15835/(S* − 15835) = 2.093019… < 2.1` (decisive
bracket; margin 0.00698). ∎

The two decisive margins are independently certified (directed-rounding
Decimal enclosures at 160 transcendental digits with 1000-ulp padding;
planted violations — 15,834 for the first threshold, 2.09 for the second
— each fail exactly their named check with nonzero exit):
`evidence/absorption_brackets/` beside this page carries both the
route-side bracket script and the independent mutation audit. The
remaining proof obligations for a mint are exactly two: the branch
coupling's derivation from the hop ledger, and the monotonicity step —
both one-page adversarial walks.

**What the lemma changes.** L610 §5's printed objection (the bare-hop
tautology) is correct for a bare hop and dissolved inside the
trichotomy: bare-(C.2) consumers keep the tautology warning; trichotomy
consumers drop the regime hypothesis at the price of the explicit branch
hypothesis `(Δ <= K, v >= 2.1·K; at K = 2: v >= 5)`. The bare-hop seam
is also the exact reason naive certificate-chaining fails across hops
and the ratchet/occupancy input is genuinely needed: certificates do not
self-sustain the floor regime — the branch hypothesis is re-earned each
hop from the churn alternative.

**Sign-sites, named per branch (none sign-blind):** churn is a strict
one-sided payment because `ε_n > 0` at the positive Mersenne carry
`c' = 2^{g_n} − 1 >= 1`; the demand EXISTS as an equation
(`v_n = d_{n+1} + g_n`) only through L381's pair ledger with `c' > 0`
odd; the cap's nonvanishing hypothesis is carry positivity verbatim
(L591's degenerate-case ledger names it at every leg). Ghost: every
branch consumes objects absent on L34's ghost (the hop equation, `ε_n`,
`v_n`) — transparent evasion. Creature (inhabited-pole): the certify
display does not exclude the creature's cell (`v = 27` needs
`log2 max(m, 1023) >= 27/15,835`; the carry alone supplies ~10 bits),
the burst floor is inhabited-sharp at its cell
(`F(17) = ln(2^27/3^17)` exactly), and no sharpening of the burst
envelope past `(2·5077565)^{1/17} = 2.583…` per step is lawful there.
Twin honesty: the cap itself is |·|-symmetric; the one-sidedness lives
in the demand's existence and `ε_n > 0` — the certify branch alone is
sign-light, the trichotomy as composed is sign-consuming.

H2 discipline: the trichotomy is a per-hop SIZE-quantified display —
H2-FLAGGED as lead material; its lawful consumption toward
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]] is through the
TENDING-gated ratchet (Target B), never as a bare bar; the certify
branch is denominated in bank LEVEL — the rank-1 door's sole open
column — and injects Diophantine content, so it is lawful under the
repaired clause-1 discipline.

## Evidence and its honest limit

Exact-integer scan over 163,540 + 34,650 anchor hops (odd seeds to
20,000 and 5,001 with skeletons to `N = 200`): the demanded valuation
never exceeded `0.61·(1 + log2 m)(1 + g)(1 + log2 d)` — the cap's SHAPE
with room.

The two-log constants are carried by a claim:
[[theory/g1_tower/L591_linear_forms_import_row/_index|L591]] (C.1)–(C.3) carries
Bugeaud–Laurent 1996 Thm 3 as a carded primary (the Pink–Ziegler
transcription
([[../library/pink_ziegler_2018_monatsh/theorem_2|their Theorem 2, a quotation of Bugeaud–Laurent's Corollary 1]])
— their preprint display
([[../library/pink_ziegler_2018_monatsh/equation_8|(8)]]) is the log isometry
`ν_p(log_p ξ) = ν_p(ξ − 1)` for `|ξ − 1|_p < p^{−1/(p−1)}` making the cap
literally a pole-repulsion radius — remains the corroborating transcription).
Card cautions on that transcription (Pink–Ziegler carded from the preprint only,
claims checked): for `p = 2` the proviso reads `ξ ≡ 1 mod 4`, and at
`ν_2(ξ − 1) = 1` the print gives only `≥`; display (8) is a property
Pink–Ziegler recall from the literature ("see e.g. [15, Chapter 5.1]"),
not a result of theirs, and "(8)" is the preprint's number, the journal's
numbering being unverified; Pink–Ziegler quote Bugeaud–Laurent's
Corollary 1 (as their Theorem 2), not Theorem 3 — L591's (C.1) is
Theorem 3 with `g`, and L591 records that Corollary 1 replaces `g` by
`p^f − 1`, so the transcription corroborates the Corollary 1 form; and
whether Pink–Ziegler's statement is verbatim to the Bugeaud–Laurent print
was not checked (the Bugeaud–Laurent card cites the primary). All three
working constants are CONFIRMED against (C.2) as printed, at certified
brackets (widths < 10⁻¹⁸), and all three are razor-thin: the exact range
coefficient is `R = b'* − 1/ln 3 = 21300.1669…` (21,300 is the largest
safe integer; margin 7.8 ppm), the nat-cap is
`C_nat = 4800·ln 3/(ln 2)⁴ = 22844.6151…` (22,845 a valid round-up,
17 ppm), the bit-cap `C_bit = 4800·ln 3/(ln 2)³ = 15834.6806…` (15,835 a
valid round-up, 20 ppm). On the floor-10 regime the cap is LINEAR in
`log m` with NO log-d factor, and every deep `g ≡ 1` arrival certifies a
bank floor `log2(m_n) >= (d_{n+1} + 1)/15,835` — the certify branch with
all constants displayed. **Two transcription seams (print discipline for
any mint):** (i) the rounded additive constant `0.0335` and the range
"ALL `d <= 21,300·ln m`" are mutually inconsistent at printed precision
(under 0.0335 the crossover coefficient drops to `21299.89…`, short by
0.108) — print the additive constant exactly (`log log 2 + 2/5 =
0.03348707…`) or lower the range coefficient to 21,299; 0.0335 stays
safe only where it rounds a cap UP; (ii) "22,845·ln m = 15,835·log2 m"
is not an equality (`22845·ln 2 = 15834.947…`) — each rounding is
separately a valid cap. **The dependent faces split by sign and the
split is load-bearing:** the plus form (this route's arrival demand,
L591 (I.3) at `u = −m/(2^g−1)` reduced, same constants by `h(−x) =
h(x)`) has LTE face `v <= 2` exactly, and the general-gap degenerate
faces (`m = (2^g−1)·3^k`, `m·3^k = 2^g−1`) are all `<= 2` — so
`v >= 3` routes EVERY dependent face away and no
multiplicative-independence side condition rides the deep-tail display;
the minus-form (C.3) face `2 + v_2(d + r)` is unbounded and belongs to
the GAP calibration, never to the arrival demand. Battery-scale verdict:
since `H_m >= 2` always, the floor-10 regime covers ALL
`d <= 21300·ln 2 = 14,764` uniformly in `m` (14.8× the standing
battery's depth ceiling with no condition on the mantissa); exact
plus-form scan (odd `m ∈ [3, 2001]`, `m ≠ 3^k`, `d ∈ [1, 400]`): max
realized demand 19 at `(d, m) = (370, 647)` against cap ≈ 147,861 —
realized maxima sit four orders below the cap, which is why the cap
feeds the certify branch, never a direct kill. Yu's n-log form (L591
(B.2)–(B.3)) is four orders worse at two logs and is the only tool past
two constants.

The burst regime gains a second, exponential floor: the Ellison bound
`|2^j − 3^q| > 2.56^q/2` for `q > 12` (Rozier–Terracol arXiv:2502.00948
v5 Lemma B.1; primary carded, claims checked on
[[../library/ellison_1971_theorem_pillai/_index|the Ellison (1971) card]]
— W. J. Ellison, "On a Theorem of S. Sivasankaranarayana Pillai", Sém.
Théorie des Nombres de Bordeaux 1970–71, printed exposé n° 12, Numdam id
STNB_1970-1971____A10_0; the finite patch
independently re-verified exactly for `q = 13..3000`, tightest margin
1.165752 at `q = 17`). Primary-fidelity facts the citation must carry:
TWO theorems in the paper share the printed label "THEOREM 3" — cite
the `|2^x − 3^y| > 2^x·e^{−x/10}` statement on p. 12-05 (its own proof
closes "of theorem 2" [sic]; the p. 12-08 Theorem 3 is a Fel'dman-based
`ω(x) ≥ m^x·x^{−K}` law with an unspecified absolute constant,
superseded by L328); the printed theorem is conditioned on a 16-element
exceptional set S (max element 27) — the inhabited pole
`2^27 − 3^17 = 5077565` sits INSIDE S (printed in Ellison's own Remark
(a) as the largest exceptional value), and the printed theorem alone
gives Lemma B.1 at every `q >= 18` (both near-resonant exponents `j`
exceed 27 and `2^j·e^{−j/10} > 2.56^q/2`, recomputed exactly on the card
for `q = 18..3000` and true for every `q`, since `j > q·log₂3 − 1` gives
`2^j·e^{−j/10} > (3e^{−log₂3/10})^q/(2e^{−1/10})` with
`3e^{−log₂3/10} ≈ 2.5603 > 2.56` and `2e^{−1/10} < 2`) and at
`13 <= q <= 16` (`j <= 26`, outside S; exact computation), so the finite
patch is LOAD-BEARING exactly at the pole `q = 17`, where `j = 27 ∈ S`,
never belt-and-braces;
Rozier–Terracol's derivation is sound as printed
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
import optional for the floor).** Ellison's own proof template (the paper's
Lemma 4(b) best-approximation inequality plus the computed
continued-fraction certificate of `log 2/log 3` — partial quotients
`<= 700` to denominators `10^160` printed; extended to `10^550` per the paper's
Remark (b), whose appendix is lost from the only located scan) applies
to `F(D)` directly: for `q_n <= D < q_{n+1}` below a computed horizon,
`||D·log2 3|| >= 1/(q_n + q_{n+1}) >= 1/(2·(a_max + 2)·D)`, so a
certified CF of `log2 3` with max partial quotient `a_max` gives
`F(D) >= ln2/(2·(a_max + 2)·D)` for ALL `D` below the horizon —
polynomial (`1/D`) across the whole burst window instead of
exponentially decaying: at `D = 566` the certificate floor
(`≈ 8.7·10^{−7}` at `a_max <= 700`) sits ~33 orders above both envelope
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
family can be flattened to a constant, so the instrument supplies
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
machinery supplies rigidity (nonzero per-block cost, resonance exclusion,
recycling depth floors), never the GROWTH of `φ(Q)`, which must come
from the demand structure (Target B's ratchet); and archimedean measures
are blind to residues of dlogs mod the torus period — the dlog-residue
rigidity stays the named missing mathematics. Sanity-harness expectations: the record-margin separation
schedules must not fire (their `Q` stays bounded); the escape schedule
pays visibly (`Δ_n ≈ (L3−1)·n ≈ 0.195·Q_n`), as only integrality kills it.

## Bridge price (in order)

1. **The import row: LANDED.**
   [[theory/g1_tower/L591_linear_forms_import_row/_index|L591]] (tier read
   live) carries all three legs with carded primary sources — Matveev
   via DLR (A.1)–(A.4), Yu/de Weger CWI-65 (B.2)–(B.3),
   Bugeaud–Laurent 1996 Thm 3 (C.1)–(C.3) — with the degenerate-case
   ledger and this route's consumption surface named as interface C2
   ((I.3)–(I.4)). The quotation-at-minting law is satisfied at the row;
   the print-discipline seams above ride any consumer.
1b. **The Ellison import (the burst leg's one new source):** the
   primary is carded (facts above); what remains for a mint is
   the row itself carrying the two-Theorem-3 disambiguation and the
   load-bearing patch at `q = 17`, with the three-schedule
   evidence harness (silent on both record-margin separation schedules,
   visibly charging the escape schedule `d_n = n + 2`). The
   certified-CF floor above, once minted, makes this import OPTIONAL
   for the floor.
2. The dictionary mint (the ruler route's business).
3. The composition lemma (cap + telescope ⟹ trichotomy, Fragment A
   flagged, Target B) — claim-sized.
4. The burst gap — the door-opening work, to be attacked together with
   the adaptive-coset lane.

**No formal source for the caps.** A search by the names of the
results and of their authors through the source of the
[[../library/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|Lean
development that proves the Riemann hypothesis and the Riemann
hypothesis for Dirichlet L-functions, a large formal library with
2-adic tools]], at the cleanup commit its card names, found no lower
bound for linear forms in logarithms, archimedean or p-adic, no
effective irrationality measure, no Padé construction and no
finiteness theorem for S-unit equations; a search by name is not a
proof of absence. Its five theorems concern the zeros of the Riemann
zeta function and of Dirichlet L-functions and supply none of these.
L591's three legs therefore keep their carded library sources, and so
does every page that consumes the caps through L591. What the
development does prove on the 2-adic side is the discrete logarithm
behind the dictionary (outside the five accepted theorems, statements
read only), recorded as a formal counterpart on
[[research/g1_tower/shared_break_ledger_l428/routes/depth_dlog_ruler/_index|the
depth–dlog ruler]]; it caps nothing.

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

## Direct-source witnesses for the 2-adic caps, and the theta-side boundary (retrieval update)

**Report of facts (tier 0; retrieval, not verification; to be
reconciled against L591's carriers).** The p-adic cap family this
route consumes has direct-source citable statements, located and
cross-checked: (i) the first consequence of Yu's 2007 Main Theorem
(page 190;
[[../library/yu_2007_padic_logarithmic_forms_iii/_index|Forum Math. 19, 187–280; card claims checked for Section 1, Theorems I–II and Lemma 13.1's statement, proofs unread; publisher's PDF read]])
in rational form, with two carriers named for it —
Palojärvi–Seppälä, Int. J. Number Theory 19 (2023), 261–291
(arXiv:2107.00971), Theorem A.2, which in fact restates the second
consequence (see the card cautions below), and the Chim thesis (TU
Graz) Theorem 1.15 — prefactor `1.5315·10^{11}` at
`(n, d, p) = (2, 1, 2)`, no Kummer condition, `p = 2` admissible,
cap shape `n·C₀(n,d,p)·h₁h₂·log B` (`κ = 1`); (ii) Bugeaud–Laurent,
J. Number Theory 61 (1996), 311–342, Corollaries 1/2 (via the
agreeing transcriptions in
[[../library/pink_ziegler_2018_monatsh/theorem_2|Pink–Ziegler, Monatsh. Math. 185 (2018), arXiv:1604.04720v1, Theorem 2]]
and the same thesis): constant
`48/(log 2)⁴ = 207.95` at `p = 2` on rationals, cap
`≤ 207.95·h′(α₁)h′(α₂)·H²` (`κ = 2`, smallest constants at `n = 2`);
(iii) the degenerate ray (`m/m′ = ±3^t`) closes by the elementary
2-adic lifting-the-exponent identities (`v₂(3^s − 1) = 1` or
`2 + v₂(s)`; `v₂(3^s + 1) = 2` or `1`). Either print meets an
`o(a)`-cap interface on bounded-cofactor windows with explicit
constants. Card cautions on (i): the print carries the statement
itself on page 190, as the first of two consequences of the Main
Theorem given "for the purpose of illustration", free of the Main
Theorem's hypotheses (1.5), (1.15) and multiplicative independence (the
Main Theorem itself does not apply over Q at `p = 2`) and stated
without proof (its deduction from Theorem 3 is omitted, page 194);
`n·C₀(2,1,2) = 1.531517·10^{11}` from the printed formula, with `h₁, h₂`
the modified heights `max(h_0(α_j), 1/(16e²))` and
`B >= max(|b_1|, |b_2|, 3)` (1.18); `κ = 1` is this route's label for
the exponent of `log B`, not the print's κ of (1.2); Palojärvi–Seppälä's
Theorem A.2, read on the Yu (2007) card in that file's text layer only,
restates the second consequence (the Sharpening II form, `log T` in
place of `log B`, with a `δB/B_m` branch and prefactor
`(16e)^{2(m+1)} m^{3/2} (log 2m)²·p/(log p)²` on page 30), matching
the first only in the prefactor at `n = 2, p = 2`, so no agreement of
two transcriptions of the first consequence is established, and the
landed Palojärvi–Seppälä card records its main p-adic bound as unread
with Lemmas 4.2 and 5.1 claims checked; the
"Chim thesis (TU Graz)" is not held and is not the JNT paper. Card
cautions on (ii): the preprint transcribes only Bugeaud–Laurent's
Corollary 1, not Corollaries 1/2; `48/(log 2)⁴ = 207.9406… ≈ 207.94`,
the prefactor of its (10) at `p = 2, f = 1, D = 1`, so the `207.95`
above rounds up by about 0.01; the `H²` stands for the `B²` of its
(10)–(11), with `B` floored at 10; and "the same thesis" (the Chim
thesis) is not held.

**The theta-side boundary, priced exactly (a standing negative).**
Against the seed-value exclusion itself (`1 + 2M + Θ = 0` on the
exactly-linear ray) the whole Baker–Yu lane is cap-side only: the only
reduction handing the deficit to a two-monomial form is the truncation
pairing `v₂(3^{c_N} a_{N−1} + 1) = d₀ + N + 1`, and there the cofactor
height is FORCED two-sidedly to `h(a_{N−1}) ~ (log 3 − log 2)·D_{N−1}`
by positivity of the truncation integers plus the size bound — every
located cap then exceeds the forced demand at every stratum, uniformly
in `(d₀, M)`, and the failure survives even a conjecturally optimal
constant. Consequence, as a fence: a "global cofactor law" on
TRUNCATION approximants (`h(a_N) = o(N/log N)`) is REFUTED — any
future lead claiming one is dead on arrival; a lead must first change
the approximant family. The lane's marginal value is exactly the
bounded-cofactor, unbounded-exponent strata, as an effective finisher
behind whatever approximant supply the q-difference lane produces.
