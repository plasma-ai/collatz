---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/evidence
desc: |
  Exact checks of the relaxed tower words at entrances and at all
  positions, the failing two-point pairs, the controls, the thresholds of
  Lemma A and of the short-defect bound, and the census for Proposition S
  on cycles of x -> (3x+c)/2.
tags: []
sources: []
created: 2026-11-29T08:26:14Z
updated: 2026-11-29T08:26:14Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/evidence

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/evidence/main.py|main.py]]: ...

***

Run from the repository root:

    uv run --no-sync python \
        wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/two_defect_circuit_words/defect_count_dependence/evidence/main.py

The full run takes under a minute; `--quick` takes a few seconds. Exit
status 0 means every check passed.

All arithmetic is exact: integers, fractions and enclosures of `log2`.
The program holds every word of [the page](../_index.md) and rebuilds
each rational cycle from its word.

**What is checked.**

1. For every retained word: its cell `(K, A)`; that the cycle realizes the
   word 2-adically, as a control; the entrance depth (E) at every circuit;
   the run condition (W) and the Wronskian identity at every defect; the
   depth of each rising defect and the length of each run;
   non-integrality and the reduced denominator; the bound (G); and the
   separation (S) at circuit entrances, by an exact close-pair scan.
2. For the words that the page reports at all positions: (S) at every pair
   of positions by the same scan, and by brute force over all pairs for
   the shorter words.
3. For the five entrance-level words: the exact pair of positions where
   (S) fails, and that the pair has the two-point form.
4. Controls: a tower with `K = 8951` that passes at entrances and fails
   (S) at 45 pairs of positions; a pure tower with equal `h` on
   consecutive circuits that fails the two-point inequality; and the
   integrality test on the trivial word.
5. The statements about the families, the printed decimals, and the
   thresholds of Lemma A and of the corollary at the published floor.
6. The census for Proposition S on positive cycles of `x -> (3x+c)/2`,
   `x -> x/2`. Control: at `c = -1` the search finds exactly the cycles
   with minima 1, 5 and 17.

**What is not checked.** The words come from a heuristic search that is
not rerun, so the run says nothing about the largest `K` the relaxed
conditions allow. The run proves none of the page's general statements;
their proofs are on the page. The quick run omits the entrance-level
words and the large brute-force passes and runs a smaller census.
