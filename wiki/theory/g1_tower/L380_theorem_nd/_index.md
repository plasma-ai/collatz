---
name: theory/g1_tower/L380_theorem_nd
desc: |
  L380 (THEOREM ND + the (v,m) price atlas + twin rigidity): the
  deep-top pricing band. ND: 861 A_2 > 285 O at every qualifying plus
  anchor pair with NO Dd condition, by repay crossing + the capped
  arrival premium, margin 46/15 bits. The price atlas
  kills deep-top sectors 7-fold (DL+ linear price, PN break-price law,
  exchange-rate form, exhaustive box walks). Twin all-tight rigidity:
  the 5-cycle is the only twin all-tight deep-top cycle, by one
  integer line. Proved; map: T (plus) / T_- (twin).
tags: []
sources: []
id: L380
statement: |
  Plus lane on the shortcut map T (T(x) = (3x+1)/2 at odd x, x/2 at
  even x); depth v(x) = v_2(x+1), y = x + 1 = 2^v m with m odd;
  potential Phi(x) = x^24 2^{15 v(x)}. An odd orbit point x_j != 1 is
  pd if 3 v(x_{j+i}) - 2 i <= 3 v(x_j) for every i >= 1 with x_{j+i}
  odd; the window of an orbit reaching 1 is the set of its pd indices
  up to the first Phi-maximizing pd index; anchors are the suffix-min
  attainers of Phi over the window. Over a stretch [s, q): O, E = odd
  and even step counts; each even step has arrival depth v' = v of the
  arrived point; E_0, E_1, N_2 count arrivals with v' = 0, 1, >= 2;
  A_2 = sum of v' over deep (v' >= 2) arrivals; Dd = v(x_s) - v(x_q).
  THEOREM ND: for anchors s < q of one plus window with every orbit
  point of [s, q] at least 13, 861 A_2 > 285 O (i.e. A_2/O > 95/287),
  with no Dd condition. Corollaries: ND-1 (at least 95/287 of all odd
  steps between anchors are deep-funded in mass at every pair); ND-2
  (under the gated integer form 2^{65 O} m_s^41 >= m_q^41, a headroom
  rebuild of DH bits costs deep mass A_2 > (779/3731) DH); ND-3 (every
  plus anchor pair contains a deep arrival). Worst LP corner margin
  46/15 bits at (Dd, N_2, E_0) = (1, 1, 0); realized anchor pairs with
  Dd = 4..8 exist (backward-CRT construction; tightest witness
  x_0 = 48314527 with A_2 = 8 exactly at the crossing floor). Twin
  lane (T_-(x) = (3x-1)/2, v = v_2(x-1)): the naked rate
  41 A_2 > 17 O holds per-pair for Dd <= 2 only; the surviving corner
  8 (E_0 + N_2) <= 3 Dd is priced at the 65 - 41 log2 3 certificate
  slack, not killed, and is realized (scope sharpness witness
  x_0 = 25104713858611985: qualifying consecutive twin anchors
  (0, 25), counters (17, 0, 7, 1, 7), Dd = 3, naked rate
  287 <= 289 violated). THE (v,m) PRICE ATLAS: deep-top start sectors
  (v >= 2) carry proved dead regions by at least seven mechanisms,
  including THEOREM DL+ (every plus deep-top tight mantissa return
  with D <= 10^100 has D > 10^4 (x+1)/3290268, so every sector with
  x + 1 >= 2^341 is dead through the fence — tight-only AND fenced,
  both qualifiers essential), the PN break-price law
  (E_0 > (log2 3 - 3/2) A_2 > A_2/12 across breaks), the sector
  exchange-rate form 24 A_2 > 41 dH + 65 dv + taxes, and exhaustive
  walks (the B(64,22) box: 132,120,576 states, zero in-box cycles).
  TWIN ALL-TIGHT RIGIDITY: the 5-cycle through x = 5 (cell
  (v, m) = (2, 1)) is the ONLY twin all-tight deep-top cycle and the
  plus lane has none, reduced to one integer line: per tight hop
  2^{g_sigma} = (3^d m + sigma)/(2^{d+1} m); plus case
  3^d m + 1 > 2^{d+1} m at every d >= 2; twin case
  (3^d - 2^{d+1}) m >= 1 with equality iff (d, m) = (2, 1).
  [map: T (plus), T_- (twin)]
status: proved
tier: 0
depends_on: [L332, L376, L379]
created: 2026-07-23T22:10:00Z
updated: 2026-10-07T22:40:08Z
---

# theory/g1_tower/L380_theorem_nd

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L380_theorem_nd/_proof|_proof]]: Proof of L380: the exact step identities and V-0 proved inline, the
one consumed climb input stated exactly, LEMMA ND-A (repay
crossing), LEMMA ND-B (the capped arrival premium) with the strong
P_up certificate, the endpoint bracket, the exact-rational LP kill
with both margin identities and the Dd <= 0 completion, the twin
transport and corner pricing, and the E-7 twin-rigidity proof.

[[theory/g1_tower/L380_theorem_nd/atlas|atlas]]: The (v,m) price atlas of L380: the seven mechanisms that kill
deep-top start sectors, with their constants and per-mechanism
warrant; the two decisive exhaustive computations; the erratum and
record-of-record history; and the survivor face every mechanism
leaves alive.

[[theory/g1_tower/L380_theorem_nd/evidence/_index|evidence/]]: Machine evidence for L380: the certificate battery and the strong
P_up form, the exact-Fraction LP assembly with both margin
identities, real-orbit anchor-pair batteries under the pd
convention (V-0, ledger, bracket, climb input, ND-A/ND-B, ND,
X-2' at every pair), the recorded gap-regime witness, the E-7
equality scan, the exhaustive deep-top box walk, the twin
V <= 600 census, the three twin Dd = 3 scope witnesses, and the
atlas spot certificates.

***

**Significance.** This claim prices the deep-top face of the plus
lane — the regime where anchors carry depth v >= 2 — and closes the
naked-demand-rate gap that the earlier record's verifier had left
open at anchor-pair depth drops Dd >= 4. The mechanism is a
completion pair: LEMMA ND-A (repay crossing) shows a depth-dropping
anchor pair cannot avoid crossing its repay point, planting one deep
arrival of depth >= ceil((5d - 2)/3); LEMMA ND-B (eps supply) shows
the +1's arrival premium — the unique positive term of the exact
per-step potential ledger — is geometrically capped at < 35/3 bits
per deep arrival. A violating pair would need an E_1 payroll the
premium cannot fund; the exact-rational LP assembly kills every case
with 46/15 bits to spare. The +1 enters precisely as eps positivity:
the plus corner dies because its only funding source is positive and
capped, while the twin corner needs no funding and survives as a
priced sliver — the per-pair twin rate stands only for Dd <= 2, and
the corner beyond is the
[doors/twin_dd3_corner](../../../research/g1_tower/theorem_nd_l380/doors/twin_dd3_corner/_index.md) door. On
the sector side, the price atlas kills deep-top start sectors seven
ways over; what every mechanism leaves alive is the same survivor
face — the eps-funded arrival-mantissa integrality residual, the
[doors/integrality_residual](../../../research/g1_tower/theorem_nd_l380/doors/integrality_residual/_index.md)
door. Twin all-tight rigidity closes the all-tight cycle inventory
outright: one integer line proves the 5-cycle unique (twin) and the
plus inventory empty, consuming the hop identity of
[[theory/g1_tower/L379_break_rewrite_dissolved/_index|L379]].

**Pages.** [_proof.md](_proof.md) carries the exact step identities
and V-0 (proved inline), the single consumed climb input, LEMMA
ND-A, LEMMA ND-B with the strong P_up certificate, the LP assembly
with both margin identities, the Dd <= 0 completion, the twin
transport and corner pricing, and the E-7 rigidity proof.
[atlas.md](atlas.md) carries the seven atlas mechanisms with their
constants, the two decisive exhaustive computations, the erratum and
record-of-record history, and the survivor-face description.

**How to verify.** The proof is elementary given the one named
input; the load is in the exact-rational assembly and the
computations. `evidence/main.py` re-derives the certificate battery
(3^41 brackets, the 14^24 bridge, the 20^24 climb-descent
certificate, the strong P_up^72 < 2^35 form with 2^34 sharpness),
re-runs the LP assembly in exact Fractions (corner margins 46/15 and
1819/285, the -9 collapse, the c_A brackets 576/95 and 744/95, the
Dd <= 0 completion constants), harvests anchor pairs from real
T-orbits under the stated pd/suffix-min convention and checks V-0,
the ledger, the endpoint bracket, the climb input, ND-A and ND-B leg
structure, and THEOREM ND at every plus pair, verifies the tightest
recorded gap-regime witness x_0 = 48314527 step by step, proves the
E-7 line's equality case and walks the deep-top box exhaustively
(B(40,18) by default, the recorded B(64,22) under --full, B(28,14)
under --quick), re-runs the break-inclusive twin
census to V <= 600 (exactly the 5-cycle and the 17-cycle, the
latter with 7 odd / 4 even steps, N = 11 = floor(7 log2 3)), and
walks the three twin Dd = 3 scope witnesses end to end
(x_0 = 25104713858611985 and its class siblings x_0 + 2^57,
x_0 + 3 2^57: consecutive qualifying twin anchors (0, 25), counters
(17, 0, 7, 1, 7), the naked rate violated inside the priced
corner), and
checks the atlas spot constants (3290268 = 228 * 14431, the 2^341
fence-death compare and its 2^340 sharpness, the PN bracket, the
247 = through-depth-96 density sum against its through-depth-21
prefix 55, the 3-adic sheet exclusion). Exact integer and Fraction
arithmetic throughout; negative controls with teeth.

**Current standing.** Proved, author-recorded at tier 0, with one
consumed input: the climb
bound C_s >= 3 d - 4 (the beyond-climb discounted depth at a window
anchor of depth d >= 2, all points >= 13) is stated exactly in
_proof.md sec 2 and consumed as the wall band's climb theorem —
discharged consumed-as-stated by
[[theory/wall/wallb/connector/L332_theorem_aw_anchored_depth_law/_index|L332]]
(tier 0 in the live ledger; it read tier 1 until it was lowered on
2026-09-18), whose THEOREM AW clause (ii) gives 3d - 5 < C_p <= 3d at
a K-local anchor of depth d >= 2 with x_p >= 13, exactly the
consumed bound (C_p is an attained sup of integers, so the strict
form is C_p >= 3d - 4) — and
machine-checked here at every harvested Dd >= 1 anchor pair. The
demand-form input the source chain also consumed is eliminated: a
short Dd <= 0 completion (_proof.md sec 6, a repair recorded there)
closes those cases from the ledger alone. In the earlier record
this row survived multiple refutation-charged adversarial passes
(one display erratum found and repaired) and an additional
independent pass at full re-run depth; no report, grade or
verification record of any of them is retained in this repository,
so they warrant no tier and the claim rests on this tree's proofs
and author evidence; the
correction items that pass and the census fence-posts imposed — the
DL+ double qualifier, the honest crossing-derivation count, the E1
density label, the twin record-of-record ruling — are carried as
standing fact in [atlas.md](atlas.md) sec 5 and _proof.md sec 7. The
twin scope is deliberate: per-pair the twin naked rate is proved for
Dd <= 2 only, and the recorded witness x_0 = 25104713858611985 —
walked end to end in `evidence/main.py` with its two class
siblings — realizes a Dd = 3 twin violation inside the priced
corner, so the restriction is sharp, not an artifact.

**Dependency roles.**
[[theory/g1_tower/L376_no_u1_return_pw/_index|L376 supplies the fenced PW
measure used by the atlas's DL+ tight-mantissa-return kill]].

**Area frame.** [[theory/g1_tower/_index|The g1_tower chapter frames this
claim as the deep-top line: the pricing band that closes the ND front,
carries the (v, m) price atlas's dead sectors, and pins twin all-tight
rigidity]].

**Scope note.** The deep-horn demand ledger's deep-top pricing share
is this page's content; its ladder share lands with
[[theory/wall/wallb/connector/L334_theorem_dl_deep_horn_ladder/_index|L334]].
Theorem AM-3 (the 3-adic arrival-mantissa lock) is filed whole in
the wall band as
[[theory/wall/wallb/connector/L402_am3_arrival_lock/_index|L402, the row
of record for the AM-3 lock]] — the row of record for that
mathematics is the wall's, not this page's. There only clause (i),
word-determination, is proved (tier 0); clauses (ii)--(iv) are open.

## Roadmap

- [x] Proved, author-recorded at tier 0: THEOREM ND with no Dd
  condition at margin 46/15 bits; the one consumed climb input
  discharged consumed-as-stated by L332; evidence green with negative
  controls.
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  paths and date, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the earlier passes this card recounts as history left none.
- [x] Twin all-tight rigidity closed outright: the 5-cycle unique on
  the twin lane, the plus inventory empty, by one integer line.
- [x] The twin per-pair scope Dd <= 2 is sharp, not an artifact: the
  recorded Dd = 3 witness realizes a naked-rate violation inside the
  priced corner.
- [ ]
  [[research/g1_tower/theorem_nd_l380/doors/integrality_residual/_index|integrality_residual]]
  — the eps-funded arrival-mantissa integrality residual, the one survivor face
  every atlas mechanism leaves alive.
- [ ] [[research/g1_tower/theorem_nd_l380/doors/twin_dd3_corner/_index|twin_dd3_corner]]
  — the twin naked rate beyond Dd <= 2, priced at the
  65 - 41 log2 3 certificate slack.

**Next:**

1. Attack the integrality residual: general-cycle closure on the
   deep top routes through it, and ND's rate bound plus DL+'s linear
   price are the standing instruments.
2. Treat the twin corner as a true wall at Dd = 3: the recorded
   witness already violates the per-pair naked rate there, so a
   per-pair rate can hold only on a part of the corner that excludes
   it; a sign-blind closure would sharpen past the 17-cycle's margin,
   so any honest closure must consume the twin sign.

## Research

Approaches and exploratory work concerning L380 are collected in
[[research/g1_tower/theorem_nd_l380/_index|its research collection]].
