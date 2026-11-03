---
name: theory/g2_divergence/zeta/L438_blind_main_term
desc: |
  L438 (blind main term): over the 2^A branch words V of the
  shortcut map T_d, the count of depth-A cycle-equation
  discrepancies v2(Delta(V) y - d C(V)) >= j equals 2^{A-j} for
  0 <= j <= A -- independent of y AND of the sign d. The bulk of
  the truncated realization object is provably sign-dead; all twin
  separation must live in the finite defect. Engine: the itinerary
  isometry and the halo law, re-derived. Proved; map: shortcut T_d
  on Z_2.
tags: []
sources: []
id: L438
statement: |
  Work in the shortcut frame: for d in {+1, -1}, T_d(n) = n/2 for n
  even and (3n + d)/2 for n odd, acting on the 2-adic integers Z_2;
  W(y) is the parity itinerary of y (letter t = parity of
  T_d^t(y)). For a branch word V in {0,1}^A with k ones let
  C(V) = SUM_i v_i 3^{sigma_i} 2^i with sigma_i = #ones of V at
  indices > i, and Delta(V) = 2^A - 3^k (odd, hence a 2-adic unit).
  Then for every d in {+1, -1}, every y in Z_2, every A >= 1 and
  every 0 <= j <= A:
  #{ V in {0,1}^A : v2( Delta(V) y - d C(V) ) >= j } = 2^{A-j},
  independent of y and of d. [map: shortcut T_d on Z_2; branch
  words are parity words]
status: proved
tier: 0
lean: Collatz.L438.claim
depends_on: []
created: 2026-07-23T22:40:00Z
updated: 2026-10-07T20:18:05Z
---

# theory/g2_divergence/zeta/L438_blind_main_term

[[theory/g2_divergence/zeta/_index|..]]

[[theory/g2_divergence/zeta/L438_blind_main_term/_proof|_proof]]: Proof of L438: the depth-A composite law, the itinerary isometry
(Lemma I), the halo law (Lemma P2'), and the prefix count that
makes the main term 2^{A-j}, blind to y and to the sign d.

[[theory/g2_divergence/zeta/L438_blind_main_term/evidence/_index|evidence/]]: Machine evidence for L438: the exhaustive blind-count check both
signs to depth, the halo-law and isometry bridges letter by
letter, the exact composite law, and a corrupted-C
falsifiability probe.

***

**Significance.** The quantities Delta(V) y - d C(V) are the depth-A
cycle-equation discrepancies -- their vanishing at an integer y *is*
realization of a cycle. This claim counts their 2-adic depth
profile over all 2^A branch words with no per-word realization test,
and finds that every trace of y and of the sign d cancels: the count
is exactly 2^{A-j}. That is the wall-mandated *blind main term* of
the realization-zeta lane: the bulk of any truncated object built
over cycle words is provably sign-dead, so whatever distinguishes
the c = +1 twin (conjecturally one cycle) from the c = -1 twin
(three known cycles) must live entirely in the finite defect terms
-- which is exactly where the truncated explicit formula
[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440]]
localizes it: its only sign-consuming term is the atom side's
positivity bit. The proof engine -- the itinerary isometry and the
halo law v2(Delta(V) y - d C(V)) = ell(W(y), V^infinity) -- is
re-derived self-contained in [_proof.md](_proof.md) and is consumed
by the sibling claims
[[theory/g2_divergence/zeta/L439_stratum_anticollision_conductor/_index|L439]]
(same-stratum specialization) and
[[theory/g2_divergence/zeta/L440_truncated_explicit_formula/_index|L440]]
(window counts and deep range).

**Relation to the frame of L268.** The Syracuse word (a_1, ..., a_r)
of [[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]]
corresponds to the parity word 1 0^{a_1 - 1} ... 1 0^{a_r - 1}; under
that dictionary A = E, k = r, Delta(V) = d(W), C(V) = R(W), and the
branch fixed point x_d(V) = d C(V)/Delta(V) is the cycle realizer
x(W). The shortcut constant d equals the Syracuse constant c.

**External-statement note.** The halo law proved in
[_proof.md](_proof.md) coincides with the adelic-rigidity input P2 of
a records lane not yet filed in this corpus; the derivation here is
complete and self-contained, so nothing on this page inherits any
external standing.

**Fence.** Proved for all parameters -- this is an identity, and it
carries no information about which words are realized (that is the
census side, [[theory/g2_divergence/zeta/L268_chi_completeness_rotation/_index|L268]]).
Nothing here excludes any cycle. The machine legs below are
calibration at their stated depths, never evidence toward infinite
statements.

**How to verify.** [_proof.md](_proof.md): the composite law, the
itinerary isometry (Lemma I), the halo law (Lemma P2'), and the
two-line prefix count. `evidence/main.py` checks the count
exhaustively (quick A <= 10, full A <= 14, both signs, a y-panel
including every realized twin-cycle element and 2-adically assorted
values), the halo-law and isometry bridges letter by letter, the
composite law exactly, and a corrupted-C falsifiability probe;
`--quick` ~0.1 s, full ~0.4 s (documented in the script).

**Fidelity and provenance.** This claim carries a minted id: its
content was historically filed under the bare-slug
`truncated_explicit_formula` page group (lemma slug zeta1_4, the
blind-main-term section), which carried no registry row of its own.
The statement here is display-faithful to that source -- same
quantifiers, same count 2^(A-j), same y- and d-independence -- and
the source's provenance parenthetical is carried as the
External-statement note above. Nothing on this page inherits
external standing from the old record; the proof and evidence are
self-contained.

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L438 as the engine claim of its zeta lane: the blind main term whose
two lemmas the anticollision and explicit-formula siblings consume]].

**Standing.** Proved for all (d, y, A, j) by the self-contained
argument in [_proof.md](_proof.md); machine-checked exhaustively at
the stated depths. The declaration named in the `lean:` field,
`Collatz.L438.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no
native_decide). No `Fidelity.lean` pins and no independent
whole-statement fidelity audit of that declaration are retained, so
the tier stays as recorded. Author-recorded (tier 0): that proof and the
machine evidence under `evidence/` are the warrant on this page.
This card describes a fresh-context refutation review that checked
display-fidelity to the earlier record quantifier for quantifier;
re-derived the proof in full (the Lemma 0 composite-law induction
with both branch cases, Lemma I's exact valuation drop, Lemma P2'
with the rotation conjugation making the fixed point rotate, and
the prefix count); found both evidence modes green over the
28-value y-panel including all twin-cycle elements, with
sigma-convention and dropped-cycle-element mutants convicting red
and fast; and mounted an original attack closing the y-quantifier
at machine depth -- the count depends on y only through y mod 2^A,
and an exhaustive sweep of ALL residues y mod 2^A for A <= 11, both
signs, every j <= A, by raw valuation counting (no halo law) found
count = 2^(A-j) everywhere, with the j = A + 1 boundary varying in
y exactly as the sharp fence predicts -- that failed to refute the
claim. The review's band-wide finding (no on-page minting
declaration) is folded above as the fidelity-and-provenance
paragraph, so the reviewed text differs from the page as it stands and
no record fixes the date and text it read; its harness is preserved
verbatim under
[[theory/g2_divergence/zeta/L438_blind_main_term/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report, grade or subject date, so
it confers no tier: no verification record of an independent
review of this claim is retained in this repository.

## Roadmap

The mathematics is closed -- a fully quantified identity, proved for
all (d, y, A, j), with no doors and no disclosed gaps. Open on the
record side:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a
  report of an independent fresh-context refutation review naming
  its subject date, paths and verdict, graded by a separate
  grader. The review described in Standing left only its harness
  there.
