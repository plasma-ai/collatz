---
name: wall/wallb/d1/L225_bs4_corridor_bar
desc: |
  L225 (the BS-4 corridor bar on R_A1): the corridor inequality
  max_{j<p} R_j > p^{5/6}/((4947/1000) x_0) on divergent orbits,
  replayed exactly from the value identity, value distinctness,
  and the packing cap; the value-minimal decade-staircase profile
  (marks p_k = p_0 10^k, depths t_k to 183) does NOT kill R_A1,
  while every fixed-scale truncation D3M dies at an explicit
  decade. Honest open face: the CORRIDOR BAND. Kill-only gate.
  Map: T with Syracuse prefixes, q = 3.
tags: []
sources: []
id: L225
statement: |
  q = 3 throughout; T is the 2-branch map, and corridor prefixes
  are read in the Syracuse frame (odd points; S_j = total halvings
  through odd step j; the shared tools package fixes the map
  definitions). R_j := 3^j / 2^{S_j} is the exact rational
  division-depth object — never a real number; every committed
  sign decision is an integer or exact-Fraction comparison. R_A1
  and D3 are the candidate of L194 (this lane's definitional row).
  (A) CORRIDOR INEQUALITY (replayed, exact): on every divergent
  positive orbit, max_{j < p} R_j > p^{5/6} / ((4947/1000) x_0)
  for every p. The proof consumes three in-tree rows — the
  renormalized value identity (L92: y_p = x_0 + (1/3)
  sum_{j<p} 1/R_j, exact, y strictly increasing), the value-repeat
  dichotomy (L29: non-eventually-periodic positive orbits have
  pairwise-distinct odd values), and the packing cap (L63(ii):
  P_p = y_p/x_0 <= e^{1/2} p^{1/6}) — with the rational enclosure
  3 e^{1/2} < 4947/1000 certified by 1649^2 = 2719201 and
  e < 2719201/10^6 (exact partial sums plus tail bound, Fractions
  only). COROLLARY (value floor, x_0-free): on every divergent
  positive orbit, max_{j < p} x_j > p^{5/6} / (4947/1000), since
  R_j <= x_j / x_0 by y-monotonicity. W-capped schedules
  (R_j <= 6^W) contradict the corridor at the explicit integer
  point PSTAR := the least p with (6^W c x_0)^6 <= p^5, and not
  before (e.g. x_0 = 27, W = 2: PSTAR = 26207), so bounded
  division depth is impossible on divergent orbits.
  (B) THE PROFILE (family convention; no spliced orbit claimed):
  the value-minimal corridor-meeting decade staircase AT DECADE
  SAMPLING — the claim is mark-wise, at the marks p_k, never
  pointwise inside decades. Cadence d_k = min{d : 2^{6d} >=
  10^{5k}} (the 10^{5/6}-per-decade demand in integer bits,
  increments in {2, 3}), anchor depths t_k = 30 + d_k up to
  t_55 = 183, marks p_k = p_0 10^k with p_0 = max{p : p^5 <=
  ((4947/1000) 2^30)^6} = 468047722515; members
  x = 2^{t_k}(2w + 1) - 1 on grids to 187 bits. Minimality is
  itself proved: by the value-floor corollary ANY corridor-meeting
  shape has max x_j > p^{5/6}/(4947/1000), and this profile
  realizes those minimal peaks within 2 bits at every decade mark.
  (C) VERDICT — NOT KILLED (exact exhibits): (1) every sampled
  excursion climb on the profile is all-ones tail-quiet with
  Delta D3 = -3K exactly, and the window response
  24 Delta log2 x + 5 Delta D3 is negative (tail-quietness is
  VERIFIED member-by-member; the reading that exponential spacing
  with logarithmic depth growth forces tail-quietness in general
  is interpretive, not claimed); (2) soundness intact: on corridor
  members, every sampled certified-descent pd window (ledger
  criterion < 0) has response < 0; (3) THE GATE HAS TEETH: the
  fixed-scale truncation D3M (v_2 data read only to scale M) goes
  FLAT on every deep-in-climb step once t_k > M + 8 — increment
  vector CONSTANT in (t, w), exactly the constancy the kill
  program's LP consumes — so EVERY fixed-M truncation is killed by
  the corridor profile at an explicit decade k(M) (kill table:
  M = 8 and 16 die at k = 0; M = 32 dies at k = 4, t_k = 42).
  R_A1's unbounded-scale reading (Delta D3 = -3 per climb step,
  varying with t_k) is what escapes: increment-vector
  NON-constancy visible in corridor terrain, matching the
  admission-bar exhibit.
  (D) THE HONEST FACE — the CORRIDOR BAND: the profile's
  divergence-consistent statistics sit strictly above the cascade
  horn. Ledger funding at the profile's density ceil(N/L3)/N with
  depth increment +3 per decade is ALLOWED (criterion >= 0 on the
  N-grid); funding at density 1/2 is certified DESCENT
  (criterion < 0); and the corridor cadence violates the
  delta = 1/2 cascade rate floor — the true floor is
  (8/5)(1 - (1/2) log2(10/3)), certified > 1/5 by the L142
  quarter-bit wedge 10^4 < 3^4 2^7 (log2(10/3) < 7/4), with
  5 d_k < p_k from k = 1 on. The corridor-extremal shape therefore
  lives at densities in (delta*_3, ~1/L3] with checkpoint-depth
  cadence Theta(log p), OUTSIDE the cascade horn's hypothesis
  (density < delta*_3): the cascade dichotomy LOCALIZES and does
  not contradict it. NAMED OPEN FACE: the corridor band — the
  divergence-side object R_A1's ledger must confront lives there,
  not in the cascade band. NO claim that the band is realizable or
  empty is made — that is the open face.
  NECESSARY-ONLY RIDER (verbatim, binding): "twin-agreeing
  terrain, can only KILL never admit -- the all-ones +K(L3-1) bar
  remains the admission test."
  CAPS LOUD: prefix lengths 200/250/140 odd steps; schedule
  sampled at k in {0, 1, 2, 27, 55}; w in {0, 1, 5} for climb
  legs, {0, 3} for truncation legs; the soundness sweep runs on
  t = 36 members; N-grid {60, 240, 960, 1920}. A fence-bounded
  "not found" is a fence datum. Everything at q = 3. Every
  quantitative leg above is machine-checked in exact arithmetic by
  this claim's evidence [map: T / Syracuse prefixes, q = 3]
status: proved
tier: 0
depends_on: []
created: 2026-07-24T01:33:10Z
updated: 2026-07-28T10:49:50Z
---

# wall/wallb/d1/L225_bs4_corridor_bar

[[wall/wallb/d1/_index|..]]

[[wall/wallb/d1/L225_bs4_corridor_bar/_proof|_proof]]: Proof of L225: the
corridor inequality from the value identity, value distinctness, and the packing
cap with the exact e-enclosure; the value-floor corollary and profile
minimality; the decade-staircase construction; the NOT-KILLED verdict legs; the
truncation-kill mechanism (the gate's teeth); and the band confrontation
arithmetic that names the corridor band.

[[wall/wallb/d1/L225_bs4_corridor_bar/doors/_index|doors/]]: Doors of L225: the
corridor band (open) — the density-depth regime (delta*_3, ~1/L3] x Theta(log p)
cadence outside the cascade horn where the divergence-side confrontation with
R_A1's ledger lives; neither realizability nor emptiness is decided.

[[wall/wallb/d1/L225_bs4_corridor_bar/evidence/_index|evidence/]]: Machine
evidence for L225: the exact e-enclosure (CB1), the corridor-inequality replay
legs A1–A5 on prefixes of 27, 703, and a ~2^181 member (with the A4 W-cap
contradiction point), and the profile legs B1–B5 — staircase exactness with
p0 = 468047722515 and t_55 = 183, tail-quiet climbs, truncation kills, band
certificates, and a 382-window soundness sweep. Exact integers and Fractions in
every verdict path.

[[wall/wallb/d1/L225_bs4_corridor_bar/leads/_index|leads/]]: The claim's lead
folder: RRW band pricing, the Kontorovich-Lagarias large-deviations rate
function read against the corridor band's realizability-or-emptiness face. One
directory per idea.

***

**Significance.** The second pre-gate of the door-1 survivor tranche:
before the candidate's validity theory is priced, R_A1 must survive the
corridor — the extremal excursion demand that the corpus's divergence
bounds impose on every divergent orbit. The corridor inequality itself
is a theorem on proved inputs (the value identity, value distinctness,
the packing cap), so the profile built from it is not a data fit but the
value-minimal shape any divergent orbit must dominate mark-wise. The row
delivers three things at once: the bar verdict (R_A1 is not killed by
corridor terrain), the mechanism verdict (every fixed-scale truncation
of R_A1 IS killed there, so the gate genuinely separates — the escape
coordinate is exactly the unbounded-scale reading that exits the kill
class on the admission-bar row
[[wall/wallb/d1/L194_ra1_admission_bar/_index|L194]]), and the honest
face (the corridor band, the density-depth regime where the real
divergence-side confrontation lives). The band placement squares with
the cascade-or-descend dichotomy
[[wall/wallb/d1/L242_cascade_or_descend/_index|L242]]: the horn's
hypothesis is density below delta*_3, the corridor lives above it — the
dichotomy localizes the cascade face and this row names what sits
outside it.

**Conventions.** Corridor prefixes are read in the Syracuse frame; k_p =
p there, so the packing cap applies with exponent p directly. R_j is
kept as an exact rational (the renormalized-value discipline: the
division-depth exponent is never used as a real number). "Response" of a
window is the sign of 24 Delta log2 x + 5 Delta D3, decided by the exact
integer comparison x_K^24 2^(5 Delta D3) vs x_0^24. D3 and R_A1 are
L194's objects, evaluated under the certified stopping rule that fails
loud at its cap. The corridor constant 4947/1000 is the rational
enclosure of 3 e^{1/2}; both e-bounds are exact-Fraction certificates.
L92, L29, L63(ii), and the L142 wedge are cited as bare ids (their
homes are other lanes); the BS-4 reference profile rows
[[g2_divergence/b1/L189_regime1_window_discrepancy/_index|L189]] and
[[g2_divergence/b1/L192_bs4_excursion_profile/_index|L192]]
are consumed kill-only, as the reference shape of a gate that can only
kill — nothing in this row's verdict rides on their tiers.

**Scope.** The profile claim is mark-wise — the staircase meets the
corridor demand AT its decade marks p_k, within 2 bits of the proved
minimum. It provably does NOT dominate pointwise inside decades: the
within-2-bits minimality forces (2^{t_k} c)^6 < 2^12 p_k^5 while
p_{k+1}^5 = 10^5 p_k^5 and 4096 < 10^5, with exact crossing at
p = 5675421495475 — a refinement recorded on the lane's
staircase-refinement companion (old working alias wallb_d1_9, a
hold-file record with no claim id), which explicitly does not demote
this row. Any restatement that drifts the claim pointwise is wrong. The
bar is necessary-only (the rider above is binding): corridor terrain is
twin-agreeing, so surviving it admits nothing — admission is the
all-ones +K(L3 - 1) bar of L194. No realizability or emptiness of the
corridor band is claimed. All caps are as stated; q = 3.

**Area frame.** [[wall/_index|The wall chapter's sign law prices this
gate: corridor terrain is twin-agreeing, so the bar can only kill —
every fixed-scale truncation dies on it while the candidate's
unbounded-scale read survives, and survival admits nothing beyond what
the admission bar already paid]].

**Standing.** Proved as stated (see [_proof.md](_proof.md)): part (A) is
an unconditional theorem assembled from the three cited rows with the
enclosure certificate; parts (B)-(D) are exact machine exhibits on the
committed profile, all re-derived and re-run by this claim folder's
evidence (44 executed checks full, 42 quick, exit 0 both; the soundness
sweep here covers 382 certified-descent windows, a superset of the
historical artifact's 197-window sample). Two dated records are part of
this row's surface. First, at its original filing the reference-profile
source bytes were not yet in the tree: the profile-table comparison was
deferred under a loud pending rider, and that rider was later
discharged by the staircase-refinement companion's
profile-table leg against verified bytes — the deferred comparison is
closed, and the mark-wise reading hazard above is that record's other
yield. Second, the verification channel (stated so successors can price
it): this row was never subjected to an adversarial batch verification;
its promotion rests on a fresh-context re-verification
that re-derived the corridor inequality end-to-end from the cited
Tier-1 inputs, re-derived the band constants and the truncation-kill
mechanism, re-ran the machine leg exactly, and failed to refute the
row; a second confirmation exists only as a recorded attestation with
no separate artifact filed — demandable per its own terms — and nothing
stronger than that dual record is implied. The open face is the door:
the corridor band.

## Roadmap

- [x] Proved as stated: the corridor inequality is an unconditional
  theorem on three cited rows with the exact e-enclosure, and the
  profile, verdict, and truncation-kill legs are exact machine
  exhibits (44 checks full, 42 quick, exit 0 both).
- [x] Tier 0 with the channel disclosed: promotion rests on a
  fresh-context re-verification (corridor inequality re-derived
  end-to-end, machine leg re-run) plus a recorded attestation with
  no separate artifact — no adversarial batch verification has run.
- [x] The gate has teeth: every fixed-scale truncation D3M dies at
  an explicit decade while R_A1's unbounded-scale reading escapes;
  the pending profile-table rider is discharged by the
  staircase-refinement companion.
- [ ] The corridor band —
  [[wall/wallb/d1/L225_bs4_corridor_bar/doors/corridor_band/_index|corridor_band]]
  — neither realizability nor emptiness of the density-depth regime (delta*_3,
  ~1/L3] x Theta(log p) is decided.

**Next:**
1. Attack the band from the emptiness side: no integral orbit
   sustains band statistics — combined with the cascade face and the
   descent face this closes the divergence side of the lane.
2. Or sharpen the wall from the realizability side: an integral
   orbit family, or a proved combinatorial shape at integral scale,
   occupying the band.
3. Read the band against the end-to-end map's top-density horn — the
   same confrontation named from the amortization side.
