---
name: theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence
desc: |
  Exact checks of the proof of the plateau exclusion and of the numbers
  on its claim page: the bound on a forced orbit, the case analysis and
  the coherence step on plateau words, the thresholds against their
  definitions, the heights of true orbits, the table, the two depth
  lists and one control.
tags: []
sources: []
created: 2026-11-29T09:02:13Z
updated: 2026-11-29T13:20:03Z
---

# theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/_index|..]]

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/main.py|main.py]]: ...

[[theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/verify/_index|verify/]]: Independent verification records for L13487: refutation_review/ holds
the fresh-context refutation-charge whole-claim review of the claim as
frozen on 2026-11-29 (verdict refutation-failed; grade pass, tier 1
asserted), the record L13487's tier 1 cites.

***

Run from the repository root:

    uv run --no-sync python \
        wiki/theory/g1_tower/L13487_bounded_spread_plateau_exclusion/evidence/main.py

The full run takes about 45 seconds; `--quick` takes about 5 seconds and
uses fewer depths and a shorter table. Exit status 0 means every check
passed.

Rational and integer arithmetic is exact. An inequality with a logarithm
is decided in ball arithmetic at 256 bits and counts only when it is
certain; the last check confirms that every such comparison was decided.

**What is checked.**

1. The recursion that computes the convergents returns exactly the
   convergents of the definition, with their exact contacts.
2. Lemma G of [the proof](../_proof.md) on sampled windows: the value
   that a convergent forces is iterated exactly through the block maps,
   and at every step the shift identity, the bound on the forced orbit
   and the Liouville step hold.
3. The case analysis and the coherence step, as statements about words,
   on plateau words at depths 14 to 16, some with a planted rational
   structure.
4. The thresholds: the function that the inequality compares increases
   on its range for depths 7 to 20, and the thresholds, the window J and
   the truth of the hypotheses agree when computed from the definitions
   and by bisection.
5. True orbits: integers that follow a pair word over a whole plateau at
   depths 12 to 16 have the plateau's parities step by step and satisfy
   the two height bounds at every block, and the hypotheses of
   [the claim](../_index.md) fail at their heights, as the claim
   requires. At depths 12 and 13 they also satisfy the shift identity
   on their true values.
6. The table of the claim page, and the statement for spread 4.
7. The two depth lists for seeds of exactly 1000 and exactly `10^6`
   bits.
8. Control: with spread `M/4` window 0 is not admissible at 9 bits, for
   depths 12 to 60.

**What is not checked.** The run finds no integer that the claim
excludes: an excluded integer does not exist, so the exclusion itself
rests on the proof. The forced orbits of check 2 are rational, not
integer, orbits. Depths beyond those listed are not run, and the run
proves no general statement.
