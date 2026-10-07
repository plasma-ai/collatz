---
name: theory/g2_divergence/bx/L156_wsat_engine_witness
desc: |
  L156 (W-SAT, the Ax2-window-saturating witness; FENCED form -- root
  non-periodic): for each gauge eps a structure with genuine labels
  and surgered sizes s(O) = (2/3)(s + C1) satisfying the ENGINE
  HYPOTHESIS SET of the phase-average engines while violating SL(i)'s
  upper face at every O-edge by exactly (2/3)C1: the engine subset
  entails neither the face nor its additive constant. Not a full
  class-A member; full-class non-entailment OPEN. Proved (fenced);
  map: genuine eps-systems as label carriers.
tags: []
sources: []
id: L156
statement: |
  Fix a gauge eps in {+1, -1}, a constant C1 >= 1, a root size
  S0 >= 2 C1, and an even genuine root u0 with 3 not dividing u0 that
  is NON-PERIODIC in the eps-system (the fence; canonical instances
  u0 = 8 at eps = +1, u0 = 4 at eps = -1). Define the structure
  W-SAT(eps; C1, S0): its point set, labels, and dynamics are the
  genuine eps-system's backward tree of u0 (forward odd step
  u -> (3u + eps)/2, even step halving; for eps = +1 this is the
  shortcut map T), and its size function is surgered on that tree by
  s(u0) = S0, s(E-child) = 2 s(parent), s(O-child) =
  (2/3)(s(parent) + C1). Then, with the instance (C1, S0) = (3, 10)
  machine-checked at both gauges: (i) COMPLIANCE -- W-SAT(eps)
  satisfies the ENGINE HYPOTHESIS SET, i.e. every hypothesis the
  phase-average engines (per L95/L103/L130 and the tree floor L97)
  consume: the 2-Lipschitz normalization (equality at E-edges);
  finite sublevel sets (properness, by the Ratio-Floor Lemma
  r = s/label >= min(S0/u0, 2 C1) plus tree label-injectivity, which
  is where the fence is consumed); the Lemma-S branch of Ax2 WITH
  EQUALITY, s(O) = (2/3)(s + C1); the (D1)/(D2) windows of the BX
  difference system with (D2) saturated at its (4/3) C1 form; and the
  full BX(eps, K) LABEL package for every K. (ii) VIOLATION -- at
  EVERY O-edge, SL(i)'s upper face fails:
  s(O-child) - (2/3) s(parent) = +(2/3) C1 > 0, and the additive gap
  to the genuine eps-law u = (2w - eps)/3 applied to sizes (i.e.
  against the reference (2/3) s(parent) - eps/3) is exactly
  (2/3) C1 + eps/3 per O-edge. (iii) NON-ENTAILMENT (engine subset) -- no statement
  derivable from the engine hypothesis set alone entails SL(i)'s
  upper face, its additive constant, or the exact identity
  3u = 2w - eps: any such derivation would hold in W-SAT(eps), which
  satisfies the set and violates the face. SCOPE: W-SAT is NOT a full
  class-A member -- the two-sided counting axiom Ax1 provably fails
  on it (sizes inflate by >= 5/4 over distinct integer labels) and
  its sizes are non-integral -- so compliance and non-entailment are
  claimed at the ENGINE SUBSET ONLY; the full-class (Ax1-Ax3 + BX)
  non-entailment is OPEN. The UNFENCED form (u0 allowed periodic) is
  REFUTED: five eps = -1 periodic roots {10, 34, 68, 82, 136} break
  finite-sublevel properness (backward cycle laps contract at 8/9 and
  2048/2187), and u0 = 2 at eps = +1 breaks label injectivity. The
  b1kl-family consumption reading and the four-locus breakage mapping
  onto L105's consumption table are subject-commentary at L105's own
  standing, NOT certified consequences of this claim. [map: genuine
  eps-systems (3n+1 and 3n-1, shortcut form) as label carriers; the
  witness is a size-surgered structure, not a class-A member; nothing
  here asserts anything about the truth of convergence statements for
  any system]
status: proved
tier: 0
depends_on: [L96]
created: 2026-07-23T21:50:00Z
updated: 2026-10-07T20:08:29Z
---

# theory/g2_divergence/bx/L156_wsat_engine_witness

[[theory/g2_divergence/bx/_index|..]]

[[theory/g2_divergence/bx/L156_wsat_engine_witness/_proof|_proof]]: Proof of L156 (fenced W-SAT witness): construction, Size-Floor and
Ratio-Floor lemmas (fence consumed at the injectivity step),
compliance with each engine hypothesis, the exact violation
arithmetic both gauges, the non-entailment inference, the
refutation record of the unfenced form, and the commentary section
with its status marked.

[[theory/g2_divergence/bx/L156_wsat_engine_witness/evidence/_index|evidence/]]: Machine evidence for L156: the surgered backward trees at the
canonical fenced roots both gauges (compliance, violation,
ratio-floor, and injectivity checks on the box), the fence
verification by exact cycle detection, the periodic-root
refutation of the unfenced form reproduced (lap slopes 8/9 and
2048/2187), the drift recursion, and the breakage-zone placement
integers.

***

**Significance.** The adversary side of the engine ladder: where
[[theory/g2_divergence/bx/L95_level2_phase_engine/_index|L95]],
[[theory/g2_divergence/bx/L103_level3_phase_engine/_index|L103]], and
[[theory/g2_divergence/bx/L130_windowed_level3_engine/_index|L130]] certify
what the engine hypothesis set DOES yield, this page fences what it
does NOT: the signed additive constant of the odd-step size law. The
engines consume only the unsigned upper window
s~(O) <= (2/3) s~ + (4/3) C1; the genuine arithmetic realizes the
signed constant -eps/3 strictly inside that window. W-SAT saturates
the window while violating the genuine face at every O-edge, so no
engine of this family can derive the face -- or any signed additive
datum -- from its own hypotheses. Combined with the transport and
witness results of the area
([[theory/g2_divergence/kl/L102_kl_profile_transport/_index|L102]]
exponent-complete transport,
[[theory/g2_divergence/kl/L99_sw_full_package/_index|L99]] fat-bad-set
witness), this pins the surviving channel
for any divergence-elimination mechanism to the SIGNED
ADDITIVE/PLACEMENT term: fixed-level class data, uniform-theta
floors, and sign-blind statistics are all provably insufficient, and
this page is the witness for the additive leg of that
characterization.

**The fence, honestly.** The statement is proved ONLY for non-periodic roots,
and this is load-bearing, not decorative. As originally pinned, part (i) claimed
properness for every admissible root; that form is REFUTED: at the five eps = -1
periodic roots 10, 34, 68, 82, 136 the backward tree revisits its own root label
every cycle lap while the surgered sizes contract per lap (affine lap maps with
slopes 8/9 on the 3-cycle and 2048/2187 on the 11-cycle, both < 1), so
infinitely many tree nodes carry bounded size and finite-sublevel properness
fails; at eps = +1 the periodic root u0 = 2 already breaks the label-injectivity
step. The unfenced form never entered the registry of proved claims; the fenced
form was minted directly at the corrected scope. The refutation is recorded as a
walled door
([[research/g2_divergence/bx/wsat_engine_witness_l156/doors/unfenced_form/_index|unfenced
form]]), and the evidence reproduces the counterexample laps as checks. Under
the fence, injectivity is a two-line argument (a repeated label would force the
root to be periodic) and everything downstream is sound.

**Scope honesty: engine subset, not class membership.** W-SAT is not
a class-A member and no membership claim is made: the frozen
counting axiom Ax1 is two-sided, and the Ratio-Floor Lemma itself
shows W-SAT's sizes inflate by at least min(S0/u0, 2 C1) over
distinct integer labels, capping counts at a proper fraction of N --
no constant repairs that. Its sizes are also non-integral (26/3 at
the first O-edge of the canonical +1 instance) where the frozen
interface demands integers. The witness therefore fences the ENGINE
SUBSET -- Lemma-S window, BX labels, properness, (D1)/(D2) -- which
is exactly what the engine family consumes; whether a
counting-compatible surgery can extend the non-entailment to full
class A is OPEN and is this page's named successor (see the doors).

**Commentary fenced off.** Two readings recorded alongside the
original result are commentary, not certified consequences, and are
kept out of the claim: the operational rider that the b1kl engine
family "consumes exactly this size-input set" (it rests on L105's
consumption certificate -- L105 is the SUBJECT witnessed against,
cited at its own standing, never a dependency; every genuine law
used in the proof is re-derived inline), and the four-locus mapping
of the breakage onto L105's table (exact-grade bookings fail,
slack-grade bookings survive). Both are preserved in _proof.md's
commentary section with their status marked.

**How to verify.** [_proof.md](_proof.md) is the complete argument:
the construction, the Size-Floor Lemma (s >= 2 C1 everywhere), the
Ratio-Floor Lemma with its two-case O-edge analysis and the
injectivity step that consumes the fence, compliance hypothesis by
hypothesis, the exact violation arithmetic at both gauges, and the
non-entailment inference. `evidence/main.py` rebuilds the surgered
backward trees at the canonical roots (both gauges), checks
compliance and violation edge by edge on the box, verifies the ratio
floor and (+1) monotonicity, verifies the FENCE (both canonical
roots non-periodic, by exact forward-orbit cycle detection),
reproduces the refutation of the unfenced form (the five periodic
roots are periodic; their backward cycle laps contract at exactly
8/9 and 2048/2187), and checks the drift recursion and the
breakage-zone placement integers.

**Dependency roles.**
[[theory/g2_divergence/bx/L96_backward_package_bx/_index|L96 supplies the
BX label package and the (D1)--(D3) size-window forms that W-SAT is
built to satisfy]].

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L156 as the witness fencing its engine subset: at a non-periodic root
W-SAT satisfies the engines' hypothesis set while violating SL(i)'s
upper face at every O-edge]].

**Standing.** Proved at the FENCED statement by the self-contained
argument in [_proof.md](_proof.md).
The statement above is the registry-pinned fenced form -- the fence
(root non-periodic) is part of the claim, the periodic-root
refutation is part of the record, and the unfenced form is not
claimed anywhere on this page. Author-recorded (tier 0): the
retained verification material is a reviewer harness, kept verbatim
under
[[theory/g2_divergence/bx/L156_wsat_engine_witness/evidence/verify/_index|evidence/verify/]]
as a leg without a report, grade or subject revision, so it confers
no tier. This card describes the fresh-context refutation review
that produced it: the review -- the fenced form scrutinized hardest
-- matched the filed statement to the registry-pinned form with the
recorded caveat carried verbatim and the unfenced history declared
in all four places; re-derived the proof by hand (Ratio-Floor both
cases and gauges, the two-line injectivity-under-fence argument, the
Size-Floor induction, the exact violation arithmetic, the lap maps,
and the a-fortiori non-entailment inference); confirmed both
evidence modes green with four mutation probes convicting red and
fast (replacing the canonical root by a periodic one kills both the
fence check and injectivity -- the fence has real teeth in the
evidence); and mounted original attacks (the periodic-root
completeness sweep to 2*10^5 both gauges -- the refuter set is
exactly the recorded one -- plus the general-quantifier
compliance/violation sweep at five (C1, S0) pairs including the
tight boundary, and a depth-17 injectivity probe) that failed to
refute the claim. One review phrasing finding is folded in the
statement (the gap clause says "applied to sizes"); the
dependency note stands as filed (L105 is attributed commentary,
never a dependency -- cleaner than the row and declared in prose).

## Roadmap

The delivered fenced witness and the described scrutiny are folded
into the standing prose. Open:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The retained
  reviewer harness there is a leg, not a report.
- [ ] Full-class (Ax1-Ax3 + BX) non-entailment --
  [[research/g2_divergence/bx/wsat_engine_witness_l156/doors/counting_compatible_surgery/_index|counting_compatible_surgery]].
- [ ] Threshold-rung successor (design complete, unbuilt) --
  [[research/g2_divergence/bx/wsat_engine_witness_l156/doors/threshold_rung_spec/_index|threshold_rung_spec]].
- [ ] Breakage-zone exponent-mode witness --
  [[research/g2_divergence/bx/wsat_engine_witness_l156/doors/exponent_mode_witness/_index|exponent_mode_witness]].

**Next:**

1. Attempt the counting-compatible surgery (violation on a sparse
   subtree, explicit counting budget, integral sizes) -- or the
   opposite walling theorem; either outcome sharpens the area's
   characterization.
2. Build the T = 6 threshold rung with the recorded
   witness-vs-hypothesis split (SL2 lower faces as explicit
   hypotheses, size-threshold boundary machinery).
3. Prove the sharp amortized-alpha-window statement the properness
   obstruction forces on the exponent-mode witness.

## Research

Approaches and exploratory work concerning L156 are collected in
[[research/g2_divergence/bx/wsat_engine_witness_l156/_index|its research collection]].
