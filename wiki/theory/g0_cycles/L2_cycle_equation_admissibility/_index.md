---
name: theory/g0_cycles/L2_cycle_equation_admissibility
desc: |
  L2 (cycle equation + admissibility): the exact T-cycle equation
  x_0 (2^n - 3^k) = rho_n = sum_i 3^(k-i) 2^(q_i), derived from the
  parity-vector orbit formula, with the admissibility consequences:
  k >= 1 on the nonzero integers, positive cycles force 2^n > 3^k,
  sharp rho bounds with equality characterizations, and
  minimum-element normalization. The Diophantine engine of the
  cycle area. Proved; map: shortcut T.
tags: []
sources: []
id: L2
statement: |
  For the shortcut map T(x) = x/2 (x even), (3x+1)/2 (x odd) on the
  nonzero integers: a T-cycle traversal x_0, x_1, ..., x_n = x_0 of
  period n >= 1 (not necessarily minimal) with k odd steps at
  positions 0 <= q_1 < q_2 < ... < q_k <= n - 1 satisfies the exact
  cycle equation x_0 (2^n - 3^k) = rho_n = sum_{i=1}^{k} 3^{k-i}
  2^{q_i}. Consequences: (a) k >= 1 and n >= 1 for every cycle on
  the nonzero integers; (b) positive cycles force 2^n > 3^k (all
  elements negative forces 2^n < 3^k); (c) for any admissible
  position set, 3^k - 2^k <= rho_n <= 2^{n-k} (3^k - 2^k), with
  equality on the left iff q_i = i - 1 (all odd steps first) and on
  the right iff q_i = n - k + i - 1 (all odd steps last); (d) a
  minimal-period cycle on Z+ rotated to start at its least element
  x_min has x_min odd, q_1 = 0, and x_min = rho_n / (2^n - 3^k)
  within the bounds transported from (c). The equation is a
  necessary condition; realizability of an arbitrary parity word by
  an actual positive cycle is not claimed sufficient from
  integrality alone. [map: shortcut T]
status: proved
tier: 1
lean: Collatz.L2.claim
depends_on: []
created: 2026-07-23T16:35:50Z
updated: 2026-10-31T21:28:12Z
---

# theory/g0_cycles/L2_cycle_equation_admissibility

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2_cycle_equation_admissibility/_proof|_proof]]: Proof of L2 (cycle equation + admissibility): the orbit formula
by induction, the cycle equation by closing it up, the four
consequences, and the integrality-forces-parity-match remark.

[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/_index|evidence/]]: Machine evidence for L2: the orbit formula on random words and
true orbits, the cycle equation on all four known cycles,
exhaustive rho-bound and sharpness checks, minimum normalization,
and the integral-realizer scan.

***

**Significance.** This is the Diophantine engine of the cycle area: it
converts "T-cycle" into the exact exponential-Diophantine equation
x_0 (2^n - 3^k) = rho_n, on which every counting, valuation, and
approximation argument downstream operates. The admissibility consequences
fix the standing conventions -- positions indexed from 0, exponents 3^{k-i},
minimum rotation with q_1 = 0 -- used by the whole area, notably the product
identity [[theory/g0_cycles/L3_cycle_product_identity/_index|L3]] and the packaged
algebra of [[theory/g0_cycles/L6_cycle_algebra_package/_index|L6]], the
cycle algebra package. Conclusions transfer to the charter map via
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]], the cycle bijection.

**Fidelity notes.** The statement is the engine of the classical cycle
literature (Steiner's, Simons--de Weger's, and Hercher's arguments all work
from equivalent forms), re-derived from scratch to fix conventions; no
novelty is claimed for the theorem itself. Three boundary details are part
of the statement's exact shape: the traversal period need not be minimal
(the equation holds for every period); the domain is the nonzero integers
(consequence (a) fails at 0, where every k = 0 equation degenerates); and
the kernel form states clause (d)'s value pinning division-free,
through the equation x (2^n - 3^k) = rho_n together with positivity of the
bracket, rather than as a quotient. The kernel packaging also covers the
formal statement at n = 0 and non-minimal periods -- a strict superset of
the prose; nothing here depends on excluding them.

**The realizability caveat, sharpened.** The equation is necessary, not
sufficient: an arbitrary parity word v in {0,1}^n with k ones defines the
rational fixed point x(v) = rho(v) / (2^n - 3^k) of the affine composite
prescribed by v, but x(v) is an actual T-cycle element only under further
conditions. A 2-adic remark in [_proof.md](_proof.md) pins down where the gap
lives: if x(v) is a nonzero *integer*, the true parities of its iterates
necessarily match v (a mismatch sends the 2-adic valuation of the iterates
strictly and irreversibly negative, so the affine loop could not close on
an integer). The residual gap for cycle exclusion on Z+ is therefore
integrality and sign, not parity fidelity: x(v) can be non-integral, and it
can be a negative integer (the word (1, 1, 0) realizes -5). This gap is
precisely where uniform-in-m exclusion must live -- see
[[theory/g0_cycles/L5_real_relaxation_barrier/_index|L5]], the
real-relaxation barrier, for the statement of what any uniform exclusion
must consume.

**How to verify.** [_proof.md](_proof.md) is self-contained (induction for
the orbit formula, then closing the loop; each consequence is a short
argument on top). `evidence/main.py` checks the orbit formula as a formal
affine identity over exact rationals on seeded random parity words and
against true shortcut orbits, the cycle equation and both rho forms on all
four known cycles (positive and negative), the rho bounds and both equality
characterizations exhaustively over every admissible position set for all
n <= 12, minimum normalization on the positive fixture, and the
integral-realizer scan supporting the 2-adic remark (every nonzero integral
realizer with word length <= 14 is parity-faithful). Runtime well under a
second (`--quick` trims the exhaustive ranges).

**Standing.** Proved by the self-contained argument in [_proof.md](_proof.md),
with green machine evidence. Tier 1 on a filed record: the whole statement,
proof and evidence as of 2026-09-18 survived an independent
fresh-context refutation-charge review (reviewer: fresh-context session,
Claude Fable 5.1; verdict **refutation-failed**), graded **PASS** with tier 1
asserted by a separately spawned fresh-context grader (Claude Fable 5.1),
distinct from author and reviewer; the record -- report, grade, the
reviewer's leg and seven planted controls, the grader's spot-check and the
recorded outputs -- is retained under
[[theory/g0_cycles/L2_cycle_equation_admissibility/evidence/verify/refutation_review/_index|evidence/verify/refutation_review/]],
whose filing page names the subject by date and paths, the reviewer and the
grader by role and model, and the dependency rows read; this card records
the tier citing that grade (`grade.md`) and the report (`report.md`) and
asserts none of its own. The review re-derived Lemma A and the cycle
equation by hand and checked them by two routes sharing no code on every
rotation and on the 1x, 2x and 3x traversal periods of the four T-cycles
found by integer enumeration over 0 < |x| <= 100000; re-derived (c) with
both equality characterizations and computed the extremizer sets of rho by
bitmask enumeration of all words for n <= 14, finding them unique; showed
the Z+ hypothesis of (d) load-bearing by the negative cycles' even least
elements -10 and -136; checked the proof-page remark as a set equality of
integral realizers and T^n-periodic points for n <= 12 and the closing
sentence's witness (1, 1, 0) with realizer -5; reran the author evidence in
both modes and planted seven one-line controls on it, six caught and the
seventh (the fixture check `k >= 1` weakened to `k >= 0`) staying green;
the grader re-derived the load-bearing steps by a third route (the affine
composite as an integer matrix product, an exchange argument for (c)) and
reran the author evidence, the reviewer's leg and three of the planted
controls. Four findings, none a counterexample or an unproved load-bearing
step, recorded on the record page and as Roadmap items here, none applied:
the proof's (d) remark that the all-odd-steps-last extremizer is excluded by
q_1 = 0 needs k < n, which (b) supplies but the proof does not state;
"admissible position set" in the statement field is defined by its setup
sentence, not by name; two evidence checks (the k = 0 degeneration and the
fixture `k >= 1` test) cannot fail and are decoration with respect to (a),
which the analytic proof carries; and the `main.py` link row of
`evidence/_index.md` carries the generated placeholder description. No premise
is consumed (`depends_on: []`); the proof's mentions of L3 (the instance
checks) and L5 (where uniform exclusion must live) were classified by reviewer
and grader as pointers, not premises, so the acceptance holds whatever their
tiers (L3 proved, tier 0, and L5 proved, tier 0, in the live ledger; at the
2026-09-18 filing L3 read tier 2). The acceptance covers the statement field,
[_proof.md](_proof.md) and `evidence/main.py` as they stood on 2026-09-18,
which are the current text: since that date this folder has changed only in
this card's `tier:` line, `updated:` stamp and body from Standing onward, the
`verify/` row and `updated:` stamp in `evidence/_index.md` and the added
`evidence/verify/` record; any edit to the statement field is a new subject
needing its own review, and the non-statement repairs the review recommends are
open Roadmap items, each an edit to a reviewed byte disclosed here when made.
The declaration named in the `lean:` field, `Collatz.L2.claim`, exists in the
Lean corpus and passes the axiom audit (propext, Classical.choice, Quot.sound;
no sorry, no native_decide); its module's `Fidelity.lean` carries the author's
restatement pins. Tier 2 remains open: the grade says nothing about Lean
fidelity, and no independent whole-statement fidelity audit of
`Collatz.L2.claim` is retained (no report, grade or decision record with
subject revision, scope and verdict). Chaining the kernel forms of L1 and L2
requires the cycle-encoding bridge noted on
[[theory/g0_cycles/L1_cycle_bijection/_index|L1]].

**Literature.** Consistency-only, as the fidelity notes state: the
statement is the engine of the classical cycle literature --
[[../library/hercher_2023_no_mcycles_91/_index|the cycles shelf's Hercher card]] and
[[../library/simons_de_weger_2010_mcycles_bounds/_index|the linear-forms shelf's
Simons-de Weger card]] hold the arguments that work from equivalent
forms -- while the derivation here is from scratch to fix
conventions, with no source on the proof path. The classical printed source
of the cycle criterion is
[[../library/bohm_sontacchi_1978_cycles_given_length/proposition_5|Böhm-Sontacchi
1978, Proposition 5 (claims checked; proof read, not independently
verified)]], stated for the same shortcut map in both directions. Its
forward direction is the cycle equation, with their m and v_{i-1} being k
and q_i here; its converse, that an integer of that form returns along the
prescribed parity pattern, is what the 2-adic remark in
[_proof.md](_proof.md) proves. The same note's Proposition 4 is the n-step
orbit formula of Lemma A, and its proof of Proposition 6 gives the upper
bound of (c); the printed exponent n - m - k there is a misprint for
n - m + k, as the result page records. Read as a bare criterion, the
display also needs v_{m-1} < n. This is provenance only: nothing from the
note is on L2's proof path.

**Area frame.** [[theory/g0_cycles/_index|The g0_cycles chapter frames this
claim as the foundation stratum's Diophantine engine: the exact
cycle equation on which every counting, valuation, and approximation
argument of the area operates]].

## Roadmap

The mathematics is closed; a kernel-held engine whose realizability caveat is
part of the statement, not a gap. Tier 1 is filed; the open item is the
fidelity-audit record for tier 2.

- [x] Proved; the declaration `Collatz.L2.claim` passes the axiom audit.
- [x] Tier 1: filed at `evidence/verify/refutation_review/` -- the
  subject revision and paths, the fresh-context reviewer's report with its
  restatement, attacks and verdict refutation-failed, the reviewer's leg and
  seven planted controls with recorded outputs, the grader's spot-check, and
  the grade PASS with tier 1 asserted by a grader distinct from author and
  reviewer.
- [ ] Tier 2: the kernel declaration and its axiom audit are in place; what is
  missing is an independent whole-statement fidelity audit of `Collatz.L2.claim`
  under the verification contract, with its report (subject revision, paths,
  verdict), a distinct grader's accepted grade, the non-author clean gate and,
  where one applies, the promotion decision record retained under
  `evidence/verify/`. The tier-1 grade says nothing about Lean fidelity.
- [ ] The review's non-blocking repairs, each an edit to a reviewed byte to be
  disclosed on the standing line when made: a one-line note in `_proof.md` (d)
  that (b)'s 2^n > 3^k forces k < n, so the all-odd-steps-last set has
  q_1 = n - k >= 1 and is excluded by the forced q_1 = 0 (Finding 1); an
  explicit definition of "admissible" in the statement field, which refreezes
  the statement and needs its own review (Finding 2); a failing input or a
  retired leg for the two evidence checks that cannot fail (Finding 3); the
  `main.py` link row of `evidence/_index.md`, whose "..." is the generated
  placeholder for a non-page file and has no `desc:` source to edit
  (Finding 4). None affects the verdict.
- [x] Evidence green: orbit formula, cycle equation on all four known
  cycles, rho bounds and sharpness exhaustive to n <= 12, the 2-adic
  integral-realizer scan.
