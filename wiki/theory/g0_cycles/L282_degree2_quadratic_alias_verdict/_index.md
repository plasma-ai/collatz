---
name: theory/g0_cycles/L282_degree2_quadratic_alias_verdict
desc: |
  Lemma D2-1 decided: on the T map with c = +1, at every instance
  (K, m) in {1,2,3,4,6,8,10,12} x {0,2}, no degree <= 2 certificate
  beats the linear Farkas bar B = K(L3 - 1) on every pre-registered
  family — ALL SIXTEEN DEATH, each with an exact Motzkin certificate
  over Q(L3). Scope fence: the registered families are necessary
  rows, so death holds for the full degree-2 program at these sixteen
  instances, not beyond this grid and L281's atom set.
id: L282
statement: |
  On the T map with c = +1, gauge-fixed alpha >= 1: at every grid
  instance (K, m) in {1,2,3,4,6,8,10,12} x {0,2}, no degree <= 2
  candidate certificate beats the linear Farkas bar B = K(L3 - 1)
  simultaneously on every pre-registered recession family (the
  registered depth-recession families, the pinned CRASH_X1 class
  families, and the named CUT generator at (1, 2)). Every instance
  is DEATH, witnessed by exact Motzkin certificates over Q(L3) on
  every branch of the Lemma-R disjunction tree. SCOPE FENCE: this is
  death relative to the pre-registered family basis — a
  necessary-row relaxation of the true degree-2 program, so the
  death holds for that program at each of these instances; it is
  not an impossibility theorem for degree 2 beyond this grid and
  L281's atom set.
status: proved
tier: 0
depends_on:
  - L281
created: 2026-07-23T19:03:50Z
updated: 2026-10-07T22:40:03Z
---

# theory/g0_cycles/L282_degree2_quadratic_alias_verdict

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/_proof|_proof]]: Proof of L282 by exact decision at all sixteen grid instances: the
registered basis and response tables from the symbolic window
engine, the lex Lemma-R branch tree, float LP as finder only, exact
Motzkin reconstruction over Q(L3) at every dead leaf, independent
re-verification rebuilding each branch from its path labels, and
dead-leaf counts pinned to the recorded verdict table.

[[theory/g0_cycles/L282_degree2_quadratic_alias_verdict/evidence/_index|evidence/]]: Machine evidence for L282: the full decision layer re-implemented
from scratch -- registered basis, lex branch tree, float-finder /
exact-Motzkin-reconstruction split, independent certificate
re-verification, and provenance pins to the recorded verdict table.
Quick mode decides the four m = 0 instances K <= 4; full mode
decides all sixteen.

***

## Significance

The degree-2 window program asks whether a quadratic certificate can
beat the linear Farkas bar that
[[theory/g0_cycles/L281_degree2_window_engine/_index|L281]] erects
family-by-family. This claim closes that question at the registered
grid: at all sixteen instances the answer is no. The alias reading
(check D6 of the evidence) sharpens the verdict: the linear
certificate q = a_L itself attains the bar exactly on the all-ones
face, so the death of every strict improvement means degree 2
*aliases* the linear bar — the quadratic layer adds nothing over the
registered basis.

The scope fence is part of the theorem, not a caveat to it: the
family basis is a pre-registered finite subset of the true recession
structure, so each family contributes a *necessary* row. Death
against necessary rows kills every certificate that the full program
could have admitted; what it does not do is certify that the full
program's value equals the bar. A degree-2 revival would have to
present a certificate that beats the bar on all registered families —
the verdict here says no such certificate exists.

The bar has a cross-face identity: its slope L3 - 1 is the reciprocal
of the supercritical-supply rate 1/(L3 - 1), odd steps per net unit of
2-adic budget.
[[theory/g2_divergence/div/L546_gap_forced_cheapness_floor/_index|L546(a)
certifies the strict bracket 1.7095 < 1/(L3 - 1) < 1.7096 and proves
the divergence-face gap-forced floor: D >= 2 forces
g > (j - 1)/(L3 - 1), an antecedent witness-free through level 23]];
on this face the same constant is the lower edge of
[[theory/g0_cycles/L116_sdw_ceiling_anatomy/_index|L116(C)'s residual window
1.7095 m < K after any total tower kill]]. The identification is
navigation only: what dies here at degree 2, relative to the registered
basis, is every certificate that would beat the linear form of the
constant the divergence face prices as a gap floor.

## How to verify

Run `evidence/main.py` (`--quick`, the default, decides the four
m = 0 instances K in {1,2,3,4}, roughly a minute and a half;
`--full` decides all sixteen — the m = 2 instances carry branch trees
2.4 to 5.3 times the m = 0 dead-leaf counts, expect half an hour to an
hour). The
evidence re-implements the whole decision layer from scratch: the
registered basis and its
response tables from the symbolic window engine, a lex branch tree
over the Lemma-R disjunctions, a float LP that only *proposes*
verdicts, exact Motzkin reconstruction over Q(L3) for every dead
leaf, and an independent pass that rebuilds each branch's rows from
its path labels and re-verifies every certificate. Floats decide
nothing. The dead-leaf counts are pinned to the recorded verdict
table of the source decision (check D5), so the tree shape itself
certifies basis fidelity.

## Standing

Proved at the grid, with the scope fence stated. All sixteen instances
have been re-decided green in this corpus with exact Motzkin
certificates and exact provenance pins — the dead-leaf count of every
instance matches the recorded verdict table (the four m = 0 instances
K <= 4 under `--quick`, the full grid including all eight m = 2
instances under `--full`).
Provenance: the source decision decided all sixteen instances with exact
certificates and recorded the verdict table this evidence pins against;
one CUT generator at (1, 2) sits beyond the enumerated coverage of the
original audit and is re-registered here from its full specification.
Author-recorded (tier 0): no independent verification record (paths,
date, scope, verdict) is retained under `evidence/verify/`; the standing rests
on the proof and evidence named here. Disclosure (2026-10-07): the proof
page's family counts were reattributed (12 to 18 is the whole basis: ten
depth-recession families plus the CRASH_X1 class families) and its alias
reading now gives the CLIMB response of q = a_L as +K(L3 - 1), the bar, as
check D6 asserts. On 2026-10-07 the statement's family list was corrected
from "the pinned-class families, CRASH_X1, and the named CUT generators" to
"the pinned CRASH_X1 class families, and the named CUT generator at
(1, 2)" (the registered basis on [_proof.md](_proof.md) and `catalog` and
`instance_catalog` in `evidence/main.py`), and its scope fence from "not
an absolute impossibility theorem for degree 2" to "the death holds for
that program at each of these instances; it is not an impossibility
theorem for degree 2 beyond this grid and L281's atom set", since every
registered family is a class of realized windows (check D2) and so a
necessary row under L281's row semantics, and infeasibility against
necessary rows is infeasibility of the full program.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the degree-2 engine's plain-block decision layer: all sixteen
pre-registered instances die against the linear Farkas bar, relative to
the registered family basis]].

## Roadmap

- [x] Proved at the grid: all sixteen instances DEATH with exact Motzkin
  certificates over Q(L3), re-decided green here with dead-leaf counts
  pinned to the recorded verdict table.
- [ ] Tier 1: an independent fresh-context refutation review under the
  verification contract, with its report (subject paths, date,
  verdict) and a distinct grader's grade retained under
  `evidence/verify/`.
- [x] The scope fence is stated as part of the theorem: death of the
  full degree-2 program at the sixteen instances, through the
  pre-registered necessary rows; no degree-2 impossibility beyond this
  grid and L281's atom set.
- [ ]
  [[research/g0_cycles/degree2_quadratic_alias_verdict_l282/doors/absolute_degree2_death/_index|absolute_degree2_death]]
  (dormant): extend the degree-2 death beyond this grid and L281's
  atom set.

**Next:**

1. Work the door when a consumer genuinely needs death beyond the
   grid: register the basis at a new instance or over a larger atom
   set, decide it, and only there ask whether a candidate beating the
   bar on every registered row fails on a realized window. At the
   sixteen decided instances no such candidate exists, so neither a
   separating candidate nor a completeness theorem for the rows has
   content there.

## Research

Approaches and exploratory work concerning L282 are collected in
[[research/g0_cycles/degree2_quadratic_alias_verdict_l282/_index|its research collection]].
