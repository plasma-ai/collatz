---
name: state
desc: |
  Current mathematical and verification state of the six-lot
  second-cycle docket, including closed verdicts and the next
  dependency-ordered lot.
tags: []
sources: []
created: 2026-07-30T11:38:46Z
updated: 2026-07-30T11:38:46Z
---

# state

Lot L683 is closed **refutation-failed**. The load-bearing composition is:
Garcia–Tal's every-window power-saving bound, synchronized collision-freedom
of an infinite orbit, inclusion in a complete transversal, and Abel
summation-by-parts. A zero-Banach-density headline alone would not suffice;
the strict power saving in displayed bound (6) is essential. The independent
runner is `harness/lot1_l683/check.py`; it uses forward orbit scans and Abel
prefix telescoping with seed `68320260730`, disjoint from the first-cycle
dyadic/Chernoff/reverse-lift route.

Lot L582 is also closed **refutation-failed**. Its delicate point is that final
numerator divisibility alone does not force the intermediate parity word;
L260(T1)'s one-word/one-residue theorem identifies the two full residue
classes. The new runner uses ternary digit lifting and checks both directions
of that equivalence. It also closes an unwatched clause of the primary runner
by recomputing D3 maxima across the power-of-two cutoff; the `E >= N+2` fence
is necessary, as the gap-zero mutation fails on the word `(1,0)`.

L581's principal implication is closed **refutation-failed**. Its proof is the
trichotomy for the odd tame heights `a_i`: nonconvergent, positive-limit, or
null-limit. Only the null-limit residual uses orbit growth, via L326(iii) and
L325's exact odd-time multiplier bridge; the factor-two downcrossing then
forces width-difference visits. The independent runner uses exponent-lattice
paths and exact case inventories with seed `58120260730`.

Two non-load-bearing frozen defects accompany that scoped verdict:
`_proof.md:23-24` needs `S >= nu/3` when `nu=0`, and
`evidence/_index.md:38` says `15/15` although the fresh full runner prints
fourteen `[PASS]` lines. The commissioner should repair the inequality and
either change the count to `14/14` or add a real fifteenth check. The excluded
mechanical-word corollary remains outside this node's adjudication.

The next dependency-ordered work is L594, followed by L596 and the repaired
Lemma-SZ bridge in L576. Those artifacts remain unopened in the current
execute scope.
