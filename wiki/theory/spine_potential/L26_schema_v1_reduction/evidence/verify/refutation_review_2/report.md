---
name: theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/report
title: L26 refutation review 2
desc: |
  Tier-1 refutation-charge whole-claim review of L26 (schema-v1 reduction),
  examined 2026-10-07 by a fresh-context reviewer (Claude Opus 5.5), not the
  author. Attacks: semantic versus (B1) window determination, gauge
  legibility, the (C4) threshold equivalence, potential stalling, the L24
  instantiation and the L25 transfer, plus two independent exact legs.
  Two minor non-load-bearing remark findings. Verdict: refutation-failed.
tags: []
sources: []
created: 2026-10-07T21:26:32Z
updated: 2026-10-07T21:26:32Z
---

# L26 refutation review 2

***

## Subject

- **Reviewer.** An independent reviewer in a fresh context (model Claude Opus
  5.5). The reviewer is not the author of L26, did not help build it, and had
  no earlier context on it. The reviewer worked only from the commissioned
  assignment.
- **Frozen subject, as of 2026-10-07.** The `statement:` field of
  `wiki/theory/spine_potential/L26_schema_v1_reduction/_index.md` (the card has
  no Conventions or Scope paragraphs), and
  `wiki/theory/spine_potential/L26_schema_v1_reduction/_proof.md`. The evidence
  program is
  `wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/main.py` (its
  `_index.md` and `evidence/verify/` are excluded). The subject also
  includes the statement fields and standing rows of the premises L24 and L25.
  The claim cites no library sources. The subject was read through the
  commissioner's extraction `tmp/review_L26/subject.md`.
- **Claim scope and convention.** This is a conditional reduction on the
  Syracuse map Syr(n) = (3n+1)/2^{v2(3n+1)} on odd n, with block valuations as
  in L25 and the map tag `[map: Syr -> C]`. If a schema-v1 certificate
  satisfying (C1)-(C5) exists, every C-orbit from n >= 1 reaches 1. The claim
  does not assert that such a certificate exists.
- **Code.** The independent legs are in
  `wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/legs.py`.
  The output of the run that this report quotes is in `legs_output.txt` beside
  it. The legs use exact integers and Fractions only and are deterministic. A
  run takes about 10 s. Rerun from the repository root:

      python3 wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/verify/refutation_review_2/legs.py

  It exits 0 when legs A and B pass and leg C reproduces its witness. The
  author's program was also rerun as committed:

      python3 wiki/theory/spine_potential/L26_schema_v1_reduction/evidence/main.py

  It printed `L26 evidence: PASS`, exited 0, used about 0.05 s of CPU time, and
  passes with `--quick` too.

## Independence

- **Separation from authorship.** The review ran in a fresh, isolated context.
  The reviewer did not author or help construct L26 and received no motivating
  narrative, plans or earlier-cycle attacks. This is a fresh blind cycle on a
  repaired statement.
- **Material read.**
  - The extraction `tmp/review_L26/subject.md`.
  - `docs/verification.md`, read whole.
  - `docs/anatomy.md`, section "Tiers".
  - The evidence program `evidence/main.py`, read in full and run.
  - `_proof.md`, read only to confirm that its body equals the extraction's
    proof section. A Python comparison found them byte-identical: 7,118
    characters each.
  - The L24 and L25 rows of `wiki/standing.md` and of `wiki/lemmas.md`. The
    `wiki/lemmas.md` rows carry the same statements as the extraction.
- **Material not read.** The card file `_index.md` of L26 was not opened. The
  statement field was taken from the extraction, as the contract directs.
- **Unchanged subject.** The frozen subject was not modified. The only writes
  are the new record folder and scratch files under `tmp/review_L26/`.
- **Exposure.** There was no excluded communication. A directory listing showed
  only file and folder names: `evidence/_index.md`, `evidence/verify/_index.md`,
  and an earlier record folder `evidence/verify/refutation_review/`. None of
  their contents were read. Reading the standing table showed rows of unrelated
  claims (L1-L14 in its head, and L302, L303 and L585 from a search for the
  stale mark). None of this touches L26's mathematics. The reviewer judges the
  exposure immaterial and leaves the materiality ruling to the grader.

## (a) Restatement

A schema-v1 certificate consists of the following data:

- a depth tau >= 0;
- positive rational weights gamma(u) on the odd residues u mod 2^tau, with
  gamma read as identically 1 when tau = 0;
- a rational q with 0 < q < 1;
- finitely many odd residue classes (r_c mod 2^{d_c}), each with a window length
  L_c >= 1.

The data must satisfy five conditions.

- **(C1)** The classes partition the odd integers.
- **(C2)** All members of a class share their first L_c Syracuse valuations
  v_1, ..., v_{L_c}, and the sum s_c of those valuations is at most d_c - 1.
- **(C3)** d_c >= tau and d_c - s_c >= tau.
- **(C4)** Write g_start for gamma at r_c mod 2^tau, and g_end for gamma at the
  common residue mod 2^tau of Syr^{L_c}(n) over the class. Then
  K_c = q g_start 2^{s_c} - 3^{L_c} g_end must be positive. Define
  rho_c = sum_{i=1}^{L_c} 3^{L_c - i} 2^{s_{i-1}} and
  N_c = max(1, ceil(rho_c g_end / K_c)).
- **(C5)** Every odd n with 1 < n < N** has a Syracuse orbit that reaches 1,
  checked by direct finite computation. Here
  N** = max(max_c N_c, floor(gmax/gmin) + 1).

Conclusion: if such a certificate exists, then for every integer n >= 1 the
Collatz C-orbit of n reaches 1. The claim is an implication. Its antecedent is
an explicit hypothesis and is not asserted.

## (b) Checklist verdicts

- **"Almost all" upgraded to "all": not present.** Every obligation is a
  pointwise inequality at each member of a full residue class. No density
  statement appears anywhere.
- **Induction that presupposes termination: not present.** Termination comes
  from L24's well-founded descent on the natural number Psi. Below N** it comes
  from the (C5) hypothesis, which supplies a finite k(n). Neither route assumes
  the conclusion.
- **Probabilistic or averaging heuristics as proof: not present.**
- **Circular use of a statement equivalent to the claim: not present.** The
  only orbit hypothesis is (C5), which covers finitely many n below N**. It is
  not equivalent to the conclusion. L25 is used only for its proved equivalence
  and transfer corollary.
- **Exceptional sets dropped from density arguments: inapplicable.** There is
  no density argument.
- **Finite verification cited as more than base-case coverage: not present.**
  (C5) is used exactly as base-case coverage of 1 < n < N**. The large known
  verified range (about 2^71) is not cited, and Remark 3 excludes external
  verification records.
- **Relaxed or averaged system standing in for the actual objects: not
  present.** Phi and Psi are evaluated on the actual integer iterates
  Syr^{L_c}(n).
- **Model-class transport instead of entailment: inapplicable to the
  implication.** The claim does not classify the strength of a certificate
  class. Remark 2 says the reduction pattern is "reusable verbatim" for richer
  certificate spaces. That is a methodological remark and certifies nothing
  here. Each such reuse would be a new claim with its own proof.
- **Uniformity asserted from finitely many instances: not present.** (B1) and
  (B2) are proved symbolically. N_c and N** depend explicitly on the
  certificate, and no uniform constant is claimed. The evidence program's
  sampling only illustrates (B1) and (B2).
- **Extremal claims audited in their own units: one finding (F1).** Remark 4
  says the bound s_c <= d_c - 1 is "tight: max slack 0". Leg A computed this in
  the claim's own coordinates over every odd class with d_c <= 10, for the three
  maps 3n+1, 3n-1 and 5n+1.
  - The maximum of s - (d_c - 1) over determined prefixes is 0, so the bound is
    attained and never exceeded.
  - The room (d_c - 1) - s over nonempty full windows ranges from 0 to 8.

  The sentence is therefore true only if "slack" means the excess
  s - (d_c - 1). See F1.

- **Consequence sentences as claim surfaces: checked.** Each consequence
  sentence was attacked on its own.
  - (C4) says the obligation holds at "every class member at or above N_c and
    at no class member below the exact rational bound". This is correct
    because the obligation is equivalent to n K_c >= rho_c g_end, re-derived in
    (c).
  - "Both halves are load-bearing" is correct: leg B and the author's mutation
    leg show Psi = 0 at points above N_c when the guard is dropped.
  - Remark 4 says "Dropping the bound ... would leave an equivalent schema".
    This is correct; see (c) step 1.
  - Remark 2's claim of emptiness is L27's result. It is not consumed here.
- **Carry the hypotheses a quantified argument uses: satisfied.** Finiteness of
  the class list makes max_c N_c finite. Positivity of gamma makes
  gmax/gmin finite, and q < 1 makes Psi exist. All three are stated in the
  claim.
- **A composition inherits its unproved premises: satisfied.** The proof
  consumes the conclusion of L24 and the transfer corollary of L25. Both are
  stated in full in those premises' statement fields, and both stand at tier 1
  (see (e)). No other clause is owed.
- **Reproducibility notes are claims: one finding each for F1 and F2.**
  - The `main.py` claims hold on rerun. It reports PASS with exit 0, runs in
    about 0.05 s, passes with `--quick`, and its printed counts are produced
    by recomputation.
  - Remark 1 says the program "implements the checks (C1)-(C4) exactly". This
    is slightly overstated: the checker does not enforce L_c >= 1 (F2).
  - Remark 4 cites "an exhaustive probe of all classes with d_c <= 10". The
    evidence program does not ship that probe (F1). Leg A now reproduces it.
- **Verifier quotations are claims: inapplicable to the reviewer.** The card's
  standing text is outside the subject. The grader makes this check.
- **Verdict words spelled in full: complied with.** This report uses
  refutation-failed throughout.
- **Certified-bracket functions fail loudly: inapplicable to `main.py`.** It has
  no capped numeric routine, and its `class_window` loop terminates because the
  depth drops by at least 1 per step. The reviewer's `psi` raises if its cap is
  exhausted.
- **A harness leg with no failing input is decoration: each leg can fail.**
  - (B1) and (B2) fail on a wrong valuation, landing or affine value.
  - The checker leg fails if a known-bad certificate is accepted.
  - Exactness fails if the obligation holds below N_c or fails above it.
  - The stall guard fails if the guard is gmax//gmin without +1 at an integer
    ratio.
  - The mutation leg fails if lowering N_c by one admits a member.

  The exactness leg's sub-threshold coverage is thin (10 members). Leg B adds 92
  sub-bound members across tau = 0..3.

- **A gate that reads caches instead of re-running: not present.** Both
  programs recompute everything and read no cached output.
- **2-adic conjugacy misuse (Collatz-specific): not present.** (B1) is proved
  for every integer member n = r + 2^d s, not for 2-adic shift sequences.
  Every inequality is evaluated at integer iterates.

The two neighboring disciplines also hold. There is no statistical inference.
Each computational check matches its stated coverage, and the theorem rests on
the prose proof, with the code as an executable shadow.

## (c) Weakest steps re-derived

**1. "Class-determined" in the statement versus "iterating (B1)" in the
proof.** The statement asks only that the first L_c valuations be the same at
every class member. The proof uses the stronger form: (B1) is iterated L_c
times with v < remaining depth at each step. The two forms are equivalent.

- **(B1) implies constancy.** This direction is (B1) itself.
- **Constancy implies (B1).** Suppose the members r + 2^d s (s >= 0) all share
  the first valuation v. If v2(3r+1) >= d, then 3n+1 = (3r+1) + 3 2^d s, and
  the cases s = 0 and s = 1 give different valuations: one equals d and the
  other exceeds d. So constancy forces v2(3r+1) < d.
- **Induction.** After j determined blocks, the members map onto
  r_j + 3^j 2^{d - s_j} s with 3^j odd. Rerun the same argument with the odd
  factor 3^{j+1} in place of 3.

The determined steps give v_i < d - s_{i-1} at each step, so
s_{L_c} <= d_c - 1. The bound in (C2) is therefore implied. Leg A confirms the
equivalence by computation: for three maps and every odd class with d <= 10,
the shared prefix measured from actual orbits equals the (B1) window.

**2. Gauge legibility and the (C4) equivalence.** Fix n in class c.

- **Start residue.** By (C3), d_c >= tau, so n mod 2^tau = r_c mod 2^tau.
- **End residue.** Iterated (B1) puts Syr^{L_c}(n) in the class
  (e_c mod 2^{d_c - s_c}). Since d_c - s_c >= tau, its residue mod 2^tau is the
  constant e_c mod 2^tau. Hence Phi(n) = n g_start and
  Phi(n') = n' g_end for n' = Syr^{L_c}(n).
- **Affine form.** By (B2), n' = (3^{L_c} n + rho_c)/2^{s_c}, and this is exact
  because the class's valuations are n's own.
- **The equivalence.** Multiply n' g_end <= q n g_start by 2^{s_c} > 0. The
  result rearranges to rho_c g_end <= n K_c.
- **The threshold.** K_c > 0 and n >= N_c >= rho_c g_end / K_c, so
  Phi(n') <= q Phi(n).
- **The reverse direction.** Every member with n < rho_c g_end / K_c fails the
  obligation, so N_c is exact, not merely sufficient.
- **The (B2) induction.** 3 rho + 2^{s_L} re-indexes to
  sum_{i=1}^{L+1} 3^{L+1-i} 2^{s_{i-1}}. This checks.

**3. Discretization and the stall guard.**

- **Psi is well defined.** Psi(n) = min{t >= 0 : Phi(n) <= gmax q^{-t}} exists
  because q^{-t} grows without bound. Its values are natural numbers, and the
  natural numbers are well-ordered.
- **Strict descent.** Phi(n') <= q Phi(n) and Psi(n) = t >= 1 give
  Phi(n') <= gmax q^{-(t-1)}, so Psi(n') <= t - 1.
- **The guard.** If n >= N** >= floor(gmax/gmin) + 1 > gmax/gmin, then
  Phi(n) >= n gmin > gmax, so Psi(n) >= 1. Without the guard, Psi can equal 0
  above every N_c, and the descent then stalls. Leg B found no case of
  Psi(n) = 0 at n >= N**, and found no non-strict drop.
- **Fit to L24.** S is the odd positive integers, F = Syr and t = 1. Syr maps
  odd positives to odd positives, and Syr(1) = 1.
  - For odd n with 3 <= n < N**, (C5) gives k(n) >= 1 with Syr^{k(n)}(n) = 1.
    This is case (a).
  - For n >= N**, set m(n) = L_c. Either 1 is in the window (case (a)), or
    n' != 1. Then n' >= 3, Psi is defined at n', and Psi(n') < Psi(n). This is
    case (b).
- **Conclusion.** L24 gives every odd Syracuse orbit reaching 1. The L25
  corollary for (odd Z_{>=1}, Syr, 1) gives every C-orbit on Z_{>=1} reaching
  1. Its hypothesis is exactly the L24 hypothesis just verified.

## (d) Strongest attack

The strongest attack looked for a member n >= N** at which the integer-level
descent fails although the rational obligations all hold. Three possible
failures were tested:

- the potential stalls at Psi(n) = 0;
- the iterate Syr^{L_c}(n) reads a gauge value other than g_end;
- the ceiling in N_c, or the max(1, .), admits a member below the exact
  rational bound.

Leg B implements the theorem's chain from the definitions and takes nothing
from the author's checker:

- windows come from the reviewer's own (B1) routine and are checked against
  actual orbit valuations in leg A;
- rho_c, K_c and N_c follow the statement's formulas;
- Phi and Psi are computed from their definitions, with a cap that raises if
  exhausted.

It covered 3n+1 with tau = 0..3, six gauges (spreads gmax/gmin up to 180),
q in {1/2, 3/4, 9/10, 99/100}, every class with d <= 7, and every determined
window length L >= 1 that passes (C3) and (C4). That is 1,865 passing
combinations.

- At 12 consecutive members from max(N_c, guard) upward, Psi(n) >= 1 held
  everywhere.
- Psi dropped strictly in all 22,308 cases where 1 was not in the window.
- The end residue mod 2^tau was the same at all 40 sampled members of every
  combination.
- All 92 members below the exact bound failed the obligation.

The attack fails for the reasons re-derived in (c). (C3) fixes both gauge
reads. (C4) is an exact equivalence, and an integer n satisfies n >= ceil(x)
exactly when n >= x. The guard term in N** forces Psi(n) >= 1.

Other attacks tried:

- **A zero window length.** For L = 0 the start and end residues
  coincide, so K = (q - 1) g < 0 and the class is rejected.
- **The member n = 1 inside a class.** n = 1 is never evaluated by Psi, and
  (B1) and (B2) hold for it as a class member.
- **The tau = 0 reading of gamma.** Then gmax = gmin = 1, N** >= 2, and
  Phi(n) = n.
- **Negative odd integers in "partition the odd integers".** Residue classes
  partition the negative and positive odds alike, so this changes nothing.
- **The meta-clause "verified by direct finite computation" in (C5).** The
  proof uses only the mathematical content of (C5), that the finitely many
  orbits reach 1. The clause only strengthens the hypothesis.
- **A hidden unconditional reading.** The statement is explicitly "If a
  schema-v1 certificate exists, then ...". Remark 2 discloses that L27 makes the
  antecedent unsatisfiable for this potential class, so the implication is not
  presented as a Collatz result.

## (e) Dependencies

The premises were derived again from the frozen bytes.

- The statement field names no claim.
- The proof consumes L25: its definitions of Syr, v and blocks (definitional),
  and its certificate-transfer corollary (load-bearing).
- The proof consumes L24: its windowed descent schema (load-bearing).
- L27 appears only in Remarks 2 and 4. It is named as the result that shows the
  schema empty and as a consumer of the (C2) form. The proof's validity does not
  rest on it, so it is not an (e) citation.

The commissioner's list (L24, L25) is complete. No consumed row is omitted.

Standing read in `wiki/standing.md` at filing, 2026-10-07 (link and Lean
columns abridged; the Lean column reads `Collatz.L24.claim` and
`Collatz.L25.claim`):

```text
| L24 | windowed descent schema | spine_potential | proved | 1 | L24.claim |
| L25 | reaching one equivalence | spine_potential | proved | 1 | L25.claim |
```

Both stand at tier 1 with status `proved` and no `stale` mark. Both live rows
match the frozen extraction, and their `wiki/lemmas.md` statements equal the
extracted statement fields. No dependency grade is pending. Dependency check:
satisfied.

## Findings

Neither finding touches the statement field or a load-bearing step of the
proof.

- **F1 (Remark 4, wording and reproducibility; minor).** Remark 4 has two
  defects.
  - It cites "an exhaustive probe of all classes with d_c <= 10 over the three
    maps ... max slack 0". No such probe is shipped in `evidence/main.py`.
  - "Max slack 0" is true only if slack means the excess s_c - (d_c - 1). Over
    all three maps and d_c <= 10, that excess has maximum 0 over determined
    prefixes. If slack means the room (d_c - 1) - s_c over nonempty full
    windows, its minimum is 0 but its maximum is 8, so the sentence is false
    under that reading.

  The mathematical content of the remark is correct: the bound is implied by
  determination and is attained. Leg A reproduces it. Suggested repair: ship the
  probe in the evidence program, and say "attained (minimum room 0)" in place of
  "max slack 0".

- **F2 (Remark 1 and `evidence/main.py`, checker input validation; minor).**
  `check_class` never checks that L_c >= 1. It slices `vs[:L]`, so a negative L
  takes a Python suffix-dropping slice. Witness: `check_class({"r": 1, "d": 5,
  "L": -1}, 0, {}, Fraction(9, 10))` returns `(True, "ok", 2)`. The window of
  1 mod 32 is [2, 2], and L = -1 silently checks its length-1 prefix (leg C).

  This does not make the checker unsound. An accepted negative L always stands
  for a valid determined window of length len(vs) + L >= 1, because length 0
  gives K = (q - 1) g < 0 and is rejected. The N** reported is therefore the
  correct one for a genuine certificate. The finding is that Remark 1's
  "implements the checks (C1)-(C4) exactly" overstates the checker's input
  validation. Suggested repair: reject any L_c that is not an integer >= 1.

## Verdict

**refutation-failed.** The frozen statement of L26, an implication from a
schema-v1 certificate satisfying (C1)-(C5) to every C-orbit from n >= 1 reaching
1, survived the commissioned attacks. Its proof is complete and correct:

- the statement's semantic (C2) is equivalent to the proof's (B1) form;
- (C3) and (C4) give Phi(Syr^{L_c}(n)) <= q Phi(n) exactly at members
  n >= N_c;
- the guard in N** makes the natural-number potential Psi drop strictly;
- the instantiation of L24 and the L25 transfer are exact.

The two premises stand at tier 1 with no stale mark. The two findings concern
non-load-bearing remarks and the checker's input validation. They do not
affect the claim.
