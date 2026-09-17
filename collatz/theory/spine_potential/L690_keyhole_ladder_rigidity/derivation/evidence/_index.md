---
name: theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/evidence
desc: |
  Exact stdlib evidence for ladder rigidity: the ladder condition on the whole
  pinned transport spine, exhaustive fiber tests over all 2^8 and all 2^19
  seeds for three ladders, the two-fold deep-window defect with exact carry
  counts, a big-integer deep-ladder probe through (149,94), and the
  Question-3 certificates -- the universal 0,1 collision and the exact
  ladder optimum with its single unavoidable fiber.
tags: []
sources: []
created: 2026-07-31T02:58:33Z
updated: 2026-09-17T09:33:17Z
---

# theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/evidence

[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/_index|..]]

[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/evidence/main.py|main.py]]: ...

[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/evidence/mutation_audit.py|mutation_audit.py]]: ...

[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/evidence/question3_impossibility.py|question3_impossibility.py]]: ...

[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/evidence/question3_sharp.py|question3_sharp.py]]: ...

[[theory/spine_potential/L690_keyhole_ladder_rigidity/derivation/evidence/verify/_index|verify/]]: The rigidity steward's verification instruments, adopted whole:
main.py runs the eight independent legs twice each -- ordinary
run green, negative control nonzero; no author code, exact
arithmetic only. report.md is the docket report of record
(C1/C2/C3/C5/C6/C8 refutation-failed; C4/C7 refuted-as-stated,
repaired by the owning lane); grading_record.md carries the
accepted verdicts. The pin grades the steward's freeze, not the
working tree.

***

`main.py` is stdlib-only, takes no arguments, and exits nonzero if any check
fails. It runs five groups of exit-determining checks:

1. **Ladder condition.** \(\ell_j+\ell_{j+1}-2<2^{A_j}\) at every consecutive
   pair of the pinned spine \((3,2),\ldots,(149,94)\); it must hold at every
   pair from \((5,3)\) upward and fail only at the degenerate \(D=1\) rung.
2. **Exhaustive fiber tests.** For the ladders \(\{(5,3),(8,5)\}\),
   \(\{(8,5),(19,12)\}\) and \(\{(5,3),(8,5),(19,12)\}\), every seed modulo
   \(2^{A_J}\) is grouped by its residue family and compared against the
   interval of translates Theorem 2 predicts; the prediction must match the
   actual fiber for **every** seed, must always admit \(\Delta=0\), and must
   never exceed \(\min_j\ell_j\). Fiber-size histograms are printed.
3. **Deep-window defect.** At \((8,5)\) and \((19,12)\), for three window
   starts each, the tape window \([s,A)\) must take at most two values on every
   residue fiber, and the count of ambiguous residues must equal the carry
   count of Proposition 4.
4. **Deep-ladder probe.** On the ladder \((5,3),\ldots,(149,94)\), 600 exact
   big-integer samples: every predicted translate must reproduce the whole
   residue family, one step outside the predicted interval must break it, no
   fiber may exceed \(\min_j\ell_j\), and residues plus the lift index at the
   smallest rung must leave exactly one seed.
5. **Rigidity Question 3.** The universal \(0,1\) collision, its lift-index
   reading, and the ceiling-bound floor are checked on all 189 admissible
   S-unit rungs with \(2\le A,K\le24\); the pinned small ladder's all-zero
   fiber is exhaustively checked to be exactly \(\{0,\ldots,6\}\).

Exact rerun:

```sh
python3 evidence/main.py
```

`mutation_audit.py` is the planted-mutation audit, which must fail closed. It
writes its report to the path given by `--output` (pass a scratch path; the
default lands beside the script); the claim's `evidence/main.py` runs it with
a scratch path, and no report is retained here.

`question3_impossibility.py` is the standalone output-taking certificate for
the universal \(0,1\) collision: the same 189-rung sweep and pinned-ladder
zero-fiber check as group 5, taking an optional JSON output path defaulting
to `output/` beside itself.

`question3_sharp.py` is stdlib-only and exact. It certifies the Question-3
optimum: tight rungs exist at every height \(3\le A\le40\); the ladder
\(L^{*}\) has exactly one non-singleton residue fiber, \(\{0,1\}\),
exhaustively over all \(2^{19}\) seeds and at every truncation \(A\le19\);
dropping its \((4,3)\) rung leaves exactly the three predicted fibers
\(\{0,1\},\{-\frac13,\frac23\},\{-\frac23,\frac13\}\); the interleaved ladder
\(L^{**}\), which contains the whole pinned transport spine, has the same
single fiber exhaustively over all \(2^{21}\) seeds with (LC) checked at
every junction; and the pinned transport spine on its own has fibers of size
up to \(7\). It takes an optional JSON output path defaulting to `output/`
beside itself.
