---
name: g0_cycles/L188_ostrowski_anchor_dichotomy
desc: |
  L188 (Ostrowski anchor dichotomy): every b with above-side margin
  delta(b) < 1/2 has an odd Ostrowski anchor -- equivalently
  delta > 1/2 for every even-anchored b -- and, sharper, per-anchor
  floors F(m) and even-site floors phi(i), each exactly attained by
  convergent-difference witnesses, assemble into the sharp support
  theorem eps5(mLo, Mc) parametrizing L187 across the certified
  ladder. Proved; margin convention delta(x) = ceil(x theta) -
  x theta, theta = log2 3.
tags: []
sources: []
id: L188
statement: |
  Let theta = log2 3 with continued-fraction terms a_j, convergents
  p_j/q_j, beta_j = |q_j theta - p_j|, margin convention delta(x) =
  ceil(x theta) - x theta; fix a cap Mc within the certified ladder,
  M1/M2 the largest odd/even index <= Mc - 1. Dichotomy (the consumed
  surface): every b in [1, q_Mc) with delta(b) < 1/2 has an ODD
  Ostrowski anchor (lowest nonzero digit index) -- equivalently
  delta(b) > 1/2 for every even-anchored b; the even-anchor floor
  splits by case, E(b) >= beta_{m+1} + beta_{M1+1} for even anchor
  m <= M1 - 1 and E(b) >= beta_{M2} (exactly attained) at m = M2 >
  M1. Support theorem: with anchor floors F(m) = beta_{m+1} +
  beta_{M2+1} (m <= M2 - 1), F(M1) = beta_{M1} when M1 > M2 (even
  caps; at odd caps M1 <= M2 - 1 and the general formula already
  covers M1), and even-site floors
  phi(i), each exactly attained by explicit convergent-difference
  witnesses, every b with delta(b) < eps5(mLo, Mc) =
  min(F(mLo - 2), min over live even sites of phi(i)) has support in
  the odd band {mLo, ..., M1} with exactly additive margin, and
  conversely; the bar is exactly sharp.
status: proved
tier: 1
depends_on: []
created: 2026-07-23T16:21:07Z
updated: 2026-07-28T10:29:29Z
---

# g0_cycles/L188_ostrowski_anchor_dichotomy

[[g0_cycles/_index|..]]

[[g0_cycles/L188_ostrowski_anchor_dichotomy/_proof|_proof]]: Proof of L188 in
five parts: window lemma W, two-case even-anchor exclusion A, anchor floors F
with convergent-difference witnesses, even-site floors Ev (cases CA/CB), and the
support theorem S with the exactly sharp bar eps5(mLo, Mc); the (19, 22)
instance re-proves L187.

[[g0_cycles/L188_ostrowski_anchor_dichotomy/doors/_index|doors/]]: Doors of
L188: two dormant programs -- extending floors and witnesses past the certified
202-term ladder, and the unwritten below-side mirror theory (even anchors,
mirrored witnesses) -- and the open Christoffel-cone route, which reads the
residual +1-cycle class as digit-band cells in this claim's coordinates.

[[g0_cycles/L188_ostrowski_anchor_dichotomy/evidence/_index|evidence/]]: Machine
evidence for L188: exact certified ladder to 202 terms, every anchor and
even-site floor with its witness verified as an integer form identity across the
cap table, the two-case-split necessity exhibit at cap 9, the (19, 22)
regression onto L187's threshold, exhaustive dichotomy/floor/support scans of
every b at caps 9, 10, 12, the 26-hit two-sided rung-15601 window census (both
rays), and the R*-pilot at cap Mc = 23 (delta(R*) = F(21) exactly, below the
1e-9 bar; window singleton).

[[g0_cycles/L188_ostrowski_anchor_dichotomy/leads/_index|leads/]]:
Leads of L188: the parity-split mirror -- L217's geography
companion already realizes the unwritten below-side theory's
skeleton empirically (sign covariance as a CF parity split, first
entrances three-distance-forced onto the record rays, 49/49
sign-twin pairs resolved), the same rays this claim's two-sided
rung-15601 census exhibits: a ready skeleton for the even-anchor
floor/witness theory.

***

**Significance.** Where [[g0_cycles/L187_rung_sum_completeness/_index|L187]]
classifies one instance -- the sub-eps* hits below q_22 -- this claim is the
scale law: what forcing near-collisions of 2^n and 3^k costs at every depth
of the continued-fraction ladder of theta = log2 3. The dichotomy (odd
anchors only, below margin 1/2) is the consumed surface for rung-word
counting; the floors are the quantitative content. The anchor side decays
like beta_{m+1} ~ 1/q_{m+2}: forcing the anchor above rung m costs a bar
below F(m), and the certified bar-vs-depth curve runs the full ladder (caps
up to 200, q_Mc up to ~1e95). The even side is cap-scale: generically the
top even sites are live, so gamma_even ~ beta_{M2} + beta_{M2+1}, and bars
above it admit even-contaminated near-misses. The pure-odd regime of L187
is thereby exposed as a continued-fraction coincidence of the (19, 22)
instance -- the band's only even site i = 20 dies in case CA because
a_21 = 1 and in case CB because 17 < mLo = 19. The support theorem at
(19, 22) re-proves L187 and sharpens its sharpness: eps* is exactly
attained by the floor witness q_21 - q_18. Rung-word translation: for a
rung word at (n, k), delta(k) < eps iff D = 2^n - 3^k < 3^k (2^eps - 1);
the factor ln 2 separates this log2 margin from the natural-log margin
convention.

**The dependency on L187** is as regression target only -- the support
theorem at (19, 22) re-proves it; nothing here consumes it as a premise.

**A prospective consumer in the zeta lane.**
[[g2_divergence/zeta/L270_ef_reduction_window_landing/doors/f_bound_deep_regime/_index|L270's
f_bound_deep_regime door]] demands a convergent-gap bound on the
near-critical cells of log2 3 -- cells where 3^k approaches 2^A --
consumed through L270's citable interface as truncation control for
the realization zeta; within the certified ladder, this claim's
exactly attained anchor floors F(m) are certified per-k margin floors
for exactly those approaches on the above side (2^n barely clearing
3^k). The cells are two-sided, so a consumer taking this route would
be the first to need the mirror theory of the dormant
[[g0_cycles/L188_ostrowski_anchor_dichotomy/doors/below_side_margins/_index|below_side_margins]]
door. No consumption is recorded; the edge asserts navigation only.

**Honesty: the even-anchor floor is two-case.** A single-case display
("even anchor m forces E(b) >= beta_{m+1} + beta_{M1+1}") is refuted as
stated: at odd caps the top even anchor m = M2 > M1 has no odd site above
it, the derivation would reference a nonexistent digit, and the bare
convergent b = q_{M2} attains E = beta_{M2} strictly below that display
(cap 9: b = q_8 = 665). The correct floor at m = M2 > M1 is
E >= beta_{M2}, exactly attained. The consumed conclusion -- delta > 1/2
for every even-anchored b -- is unaffected by the split; the evidence
verifies both the failure of the single-case display and the two-case
repair exhaustively at small caps.

**How to verify.** [_proof.md](_proof.md) carries the five parts: window
lemma W (max E = beta_1 - beta_{M2+1} < 1/2, killing the wrap branch),
even-anchor exclusion A (two-case), anchor floors F with attaining
witnesses b_F(m) = q_{M2+1} - q_{m+1}, even-site floors Ev (cases CA/CB
with witnesses), and the support theorem S. `evidence/main.py`
recomputes the ladder exactly (certified log2-3 enclosures, 62 terms
quick / 202 full), verifies every floor and witness as an integer form
identity across the cap table, and scans EVERY b at caps 9 and 10 (12 in
full mode) exhaustively: the dichotomy over every b, then floors, exact
per-class attainment, and the support theorem's hit-set equality
including the empty undercut regime on the sub-half (odd-anchor) side;
the even-anchor E-floors of part A are certified as form identities
with attaining witnesses, not by the scan loop. Two census legs run
the theory in vivo at scale: the complete two-sided window census at
the rung q_9 = 15601 (half-width 12,000, bar 1/1000 — exactly 26
hits: the rung, 15 left hits on the q_8-reflection ray with the
reflection identity verified per hit, 10 right hits at offsets
306 + 665 t, t = 8..17, on the q_7 + t q_8 ray with additive
margins), and the R*-pilot at cap Mc = 23: R* = q_21 + q_22 =
72,057,431,991 = q_23 - q_22 is exactly the cap-23 anchor-floor
witness b_F(21), so delta(R*) = F(21) = beta_22 + beta_23 as an
exact form identity, certified below the 1e-9 bar, and the window
census [R* - 10^6, R* + 10^6] (inside [1, q_23), beyond any cap-22
domain) returns exactly one hit — R* itself.

**Standing.** Proved. Scope: above-side margins only; caps within the
certified ladder only (deeper caps need a deeper certified ladder run --
see the doors). The claim neither implies nor conflicts with the record
sequence of delta (a convergent/semiconvergent ladder classification) and
says nothing about rung words' two-adic structure; those live on other
claims of the area. The census legs pin the theory at two scales: the
26-hit rung-15601 window structure (both rays exactly the predicted
convergent combinations) and the R* singleton, whose margin is not
merely measured but IS a cap-23 anchor floor — the instantiation that
puts the silent-regime frontier rung inside this claim's support
machinery (R* > q_22 places it beyond every cap-22 instance, e.g.
[[g0_cycles/L187_rung_sum_completeness/_index|L187]]'s (19, 22) band).
Holding at tier 1: an independent fresh-context refutation campaign -- a
parametric brute-force run at caps 5..13 over both parities matching
every floor and argmin exactly (with the predicted single-case odd-cap
violations and nothing else), and a self-validated unimodular strip
pushed beyond the exhaustive caps with the bar exactly sharp -- failed
to refute the claim. Beyond this area, the evidence's certified
202-term ladder is a named prospective input:
[[models_computation/L497_m3_survival_growth_floor/doors/beat_the_worst_window/_index|the
m = 3 survival floor's dormant frequency-weighting route asks for
certified rational cell-length bounds via three-distance structure,
whose cell lengths are integer combinations of this ladder's
convergent errors after the elementary mirror to the reciprocal
slope log_3 2]] -- a hook, not a dependency in either direction.

**Estate note.** The old corpus's registry row L121 (the rung
reflection identity delta(k0 - c) = 1 + delta(k0) - delta(c)) is
absorbed by this page's content; the old id is retired, not refiled.

**Area frame.** [[g0_cycles/_index|The g0_cycles chapter frames this
claim as the Hercher-capstone stratum's scale law: what forcing
near-collisions of 2^n and 3^k costs at every depth of the
continued-fraction ladder, parametrizing L187's one instance across
the certified caps]].

## Roadmap

- [x] Proved (above-side margins, caps within the certified 202-term
  ladder); holding at tier 1 by an independent fresh-context
  refutation campaign.
- [x] Evidence green: exhaustive dichotomy/floor/support scans at caps
  9, 10, 12, every floor and witness certified as an integer form
  identity, and two in-vivo census legs (the 26-hit rung-15601 window,
  the R*-pilot singleton at cap 23).
- [x] The even-anchor floor's two-case repair is disclosed and
  verified; the consumed dichotomy is unaffected.
- [ ]
  [[g0_cycles/L188_ostrowski_anchor_dichotomy/doors/christoffel_cone/_index|christoffel_cone]]
  (open): the residual +1-cycle class as odd-band digit cells in this claim's
  coordinates.
- [ ]
  [[g0_cycles/L188_ostrowski_anchor_dichotomy/doors/below_side_margins/_index|below_side_margins]]
  (dormant): the mirrored below-side floor/witness theory is unwritten.
- [ ]
  [[g0_cycles/L188_ostrowski_anchor_dichotomy/doors/deeper_caps/_index|deeper_caps]]
  (dormant): floors and witnesses past the 202-term certified ladder.

**Next:**

1. Run the christoffel_cone door's first test: write the residual
   class as explicit odd-band digit cells at the working depth, run
   the realization congruence and the Wieferich bar on the shallowest
   surviving cell, and count survivors.
2. Write the below-side mirror theory when a consumer needs it -- the
   proofs suggest it goes through symmetrically, but that is recorded
   as a judgment, not a theorem.
3. Extend the ladder past cap 200 when a consumer needs a deeper cap
   -- pure computation at higher enclosure precision, no new
   mathematics; most of that run already stands on
   [[g1_tower/L376_no_u1_return_pw/_index|L376's 530-term certified CF of log2 3]],
   and the deeper_caps door records the one ingredient it lacks.
