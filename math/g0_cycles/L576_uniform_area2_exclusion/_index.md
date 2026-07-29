---
name: g0_cycles/L576_uniform_area2_exclusion
desc: |
  L576 (the uniform area-2 exclusion, open): for every convergent
  level j >= 4, no word obtained from a rotation of the standard
  necklace by two distinct signed unit height defects has
  D_j | rho -- letter-valid or not; letter-valid at j = 3. Carries
  a complete tier-0 candidate-proof dossier (the staircase
  normalization cover, the two-step Wronskian lemma at a_j = 1,
  witness residues mod 2/3/4) whose independent adversarial audit
  is the open act. Map: exact (3x+c)/2^e steps.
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

**Standing.** Open: the statement carries a complete author-recorded
candidate-proof dossier (tier 0) whose independent adversarial audit
is the open act — the owning door's bar
([[g0_cycles/L372_area1_shell/doors/two_defect_frontier/_index|two_defect_frontier]])
holds this leg CLOSED-PENDING-AUDIT, and tier movement is the
auditor's act, never the author's. The dossier's level-closure leg
carries a disclosed correction: the EIM tail takes four L328
applications (constant 31290.07), not three; the corrected chain
starts the uniform tail at j = 17 behind exact checks through j = 16
and is machine-checked in the evidence.

## Roadmap

- [x] Statement of record posed and filed with the candidate-proof
  dossier and exact-arithmetic evidence at every enumerable level.
- [ ] Independent adversarial audit of the dossier (the SZ/CV
  constants line by line against (S)/(V)/theta; the lambda-tie
  absorption at the a_j = 1 top seams; the (S) import at level j-2;
  the seam-q/(V) extension) — the tier move rides this audit through
  the verify channel.
- [ ] The magnitude-2 single-defect component of the metric area-2
  shell (the owning door's second surviving pose; not covered here).
