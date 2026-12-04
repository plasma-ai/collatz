---
name: theory/g0_cycles/L576_uniform_area2_exclusion
desc: |
  L576 (the uniform area-2 exclusion, open; the repaired dossier is a
  candidate proof, one audit filed, ungraded): for every convergent
  level j >= 4, no rotation of the standard necklace with two distinct
  signed unit defects has D_j | rho — letter-valid or not. The earlier
  dossier was refuted as stated (Lemma SZ underived); the repair
  derives the bridge from the same imports with exact integer
  predicates 49 q_{j+1} / 16 q_{j+1}; grading the filed audit is the
  open act.
tags: []
sources: []
id: L576
statement: |
  Words are finite sequences of positive integers, the 2-adic step
  exponents of the exact dynamics x -> (3x+c)/2^e, c = +-1, on
  nonzero integers; for the convergents p_j/q_j of log2 3 write
  D_j = 2^{p_j} - 3^{q_j} and s_j for the standard word at
  (q_j, p_j) (s_0 = (1), s_1 = (2), s_j = s_{j-1}^{a_j} s_{j-2});
  rho(w) = SUM_{m<|w|} 3^{|w|-1-m} 2^{E_m} with E_m the letter
  prefix sums; a two-defect word at level j is any word obtained
  from a rotation of s_j by two seam moves (s, d), d = +-1, at
  distinct cyclic seams -- a seam move sends the letter pair
  (e_{s-1}, e_s) to (e_{s-1}+d, e_s-d) -- letter validity not
  required. CLAIM: for every convergent level j >= 4 and every
  two-defect word w' at level j, D_j does not divide rho(w'); at
  j = 3 the same holds for every letter-valid two-defect word (the
  four formal hits at j = 3 have nonpositive letters). Consequence
  (with the rotation-invariance step and Bohm-Sontacchi, as in
  L372's cycle corollary): no integer cycle of x -> (3x+c)/2^e,
  c = +-1, either sign of integers, has a parity word in the
  two-unit-defect shell of any convergent necklace at level
  j >= 4. The magnitude-2 single-defect component of the metric
  area-2 shell is NOT covered. The proof dossier consumes L372's
  (4)/(S)/(V)/theta facts and L328 at stated strength (the EIM
  tail, exactly as L372's area-1 theorem consumes it), and no
  prime of any D_j, no factorization, no quotient bound. [map:
  exact (3x+c)/2^e steps, letters = 2-adic exponents]
status: open
depends_on: [L328, L372]
created: 2026-07-29T16:45:00Z
updated: 2026-12-04T04:00:22Z
---

# theory/g0_cycles/L576_uniform_area2_exclusion

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L576_uniform_area2_exclusion/_proof|_proof]]: Proof dossier for L576 (candidate proof awaiting adversarial
audit; the repaired successor of the audited dossier): the exact
two-defect collapse, the normalization lemma, the two-step
Wronskian lemma W2S, absolute seam coordinates and the staircase
cover, the witness lemmas, the repaired size lemma with exact
integer predicates (49 q_{j+1} / 16 q_{j+1}), the cover lemma under
Cond2/Cond2'' with exact interlocks, and the level closure with the
exact-display four-application EIM tail.

[[theory/g0_cycles/L576_uniform_area2_exclusion/evidence/_index|evidence/]]: Machine evidence for L576, exact integer arithmetic: exhaustive
two-defect census with per-configuration soundness at j = 5, 6,
full staircase closure with the analytic cover tree at j = 7, 8,
the one-step and two-step Wronskian identities exact per level,
the Cond2/Cond2'' integer table at j = 4..13, the branch-analysis
closures at j = 14, 15, 16, the corrected four-application EIM
tail boundary instance at q_14, and the definition-first
exhaustive finite base scan at j = 3, 4, 5.

***

**Significance.** The first uniform-in-j exclusion past
[[theory/g0_cycles/L372_area1_shell/_index|L372]]'s area-1 shell — the
two-defect corner/straddle family was the shell mechanism's named
true boundary, posed as a genuinely new 4-term S-unit problem, and
the dossier's answer is that the family needs no new arithmetic
beyond the ladder itself: the Wronskian ladder supplies a second
collapse unit (D_{j-2}, with the two-step identity degenerating to a
pure monomial exactly at a_j = 1), and three staircase
normalizations of the collapsed 3-monomial integer, sized by L372's
own (S)/(V) facts and certified by residues mod 2/3/4, close every
configuration at every level — analytically for j >= 6, by finite
exact scan at j = 3, 4, 5. Published context (recorded at design
time): three-term S-unit equations are effectively solvable (Baker);
four-and-more-term equations have no general effective method — this
claim closes a structured five-monomial family uniformly over the
growing conductors D_j by exploiting its Christoffel structure.

**Twin duty and kill-test posture.** The predicate D | rho is
c-independent (candidate-scaling-free); the statement is
sign-uniform, lawful below area 4 exactly as L372's shell theorem is
(both signs covered, both signs' cycles at the |D| = 1 loophole cells
j <= 2 outside scope). The 3n-1 twin 17-cycle lives at the
non-convergent cell (7, 11) and admits zero two-unit-defect
representations of any convergent necklace (exhaustive check in the
iteration record); its prefix-height area is 4 under the fixed
representative and 3 minimized over rotations — the convention is
flagged on the owning door, and no "area 4 exactly" fence is consumed
here. L5's fence: the exact divisibility D | rho and the positional
data (V_r, Btilde_r) are what the certificates consume. L118's
fence: every certificate couples a residue read to a global size
bound; neither leg fires alone. No L167 descent object appears.

**Dependency roles.**
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328 supplies the
effective irrationality measure, at its stated strength, on which the EIM
tail is conditional]]; the tail applies that measure four times.

**How to verify.** Walk
[[theory/g0_cycles/L576_uniform_area2_exclusion/_proof|_proof]] top to
bottom (the collapse and W2S are a page of exact identities; the
witness lemmas are two lines each; Lemma SZ states exact integer
predicates as the theorem and carries its full term-by-term
derivation — the audit's highest-risk surface, machine-validated at
the enumerable levels; Lemma CV's interlocks are three exact integer
comparisons; the level closure is exact integer checks plus the
four-application L328 tail). Then run `python3 evidence/main.py`
(exact arithmetic, minutes, stdlib only): exhaustive closure at
j = 5..8, the identity and Cond tables (verdict threaded), the tail
boundary instance, and the finite base scan at j = 3, 4, 5; exit 0 =
green.

**Standing.** Open; the dossier standing is **candidate proof, one
pre-adjudication audit filed, ungraded** (author-recorded; no tier
while open) — the repaired successor of a dossier refuted as stated
by its commissioned independent audit (the first cycle, pinned on
2026-07-29), with the killing arithmetic re-verified at adjudication
and retained in the proof's correction records. What the audit
killed and the repair replaces: Lemma SZ's asserted 3.53/3.47/3.36/
2.47 margins (underived; the dominant H2a requirement is exactly
c >= 1 + log3(40/3) + (11/60) log3 2 = 3.473433..., witnessed by
40^300 * 2^55 > 3^1041) and the machine's alpha threshold 15 q_{j+1}
(log3 15 = 2.46497... < 2.474, unsound). The repaired Lemma SZ
states rounding-free integer predicates (49 q_{j+1}, 16 q_{j+1}) as
the theorem, derives every bound from the same declared imports
((S), (V), theta at |theta| <= 1/12 — no sharper import consumed),
and proves the cover interlocks exactly (49^2 < 3^11, 49^3 < 3^11,
49^2 * 16 < 3^12); the binding margin of the whole chain is the
two-theta T2/X2 line 40^15 * 2^4 < 49^15 (ratio 1.311962...). Every
audit finding is discharged: the derivation exists on the page, the
EIM displays are exact, the evidence gains the j = 3, 4, 5
definition-first scan leg, the 16 q_{j+1} threshold, and the
Cond-table verdict threaded into the driver's exit code. The audit's
witness family rides the companion probe as a regression fixture.
The repaired whole has since had one independent fresh-context audit,
filed pre-adjudication (refutation-failed; harness and report retained
at `evidence/verify/`, see the roadmap); grading and any tier motion
remain the grader's, and no tier is asserted. A second-cycle verifier's
verdict found the repaired Lemma SZ's "j >= 4" header refuted-as-stated,
narrow; the header states j >= 6, all that Theorem A2 consumes,
with j = 3, 4, 5 closed by the finite scans (see the roadmap and
[_proof.md](_proof.md)). No record of that second-cycle verdict is
retained under `evidence/verify/`, whose one report is the
refutation-failed audit above. Highest-risk surfaces for the filed
audit, recorded by the repairing iteration: splice fidelity of the
repaired sections against the unchanged
collapse/normalization/W2S/rotation sections; the general terminal
X2''/top-pair algebra beyond the
exhaustively tested a_j = 1 level (j = 6; symbolically re-derived
and adversarially spot-checked at j = 12, 13 in the iteration
record); the L328-dependent tail; whole-statement fidelity at j = 3. Since
the filed audit, the level-coverage branch analysis in [_proof.md](_proof.md)
has been corrected for a_j = 1 from LHS >= q_{j-3} >= q_13 (false at j = 15,
where q_12 = 111202 < q_13) to LHS = q_{j-1} - q_{j-2}, which is
q_14 - q_13 = 10400200 at j = 15 and >= q_{j-3} = q_13 at j = 16; the
conclusion and the evidence's branch leg are unchanged.

## Roadmap

- [x] Statement of record posed and filed with the candidate-proof
  dossier and exact-arithmetic evidence at every enumerable level.
- [x] Second-cycle independent verdict on the repaired Lemma SZ:
  REFUTED-AS-STATED, narrow — the "j >= 4" header overstated the
  uniform derivation's scope (proved uniform at j >= 6; j = 6, 7, 8
  machine-exhaustive; the j = 5 clauses proved by the verifier's own
  enumeration). Repair: the SZ header restated to
  j >= 6 (all Theorem A2 consumes), with the j = 4, 5 coverage
  routed through the finite scans as the dossier already proves.
- [x] Independent adversarial audit of the dossier returned:
  refuted-as-stated on the uniform bridge (Lemma SZ underived; the
  3.47/2.47 margins under-derived by an exact 0.003433) — the
  finite-level machinery and identities survived.
- [x] REPAIR (the dossier's successor): the SZ gap closed by
  derivation from the same declared imports — exact integer
  predicates 49 q_{j+1} / 16 q_{j+1} stated as the theorem, the
  term-by-term size derivation on the page, exact cover interlocks,
  exact tail displays, and the evidence's alpha threshold, Cond
  verdict, and finite-base legs repaired; the L587 transplants were
  weighed and not consumed (the bridge re-derives W2S organization
  from L372 alone, so no new audit exposure is inherited). The
  repaired whole stands at candidate proof awaiting adversarial
  audit, with no tier while open.
- [x] Independent fresh-context adversarial audit of the REPAIRED
  dossier (the fresh-context verification whose harness and report
  are retained at `evidence/verify/`):
  **refutation failed** — the repaired dossier survived a four-leg
  disjoint attack (finite ground truth, W2S surface, margin splice, tail
  interlocks; each leg with a planted flipping control), with three
  non-load-bearing findings disclosed in the report. Keeper
  harness and report adopted at `evidence/verify/`. Any tier motion
  remains the grader's, not this page's.
- [x] The magnitude-2 single-defect component of the metric area-2
  shell: landed at every magnitude as
  [[theory/g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]]
  (open on the ledger: candidate proof awaiting its own audit; inputs
  L328 and L372 at their ledger standing; letter-invalid above
  magnitude 1, so cycle-vacuous there).

*Reported as an unchecked draft, not derived here.* A working text
draws a corollary from
[[theory/g0_cycles/L13519_cycle_repeat_separation/_index|L13519 (tier 0), which bounds the longest repeated factor of a cycle word by its largest state]].
Its hypotheses, as the text states them: `gcd(n, K) = 1`, and `w'` is
a letter-valid word obtained from a rotation of the balanced word of
the cell `(n, K)` by D seam moves at distinct seams. Its conclusions:
the longest repeated factor of `w'` has length at least
`(n - 4D)/(D + 1) - 2`; the largest state of `w'` is at most twice
that of the balanced word; and so, with L328, `2^n - 3^K` of either
sign does not divide `rho(w')` whenever
`D + 1 <= n / (14.3 log2 n + 16)`. At `D = 2` that would cover the
letter-valid two-defect words of this claim from the level `(65, 41)`
on. None of it is checked. The text quotes from memory the count of
factors of a balanced word, on which the first bound rests. It
sampled the two bounds on a few words and proved neither. Its
definitions of the balanced word, of a seam move and of letter
validity were not compared with those of this claim. No second reader
has read it.

- [ ] A report, not derived, has the last conclusion of that draft
  with a proof by a repeated factor and a height bound:
  [[research/g0_cycles/integer_root_arithmetic/denominator_floor|the page on the denominator floor has the statement, its proof as reconstructed by a second reader, and a comparison of its definitions with those of this claim on four points]].
  The reconstruction has its own count for the repeated factor, and it
  replaces the draft's bound on the largest state, which it shows to
  be false. Among the convergent cells the condition at `D = 2` first
  holds at `(485, 306)`, the level 7, and not at `(65, 41)`. If the
  statement stands and the four points are the whole dictionary, it
  excludes the letter-valid two-defect words at every convergent level
  `j >= 7`; that page claims neither. It covers no formal word and no
  level below 7, and no one has read the reconstruction.

## Research

Approaches and exploratory work concerning L576 are collected in
[[research/g0_cycles/uniform_area2_exclusion_l576/_index|its research collection]].
