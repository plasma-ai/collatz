---
name: research/models_computation/native_offset_descent/closed_decoders/evidence
title: "Exact evidence for source-closed delayed decoders"
desc: "Self-contained integer and rational checks for the level identities, high-root witness, delayed dictionary, signed-tail decisions and complete control heights."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T14:05:01Z
---

# Exact evidence for source-closed delayed decoders

[[research/models_computation/native_offset_descent/closed_decoders/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/evidence/main.py|main.py]]: ...

***

From the repository root run:

    uv run --no-sync python wiki/research/models_computation/native_offset_descent/closed_decoders/evidence/main.py

The deterministic entry point uses exact Python integers and fractions,
SymPy for one algebraic resultant, and the repository Checker.
All required words and integer parameters are embedded in the program.
No private path, saved search table or cached success is consumed.
Expected runtime is under one minute. There is no reduced quick mode.
Checks fail with a nonzero exit, including under Python optimization.

The checked clauses are:

- L9696's two-generator identity for all 7,835 positive words with
  $3\leq n\leq8$ and $3^n<2^E<4^n$, primitive level-change clauses,
  and the repeated mechanical numerator and denominator.
- L9695's explicit type $(7621,12079)$, common label floor above 100,
  four independent switches and the resulting five-divisible numerator.
  The program does not enumerate the class or claim to identify its minimum.
- The rational norm-bound failure: every positive composition of type
  $(7,12)$ is checked for class minimality, and the norm 9821 is
  calculated as a resultant. The resonance-prime countermodel is checked
  from its two explicit words and actual residues.
- L9697's predecessor filters on an explicit rational calibration,
  the four repeated-type prefix witnesses, all three cross-type failure
  witnesses and their distinct width/floor qualifications.
- L9698's exact induction identities and all-production affine
  inequalities on their whole stated half-lines, plus the compatible
  eleven-step adjacent-B row and the resonant closed height witness.
  Replay at $0\leq k\leq20$ is supplementary; the induction proves all k.
- L9699's completed signed preimages. For the fixed BB block, every even
  $2\leq J\leq52$ is resolved, and its all-tail prediction is independently
  compared with positive peeling for the first 25 tails. A cap raises an
  error rather than certifying a failure.
- The finite repair domains stated in the mathematical page:
  $BA^jB$ with $0\leq j\leq80$, even $6\leq J\leq52$;
  $BBA^jB$ with $1\leq j\leq12$, $J=46$;
  fixed offsets -1 and 3 for $A^jB$, $0\leq j\leq80$.
  The two failed height repairs are also checked as closed rational cycles.
- The complete eighteen-minimum signed denominator-eleven reduction,
  its retained type-(3,4) cycle, both native signed controls, both native
  coefficient-five controls, terminal repetitions and both matched-width
  rational height directions.

The infinite conclusions use the proofs and reductions on the claim
pages. Passing these author checks supplies no independent verification
tier and no ordinary nonterminal cycle, universal source coverage,
exceptional-order classification or arbitrary signed convergence theorem.
