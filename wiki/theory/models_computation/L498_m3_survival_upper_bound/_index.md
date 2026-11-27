---
name: theory/models_computation/L498_m3_survival_upper_bound
desc: |
  L498 (m3 survival upper bound): all-k upper bound on the m = 3
  never-dip survival count -- N3(k)^65 <= R^k with
  R = 65^65/(24^24 41^41) < 2^65, by endpoint relaxation, the
  rational tilt t = 41/24, and the Beatty floor
  65 nu3(k) >= 41k + 1 from the single integer inequality
  3^41 < 2^65. The growth rate is at most r3 = R^(1/65), isolated
  in (19319/10000, 1932/1000); never-dip class density decays
  geometrically. b-blind; upper bound only; matched pair with
  L497.
tags: []
sources: []
id: L498
statement: |
  Fix the T-form shortcut maps T_{m,b}(n) = n/2 for even n,
  (m n + b)/2 for odd n, at (m, b) = (3, +1) (equivalently
  (3, -1): every object below is b-blind, L48). Survival is the
  coefficient-domination condition of L47: a parity word
  v_1 ... v_k in {0,1}^k with partial ones-counts
  a_i = v_1 + ... + v_i survives through level k iff 3^{a_i} > 2^i
  for every i <= k, and N3(k) denotes the number of length-k
  survivor words -- equal, by the Terras bijection (L47 (iii)), to
  the number of never-dipped residue classes mod 2^k. Let
  nu3(k) be the least a >= 0 with 3^a > 2^k, and set
  R = 65^65 / (24^24 * 41^41), an exact rational. Then for every
  k >= 1: (a) N3(k) <= sum over a >= nu3(k) of C(k, a) (endpoint
  relaxation); (b) N3(k)^65 <= R^k; (c) R < 2^65 -- equivalently
  the single integer inequality 65^65 < 2^65 * 24^24 * 41^41 --
  so that, writing r3 = R^(1/65) (the unique positive real 65th
  root of R; no minimality claim for the annihilating polynomial
  24^24 41^41 x^65 - 65^65), N3(k) <= r3^k for all k >= 1, with
  the exact isolating interval 19319/10000 < r3 < 1932/1000
  (certified by integer cross-multiplication of 65th powers).
  Consequently the never-dipped class density satisfies
  N3(k)/2^k <= (r3/2)^k < (966/1000)^k: geometric decay with an
  exact rational ratio bound. Upper bound only: this claim
  asserts no lower bound on N3(k) and no existence of
  lim N3(k)^(1/k). [map: T-form shortcut; b-blind]
status: proved
tier: 1
depends_on: [L47, L48]
created: 2026-07-23T16:40:00Z
updated: 2026-10-31T22:10:48Z
---

# theory/models_computation/L498_m3_survival_upper_bound

[[theory/models_computation/_index|..]]

[[theory/models_computation/L498_m3_survival_upper_bound/_proof|_proof]]: Proof of L498: endpoint relaxation of the survival condition to
the single constraint a_k >= nu3(k), the rational tilt bound on
binomial tails at t = 41/24, the Beatty floor
65 nu3(k) >= 41k + 1 from 3^41 < 2^65, and the assembly into
N3(k)^65 <= R^k with the isolating interval for R^(1/65).

[[theory/models_computation/L498_m3_survival_upper_bound/evidence/_index|evidence/]]: Machine evidence for L498: both integer inequalities in full,
the swept Beatty floor, the exact tilt identity at t = 41/24,
the isolating interval by cross-multiplication, the per-k chain
against a locally rebuilt survivor count, and three
mutation-falsifiability legs. Exact integer and Fraction
arithmetic; quick ~0.07 s, full ~0.08 s.

***

**Significance.** The descent-relevant half of the m = 3 survival economics: the
never-dip obstruction layer thins geometrically, at a certified rational rate
strictly below 2. The whole bound is bought by two big-integer inequalities --
3^41 < 2^65 (a continued-fraction convergent's worth of information about
log_3 2) and 65^65 < 2^65 * 24^24 * 41^41 -- threaded through a relaxation that
keeps only the endpoint constraint of the survival condition. It is the upper
half of the matched pair with
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]] (the m3
survival growth floor): together they pin the m = 3 survival growth to the
window [19/10, r3] with r3 < 1932/1000, so the analysis is tight to within about
1.7 percent, not vacuously loose. Downstream, the bound is the input that walls
the port of the m = 5 positive-fraction survival mechanism to m = 3 (see
[[research/models_computation/m3_survival_growth_floor_l497/doors/port_the_death_ledger/_index|L497's
port_the_death_ledger door]], brick on this claim).

**Literature.** Prior art, compared and not consumed:
[[../library/lagarias_1985_generalizations/_index|Lagarias 1985 Theorem D
bounds the same survivor count by the same route, at the entropy-floor rate]].
Its proof (pages 9-10) writes the density of integers with stopping time above
k as 2^(-k) |C_2|. Its C_2 is the length-k words with no admissible initial
segment, which are this page's survivor words, so |C_2| = N3(k). It bounds
|C_2| by the binomial tail over ones-counts above k log_3 2 (its (2.19), which
is (a)), then applies Ash's tail estimate to reach
N3(k) <= 2^{H(log_3 2) k} for every k >= 1, H the binary entropy. That rate is
strictly below r3: this page's tilt gives the same bound with log_3 2 replaced
by its convergent 41/65, R being 2^{65 H(41/65)}. The endpoint relaxation
itself is older:
[[../library/terras_1976_stopping_time_problem/_index|Terras 1976 bounds his
tail P[tau >= k] by the same ones-count relaxation in his (12) (p. 246)]],
with a central-limit estimate in place of an exponential rate. This page's own
contribution is the exact rational certificate: the integer inequalities
3^41 < 2^65 and 65^65 < 2^65 * 24^24 * 41^41, and the isolating interval for
r3. The cited statements are claims checked on the two source cards; their
proofs are not verified there.

**Conventions.** T-form shortcut map throughout; survival and the
excess vocabulary are
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47's (the
survival cocycle, whose encoding bridge also gives N3(k) its
never-dip class reading against the fixed-level obstruction sets of
L21)]]. b-blindness -- the identity of
the (3, +1) and (3, -1) counts at every level -- is
[[theory/models_computation/L48_b_blindness_theorem/_index|L48]] and is why
the statement names the pair of rigs at once. Decimal displays
anywhere in this folder are displays only; every asserted comparison
is an exact integer or rational comparison.

**Scope.** Density side of the wall: the claim bounds how fast the
never-dipped fraction of residue classes decays; it says nothing
about any individual integer's orbit, nothing about cycles, and
nothing about divergence. The relaxation direction is one-sided by
construction; the lower-bound direction is
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]]'s.
The upper growth rate is strictly below r3 -- Theorem D (Literature
above) bounds N3(k)^(1/k) by the entropy floor 2^{H(log_3 2)} -- and no
limit existence is claimed here; see the doors for what a bound below
that floor or a limit statement would have to supply.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the survival-spectra lane this claim caps from above:
the m = 3 half of the area's growth-window pinning]].

**How to verify.** Run `evidence/main.py` (quick ~0.07 s, full
~0.08 s): both integer inequalities in full, the Beatty floor swept,
the tilt identity (1 + t)^65 / t^41 = R at t = 41/24 verified as an
exact Fraction identity, the isolating interval, and the per-k chain
N3(k) <= tail(k) and N3(k)^65 <= R^k against an independently
recomputed survivor count (the L47 cocycle DP rebuilt locally,
anchored to a hard-coded known prefix), plus mutation-falsifiability
legs. The all-k quantifier is carried by the proof's Steps 1-3, not
by the finite sweep; see [_proof.md](_proof.md).

**Standing.** Proved (see [_proof.md](_proof.md)); the proof is
five steps of explicit rational arithmetic around the two integer
inequalities. Machine evidence green in quick and full modes.
Proved at tier 1. The whole statement as of 2026-09-18T04:19:12Z survived an
independent fresh-context refutation-charge review (reviewer: fresh-context
session, Claude Fable 5.1; verdict **refutation-failed** -- every
load-bearing step of the five-step proof re-derived from the statement text
and surviving, the three 65th-power certificates and the tilt identity
confirmed by two structurally different primitives, the all-k quantifier
carried analytically by Steps 1-3, a structurally different survivor count
agreeing with the author's and satisfying the chain exactly to k = 600, the
floor equality at k = 19 and k = 84 and the upper endpoint's margin holding
exactly; twelve attacks, six findings, none touching a statement clause or
a proof step), graded **PASS** by a separately spawned fresh-context grader
(Claude Fable 5.1), who re-derived the Beatty floor, the assembly's
strictness and the certificates by its own routes and asserted tier 1
effective once
[[theory/models_computation/L47_survival_sturmian_cocycle/_index|L47]]
stands at tier at least 1 with no stale mark, L47 promoted first and the
order recorded on both cards. The record -- report, grade, the reviewer's
runnable leg with its transcript, and the six planted controls as diffs
with their transcript -- is retained under
[[theory/models_computation/L498_m3_survival_upper_bound/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and
the grader by role and model, the dependency rows read, and the
reconstruction of the controls. Through a defect in the commissioning
extraction, since repaired (the repaired extraction ends at the
Conventions paragraph), the reviewer's frozen extraction also carried
this card's Scope, Area frame, How to verify, Standing, Roadmap and
Research text as it stood on 2026-09-18T04:19:12Z, including the
then-Standing paragraph's account of an earlier, unretained review; the
grader ruled that exposure not a breach on a content test recorded in the
grade, and the acceptance stands.
The condition is met at this landing: L47 stands at tier 1 on its own filed
record of the same subject revision
(`wiki/theory/models_computation/L47_survival_sturmian_cocycle/evidence/verify/refutation_review/`,
grade PASS, tier 1 accepted), promoted first;
[[theory/models_computation/L48_b_blindness_theorem/_index|L48]], declared
in `depends_on` and cited in the statement's parenthetical, stands at tier 1
on its record
(`wiki/theory/models_computation/L48_b_blindness_theorem/evidence/verify/refutation_review/`,
grade PASS, tier 1 under the ordering rule behind L47), and the grader
ruled its citation here not load-bearing -- a scope remark, every object in
the statement being defined without reference to b and the b-independence
of the class count being a clause of L47 (iii) -- so its tier does not gate
this claim; neither carries a stale mark. The order at this landing is L47,
L48, L498, then
[[theory/models_computation/L497_m3_survival_growth_floor/_index|L497]]
(whose clause (iv) consumes this bound), recorded here and on the record's
filing page; this card cites the grade and asserts no tier of its own. The
tier lapses if L47 is refuted, returns to open or is marked stale; should
L47 later fall to tier 0 only for want of a retained record, the acceptance
stays in force and this card discloses the premise's live standing.

The reviewed text is the current text except in one paragraph: the
`statement:` field and `evidence/main.py` are byte-identical to their text
of 2026-09-18T04:19:12Z, `evidence/_index.md` differs only by the generated
link row for `verify/` and its `updated:` stamp, and [_proof.md](_proof.md)
differs only in the closing sentences of its "Where the slack lives"
commentary, corrected as the grade's fourth condition specifies. The review
showed (Finding 1) that the reviewed text's account of the slack is false as
literally written. That account said Steps 2 and 3 leave no rate slack, so
any strict improvement of the rate bound must re-consume prefix structure.
In fact the same five steps with the finer convergent 306/485 of log_3 2 give
N3(k)^485 <= R'^k for every k >= 1, where R' = 485^485 / (179^179 * 306^306)
(the tilt at t' = 306/179), and R'^(1/485) < r3. The current text
names the slack as the rational approximation 41/65 < log_3 2 and states the
entropy-floor form. Steps 1-5 and the statement are unchanged, so the
acceptance stays in force (`docs/verification.md`, Grading and claim
standing). This filing changed this card's `tier:` line, its
`updated:` stamp and its body, and added the record under
`evidence/verify/`. The grade's flagged items, not required for the tier,
are unmade: two evidence checks have no failing input (Finding 2: the
density-ratio check compares 966/1000 with itself, and F3 repeats the
lower-endpoint predicate), and leg E's rebuilt survivor count is anchored
only by its 14-term prefix, so a planted factor-2 miscount past k = 14
passes all 13 checks (Finding 3); each repair would move `evidence/main.py`
off the reviewed subject, and the record keeps the text of
2026-09-18T04:19:12Z as the reviewed subject if they are made later. No
Lean declaration exists for this claim in this tree.

History, kept for the record and not the warrant. An earlier
fresh-context review (an analytic re-derivation of the chain from the
statement text and an exact check of the bound through k = 600) left no
report, grade or record in this repository. That review confers
nothing; the review of record is the one filed above.

## Roadmap

- [x] Proved: N3(k)^65 <= R^k for every k >= 1, with r3 = R^(1/65)
  isolated in (19319/10000, 1932/1000); the never-dip class density
  decays geometrically at an exact rational ratio bound.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` -- the subject
  by date and paths, the fresh-context reviewer's report with its
  restatement, twelve attacks and verdict refutation-failed, the runnable
  leg with its transcript and the six planted controls as diffs, and the
  grade by a grader distinct from author and reviewer, PASS with tier 1
  asserted on L47's standing, met at this landing in the order L47, L48,
  L498, L497.
- [x] Evidence green in quick and full modes.
- [ ] The grade's flagged evidence items, none needed for the tier: give the
  density-ratio check and F3 a failing input (Finding 2) and anchor leg E's
  rebuilt count beyond its 14-term prefix (Finding 3); each moves
  `evidence/main.py` off the reviewed revision, and Standing must then say
  so.
- [ ] A certified upper rate below the entropy floor 2^{H(log_3 2)} --
  [[research/models_computation/m3_survival_upper_bound_l498/doors/tighten_the_relaxation/_index|tighten_the_relaxation]]
  (dormant). Rates strictly below r3 down to that floor are known: the same
  five steps at a deeper convergent of log_3 2 lower the bound toward it
  ([_proof.md](_proof.md), "Where the slack lives"), and Lagarias 1985
  Theorem D reaches it (Literature above). A bound below the floor must
  re-consume prefix structure, and the sharp-survival author argument, if it
  stands, leaves only a polynomial saving there.
- [ ] Existence of lim N3(k)^(1/k) by the ergodic route --
  [[research/models_computation/m3_survival_upper_bound_l498/doors/limit_existence/_index|limit_existence]]
  (dormant); the
  [[research/models_computation/survival_sturmian_cocycle_l47/doors/sharp_survival/_index|sharp-survival author argument]]
  already proves the limit exists and equals 2^{H(log_3 2)}, at author
  standing by generating identities, unconsumed here; the
  [[../library/damanik_lenz_2004_uniform_ergodic_theorem/_index|Damanik-Lenz
  uniform ergodic theorem, for locally constant SL(2,R) cocycles over
  minimal subshifts with Boshernitzan's condition, is carded on the
  matrix-cocycles shelf as that door's prospective motivation; its
  identification with the counting cocycle is unresolved]],
  unconsumed here.

**Next:**

1. For a bound below the entropy floor, the two-constraint relaxation
   (endpoint plus one interior level, a doubly-tilted tail bound) -- the
   first mechanism the tightening door names.
2. For the limit, patch the uniform-convergence gap with
   Sturmian-specific arguments (bounded discrepancy, three-distance),
   the door's recorded failure point.

## Research

Approaches and exploratory work concerning L498 are collected in
[[research/models_computation/m3_survival_upper_bound_l498/_index|its research collection]].
