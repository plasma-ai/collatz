---
name: g0_cycles/L576_uniform_area2_exclusion
desc: |
  L576 (the uniform area-2 exclusion, open; dossier REFUTED AS
  STATED by its commissioned audit): for every convergent level
  j >= 4, no word obtained from a rotation of the standard necklace
  by two distinct signed unit height defects has D_j | rho --
  letter-valid or not; letter-valid at j = 3. The candidate-proof
  dossier does not prove the uniform statement: Lemma SZ carries no
  derivation and its 3.47/2.47 margins do not follow from the
  declared imports (exact deficit: the dominant monomial needs
  c >= 3.473433..., witnessed by 40^300 * 2^55 > 3^1041). The
  underlying proposition remains open — independent exhaustive
  enumeration through j = 6 found no letter-valid hit. Repair spec
  on the owning door. Map: exact (3x+c)/2^e steps.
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
updated: 2026-07-29T16:56:17Z
---

# g0_cycles/L576_uniform_area2_exclusion

[[g0_cycles/_index|..]]

[[g0_cycles/L576_uniform_area2_exclusion/_proof|_proof]]: Proof dossier for L576 (candidate proof awaiting adversarial
audit): the exact two-defect collapse, the normalization lemma,
the two-step Wronskian lemma W2S, absolute seam coordinates and
the staircase cover, the witness lemmas, the per-case size lemma,
the cover lemma under Cond2/Cond2'', and the level closure with
the corrected four-application EIM tail.

[[g0_cycles/L576_uniform_area2_exclusion/evidence/_index|evidence/]]: Machine evidence for L576, exact integer arithmetic: exhaustive
two-defect census with per-configuration soundness at j = 5, 6
(j = 6 through the D''-collapse), full staircase closure with the
analytic cover tree at j = 7, 8, the one-step and two-step
Wronskian identities exact per level, the Cond2/Cond2'' integer
table at j = 4..13, the branch-analysis closures at j = 14, 15,
16, and the corrected four-application EIM tail boundary
instance at q_14.

***

**Significance.** The first uniform-in-j exclusion past
[[g0_cycles/L372_area1_shell/_index|L372]]'s area-1 shell — the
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

**How to verify.** Walk
[[g0_cycles/L576_uniform_area2_exclusion/_proof|_proof]] top to
bottom (the collapse and W2S are a page of exact identities; the
witness lemmas are two lines each; Lemma SZ's constants are the
audit's highest-risk surface and are machine-validated at the
enumerable levels; Lemma CV's interlocks are four lines of
arithmetic; the level closure is exact integer checks plus the
four-application L328 tail). Then run `python3 evidence/main.py`
(exact arithmetic, ~5 min): exhaustive closure at j = 5..8, the
identity and Cond tables, and the tail boundary instance, exit 0 =
green.

**Standing.** Open; the dossier is refuted as stated by its
commissioned independent audit (docket #1, pinned commit 92e35f0),
with the killing arithmetic re-verified by the commissioning front:
Lemma SZ — the all-level bridge — carries no derivation, and from
only the dossier's declared imports ((S), (V), the theta bound) its
dominant H2a margin requires
c >= 1 + log_3(40/3) + (11/60) log_3 2 = 3.473433..., exactly
witnessed by the integer comparison 40^300 * 2^55 > 3^1041 against
the dossier's c = 3.47 (300 * 3.47 = 1041); the same 0.003433
deficit hits the 2.47 alpha margin. Finite checks cannot close the
missing quantifier, so the uniform statement is unproved as pinned.
The verdict is NOT a counterexample to the proposition: the audit's
own definition-first enumeration exhausted every rotation, seam
pair, and sign pair through j = 6 (3168, 134480, 292136
configurations at j = 4, 5, 6) and found zero hits beyond the four
recorded letter-invalid j = 3 hits. Surviving fragments: the
collapse and two-step identities (independently reconstructed), the
finite-level closures at j <= 8, the lambda-tie case analysis, the
(S) re-indexing at level j-2, and the four-application EIM tail
line (its displayed coefficients round down but the ceilings 93871
and 40994 hold — repairable). Repair spec on the owning door
([[g0_cycles/L372_area1_shell/doors/two_defect_frontier/_index|two_defect_frontier]]):
re-derive the H2a/T2-beta/X2'' margins at >= 3.474 (and the alpha
margin at >= 2.474) or replace the SZ bridge; the Cond+-only
condition analysis and the three-line W2S-from-L372 derivation
standing in
[[g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]] are
transplant candidates. The steward report's formal grading and the
root countersign are pending; no tier is asserted.

## Roadmap

- [x] Statement of record posed and filed with the candidate-proof
  dossier and exact-arithmetic evidence at every enumerable level.
- [x] Independent adversarial audit of the dossier returned:
  refuted-as-stated on the uniform bridge (Lemma SZ underived; the
  3.47/2.47 margins under-derived by an exact 0.003433) — the
  finite-level machinery and identities survived.
- [ ] REPAIR (the dossier's successor): close the SZ gap — margins
  at >= 3.474/2.474 from sharper imports, or a replacement bridge;
  weigh the L587 transplants (Cond+-only conditions; W2S from L372
  alone) which would also cut this dossier's own condition chain;
  then re-enter the verify channel as the repaired whole.
- [x] The magnitude-2 single-defect component of the metric area-2
  shell: landed at every magnitude as
  [[g0_cycles/L587_single_seam_shell_all_magnitudes/_index|L587]]
  (candidate proof awaiting its own audit; tier-1 inputs only;
  letter-invalid above magnitude 1, so cycle-vacuous there).
