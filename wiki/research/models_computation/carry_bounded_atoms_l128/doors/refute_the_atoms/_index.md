---
name: research/models_computation/carry_bounded_atoms_l128/doors/refute_the_atoms
desc: |
  Walled door: the fresh-context refutation program against the
  L128 bundle — lemma-by-lemma re-derivation of A1/A2/B/C/E, an
  independent fresh-walk re-verification of all 5,235 pair
  separations, byte-level diffs of the b-negation decision tables,
  and hand recomputation of the refuted one-sided Lemma C
  counterexample and all four periodic instances. Every prong
  terminated in a re-derivation; honest judgment, not a theorem
  brick.
tags: []
sources: []
status: walled
created: 2026-07-23T18:30:00Z
updated: 2026-10-07T21:08:44Z
---

# research/models_computation/carry_bounded_atoms_l128/doors/refute_the_atoms

[[research/models_computation/carry_bounded_atoms_l128/doors/_index|..]]

***

**The program.** A refutation effort against the bundle, run
fresh-context against the claim as stated, with these prongs:

1. **A1 soundness.** Re-derive the interval identity (liveness of
   w from r iff r in J_w), the position-independence of the
   normalized recurrence (Nerode behavior of a live prefix depends
   only on its final carry), and the boundary-in-the-gap step —
   probing whether a non-binding endpoint could ever be a J_w
   boundary, and whether the one-directional claim quietly uses
   its own converse anywhere.
2. **A1' honesty.** Check that the conjecture label is real: run
   the A/B sandwich and confirm it ran at exactly the five cells
   claimed, with the claimed equalities, and that no downstream
   consumer needs the converse.
3. **A2.** Attack the zero-exclusion: search for a reachable value
   equal to an endpoint, and re-derive the parity argument that
   forward images of 0 are 0 or odd/2^i.
4. **B at the data level.** Regenerate the (3, +1) and (3, -1)
   decision tables independently and diff — any byte difference
   beyond headers refutes the language-identity lemma.
5. **C.** Recompute the one-sided counterexample by hand (m = 3,
   b = +1, C = 1, r = 2/5, r' = 3/10, word "1": images 11/10 dead
   vs 19/20 live) and audit that nothing else consumes the
   one-sided form; re-derive the two-sided proof.
6. **D.** Re-verify ALL 5,235 pair separations across the nine
   (rig, C) cells with an independently written walk (chains of
   15/41/41 per rig; strict increase; witness liveness; exactly
   one of each pair dies), and check the bound is presented as a
   finite bound, not a non-regularity claim.
7. **E.** Re-derive E1 from the cycle equation, E2 including
   mu != 0 for h >= 1 and the phase-subsequence convergence, E3's
   sign forcing; recompute all four instances by hand (trivial
   (3,+1) walk 1/2, 1/4, 7/8, 7/16, 37/32 — exit of W^(1) at
   index 5; the cycles through 5 and 17 at (3,-1); the (5,+1)
   13-cycle 13 -> 33 -> 83 -> 208 -> 104 -> 52 -> 26 with
   sup = 208).
8. **Quantification form.** Audit the coverage paragraph for a
   hidden return-map closure (occupation-style double counting
   across window re-entries).

**Outcome.** Every prong terminated in a re-derivation or an exact data match;
no prong produced a counterexample or an inconsistency. The one genuine defect
this program's lineage ever surfaced — the one-sided Lemma C — is already
incorporated: the two-sided form is the statement of record and the
counterexample is recorded on [_proof.md](../../../../../theory/models_computation/L128_carry_bounded_atoms/_proof.md). This door is walled
by judgment, not by a theorem: the wall records that the known attack designs
are exhausted against the current statement, and it reopens the moment a
sandwich cell shows strict inequality (see the
[[research/models_computation/carry_bounded_atoms_l128/doors/a1_prime_converse/_index|a1_prime_converse]]
door) or a fresh walk finds a failing pair. The claim's own evidence re-runs the
load-bearing parts of prongs 4-7 in full mode (all nine (rig, C) cells); quick
mode runs prongs 5 and 7 and reduced forms of prongs 4 and 6 (word-level
b-blind membership, and the (3, +1) C = 1 cell only). No record of this program
is retained in this repository: it is research narrative and warrants no tier,
and L128 stands author-recorded at tier 0.
