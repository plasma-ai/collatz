---
name: theory/g0_cycles/L168_face_b_idempotent_types
desc: |
  L168 (Face-B idempotent run-types): window affine data and
  level-kappa run-types formalized exactly; idempotency iff
  2^{kappa-2} | o and 2^kappa | e; for kappa >= 4 the all-ones
  anchor is a fixed nonneg-drift idempotent type realized in
  orbit(2^b - 1) at >= b - 2^{kappa-2} + 1 starts (sharp; equality
  at kappa in {6, 8}), so the orbit-uniform strengthening of
  restated Face-B is FALSE; the single-orbit form is not refuted
  (random orbits null-consistent; twin mirror exact). Proved;
  map: honest T.
tags: []
sources: []
id: L168
statement: |
  Honest 2-branch map T (T(n) = (3n+1)/2 for n odd, n/2 for n even);
  T' is the 3n-1 twin. A window is a parity word of length L,
  realized on one residue class mod 2^L with canonical
  representative r in [0, 2^L); on its class T^L acts affinely,
  T^L(r + q 2^L) = 3^o q + d, with o the odd-step count and
  d = T^L(r) >= 0; squaring the word gives the exact data
  (2L, 2o, r2, d2) with e = (3^o q0 + d - r)/2^L in Z>=0,
  q0 = 3^{-o}(r - d) mod 2^L. The run-type at level kappa (defined
  for L >= kappa >= 3) is type_kappa = (r mod 2^kappa, 3^o mod
  2^kappa, d mod 2^kappa, [3^o > 2^L]); a window is idempotent at
  level kappa iff type_kappa(ww) = type_kappa(w). Theorem
  (characterization): for L >= kappa >= 3, idempotency holds iff
  2^{kappa-2} | o AND 2^kappa | e, the clauses independent. Theorem
  (anchor, kappa >= 4): the all-odd word of length L = 2^{kappa-2}
  is idempotent at level kappa and not at kappa + 1 (sharp by LTE;
  for kappa >= 5 read at the level-(kappa+1) type, which is in
  domain since 2^{kappa-2} >= kappa + 1; at kappa = 4 the level-5
  type sits below the domain floor L >= kappa and the failure reads
  off the clauses, nu2(e) = 4 < 5 and 8 not dividing o = 4), has
  positive drift, and its type epsilon_kappa = (2^kappa - 1, 1,
  0, +) is realized in orbit(2^b - 1) at >= b - 2^{kappa-2} + 1
  pairwise-distinct start values; at kappa = 3 the anchor claim
  fails in substance (on the length-2 all-odd word the divisibility
  predicate and the raw level-3 evaluation disagree).
  Corollary: the orbit-uniform strengthening of the restated Face-B
  hypothesis — no fixed nonneg-drift idempotent type is realized
  with unbounded within-orbit multiplicity, uniformly over orbits —
  is FALSE; measured equality with the bound at kappa in {6, 8}.
  The restated single-orbit hypothesis itself is NOT refuted:
  random orbits are null-consistent, the only concentrating type
  observed is epsilon_kappa itself, and the 3n-1 twin mirror is
  exact ((1, 1, 1, +) with identical multiplicities) — all
  discrimination lives in order/positivity data. [map: honest
  2-branch T]
status: proved
tier: 1
depends_on: []
created: 2026-07-23T18:00:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L168_face_b_idempotent_types

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L168_face_b_idempotent_types/_proof|_proof]]: Proof of L168: the window affine action (Lemma 1, both maps), the
exact idempotency characterization (Lemma 2), the all-ones anchor
and its multiplicity bound for kappa >= 4 with the level-3
boundary failure (Lemma 3), the refutation of the orbit-uniform
strengthening (Corollary 4), the exact twin mirror, and the E2
measurement record with its null model.

[[theory/g0_cycles/L168_face_b_idempotent_types/evidence/_index|evidence/]]: Machine evidence for L168: honest order computation, window
affine action and squaring cross-validated on live orbits (both
maps, direct dynamics + symbolic composition), the idempotency
characterization against the definition, the level-3 boundary
witness, anchor data with LTE sharpness, exact multiplicity
equalities at kappa in {6, 8}, twin mirror counts, the
descent-entry zero control, level-4 coarseness, and random-orbit
null consistency. Big-int/Fraction arithmetic only; ~2 s.

***

**Conventions.** T is the honest 2-branch map (not the shortcut):
T(n) = (3n+1)/2 for n odd, n/2 for n even; T' is the 3n-1 twin. An
orbit is the pre-cycle segment (to the first 1 under T; to the
first entry into one of the three known twin cycles under T'), so
start values within one orbit are pairwise distinct and
"multiplicity" counts distinct start values hosting a
realized-nonneg occurrence. The restated Face-B hypothesis reads:
no idempotent run-type with per-realization drift >= 0 is realized
with unbounded multiplicity within a single integer orbit.

**Significance.** Face B is the statistics face of the MARF brief:
where [[theory/g0_cycles/L167_marf_no_decrease_certificate/_index|L167]]
kills the certificate language, this claim pins down what the
run-type combinatorics can and cannot say about a single orbit. The
formalization is exact (window affine action, level-kappa types,
a two-clause divisibility characterization of idempotency), and it
immediately yields a hard negative: the all-ones anchor is a fixed
nonneg-drift idempotent type whose within-orbit multiplicity along
n0 = 2^b - 1 grows linearly in b, so no orbit-uniform bound on
within-orbit type multiplicity exists — the same progression
geometry that pre-falsified the naive Face-B form transports intact
into single-orbit statistics. What survives is the non-uniform,
single-orbit form, and the measurements say it survives for a
structural reason: random orbits show no super-null concentration
of any fixed type, the only concentrating direction is the climb
type itself, and the exact twin mirror shows the entire congruence
skeleton is sign-blind — a proof would have to consume
order/positivity data (per-realization drift, convergence itself),
non-uniformly per orbit. The anchor family is the same all-ones
geometry as L167's CLIMB kill family: one wall, two faces.

**How to verify.** Run `evidence/main.py` (~2 s; `--quick` ~1 s).
It re-derives the order of 3 mod 2^kappa honestly, cross-validates
the affine action and squaring on seeded live windows for both maps
(direct dynamics and an independent symbolic-composition path),
checks the idempotency characterization against the definition at
kappa in {4, 6, 8}, exhibits the level-3 boundary failure exactly,
verifies the anchor data with LTE sharpness, reproduces the
multiplicity equalities (17/49/113/241/497 at kappa = 6;
0/1/65/193/449 at kappa = 8; identical twin-climb counts), runs the
descent-entry zero control and the level-4 coarseness witness, and
confirms random-orbit null consistency with an exact-rational null.
Then read [[theory/g0_cycles/L168_face_b_idempotent_types/_proof|_proof]]
for Lemmas 1–3, Corollary 4, the twin mirror, and the measurement
record.

**Standing.** Proved (the formalization, the characterization, the anchor lemma
for kappa >= 4, and the refutation of the orbit-uniform strengthening), with the
measurement layer documenting the landscape around it. The two lanes out are
doors: the surviving
[[research/g0_cycles/face_b_idempotent_types_l168/doors/single_orbit_hypothesis/_index|single_orbit_hypothesis]]
(open — what a non-uniform proof must consume, and the concrete observable that
would move the verdict) and the
[[research/g0_cycles/face_b_idempotent_types_l168/doors/congruence_skeleton/_index|congruence_skeleton]]
(walled — sign-blind by the exact twin mirror). Holding at tier 1: an
independent fresh-context refutation review — the statement re-implemented
from its text alone and exhausted over ALL 2^L windows for L = 3..12,
kappa = 3..min(L, 10), both maps (affine law, squaring data, characterization)
with zero mismatches; the anchor facts recomputed at kappa = 3..12; an
independent multiplicity census of orbit(2^b - 1) to b = 512 meeting the bound
exactly at kappa in {6, 8} including the vacuous b = 32 edge, with the
twin-climb and predecessor grids and a kappa = 7 equality consistent with the
zero-extra claim; and an independent kappa = 8 miner finding eps_8 as the only
mined type, with both evidence modes exit 0 — failed to refute the claim. No
record of that verification (revision, scope, verdict) is retained in this
repository; the tier rests on this card's assertion until a record is filed
under `evidence/verify/` or the tier is revised.

**Statement provenance and reconciliation.** The registry row and
the proof page agree on the claim; one correction from the source's
history is folded into the standing text rather than carried as an
erratum: the anchor lemma, its type epsilon_kappa, and the
corollary were originally quantified over kappa >= 3 and were
rescoped to kappa >= 4 — at kappa = 3 the anchor length
2^{kappa-2} = 2 lies below the type domain's L >= kappa floor and
the claim fails in substance (the length-2 all-odd word satisfies
the divisibility predicate yet type_3(w) = (3, 1, 0, +) differs
from type_3(ww) = (7, 1, 0, +)); this page states the kappa >= 4
scope from the start and the evidence exhibits the boundary
witness. The measured-equality, null-consistency, and
squaring-stability figures are measurements on stated finite
samples (window lengths capped at 40 and 104), descriptive beyond
the proved bounds. No inherited label binds here — tiers are warranted
by this tree alone, and this page's tier stands on its own
re-derivation, green
evidence, and the fresh-context refutation review recorded in
Standing.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim beside the MARF fence: the Face-B idempotent run-types supplying
the fixed nonnegative-drift obstruction behind the L167 kill, with the
orbit-uniform strengthening refuted]].

## Roadmap

- [x] Formalization, the idempotency characterization, the anchor
  lemma (kappa >= 4), and the refutation of the orbit-uniform
  strengthening proved; evidence green.
- [x] Tier 1: an independent fresh-context refutation review
  survived (all 2^L windows exhausted for L = 3..12, both maps,
  zero mismatches).
- [x]
  [[research/g0_cycles/face_b_idempotent_types_l168/doors/congruence_skeleton/_index|congruence_skeleton]]
  walled — the entire congruence skeleton is sign-blind by the exact twin
  mirror.
- [ ]
  [[research/g0_cycles/face_b_idempotent_types_l168/doors/single_orbit_hypothesis/_index|single_orbit_hypothesis]]
  — the surviving non-uniform hypothesis: no nonneg-drift idempotent type
  realized with unbounded multiplicity within one orbit.

**Next:**

1. Watch the door's tripwire: super-null concentration of a fixed
   type in random orbits at kappa >= 6 — the concrete observable
   that would move the verdict (none observed).
2. Shape any proof attempt around per-orbit order/positivity
   consumption (per-realization drift, convergence itself) — the
   skeleton alone is walled.

## Research

Approaches and exploratory work concerning L168 are collected in
[[research/g0_cycles/face_b_idempotent_types_l168/_index|its research collection]].
