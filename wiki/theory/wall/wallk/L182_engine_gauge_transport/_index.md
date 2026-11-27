---
name: theory/wall/wallk/L182_engine_gauge_transport
desc: |
  L182 (engine gauge transport): the negation gauge
  nu(a) = -a mod 3^k is an involution of unit labels carrying the
  level-k one-step ancestry tables at sign eps onto the tables at
  -eps (E-edges to E-edges, live sets to live sets, lift trios onto
  lift trios with canonical lift index t -> 2 - t); hence
  u is feasible at rate rho for sign eps iff u o nu is feasible at
  rho for -eps, and rho*(k, +1) = rho*(k, -1) EXACTLY for every
  k >= 2. Proved; map: backward C ancestry format.
tags: []
sources: []
id: L182
statement: |
  Setting as in L144: for k >= 2 and eps in {+1, -1}, E_k(eps) is
  the level-k one-step ancestry engine on unit labels a mod 3^k
  (counting format reading backward 3n+eps ancestry of the charter
  map C; the shared tools package fixes the map definitions;
  E-edge a -> 2a, O-edge from a iff a == 2 eps (mod 3) with unit
  determined class c = (2a - eps)/3 mod 3^(k-1), lift trio
  {c + t 3^(k-1)}), and rho*(k, eps) is the optimal rate of the
  adversarial min-system. Let nu(a) = -a mod 3^k. Then:
  (i) GAUGE ON TABLES: nu is an involution of the units carrying
  the eps-tables onto the (-eps)-tables -- nu(2a) = 2 nu(a); a is
  eps-live iff nu(a) is (-eps)-live; the determined class
  transports by negation (c' == -c mod 3^(k-1)); and nu maps the
  lift trio of a onto the lift trio of nu(a) as a set, acting on
  canonical lift indices (lifts of the reduced class listed as
  c + t 3^(k-1), t = 0, 1, 2) by t -> 2 - t, so t = 1 is the
  unique nu-fixed lift index.
  (ii) EXACT SIGN-BLINDNESS OF THE ONE-STEP RATE: for every rho, a
  positive u is feasible for E_k(eps) at rate rho iff u o nu is
  feasible for E_k(-eps) at rate rho. Hence
  rho*(k, +1) = rho*(k, -1) exactly for every k >= 2, and the
  certified one-step counting exponent gamma_k = log2 rho*(k) is a
  sign-free quantity [map: counting format on unit labels mod 3^k,
  backward 3n+eps ancestry of the charter map C; no integer orbits
  are read]
status: proved
tier: 0
lean: Collatz.L182.claim
depends_on: []
created: 2026-07-23T21:40:00Z
updated: 2026-11-05T19:35:16Z
---

# theory/wall/wallk/L182_engine_gauge_transport

[[theory/wall/wallk/_index|..]]

[[theory/wall/wallk/L182_engine_gauge_transport/_proof|_proof]]: Proof of L182: (i) by congruence algebra -- units, E-equivariance,
live transport, determined-class negation, lift-trio images with
the index action t -> 2 - t; (ii) by the substitution u -> u o nu,
which carries the sign-eps constraint system onto the sign-(-eps)
system inequality by inequality.

[[theory/wall/wallk/L182_engine_gauge_transport/evidence/_index|evidence/]]: Machine evidence for L182: exhaustive gauge-on-tables checks at
k = 2..7 both directions, whole-system nu-identification, exact
functional transport at deterministic rational vectors, and a
certified level-3 feasibility pair transported across the gauge.
Quick ~0.1 s; full ~0.2 s.

***

**Significance.** The exact reason the one-step ancestry format cannot
see the sign of the additive term: the two signed table systems are the
same labeled graph up to the negation relabeling, so their optimal
certified rates are equal -- not approximately, and not level by level
as a numerical coincidence, but exactly and for every k >= 2 at once.
The identical per-sign pinned brackets of
[[theory/wall/wallk/L144_ancestry_rate_recomputation/_index|L144]] (each sign
derived and certified independently, k = 2..5) are this theorem's
computational confirmation that the equality survives independent
implementation. The theorem is also the engine of everything downstream
in the stratum: the repaired attribution guard of
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]] is the
class of value-free engines whose feasibility rules respect this gauge
(with sign-independent weights), and its sharpness exhibits outside
the class are engines that break it. This claim carries the
two legs precisely because they are consumed separately from any class
quantification: the class-level guard that once accompanied them is a
different claim with a different fate
([[theory/wall/wallk/L145_engine_sign_blindness/_index|L145]], refuted as
stated; the equality legs here are unaffected by that refutation and
stand on their own proof).

**Conventions.** Tables and rates as on
[[theory/wall/wallk/L144_ancestry_rate_recomputation/_index|L144]]; the format
reads no integer orbits. Canonical lift indexing lists the lifts of the
reduced determined class c in [0, 3^(k-1)) as c + t 3^(k-1), t = 0, 1,
2. The index action t -> 2 - t in (i) is stated relative to THIS
indexing; relative to the representative -c the offsets permute as
(0, 2, 1) -- the same set facts, two bookkeepings. The index action
matters downstream: a lift-index-reading feasibility rule is
label-reading in disguise (t = 1 is nu-fixed, t = 0 and t = 2 swap),
which is exactly how the t = 2 lift-pin of
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]] realizes a
certified sign gap.

**Scope.** The equality is a statement about the one-step format's
optimal certified rate at each fixed k. It says nothing about which
LARGER formats (windowed, multi-step, composed) are sign-blind -- that
is a class question with a semantic answer
([[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]]), and
nothing about level-unbounded composition (the open door of
[[theory/wall/wallk/L144_ancestry_rate_recomputation/_index|L144]]).

**Area frame.** [[theory/wall/_index|The wall chapter's level-k engine
wall opens with this claim: the negation-gauge transport and the
exact rate equality at every level are the transfer theorem that
makes the stratum's sign-blindness a theorem-backed grade — the
chapter's per-level values are infrastructure because this equality
holds exactly, not level by level as coincidence]].

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is
elementary congruence algebra plus one substitution, and the machine
evidence checks every clause exhaustively -- the involution, the
E-equivariance, the live transport, the determined-class negation, the
lift-trio images, and the index action at k = 2..7 both directions;
the structural identification of the two signed constraint systems
under nu; exact bit-identical transport of the Collatz-Wielandt
functional at deterministic rational test vectors; and an explicit
certified feasibility pair transported across the gauge at the pinned
level-3 rate. Evidence green in quick and default modes, exact
arithmetic in every check. The declaration named in the `lean:` field,
`Collatz.L182.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so
the card stays author-recorded (tier 0).

## Roadmap

Nothing open on this page; the questions its scope names live elsewhere (which
larger formats are sign-blind:
[[theory/wall/wallk/L166_repaired_attribution_guard/_index|L166]]; level-unbounded
composition:
[[research/wall/wallk/ancestry_rate_recomputation_l144/doors/level_unbounded_composition/_index|L144's
door]]).

- [x] Proved by elementary congruence algebra plus one substitution
  (see [_proof.md](_proof.md)); evidence green in quick and default
  modes, exhaustive at k = 2..7 both directions.
- [x] Tier 0 (author-recorded); consumed downstream by L166's walk
  identification and computationally confirmed by L144's identical
  per-sign pins.
