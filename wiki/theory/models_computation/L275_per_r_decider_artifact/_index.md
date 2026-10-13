---
name: theory/models_computation/L275_per_r_decider_artifact
desc: |
  L275 (the definability decider artifact): L274's decision
  procedure realized as synchronized 2-track lsd-first automata at
  r <= 4, both signs, no length caps; source gates all green
  (mu = fixture on 148 cells; V = the committed X2 tables); the
  c = -1 cycle face at m <= 7 is SAT at exactly the three known
  cycles, the nontrivial c = +1 face UNSAT. Adopted row of record;
  the cycle-face headline corroborated in-tree by bounded census.
  Map: FO(N, +, V_2), r <= 4.
tags: []
sources: []
id: L275
statement: |
  Setting as in L274: the committed INTO-1 domain in FO(N, +, V_2),
  the realized register sets Real_r^c, and the per-r existential
  Buchi-2 definability template of that claim. THE ARTIFACT OF
  RECORD: a per-r decider at r <= 4, both signs c in {+1, -1},
  implemented as synchronized 2-track lsd-first automata
  W_r x C_r^c with complete decision procedures and NO length
  caps. Source verification gates, all green: (1) mu agrees with
  the fixture on all 148 (r, E, sign) cells; (2) V agrees with the
  committed X2 tables at r = 3 (18/18, V_max = 329) and r = 4
  (54/54, V_max = 2011); (3) the twin decider side: the c = -1
  cycle face at m <= 7 odd steps is SAT at exactly the three known
  cycles ((1), (5,7), and the 17-cycle), and the nontrivial
  c = +1 cycle face is UNSAT at m <= 7 -- with no length caps, by
  the automaton; (4) the per-r floor certificates r = 1..4 at
  c = -1 (79 + 1 classes) re-verified by an import-disjoint
  verifier (in-branch and author-written -- NOT structural
  independence, recorded as such); (5) the minimized automata for
  Real_r^c have 5, 13, 46, 158 states at c = -1 and 5, 13, 45, 156
  at c = +1 for r = 1..4 -- Theta(3^r) scale on data, with no
  blow-up at r = 4. [map:
  FO(N, +, V_2) decider packaging over L274's setting, r <= 4]
status: proved
tier: 0
depends_on:
  - L274
created: 2026-07-24T12:45:00Z
updated: 2026-10-07T20:43:14Z
---

# theory/models_computation/L275_per_r_decider_artifact

[[theory/models_computation/_index|..]]

[[theory/models_computation/L275_per_r_decider_artifact/evidence/_index|evidence/]]: Machine evidence for L275 (3): a bounded exhaustive census of
cyclic parity words with m <= 7 odd steps and length n <= 24
(--full: 28), both signs -- integer cycles found at exactly the
three known c = -1 cycles and the trivial c = +1 cycle.

***

**Significance.** This is the artifact leg of the definability
corpus: [[theory/models_computation/L274_per_r_buchi_definability/_index|L274]]
proves the realized register sets 2-automatic per fixed r with
every per-class floor question decidable; this row records that
the decision procedure was BUILT and gate-checked, and what it
returned. The wall's diagonal-mu claim
[[theory/wall/wallk/L284_diagonal_exact_mu/_index|L284]] cites the two
rows together as the definability corpus it reads against. The
decider's cycle-face verdicts (clause 3) are the corpus's exact
automaton-grade statement that the known cycle inventory is
complete at m <= 7 -- unconditionally in length, per fixed odd-step
count.

**Statement notes (fidelity).** The source row of record is the
defw1 artifact row of the earlier record (its registry id L275,
alias defw1_2), verified there (its Tier 1) -- standing this tree
records but cannot warrant. The automata, the fixture tables, and
the floor certificates stay with the earlier record and are not
ported; clause (4)'s independence caveat is the source's own and
is preserved verbatim because it bounds what the certificates
prove. Clause (5) gives the minimized state counts per sign, as
L274's evidence records; the source wrote them as |Real_r| = 5, 13,
45-46, 156-158, ranges over the two signs that count automaton
states, Real_r^c itself being infinite.

**Area frame.** [[theory/models_computation/_index|The models_computation
chapter frames the definability lane's artifact row: the per-r
decider realized as runnable automata, carrying the lane's
cycle-face headline]].

**How to verify.** `evidence/main.py` corroborates clause (3)'s
headline on the bounded slice it can reach without the automata:
it enumerates EVERY parity word with 1 <= m <= 7 ones and length
n <= 24 (`--full`: n <= 28), both signs, solves the cycle equation
x_0 = rho_c(w)/(2^n - 3^m) exactly, keeps integer solutions whose
orbits genuinely realize the word, and checks that the surviving
cycles are exactly the three known c = -1 cycles and the trivial
c = +1 cycle; exact integers throughout (exit 0 = green; ~10 s
quick, ~2 min full). The automaton's no-length-cap verdict is
adopted at recorded standing; re-proving it here means porting the
decider -- the promotion path, not claimed by this filing. L274's
Lemma CYC-A and its machine leg decide the same cycle face at
m <= 7 in-tree without a length cap (a finite A-range at c = -1, an
A-free anchor bound at c = +1), at L274's tier 0; this filing does
not rest clause (3) on it.

**Standing.** Clause (3) corroborated in-tree on the bounded
census above; all clauses adopted from the source row of record at
its recorded standing. Recorded by the filing author (tier 0).
Consumer: L284's definability-corpus read. On 2026-10-07 the
statement note on clause (5) was corrected: its ranges are the two
signs' minimized state counts, not two minimization runs. On
2026-10-07 the statement's clause (5) was corrected from
|Real_r| = 5, 13, 45-46, 156-158 to the per-sign minimized
automaton state counts 5, 13, 46, 158 at c = -1 and 5, 13, 45, 156
at c = +1 (L274 `_proof.md`, section 9, "Machine record").

## Roadmap

- [x] Clause (3)'s headline corroborated in-tree: the bounded
  exhaustive census (m <= 7, n <= 24, --full 28, both signs) finds
  integer cycles at exactly the three known c = -1 cycles and the
  trivial c = +1 cycle; evidence green.
- [x] All clauses adopted from the source row of record, with the
  source's clause-(4) independence caveat preserved verbatim.
- [ ] Tier 0 only: the automata, fixture tables, and floor
  certificates stay with the earlier record and are not ported, so
  this tree cannot warrant the source's standing.
- [ ] The no-length-cap verdicts rest on the adopted automata; the
  in-tree census reaches only the bounded slice.

**Next:**
1. Port the decider -- the promotion path named on this page: re-prove
   the no-length-cap verdicts in-tree, which also supersedes clause
   (4)'s author-written-verifier caveat.
2. After porting, run the independent fresh-context verification the
   tier ladder requires before any consumer treats the row as more
   than provisional.
