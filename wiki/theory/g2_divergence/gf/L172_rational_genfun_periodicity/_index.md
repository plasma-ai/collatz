---
name: theory/g2_divergence/gf/L172_rational_genfun_periodicity
desc: |
  L172 (rational genfun periodicity, Lemma A): a rational
  forward-orbit generating function forces an eventually periodic
  orbit, for every parity-driven affine system (ax+k)/2^sigma with
  a >= 3 odd, k odd -- in particular 3x+1, 3x-1, 5x+1, both
  normalizations, all integer seeds. Corollaries: exact rationality
  biconditional with simple poles at roots of unity; divergent
  orbits have irrational GFs; resolves the Bell-Lagarias Acta
  Arith. 170 (2015) sec.-7 open problem. Proved.
tags: []
sources: []
id: L172
statement: |
  Setting: fix an odd integer a >= 3, an odd integer k, and a
  normalization sigma in {0, 1}; define the parity-driven affine
  map U on Z by U(x) = (a x + k) / 2^sigma for x odd and
  U(x) = x / 2 for x even (sigma = 0 is the unshortened
  normalization, U = C; sigma = 1 the shortened, U = T; named
  instances a = 3, k = 1; a = 3, k = -1; a = 5, k = 1 -- both
  normalizations, all integer seeds). For n in Z let a_m = U^m(n)
  and let F_n(z) = sum_{m>=0} a_m z^m be the forward-orbit
  generating function (integer coefficients, positive radius of
  convergence; "rational" may be read analytically or formally --
  the readings coincide for series of positive radius).
  Lemma A: if F_n is a rational function, then the orbit (a_m) is
  eventually periodic.
  Corollary C1 (exact biconditional): F_n is rational <=> the
  orbit of n is eventually periodic <=> F_n is rational with all
  poles simple and located at roots of unity.
  Corollary C2 (divergence signature): a divergent orbit
  (|a_m| -> infinity; the only alternative to eventual
  periodicity) has irrational F_n.
  Corollary C3 (Bell-Lagarias sec.-7 resolution): for the
  shortened map T_k (a = 3, k = +-1) and any seed n >= 1, the
  forward-orbit generating function of Bell-Lagarias (7.2)
  (introduced by Berg-Meinardus at k = 1)
  h_{k,n}(w) = sum_{m>=0} T_k^m(n) w^m is rational if and only if
  the orbit of n is eventually periodic; in particular a divergent
  trajectory has non-rational h_{k,n} -- justifying the
  expectation stated as an open problem in Bell-Lagarias, Acta
  Arith. 170 (2015), no. 2, sec. 7. [map: parity-driven affine
  systems (ax+k)/2^sigma, both normalizations]
status: proved
tier: 0
lean: Collatz.L172.claim
depends_on: []
created: 2026-07-23T22:30:00Z
updated: 2026-12-05T03:44:34Z
---

# theory/g2_divergence/gf/L172_rational_genfun_periodicity

[[theory/g2_divergence/gf/_index|..]]

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/_proof|_proof]]: Proof of L172 (Lemma A + C1-C3): Fatou's normalization gives an integer
linear recurrence, mod-2 pigeonhole makes the parity word
eventually periodic, the period-composite affine return map has
e >= 1 halvings, and the 2-adic valuation escape pins the
subsequence to the fixed point; assembly by determinism. With the
expanding-cycle realization table, the Bell-Lagarias sec.-7
instantiation, and an independent Skolem-Mahler-Lech spine.

[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/_index|evidence/]]: Machine evidence for L172: exact return-map data for the
expanding-cycle realization table (3x-1 cycles, mirrors, 5x+1
companions), the C1 identity (1 - z^p) F_n = polynomial on ~200
eventually periodic orbits across all six covered systems, the
onset sharpening, parity structure, the 5x+1-of-7 divergent-side
control, and mutation controls. Exact arithmetic; exit 0 = green.

***

**Significance.** This is the entry point of the generating-function lane: it
converts the divergence question into an irrationality question. If any orbit of
the [[theory/g2_divergence/_index|area chapter]]'s maps diverges, its generating
function F_n is irrational (C2); every analytic attack on divergence through F_n
starts from this exact biconditional. Instantiated at a = 3, k = +-1, sigma = 1
it resolves the open problem of
Bell-Lagarias
2015 section 7 -- their paper proves natural-boundary results for
*inverse*-orbit generating functions and leaves the forward-orbit rationality
question open; C3 closes it in the expected direction. C3's display instantiates
the two Collatz-family members k = +1 and k = -1; the section-7 family runs over
odd k == +-1 (mod 6), and every such k lies inside Lemma A's scope (all odd k,
all odd a >= 3), so the resolution covers the full quoted family -- the display
names its headline members, not a narrower theorem.

**Fence (honesty).** Nothing here approaches D2-exclusion, and
nothing here discriminates the divergence half: the statement and
proof are uniform in (a, k, sigma) and hold verbatim for 5x+1, so
Lemma A carries no information that could separate 3x+1 from systems
believed to have divergent orbits. Rationality <=> eventual
periodicity is universal across parity-driven affine systems; where
a = 3 versus a = 5 must matter lives strictly downstream, in
[[theory/g2_divergence/gf/L180_pinning_package/_index|L180]] (the pinning
package, whose wall theorems and open doors consume this claim).
The claim also carries no
information about *which* fate holds for any particular orbit.

**Statement provenance.** The statement is faithful to the frozen
statement of record; no repairs were needed. "Rational" is
deliberately double-read (analytic/formal, coinciding at positive
radius); the corollary C1 pole conditions are output, not hypothesis
-- a general integer series needs a growth hypothesis for any such
converse (z/(1-z)^2 is rational with integer coefficients, a double
pole at 1, and a non-eventually-periodic coefficient sequence; no
contradiction, since (m) is not a U-orbit).

**How to verify.** [_proof.md](_proof.md) is the complete argument,
self-contained modulo two published citations: Fatou's 1906
normalization of the denominator (Step 1) and, for the alternate spine only, the classical
Skolem-Mahler-Lech theorem. The attack surface is Step 3 (eventual
versus pure periodicity of the parity word), Step 4 (e >= 1;
integrality of c), Step 5 (valuation bookkeeping), Step 6
(subsequence-to-orbit propagation), and C1's pole-simplicity claim.
`evidence/main.py` machine-checks every load-bearing computation:
the expanding-cycle realization table (exact return-map data q, x*
for the three 3x-1 cycles and their k = +1 negative-seed mirrors),
the C1 identity (1 - z^p) F_n = polynomial on eventually periodic
orbits across all six covered systems, the onset sharpening (orbit
preperiod = parity-word periodicity onset, period for period), the
structural e >= 1 / no-consecutive-odd facts, and mutation controls.
The Bell-Lagarias PDF section 7 should be read directly (carded in
the library).

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md).
The proof was re-derived fresh for this page, in the one-stroke form in which
the 2-adic valuation escape handles the contraction and expansion branches
uniformly; the older contraction/expansion case split is retained as an
expository remark because it locates the expanding-cycle realization data. A
second, independent proof spine (Skolem-Mahler-Lech on the stream 2
a_{m+1} - a_m) is recorded as a remark in _proof.md. The prior-art positioning
of the back half of the argument (parity-word periodicity => orbit periodicity,
close to known 2-adic arguments around Lagarias's periodicity conjecture) is
tracked by the open door
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|prior_art_positioning]].
The prior-art check affects only the attribution of C3, which follows
throughout the Bell-Lagarias family by combining Fatou's denominator
normalization and a finite-state argument modulo 2 with Corollary 2.1b and the
page-37 dichotomy of Lagarias (1990) applied to the T_1-orbit of n/k, leaving
priority for the resolution open.
Whatever that door's literature verdict, the corpus already holds the back
half's rigidity object on the 3n+1 diagonal, author-recorded at tier 0 with
its kernel declaration `Collatz.L260.claim` retained:
[[theory/wall/wallb/d1/L260_schedule_rigidity/_index|L260's schedule rigidity (T1)
proves that an eventually periodic parity word forces an eventual cycle, via
the unique 2-adic realizer of the period-composite affine map -- the same
object Steps 4-6 deliver, stated for T on the positive integers (a = 3, k = 1,
sigma = 1)]] -- an in-corpus anchor for the back half independent of the
citation check, with those Steps 4-6 the (a, k, sigma)-uniform generalization
the wall can cite off that diagonal.
The upgrade of the biconditional from rational to holonomic -- gated on a
holonomic Skolem-Mahler-Lech theorem (Rubel's problem, open; partial result
Bell-Burris-Yeats arXiv:1105.6078) and explicitly unable to touch the D2 hole --
is parked behind the dormant door
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/mt2_holonomic_upgrade/_index|mt2_holonomic_upgrade]].
The sign-detection probe-design space is closed and recorded on the walled
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/sign_detection_channels/_index|sign_detection_channels]]
door.

Author-recorded (tier 0): the warrant on this page is the self-contained proof
above, the machine evidence under `evidence/`, and the kernel proof
`Collatz.L172.claim` described in the Kernel surface paragraph below, which
passes the axiom audit but has had no independent whole-statement fidelity
audit and so lifts no tier by itself. This card describes a fresh-context
refutation review that confirmed fidelity to the frozen row ("no repairs
needed" verified; the sign-transport amendment correctly subsumed by the
uniform 2-adic escape; no prior tier-2 standing inherited -- no frozen artifact
in this tree carried an L172 declaration, and the kernel surface below warrants
no tier by itself); re-derived every proof step hostilely (the Fatou
normalization, the companion mod-2 pigeonhole with its eventual-only caveat,
the composite-affine integrality induction, the e >= 1 trichotomy including the
airtight sigma = 0 all-odd case, the valuation-escape contradiction correct in Q
with no completion needed, the determinism assembly, C1 pole simplicity, and
the divergence dichotomy), with the realization table and the SML second spine
recomputed by hand; found both evidence modes green with mutation probes
convicting loudly; verified both doors faithful to the old Rubel/MT2 pinning
and the un-re-verified Lagarias-1990 citation's honest tracking; and mounted an
original exotic-system sweep -- the claim is uniform in (a, k, sigma) but all
filed evidence lives on 6 systems, so the review swept 100 systems (a in
{3,5,7,9,11}, odd k in [-9, 9], both norms, seeds |n| <= 200; 14,708 closed
orbits), verifying on each the Step-5 by-products a false proof would break,
with zero failures -- that failed to refute the claim. The review's one low
finding (C3's display names k = +-1 where the resolved Bell-Lagarias family is
odd k == +-1 (mod 6)) is folded above as the display-scope note. The review's
harness is preserved verbatim under
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/verify/_index|evidence/verify/]]
as a reviewer leg, without a report, grade or subject revision, so it confers
no tier: no verification record of an independent review of the whole claim is
retained in this repository.

**Focused review of the attribution.** On 2026-12-05 an independent
fresh-context reader (GPT-6), author of none of these pages, examined whether
the attribution of C3 survives either outcome of the prior-art check. Its
report is filed as
[[theory/g2_divergence/gf/L172_rational_genfun_periodicity/evidence/verify/c3_attribution_review|c3_attribution_review]].
It took the cited theorem statements as premises, checked their hypotheses
against the orbits in C3, and derived C3 from them for the whole Bell-Lagarias
family. Its verdict is that the Standing sentence it examined, which called the
novelty framing of the Bell-Lagarias resolution unaffected by the prior-art
check, is false: what the check leaves untouched is correctness, and what it
moves is the attribution. It found shown the application of the finite-state
deduction to this series and its combination with the published parity result;
it found neither the first appearance of that application nor priority for the
assembled resolution established. The review carries no tier and changes no
statement, status or tier. It did not repeat the literature scan recorded in
_proof.md or the refreshed sweep that the Corollary 2.1b lead reports, so
priority for the
front-half application and for the assembled resolution is unchecked beyond the
works the report names; it did not collate the held Bell-Lagarias preprint with
the journal text, audit the proofs of the cited theorems, or review the rest of
this claim, its Lean proof, its evidence or its dependents.

**Where the text differs from the reviewed text.** The review read this card,
_proof.md, the prior_art_positioning door, the leads lagarias_1990_cor21b and
lane_hardening_pass and the leads index as they stood on 2026-12-05. The
statement field, the proof of Lemma A and C1-C3, the evidence and the Lean
proof are unchanged. The sentences that assigned credit are corrected to what
the review found shown:

- this card, Standing: the sentence on the prior-art check is the one the
  review gave, in this page's typography;
- _proof.md, "Attribution and prior art": the claim is called a statement about
  the Berg-Meinardus object, no longer a new one; the positioning paragraph
  says what the page contributes, that its first appearance and priority for
  the assembled resolution are not established, and that the Bell-Lagarias
  citation and open question show what those authors put in print;
- the prior_art_positioning door: its two sentences on the narrowed novelty
  and on the consistency check say the same;
- the lagarias_1990_cor21b lead: its sentence on the novelty fence and its
  sentence on the consistency check say the same;
- the lane_hardening_pass lead: its in-corpus anchor is called an internal
  reference on one instance that settles no priority.

**Kernel surface.** The Lean triple `Collatz.L172.statement` /
`Collatz.L172.claim` (module
`Collatz.G2Divergence.L172_RationalGenfunPeriodicity`) renders the
whole statement as six named parts — the setting's named-map
conventions (the a = 3, k = 1 instance identified with the frozen
core's C and T on the natural numbers), Lemma A, C1 both faces, C2
dichotomy and divergence signature, and C3 at the displayed members
k = +-1 with seeds n >= 1 — and passes the axiom audit on the
standard trio. Rendering conventions, per the statement's own
license: "rational" is read formally (Q F = P as formal power
series over Z, Q != 0; the analytic reading is not formalized), and
C1's pole face is
rendered as clearability by a denominator of the exact form
1 - X^p — squarefree with root set exactly the p-th roots of unity,
which is precisely the simple-poles-at-roots-of-unity form for
series with no pole at 0 (orbit generating functions have none).
The kernel proof route deviates from [_proof.md](_proof.md) in two
ways documented in the module header (statements exact): Step 1's
Fatou citation is not consumed — the cleared identity is reduced
mod 2 first, yielding directly the monic-head parity-word recurrence
Step 3 consumes — and Steps 4-6 run in cleared integer form, the
Step-5 valuation escape transcribed to plain-Z divisibility. The
non-author whole-statement fidelity audit that a tier-2 assertion
requires has not run; the kernel proof is retained as author
evidence and lifts no tier, so the row stays author-recorded.

## Roadmap

- [ ] Tier 2 needs, beside the kernel proof `Collatz.L172.claim`, a retained
  record under `evidence/verify/` of an independent whole-statement fidelity
  audit (subject date, paths, verdict) graded by a separate grader, with
  the clean-checkout Lean gate run by a non-author at promotion. Tier 1 needs
  a report of an independent fresh-context refutation review with the same
  identity and a grade by a grader distinct from author and reviewer; the
  retained reviewer harness under `evidence/verify/` is a leg, not a report.
- [ ]
  [[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/prior_art_positioning/_index|prior_art_positioning]]
  -- keep the post-2015 resolution sweep fresh (correctness unaffected
  either way); the Lagarias 1990 Cor. 2.1b (p. 38) citation for the proof's
  back half matches the held scan and is recorded in _proof.md.
- [ ] Dormant channels, parked:
  [[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/parity_series_probe/_index|parity_series_probe]],
  [[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/v_bridge_variation_family/_index|v_bridge_variation_family]],
  [[research/g2_divergence/gf/rational_genfun_periodicity_l172/doors/mt2_holonomic_upgrade/_index|mt2_holonomic_upgrade]]
  (the last gated on Rubel's problem moving in the literature).

**Next:**

1. prior_art_positioning -- the only open door: pin the novelty
   line with verified citations.
2. parity_series_probe -- the lane's cheapest untouched formal
   surface (the unconditional Szego iff chain), never attacked by
   any increment; the natural first dormant door to wake.

## Research

Approaches and exploratory work concerning L172 are collected in
[[research/g2_divergence/gf/rational_genfun_periodicity_l172/_index|its research collection]].
