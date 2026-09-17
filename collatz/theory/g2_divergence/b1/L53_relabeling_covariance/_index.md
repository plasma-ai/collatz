---
name: theory/g2_divergence/b1/L53_relabeling_covariance
desc: |
  L53 (relabeling covariance of counting floors): a uniform-theta
  counting floor #(S cap [1,x]) >= c(x/q)^theta transfers under any
  strictly increasing relabeling phi of bounded linear distortion,
  with the SAME exponent theta and constant c(2 lambda)^(-theta).
  Method fence: uniform-theta floors alone cannot separate genuine
  dynamics from relabeled fakes, so a +1-specific basin-density
  input must break relabeling covariance. Proved.
tags: []
sources: []
id: L53
statement: |
  Map-agnostic (no Collatz map enters the claim; the lemma is a
  statement about counting functions on Z_{>=1}). Let
  phi: Z_{>=1} -> Z_{>=1} be strictly increasing with bounded
  linear distortion: there are lambda >= 1 and Delta >= 0 with
  |phi(n) - lambda n| <= Delta for all n in Z_{>=1}. Let
  q in Z_{>=1}, c in (0, 1], theta in (0, 1], and let S be ANY
  subset of Z_{>=1} whose counting function has the uniform floor
  #(S cap [1, x]) >= c (x/q)^theta for all real x >= q. Then the
  relabeled set phi(S) satisfies, for all real
  N >= 2 lambda (q + Delta + 1):
  #(phi(S) cap [1, N]) >= c (2 lambda)^(-theta) (N/phi(q))^theta.
  Same exponent theta; the constant degrades by the factor
  (2 lambda)^(-theta) >= 1/(2 lambda) only. Nothing about S, phi,
  or any dynamics producing S is used beyond the displayed
  hypotheses. THE CLAIM IS THE LEMMA ONLY: the tandem consequence
  ("uniform-theta floors cannot control basin density") is recorded
  in the standing prose at inform grade and is not part of this
  claim.
status: proved
tier: 0
depends_on: []
created: 2026-07-23T21:25:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/b1/L53_relabeling_covariance

[[theory/g2_divergence/b1/_index|..]]

[[theory/g2_divergence/b1/L53_relabeling_covariance/_proof|_proof]]: Proof of L53 (relabeling covariance): three exact steps -- the
pullback of [1, N] under a strictly increasing phi is an exact
initial interval [1, L(N)]; bounded linear distortion gives
L(N) >= N/(2 lambda) above the threshold; the floor fires at
L(N) and re-anchors at phi(q) via phi(q) >= q. No computation is
load-bearing.

[[theory/g2_divergence/b1/L53_relabeling_covariance/evidence/_index|evidence/]]: Machine evidence for L53: distortion certificates for the two
ledger relabelings, the exact-pullback identity, the interval
bound L(N) >= N/(2 lambda), the sample hypothesis floor
(squares, c = 1/2, theta = 1/2), and the end-to-end transferred
floor at arrival-point resolution -- all exact integers.

***

**Significance (a method fence).** This lemma is negative space: it
excludes nothing about any specific system, and that is its point.
Any theorem schema of the form "uniform-theta predecessor-counting
floors hold" is relabeling-covariant -- it survives transport by any
strictly increasing, boundedly-distorted relabeling of the integer
labels, with the exponent preserved verbatim and only the constant
and threshold rescaled. Counting floors of the shape proved by
[[theory/g2_divergence/b1/L81_power_law_size_floor/_index|L81]] and
[[theory/g2_divergence/b1/L104_sharpened_power_floor/_index|L104]] (and the
predecessor engines behind them,
[[theory/g2_divergence/b1/L40_root_uniform_predecessor_pressure/_index|L40]]
and
[[theory/g2_divergence/b1/L52_predecessor_floor_sharpened/_index|L52]])
therefore hold equally inside relabeled fake systems, for any theta.

**The tandem consequence (inform grade, NOT part of this claim).**
Applied to the two-track witness constructions
([[theory/g2_divergence/b2/L49_two_track_witness/_index|L49]], the sibling
claim supplying the fakes), the lemma yields: uniform-theta counting floors
ALONE, for ANY theta, cannot separate the genuine system from fakes
with positive-density bad sets, and so cannot control basin density.
A +1-specific input controlling basin density must BREAK relabeling
covariance -- it must consume the additive/positional structure of
the integer labels (2-adic/valuation arithmetic, residue anchoring),
not merely their counting/order structure. This consequence
load-bears on L49 for its witness half (the fakes providing the
positive-density bad sets); it is recorded here at inform grade and
rises only with L49. The lemma proper is self-contained and
dependency-free.

**Instantiation ledger (how the distortion parameters look in
practice).** The order isomorphism g onto the non-multiples of 5 has
|g(n) - (5/4) n| <= 1 (lambda = 5/4, Delta = 1); the dilation
phi(n) = 5n is the exact case lambda = 5, Delta = 0. Under either,
an L40-grade floor (theta = 9/40) transfers with theta intact and
constant c (2 lambda)^(-theta) -- these are the parameter values at
which the consequence above fires against the two-track fakes.

**Scope honesty.** The lemma is deliberately map- and sign-agnostic: it is a
statement about what counting-grade inputs TRANSPORT, and it excludes nothing
itself. There is no exclusion mechanism here to over-fire; falsifier fixtures
aimed at exclusion claims do not apply. Its role for the divergence program is
to say where NOT to look for the missing +1-specific invariant, sharpening the
"what input beyond integrality controls basin density" question by naming the
invariance class such an input must violate. That guidance is woven into
[[research/g2_divergence/b1/power_law_size_floor_l81/doors/density_clash/_index|L81's
density_clash door]] (the covariance fence recorded there is exactly this
lemma).

**How to verify.** [_proof.md](_proof.md) is the complete argument --
three exact steps (pullback, distortion control, re-anchoring), no
computation load-bearing. `evidence/main.py` machine-checks the
chain's inequalities on concrete instances: the exact-pullback
identity for sample relabelings, the distortion certificates
(4-integer inequalities for g and the dilation), the interval bound
L(N) >= N/(2 lambda), and the end-to-end transferred floor at a
sample floored set, all in exact integer/rational arithmetic at
arrival-point resolution (covering all real N in range).

**Area frame.** [[theory/g2_divergence/_index|The g2_divergence chapter frames
L53 as the ladder's fence from above: the covariance lemma naming the
invariance class any basin-density input must break]].

**Standing.** Proved by the self-contained argument in
[_proof.md](_proof.md). The statement is the lemma only, deliberately
scoped; the tandem consequence is kept at inform grade in the prose
above with its L49 load-bearing named. One editorial narrowing vs
the registry row, declared here: the row leaves c and theta
unrestricted where this statement pins both to (0, 1]. The
restriction is checkability-only, not load-bearing -- the proof uses
only lambda >= 1, and the lemma holds outside the stated ranges
(verified at c = 3, theta = 1/2, S = Z+); every in-corpus consumer
(theta = 9/40, 27/64; c <= 1) sits inside it. The claim is recorded by
its author (tier 0). This card describes a fresh-context refutation
review that matched the filed inequality, constant, threshold, and
mandatory fencing to the row of record; re-derived all three proof steps
by hand (pullback exactness, the floor bookkeeping including the -1, the
re-anchoring via phi(q) >= q); confirmed the evidence green both modes
with three mutation probes convicting red and fast; and mounted a
property-based refutation attempt on the lemma itself -- 25
adversarially tight instances (extremal sets at the floor, maximal
one-sided distortions, N swept at integer resolution from the exact
threshold) plus ledger certificates re-verified exhaustively to 10^6 --
that failed to refute the claim. No second-route harness is filed: the
review's instances are property-random and the primary evidence already
covers the chain shape. No record of that review (revision, scope,
verdict, grade) is retained under `evidence/verify/`, so it confers no
tier.

## Roadmap

The delivered lemma, its inform-grade tandem consequence, and the
described scrutiny are folded into the standing prose. The
verification record and one editorial item stand:

- [ ] Tier 1 needs a retained record under `evidence/verify/`: a report
  of an independent fresh-context refutation review naming its subject
  revision, paths and verdict, graded by a separate grader. The review
  described in Standing has none.
- [ ] Declared editorial narrowing stands: c and theta pinned to
  (0, 1] where the row leaves both unrestricted (checkability-only;
  the proof uses only lambda >= 1).

**Next:**

1. Lift the (0, 1] pins to the row's unrestricted ranges if a
   consumer ever needs them -- the lemma is already verified outside
   the stated ranges (c = 3, theta = 1/2, S = Z+).
2. Re-point the inform-grade tandem prose when L49's standing moves;
   no mathematical work is open on the lemma itself.
