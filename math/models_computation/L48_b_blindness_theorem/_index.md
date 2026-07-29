---
name: models_computation/L48_b_blindness_theorem
desc: |
  L48 (b-blindness theorem): the L47 survival structure is blind to
  the additive constant -- b appears in no defining object, so every
  survival-derived quantity coincides for T_{m,+1} and T_{m,-1}; at
  class level the (m,-b) never-dipped set is the exact mod-2^k
  negation of the (m,b) set (counts equal; disjoint for m = 3,
  k >= 2); so survival-derived statements are structure facts
  bounded away from deciding convergence -- the sign lives in the
  threshold layer. Proved.
tags: []
sources: []
id: L48
statement: |
  Fix the shortcut-form cousin family T_{m,b} on Z (n odd ->
  (mn + b)/2, n even -> n/2; m >= 3 odd, b odd), the survival
  condition and the transfer structure of L47 (nu_m, the driving
  word s, the matrices M_0 and M_1, the base vector g_1, the excess
  vectors g_j, the counts N_m(k)). (i) Construction-level
  blindness: every defining object of that structure -- M_0, M_1,
  g_1, nu_m, s -- is independent of b (the matrices are additionally
  independent of m; m enters only through nu_m, by exact integer
  tests m^a vs 2^j). Consequently every quantity derived from the
  survival structure -- the counts N_m(k), the fractions
  N_m(k)/2^k, the boundary masses g_j(0), the sum identities, and
  any growth-rate or spectral data of the cocycle -- is identical
  for T_{m,+1} and T_{m,-1}. This clause is a statement about the
  L47 construction, not about every conceivable transfer
  formulation. (ii) Class-level involution: for every k >= 1 the
  never-dipped class sets satisfy S_{m,-b}(k) = { (2^k - s) mod 2^k
  : s in S_{m,b}(k) } -- the (m,-b) set is the exact mod-2^k
  negation of the (m,b) set; in particular the counts agree. The
  identity is at set level, not pointwise fixture: for m = 3 and
  k >= 2 the two sets are disjoint (every (3,+1)-survivor class is
  == 3 mod 4, every (3,-1)-survivor class is == 1 mod 4; at k = 1
  both sets are {1}, and for m = 5 disjointness fails -- the two
  sets intersect at every level machine-checked, k = 2..13).
  (iii) Honest consequence, exact form: T_{3,-1} has the positive
  cycle 5 -> 7 -> 10 -> 5 whose parity prefix never dips at any
  level, yet by (i) it shares every survival-structure quantity
  with T_{3,+1}; therefore no statement derived from the survival
  transfer structure alone can decide convergence for 3n+1 -- such
  statements are structure facts on the coefficient layer. Where
  the additive term does enter: the prefix remainder rho_p
  (recursion rho_{i+1} = m^{v_i} rho_i + v_i b 2^i, rho_0 = 0,
  reading the word 0-indexed as v_0 ... v_{k-1}) and
  the descent thresholds built from it (L20); for b = -1, rho_p <= 0
  makes every threshold vacuous, so a first coefficient dip forces
  descent -- the threshold layer, not the survival layer, is where
  +1 vs -1 lives. [map: shortcut cousin family T_{m,b}]
status: proved
tier: 1
depends_on: [L47]
created: 2026-07-23T17:00:00Z
updated: 2026-07-28T10:52:54Z
---

# models_computation/L48_b_blindness_theorem

[[models_computation/_index|..]]

[[models_computation/L48_b_blindness_theorem/_proof|_proof]]: Proof of L48
(b-blindness theorem): syntactic inspection of the L47 construction, the
negation conjugation identity with its descent to residue classes, the m = 3
mod-4 disjointness, and the never-dipping T_{3,-1} cycle with the
threshold-layer vacuity argument.

[[models_computation/L48_b_blindness_theorem/doors/_index|doors/]]: Doors of
L48: the dormant mirror_scope door (the exact boundary against the spine-side
certificate-level b-blindness kill and the audit program for other
constructions) and the dormant threshold_layer door (where the sign lives, with
the hidden-sign audit design).

[[models_computation/L48_b_blindness_theorem/evidence/_index|evidence/]]:
Machine evidence for L48: the conjugation identity on a two-sided sweep, the
four-rig survivor sets with the exact negation identity, the m = 3 mod-4
disjointness with its k = 1 and m = 5 scope boundaries, the never-dipping
T_{3,-1} cycle, exhaustive rho <= 0 for b = -1, and two mutation-falsifiability
legs. Exact integer arithmetic; quick ~0.1 s, full ~0.4 s.

[[models_computation/L48_b_blindness_theorem/leads/_index|leads/]]:
Leads of L48: the mean-blindness brick -- the theorem's blindness
run three levels up the amenable toolbox (invariant means,
characters, twisted spectra), the sign-is-cone-data law with its
binding naming caution, and the exemption clause re-pointing the
amenable toolbox at L261's (R-b) -- and the orbit-equivalence
blindness level: by Dye and Connes-Feldman-Weiss the quarantined
measured dynamics sits in the unique hyperfinite class, fencing
every orbit-equivalence-level instrument.

***

**Significance.** The design constraint that survival counting cannot
see the sign of the additive constant, made exact for the one
transfer structure the corpus actually uses; the constraint
circulated in the prior registry as its own row (L23) and has no
separate page in this tree -- this theorem is its exact carrier.
Clause (i) is what licenses every "holds verbatim for 3n-1" tag
downstream: the growth bounds and the spectral gap
([[models_computation/L493_m5_survival_lower_bound/_index|L493]],
[[models_computation/L492_survival_spectral_gap/_index|L492]]) are
b-blind because their proofs consume only
[[models_computation/L47_survival_sturmian_cocycle/_index|L47]]
structure data. Clause (ii) is the geometric mechanism: negation
n -> -n conjugates T_{m,b} to T_{m,-b} exactly on Z, descends to
classes, and carries survivor sets to survivor sets. Clause (iii) is
the fence: T_{3,-1} realizes a positive never-dipping cycle, so a
survival-derived "descent rate" that could decide convergence for
3n+1 would prove the same falsehood for 3n-1. Label discipline,
binding on this cluster's claims: every statement whose proof uses
only L47-structure data carries the reading "b-blind: holds verbatim
for the 3n-1 rig; bounded away from convergence"; a claim without
that reading must point at the exact step where b enters.

**Relation to the spine-side b-blindness.** The corpus has a second,
genuinely different b-blindness result:
[[spine_potential/L143_negation_mirror_transfer/_index|L143]] kills
b-blind descent CERTIFICATES -- check sets over an ingredient dialect
that read only the parity word -- by the same negation-mirror
mechanism applied to certificate validity. The two notions do not
reduce to one another: L143 is about what a descent proof may look
like (no valid certificate is mirror-fixed), while this page is about
what a counting structure can express (the survival cocycle computes
the same numbers for both signs). They share the conjugation identity
of clause (ii) and the same falsifying cycle, and this page's (iii)
is the counting-side shadow of L143's fixed-point argument.

**Relation to the wall-side twin transport.** Clause (ii)'s shape --
per-sign sets exchanged by exact negation, counts equal, the sets
themselves distinct -- recurs at the wall's repaired terminal row:
[[wall/wallb/d4_d5/L571_affine_collapse_repair/_index|L571's clause
(iv) transports every AP-layer exclusion price to the (3, -1) twin
bijectively with residues negated and counts unchanged, and narrows
its refuted predecessor's "identical" wording to per-(q, c)
bijectivity]] -- the counting-side pattern this clause records at
theorem grade; a corroborating edge, a dependency in neither
direction.

**Area frame.** [[models_computation/_index|The models_computation
chapter frames the sign discipline this claim legislates: the
"b-blind" label every survival-spectra statement in the area
carries traces to this theorem]].

**How to verify.** Run `evidence/main.py` (`--quick` ~0.1 s, full
~0.4 s; exact integer arithmetic only). It checks the conjugation
identity on both branches over an integer sweep, builds the
never-dipped class sets of all four rigs (3, +/-1), (5, +/-1) from
the ACTUAL maps and verifies the negation set identity, equal counts,
the m = 3 mod-4 memberships and disjointness (plus the k = 1
coincidence and a realized m = 5 overlap), verifies the 5 -> 7 -> 10
cycle and its never-dip inequality 3^{a_j} > 2^j at every level up to
the mode bound, verifies rho_p <= 0 for b = -1 exhaustively over all
words to a fixed length, and runs two mutation-falsifiability legs
(refusing to flip b, and a shifted involution, both break).

**Standing.** Proved (see [_proof.md](_proof.md)): (i) is inspection of
the L47 construction; (ii) is the one-line conjugation identity plus
the class descent; (iii) is a direct computation plus the b = -1
threshold vacuity. Machine evidence green in quick and full modes.
The consequence clause of (iii) is a meta-statement about what
survival-derived proofs can establish, not an orbit statement; it is
stated as such. Holding at tier 1: an independent fresh-context
refutation campaign machine-checked the clause (ii) involution on a
grid well beyond the page's own legs (m in {3, 5, 7, 9, 11} times
b in {1, 3, 5, 7}, k in {1, 2, 3, 6, 10, 12} -- the |b| > 1
involution had never been machine-run), confirmed the m = 3 mod-4
split and disjointness
through k = 13, re-derived the T_{3,-1} cycle and its never-dip
prefix to k = 999 with an independent implementation plus the exact
periodic argument, audited the conjugation identity on both branches,
and confirmed the k = 999 evidence leg is a genuine runtime
re-derivation (no stored artifacts) -- and found nothing. No Lean
declaration exists for this claim in this tree.

## Roadmap

- [x] Proved on [_proof.md](_proof.md): construction-level blindness
  by inspection, the class-level negation involution with the m = 3
  disjointness, and the honest-consequence fence with the
  threshold-layer vacuity argument.
- [x] Tier 1: an independent fresh-context campaign machine-checked
  the involution on a grid well beyond the page's own legs (including
  the never-run |b| > 1 cases), re-derived the T_{3,-1} cycle to
  k = 999 independently, and found nothing.
- [x] Machine evidence green in both modes; label discipline for the
  "b-blind" reading stated and binding on the cluster.
- [ ] The scope boundary against the spine-side certificate-level kill (L143)
  and the audit of other coefficient-layer constructions:
  [[models_computation/L48_b_blindness_theorem/doors/mirror_scope/_index|mirror_scope]].
- [ ] The sign-consuming threshold layer and the hidden-sign audit design:
  [[models_computation/L48_b_blindness_theorem/doors/threshold_layer/_index|threshold_layer]].
- [ ] No Lean declaration exists for this claim in this tree.

**Next:**
1. Run the hidden-sign audit against any claim wearing the b-blind
   tag whose proof route is not pure L47-structure data -- the design
   is held at threshold_layer and currently has no target.
2. Map which other coefficient-layer constructions the
   negation-mirror mechanism covers (mirror_scope), keeping the
   counting-structure/certificate distinction against L143 exact.
