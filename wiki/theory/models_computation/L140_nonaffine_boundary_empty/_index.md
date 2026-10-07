---
name: theory/models_computation/L140_nonaffine_boundary_empty
desc: |
  L140 (nonaffine boundary empty): the two seeded non-affine MS
  boundary shapes are decided empty, unconditionally. (a) No MS
  certificate has a lexicographic-pair boundary (eventually
  per-residue-polynomial primary into Q_{>=0}, secondary any
  function of v_2(n+1) into any well-founded order); the same holds
  for capped-key secondaries g(n mod Q, min(v_2(n+1), K)). (b) No
  MS certificate has a v_2-keyed piecewise-affine boundary, for any
  cutoff K. Proved; map: shortcut T.
tags: []
sources: []
id: L140
statement: |
  Let T be the shortcut map on Z_{>=1} (T(n) = n/2 for even n,
  (3n + 1)/2 for odd n), MS the macro-step certificate class of
  L138 over the T1-T7 table of the De Mol 2-tag system D (encoding
  E(n) = a^n), and v_2 the 2-adic valuation. (a) A lex-pair
  boundary is phi(n) = (A(n), B(n)) ordered lexicographically,
  where A: Z_{>=1} -> Q_{>=0} is eventually per-residue polynomial
  (any modulus M, any threshold, any degrees) and B = f(v_2(n+1))
  for an arbitrary f: N -> (W_B, <) into an arbitrary well-founded
  order. THEOREM (shape (a) empty): no MS certificate has a
  lex-pair boundary trajectory — for any such (A, f). COROLLARY
  (generalized secondaries): the same holds with
  B(n) = g(n mod Q, min(v_2(n+1), K)) for any Q >= 1, K >= 0, and
  any g into any well-founded order. (b) A v_2-keyed
  piecewise-affine boundary is phi(n) = lambda_k n + c_k with
  k = min(v_2(n+1), K), lambda_k, c_k in Q, values in Q_{>=0},
  optionally further keyed on n mod M. THEOREM (shape (b) empty):
  for every cutoff K and every mod-M refinement, no MS certificate
  has a shape-(b) boundary trajectory. Both decisions are
  unconditional. [map: shortcut T]
status: proved
tier: 0
depends_on: [L138, L139]
created: 2026-07-23T18:30:00Z
updated: 2026-10-07T20:07:02Z
---

# theory/models_computation/L140_nonaffine_boundary_empty

[[theory/models_computation/_index|..]]

[[theory/models_computation/L140_nonaffine_boundary_empty/_proof|_proof]]: Proof of L140: v_2-step facts F1-F3; the shape-(a) kill (the
halving-cycle ties forced by L139 land where the 2-adic datum is
flat, so the lex secondary must satisfy f(0) > f(0)); the
generalized-secondary corollary (per-edge constancy turns the
demand into a strictly descending cycle in a strict order); the
shape-(b) kill (capped v_2 keys are exactly periodic mod 2^(K+1),
making the shape per-residue affine — dead by L139 Corollary S
through L138's localization); post-mortems and scope notes.

[[theory/models_computation/L140_nonaffine_boundary_empty/evidence/_index|evidence/]]: Machine evidence for L140: the v_2-step facts F1-F3, exact key
periodicity of min(v_2(n+1), K) with the collision below the
exact period, flat-tie kill instances on the realized halving
cycles of a 13-modulus grid, per-edge constancy of generalized
secondaries, the B = n scope note, and mutation probes. Exact
integer arithmetic; quick about 0.1 s, full about 1.4 s.

***

**Significance.** L140 executes the boundary-shape program that
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
makes possible: localization turns "does an MS certificate with
boundary shape X exist" into a number-theoretic question about
strictly T-monotone functions, and
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]]
answers it for the two seeded non-affine shapes. The lex-pair kill
is sharp in a specific sense: by fact F1 the v_2 datum strictly
drops at every odd step, and by F3 the 2-mod-4 halving ties need
only f(0) > f(k >= 1), so every naive tie family is survivable by
choosing f well. The only unsatisfiable demand is a tie on a
0-mod-4 halving step — and that is exactly the family L139 forces.
Together with the state-affine grid of
[[theory/models_computation/L137_macro_step_cone/_index|L137]] (which
dies in the interior cone geometry rather than at the boundary),
this leaves no affine, lex-pair or v_2-keyed seeded shape surviving.
The third seeded shape, the threshold forms, is split on
[[theory/models_computation/L141_threshold_boundary_resolved/_index|L141]]:
its finitely-banked forms are empty, while its infinitely-banked forms
are blocked at a stated obstruction, not decided.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the macro-step boundary frontier this claim clears:
the two seeded non-affine shapes decided empty unconditionally]].

**How to verify.** Read `_proof.md`; the shape definitions and both
kills are self-contained given
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]
(shape localization) and
[[theory/models_computation/L139_tie_forcing_theorem/_index|L139]] (the
tie-forcing theorem and Corollary S). Run the evidence:
`python3 evidence/main.py --quick` (about 0.1 s) or full
`python3 evidence/main.py` (about 1.4 s, measured); exit 0 means
all checks pass. The arithmetic facts are also exercised by L139's
evidence (the v_2-step facts and key periodicity live there as
L140-facing legs).

**Standing.** Proved; the proof is a re-derivation, and no prior
corpus's verification outcome is carried as evidence.
Author-recorded at tier 0. An independent fresh-context refutation
review is described here as having re-judged the key-period
sharpening as written and proved it fresh (hand
proof plus exhaustive machine check, with collisions verified at
every proper divisor 2^e for K <= 8 — stronger than the page's
single witness), hand-pressed the shape-(a) f(0) > f(0) chain from
L139's tie structure with instance facts machine-verified on a
29-modulus walkthrough, independently verified the refinement
lemma behind the generalized-secondaries corollary including the
mod-2P/mod-P seam, audited all seven evidence legs against the
statement's own predicates with strictly wider independent
versions on every axis, and ran an original adversarial (Q, K, M)
sweep (Q <= 16, K <= 5, M <= 12) finding no fixedness or closure
break anywhere; no report, grade or verification record of that
review is retained in this repository, so it warrants no tier, and
the claim stands as author-recorded until a record is filed under
`evidence/verify/`.
The dependency set here is {L138, L139}: the statement of record in
the source registry carried only L139, but the proof uses L138's
shape localization essentially (both kills route the certificate
question to the boundary before any number theory runs) — the
under-recording is tightened here rather than reproduced. Both
kills are theorem-level: no LP run and no certificate search is
part of the decision, and the evidence corroborates arithmetic
facts and exhibits kill instances rather than substituting for the
proof. The seeded shapes exhaust neither non-affine boundaries nor
threshold forms: what remains open is cataloged on the doors, and
the threshold-form split lives on
[[theory/models_computation/L141_threshold_boundary_resolved/_index|L141]].
No Lean declaration is
planned for this claim. The D' mirror is
vacuous: MS(D') is empty outright by
[[theory/models_computation/L138_ms_localization_theorem/_index|L138]]'s
COROLLARY (D' mirror), so no shape decision arises there.

## Roadmap

- [x] Both seeded shape kills proved unconditionally, theorem-level
  (no LP run is part of the decision).
- [ ] Tier 1: needs a record filed under `evidence/verify/` — the subject
  revision and paths, an independent fresh-context reviewer's report with its
  restatement, attacks and verdict, and a grade by a grader distinct from author
  and reviewer; the review this card describes (key-period sharpening proved
  fresh, the f(0) > f(0) chain hand-pressed on a 29-modulus walkthrough,
  adversarial (Q, K, M) sweep clean) left none.
- [x] Evidence green in quick and full modes; the dependency
  under-recording (L138 missing from the source registry) tightened
  here.
- [ ] Boundary shapes beyond the seeded pair — uncapped v_2 keying,
  non-polynomial primaries, unbounded secondaries, ordinal-valued primaries —
  undecided, each cataloged with the hypothesis it evades:
  [[research/models_computation/nonaffine_boundary_empty_l140/doors/beyond_the_seeded_shapes/_index|beyond_the_seeded_shapes]].
- [ ] Per-cutoff boundary-only cone LPs with Farkas duals for shape (b) —
  designed but never built; the decision does not depend on it:
  [[research/models_computation/nonaffine_boundary_empty_l140/doors/boundary_cone_corroboration/_index|boundary_cone_corroboration]].
- [ ] The standing attack brief awaits a fresh-context runner:
  [[research/models_computation/nonaffine_boundary_empty_l140/doors/refute_the_shape_kills/_index|refute_the_shape_kills]].

**Next:**

1. Push
   [[research/models_computation/nonaffine_boundary_empty_l140/doors/beyond_the_seeded_shapes/_index|beyond_the_seeded_shapes]],
   starting from its catalog — uncapped v_2 keying is the nearest escape route
   to the proved machinery (the capped reduction's exact periodicity is what
   fails there).
2. Build the per-cutoff cone systems at
   [[research/models_computation/nonaffine_boundary_empty_l140/doors/boundary_cone_corroboration/_index|boundary_cone_corroboration]]
   to bring shape (b) into L137's certificate discipline.
3. Run the recorded attack brief at
   [[research/models_computation/nonaffine_boundary_empty_l140/doors/refute_the_shape_kills/_index|refute_the_shape_kills]]
   fresh-context.

## Research

Approaches and exploratory work concerning L140 are collected in
[[research/models_computation/nonaffine_boundary_empty_l140/_index|its research collection]].
