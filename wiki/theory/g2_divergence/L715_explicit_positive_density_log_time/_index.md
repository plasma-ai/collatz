---
name: theory/g2_divergence/L715_explicit_positive_density_log_time
desc: |
  L715 (explicit positive-density logarithmic-time convergence): Mazur's
  fixed positive coefficient and cutoff give at least cX starts below
  every X >= X0 reaching 1 within (523/50) log n ordinary Collatz steps.
  Native adaptation; kernel proof with independently graded whole-statement
  fidelity, tier 2.
tags: []
sources:
  - Lech Mazur, Explicit Positive-Density Collatz Convergence in Logarithmic Time,
    version 2, Theorem 1.1, Corollary 1.2, and Section 8.
  - https://www.proofatlas.ai/formalizations/positive-density-log-time-collatz/
id: L715
statement: |
  Let C(n) = n/2 when n is even and C(n) = 3n+1 when n is odd
  (the ordinary map Collatz.collatzC). Let c be the fixed rational
  Collatz.L715.densityConstant and X0 the fixed natural number
  Collatz.L715.cutoff, defined by the finite Section 8 arithmetic recipe.
  Then c > 0, X0 > 0, and for every natural X >= X0,
  #{n in N : 1 <= n < X and there exists k in N with
    k <= (523/50) log n and C^k(n) = 1} >= cX.
  Here log is natural, every ordinary map application is one step,
  and k = 0 is permitted. [map: C]
status: proved
tier: 2
lean: Collatz.L715.claim
depends_on: []
created: 2026-09-07T00:00:00Z
updated: 2026-10-22T04:56:13Z
---

# theory/g2_divergence/L715_explicit_positive_density_log_time

[[theory/g2_divergence/_index|..]]

[[theory/g2_divergence/L715_explicit_positive_density_log_time/_proof|_proof]]: Proof of L715: Mazur's quantitative mixing, convergent unit seed,
all-history height and ordinary-clock argument, with its native
proof-module and constant map.

[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/_index|evidence/]]: Exact source inputs, independent statement checks and graded
whole-statement fidelity evidence for L715.

***

**Area frame.** [[theory/g2_divergence/_index|The divergence chapter places this
positive-density convergence result beside the remaining exceptional-orbit questions]].

**Significance.** A fixed positive proportion of starting integers reaches the
fixed target 1 in at most `10.46 log n` ordinary steps. The theorem and its
substantive formal proof are due to Lech Mazur. This claim adapts the
[[../library/mazur_2026_positive_density_log_time/theorem_1_1|version 2 theorem]]
to the corpus's ordinary map and records its exact fixed constants; it claims
no new convergence result.

**Exact scope.** The count is over positive starts strictly below the natural
number `X`, including both odd and even starts. The bound holds for every
`X >= X0`, with `c` and `X0` fixed before `X` varies. The time witness counts
one step for each ordinary application, including each division by two; it is
not the shortcut-map or odd-Syracuse time. Taking the least such witness gives
the equivalent least-hitting-time bound, and the start 1 qualifies at time 0.

The constants are the closed arithmetic definitions
`Collatz.L715.densityConstant : ℚ` and `Collatz.L715.cutoff : ℕ` in
[Constants.lean](../../../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Constants.lean).
The [[../library/mazur_2026_positive_density_log_time/section_8|Section 8 recipe]]
uses `c = 3/(256 M_bound 2^m)` and `X0 = 32(2^B M_bound + 1)`, with the fixed
auxiliary naturals defined there. `M_bound` is a fixed auxiliary natural in that
closed arithmetic recipe, not a parameter chosen by the caller. No mixing, seed, or
convergence hypothesis is left to the caller. The finite recipes do not imply
that their numerical values are practical to evaluate.

**Consequences and limits.** The qualifying set has lower natural density at
least `c`. For `n >= 1`, the natural logarithm is nonnegative, so the weaker
clock `262/25 = 10.48` counts at least as many starts. The declaration
`Collatz.L715.positive_density_ten48` derives that corollary with the same
`c` and `X0`; the claim's sharper bound is `523/50 = 10.46`. Neither bound
asserts a density limit, density one, convergence of every start, or a
positive-density conclusion for every target. In particular, this result alone
does not exclude a hypothetical divergent orbit.

**Proof.** The [[theory/g2_divergence/L715_explicit_positive_density_log_time/_proof|proof explanation]]
connects quantitative mixing, a convergent unit seed, marked-history selection,
source counting, effective height bounds and the ordinary-time calculation.
Its proof machinery stays under this claim's namespace. The public
[Statement.lean](../../../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Statement.lean)
separates positivity of `c`, positivity of `X0`, and the sharp uniform counting
bound. [Proof.lean](../../../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Proof.lean)
assembles these as `Collatz.L715.claim` and derives the weaker clock.
The [[../library/mazur_2026_positive_density_log_time/formalization|formalization record]]
and [attribution](../../../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Attribution/README.md)
identify the corrected source release and its retained notices.

**Standing.** Native Lean proof with independently graded whole-statement
fidelity at the frozen v2 statement and exact constants; tier 2. The paper's
source record remains **claims checked**. The Lean build and axiom audit
establish the formal endpoint under the permitted axioms; the constant
correspondence rests on independent symbolic comparison, and the retained
kernel keepers keep their constant-equality hypotheses explicit. No analytical
proof audit and no successful constant bridge or mutation certificate is
claimed.

The [[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/fidelity_v2_graded|independently graded whole-statement fidelity assessment]]
records a pass, and its grader recommends tier 2 together with the successful
non-author clean-checkout kernel gate; once a non-author ran that gate over
the default branch's Lean tree as it stood on 2026-09-07T16:43:09Z, the tree
that landed the native fidelity files, this card applied the grader's
recommendation as the tier assertion it cites. Its constant comparison is an
independent symbolic derivation; the retained Lean statement checks keep the
two constant-equality hypotheses explicit. The assessment and its exact inputs
are retained, together with the record of that gate. The warrant is bound to the
non-author clean gate of 2026-10-13 (receipt
`wiki/theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/verify/clean_gate/clean_gate.json`,
with the captured log `clean_gate_log.txt` beside it), run from
2026-10-13T20:24:59Z to 2026-10-13T20:34:43Z over a fresh archive of the whole
`lean/` tree of the change that moved the project to Lean v4.34.1, as committed
at 2026-10-13T20:18:11Z, exit 0, which built the claim's modules, reported
`AUDIT PASS` with 0 compiler axioms over 32 claims and matched the committed
self-test stamp. A grade decision, by a maintainer who took no part in that
change, applied the filed grade to the Lean v4.34.1 tree: its surface differs
only by the boundary entry `PProd`, which Lean v4.34.1 now records from
projection nodes in three structural-recursion helpers whose bodies are
unchanged, no definition the statement reaches changed, and the statement and
its fingerprints in `lean/Manifest.json` are unchanged. The proof is
kernel-only: the L715 row of `lean/Manifest.json` lists the axioms `propext`,
`Classical.choice` and `Quot.sound` and an empty `compiler` list. The warrant is
keyed to the build inputs under `lean/`. Under the carry-forward rule
(`docs/verification.md` "Exact subjects and durable evidence"), which overrides
the grade's own wording about later changes, the warrant carries forward over
every later change to the build inputs while (a) the ordinary gate passes and
(b) the claim's statement is unchanged in meaning: its declaration
`Collatz.L715.statement`, every definition it reaches, its manifest row over
every field both rows carry except `module`, and the `statement:` field above. A
later change under `lean/` does not lower this card; only a change that ends
coverage is listed here, with what it touched, until the claim is re-graded, and
none is listed. The carry-forward check last ran on 2026-10-22, over that day's
tree, and found the statement unchanged in meaning. The earlier non-author clean
gates checked the trees of 2026-09-07T16:43:09Z, the filing gate, and
2026-10-04T22:49:57Z, on
Lean v4.32.0-rc1; the grader's clean gate, over the tree of
2026-09-07T12:32:13Z, is supporting history.

The paper's version 2.1 (September 6, 2026), the copy named on the
source card, was read against every statement this card and the fidelity
record attribute to version 2, and
[[theory/g2_divergence/L715_explicit_positive_density_log_time/evidence/mazur_v2_1_comparison|the retained comparison]]
finds each of them unchanged in 2.1, an author reading that changes no
standing.

**Verification.** From the repository's `lean/` directory, run `lake build`
and `lake exe audit --check`; `collatz gate --lean` runs the complete repository
battery from its root. Inspect the source-defined `Collatz.L715.statement`
alongside the prose statement. For fidelity, check all three named parts and
the definitions they consume, including the ordinary map and exact arithmetic
constants; a fingerprint of only the part names is insufficient. The
[frozen keeper instructions](evidence/assets/fidelity_v2/independent/README.md)
reproduce the independent statement checks from retained sources. The native
[Fidelity.lean](../../../../lean/Collatz/G2Divergence/L715_ExplicitPositiveDensityLogTime/Fidelity.lean)
is included in the repository build and records its conditional coverage.

## Roadmap

The [[research/frontiers|positive-density frontier]] records a separate research
question: whether favorable inverse histories admit an arithmetic transport or
covering argument reaching prescribed starts. L715 supplies a positive-density
set of convergent starts; that additional bridge remains unproved. A
positive-density conclusion for every target not divisible by three is the
separate, unrefereed claim of
[[../library/mazur_2026_positive_lower_density_predecessors/theorem_1_1|the
same author's predecessor-density note]], which reuses this construction's
estimates without the clock; no corpus claim states it.
[[research/g2_divergence/positive_density_constant/_index|The explicit-constant
attack]] seeks a constant with fewer exponential levels than these recipe
values and than Lau's later record; it reduces the needed seed to an open
averaged coverage bound and claims no improved constant.

- [x] Re-bound to the Lean v4.34.1 tree: the non-author clean gate of
  2026-10-13, under `evidence/verify/clean_gate/`, ran from
  2026-10-13T20:24:59Z to 20:34:43Z over the `lean/` tree of the change that
  moved the project to Lean v4.34.1, as committed at 2026-10-13T20:18:11Z,
  exit 0, and a grade decision applied the graded account to that tree, whose
  surface differs only by the boundary entry `PProd`.
- [x] Closed by the carry-forward rule (`docs/verification.md` "Exact
  subjects and durable evidence"): no fresh non-author clean gate is owed
  after a later change under `lean/`; the warrant carries forward while the
  ordinary gate passes and the statement is unchanged in meaning, checked by
  `scripts/claim_carry_forward.py`, and a change to the statement's meaning
  ends coverage of the new tree until the claim is re-graded.
