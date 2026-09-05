---
name: theory/models_computation/L43_affine_measure_unsat/_proof
desc: |
  Proof of L43: the canonicity normal form (nonnegative-coefficient
  cone, margin 1), the exact cone encoding of universal decrease
  into a finite linear system over Q, the machine UNSAT decisions
  for the plain and mod-2-refined classes with verified Farkas
  duals, the hand-checkable infeasibility chain of the 7-constraint
  core, the parity-welding post-mortem, and the D' soundness gate
  with its contrasting core.
tags: []
sources: []
created: 2026-07-23T18:20:00Z
updated: 2026-07-24T21:55:27Z
---

# theory/models_computation/L43_affine_measure_unsat/_proof

[[theory/models_computation/L43_affine_measure_unsat/_index|..]]

***

## The class

A *mod-2-refined affine measure* assigns to each canonical state of
the invariant R of
[[theory/models_computation/L18_regular_over_approximation/_index|L18]] a
value mu(S, i, j) = alpha[S, i mod 2] + beta[S, i mod 2] i +
gamma[S, i mod 2] j with rational coefficients — S ranging over the
three shapes S1, S2, S3; i the a-count; j the bc-pair count — such
that mu is bounded below on the states of R and strictly decreases
with a uniform positive margin eps > 0 at every tag step within R.
The plain affine class is the sub-case whose coefficients ignore the
parity. Such a mu, if it existed, would be a genuine termination
certificate for D on R: values in the normal form below live in
Q_{>=0} with steps of size >= 1, so an infinite run would descend
infinitely.

## Canonicity

Shifting mu by a constant and scaling by 1/eps puts any certificate
of the class into the normal form: values >= 0, margin 1. Every
shape of R admits states with i unbounded and states with j
unbounded, so boundedness below forces beta[S, p] >= 0 and
gamma[S, p] >= 0 for every shape S and parity p, and alpha >= 0
after the shift. The search space is therefore exactly the
nonnegative-coefficient cone with margin 1: deciding that cone empty
decides the whole class. The margin normalization is also where the
class boundary lies — measures whose decrease is positive but not
uniformly bounded away from zero (decrease into a general
well-founded order) do not rescale to margin 1 and are NOT decided
by this page.

## Exact encoding

The seven canonical transition rows of D (the table of L18, split
into sub-rows so that each is one tag step with an exact guard
cone): T1: S1(i,j), i >= 3 -> S1(i-2, j+1); T2: S1(2,j) ->
S2(j+1, 0); T3: S1(1,j), j >= 1 -> S3(j, 0); T4: S2(j,i), j >= 2 ->
S2(j-1, i+1); T5: S2(1,i) -> S1(i+1, 0); T6: S3(j,i), j >= 1 ->
S3(j-1, i+3); T7: S3(0,i), i >= 1 -> S1(i+2, 0). Each row's guard
region is covered exactly by cone variables (u, v) >= 0 (i-exprs
affine in u, j-exprs in v; e.g. T1 has i = u + 3, j = v). The
decrease condition mu(pre) - mu(post) - 1 >= 0 is affine in (u, v)
with coefficients linear in the measure coefficients, and its
nonnegativity over the integer cone is EQUIVALENT to: u-coefficient
>= 0, v-coefficient >= 0, and corner value >= 0 (evaluate at
u = v = 0 for the corner; let u or v grow for the slopes). For the
mod-2 class, any row whose a-count varies with u is split
u = 2t + off (off in {0, 1}), fixing both states' parities per
sub-row, with t >= 0 ranging over the same integer cone — an exact
substitution, no approximation. The resulting finite linear system
over Q is satisfiable IFF a measure of the class exists. Slope
conditions whose coefficient vector is identically zero (rows where
pre and post draw the same coefficient bank) are omitted;
with the 9 resp. 18 nonnegativity conditions the systems are 20
constraints over 9 variables (plain) and 44 over 18 (mod-2).

## (i) and (ii): the decisions

Exact computation (`evidence/main.py`): the parameter tables are
first re-validated row by row against raw word-level 2-tag
simulators on a grid of cone points — the table is checked, not
assumed — then both systems are decided by Phase-I simplex over
Fraction arithmetic with Bland's rule (deterministic, terminating,
no floats). Both are UNSAT, and each UNSAT verdict carries a Farkas
dual y >= 0 with y^T A <= 0 componentwise and y^T b > 0,
re-verified by an independent function against the re-supplied
primal system: any x >= 0 with A x >= b would give
0 < y^T b <= y^T A x <= 0. The deletion filter over the 26 decrease
rows of the mod-2 system leaves the 7-constraint minimal core of the
statement; dropping any single core constraint yields SAT with an
exactly verified witness point, so the core is deletion-minimal
(minimality is with respect to deletion, not cardinality).

## The core, by hand

Write beta[S, p], gamma[S, p] for the coefficient banks (p the
a-count parity). The seven core constraints say — sub-rows named by
the PRE state's a-count parity, with T6's post parity flipped since
i -> i + 3:

1. T6[i even] corner: alpha[S3,0] + gamma[S3,0] - alpha[S3,1]
   - 3 beta[S3,1] >= 1
2. T6[i even] u-slope: beta[S3,0] >= beta[S3,1]
3. T6[i even] v-slope: gamma[S3,0] >= gamma[S3,1]
4. T6[i odd] corner: alpha[S3,1] + beta[S3,1] + gamma[S3,1]
   - alpha[S3,0] - 4 beta[S3,0] >= 1
5. T3 v-slope: gamma[S1,1] >= gamma[S3,0]
6. T1[i odd] corner: 2 beta[S1,1] >= 1 + gamma[S1,1]
7. T7[i odd] u-slope: beta[S3,1] >= beta[S1,1]

Adding (1) + (4) cancels the alphas: gamma[S3,0] + gamma[S3,1] >=
2 + 2 beta[S3,1] + 4 beta[S3,0]; with (3),
2 gamma[S3,0] >= 2 + 2 beta[S3,1] + 4 beta[S3,0], i.e.
gamma[S3,0] >= 1 + beta[S3,1] + 2 beta[S3,0]. Chaining (5) then (6):
2 beta[S1,1] >= 1 + gamma[S1,1] >= 1 + gamma[S3,0] >=
2 + beta[S3,1] + 2 beta[S3,0]; with (7),
2 beta[S3,1] >= 2 beta[S1,1] >= 2 + beta[S3,1] + 2 beta[S3,0], so
beta[S3,1] >= 2 + 2 beta[S3,0]; finally (2) gives
beta[S3,0] >= beta[S3,1] >= 2 + 2 beta[S3,0], forcing
beta[S3,0] <= -2 — contradicting coefficient nonnegativity. Every
one of the seven constraints is used. QED (core infeasibility, by
hand; the machine legs certify that these seven ARE constraints of
the system and that the full system is UNSAT independently of the
core).

## Why: the parity weld

The core lives almost entirely on the odd-segment growth path
S1 -> S3 -> S1 (rows T3, T6, T7, with T1's corner riding along): T6
adds 3 to the a-count at every step, so it FLIPS the parity each
step and alternates between the two coefficient banks — its even-
and odd-parity corners appear together in the core, welding
beta[S3,0], beta[S3,1], gamma[S3,0], gamma[S3,1] into one
under-determined chain that must pay for the 3x growth. The mod-2
refinement therefore buys nothing on the very transitions where the
growth happens: the a-count's parity is not a stable feature along
the c-phase. Refinements keyed on j's parity (T6 decrements j each
step — same alternation) or on i mod 4 face the same structure, and
this is not an accident of small moduli:
[[theory/models_computation/L51_per_residue_affine_impossibility/_index|L51]]
proves every finite-modulus affine refinement fails, for ALL moduli
M, by rate propagation along the encoding trajectory. A certificate
class that survives must either key on a quantity invariant along
the c-phase — e.g. i + 3 (remaining j), which is affine-expressible,
but then it is a change of coordinates rather than a refinement and
the plain-affine kill applies in the new coordinates — or leave the
affine world altogether (growth terms, matrix products, lexicographic
orders; see the doors).

## (iii) The soundness gate

The identical decision procedure run on the 3n-1 rig D' of
[[theory/models_computation/L42_cousin_kill_rig/_index|L42]] (mirror table,
validated against the D' simulator in the same run) returns UNSAT
for both classes. This is REQUIRED: D' has an immortal encoding
orbit inside its state space, so a SAT there would certify a false
statement and convict the harness. The diagnostic content is finer
than the verdict: D''s plain-affine minimal core is {T2' corner,
T5' corner} — in D' the 3x growth sits on the even branch (T4'/T5'
append three a's per pair consumed), and the sign flip relocates the
infeasibility to exactly the mirrored rows, while D's plain core
lies on the odd-segment path. The harness distinguishes the two
systems' failure GEOMETRY even though both are UNSAT — the
operational sign-sensitivity the gate exists to demonstrate.
