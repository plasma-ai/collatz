---
name: theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3
desc: |
  Independent refutation-charge whole-claim review of L647 at subject
  revision bfff36c3: the reviewer's report (verdict refutation-failed)
  with its two runnable legs, the separate grader's grade (PASS, tier 1
  asserted while every premise stands at tier at least 1) with the
  grader's third-route check, all by fresh-context sessions identified
  by role and model, and the dependency rows read at filing.
tags: []
sources: []
created: 2026-09-17T20:45:00Z
updated: 2026-09-17T21:21:26Z
---

# theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/_index|..]]

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3/grade|grade]]: Grade of the L647 refutation-charge review by a separately spawned fresh-context session (Claude Fable 5.1): contract, independence, the grader's own re-derivation and a third-route check of A1; grade PASS, tier 1 asserted for L647 at bfff36c3 while its six premises stand at tier at least 1, with filing conditions.

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3/grader/_index|grader/]]: The grader's third-route check of L647's A1 from the grade's appendix,
filed unchanged: bruteforce_a1.py finds n_min by scanning seeds,
X by iterating T and rep by scanning residues, with no modular
inversion and no MASTER identity, on 161 small block words (370
prefixes). Standard library only; exit 0 = green.

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3/legs/_index|legs/]]: The reviewer's two runnable legs from the L647 refutation-charge
review at subject revision bfff36c3, filed unchanged from the report's
appendix: leg_negative_seed.py proves A1 by the negative seed of the
cylinder over 1,138,480 block words; leg_boundary_word.py checks the
boundary word (2,1)^inf and the margin law on the 3x-1 cycle members.
Standard library only; exit 0 = green.

[[theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3/report|report]]: Refutation-charge whole-claim review of L647 at revision bfff36c3 by a fresh-context session (Claude Fable 5.1): A1 proved unconditionally by a negative-seed route, the ladder stabilization, strict Phi monotonicity, both directions, the plus-lane scope, the six premises and the five-leg gate attacked, with two runnable legs and eleven planted controls; verdict refutation-failed.

***

**Subject.** L647 at revision `bfff36c3`
(`bfff36c3bffca05fbbd2ce2c3a55be927619ebd1`), read at a clean read-only
checkout of that revision. Paths reviewed: the whole `statement:` field of
`collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/_index.md`
(CONVENTIONS, HYPOTHESES BANK, CLAIM with mechanisms (a) and (b), SCOPE),
`_proof.md`, `evidence/_index.md` and `evidence/main.py`; the `statement:`
fields of the six premise cards L10, L115, L325, L379, L577 and L683; the
rows for those six and L647, and a `stale` scan, in `collatz/standing.md`.

**Verdict and grade.** The reviewer (fresh-context session, Claude Fable 5.1)
returned **refutation-failed**: "The frozen statement of L647 and its proof
survive the commissioned attacks. The one load-bearing lemma whose proof the
frozen bytes defer elsewhere (A1) is proved unconditionally in this report;
the remaining findings are convention clarity, citation precision, a tier
label, and a record gap, none of which defeats a step or the statement."
The grader (separately spawned fresh-context session, Claude Fable 5.1)
graded the report **PASS** and asserted **tier 1** for L647 at `bfff36c3`,
holding "only while every row stands at tier at least 1 with no stale mark"
(its condition 2), with the legs filed and rerun green (condition 1), the
card reconciled (condition 3), the reviewed bytes named (condition 4) and
roles by model only (condition 5).

**Dependency rows at filing** (`collatz/standing.md` at `5155ab64`, the
grade's condition 2). L10 proved, tier 0; L115 proved, tier 0; L325 proved,
tier 1; L379 proved, tier 0; L577 proved, tier 1; L683 proved, tier 2. No
stale mark on any of them (the table's stale rows are L302 and L303). At
`bfff36c3` all six read tier at least 1; `5155ab64` lowered L10, L115 and
L379 to tier 0 because no retained record warrants their earlier tier. The
report's (e) table consumes L10(a') and L115(i) for the prefix cylinders
and L379's per-hop factor for the forced package, so three load-bearing
premises read tier 0 in the live ledger and the tier-1 acceptance was not
in force at that filing: the card's `tier:` stayed 0 and its Standing said
so. Nothing in the record changes; the acceptance applies once those rows
again stand at tier at least 1 without a stale mark, or a separate decision
record rules otherwise. L10, L115 and L379 returned to tier 1 on records
filed under their own cards; L325, lowered to tier 0 by `a9fa24a6a` after
this filing on the same ground, returned to tier 1 at the landing that
filed its graded review at subject revision `01e88d5a0` under its card
(`collatz/theory/g2_divergence/div/L325_divclose_equivalence_package/evidence/verify/refutation_review_01e88d5a0/`).
That condition was met at that landing, every one of the six rows at tier
at least 1 with no stale mark, and the card records tier 1 citing this
grade, in the order L10, L115, L325, L379, L577, L683, then L647.

**Reviewed bytes.** The statement field is byte-identical to the reviewed
text. `_proof.md` differs from the reviewed text in one gloss: its
dependency paragraph now reads L10(a')/L115(i) as author-recorded (tier 0)
where the reviewed text read them as tier 1 (changed by `5155ab64`); no
mathematical step changed. The statement's glosses "tier 1 read live" on
L10(a')/L115(i) and "L683 FLOOR, tier 1" record the ledger as it stood when
the statement was filed (L683 is tier 2); they are not edited.

**Legs.** Two reviewer legs, filed unchanged from the report's appendix
(standard library only, exact integers and `Fraction`), run from the
repository root:

```sh
python3 collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3/legs/leg_boundary_word.py
python3 collatz/theory/g2_divergence/div/L647_anchor_coordinate_boundedness_equivalence/evidence/verify/refutation_review_bfff36c3/legs/leg_negative_seed.py
```

`leg_boundary_word.py` checks that the boundary word (2,1)^inf -- the 3x-1
cycle 5 -> 7 -> 10 -> 5 read on the plus lane -- is a corner word for every
V >= 1 with A1 margin exactly t_N in {5, 7}, n_min(j) = 2^{3j} - 5,
Gamma_j = 5(1 - (8/9)^j) and Phi_j = 2^{3j} - 5(8/9)^j, and the margin law
Gamma_j = t - t_N 2^{-rho_j} < t on the other 3x-1 cycle members; it exits 0
in under a second, printing `PASS boundary-word leg: ...`.
`leg_negative_seed.py` proves A1 by the negative seed of the cylinder,
computing X = (3^{D_j} n_min + c_j)/2^{N_j} by iterating T on the largest
negative member of the class (not by modular inversion) and comparing with
the least positive representative on every (d, g) word with 1 <= d, g <= 4
and length <= 5 plus 20,000 random words with 1 <= d, g <= 9 and length up
to 40; it exits 0 in about one minute, printing
`PASS negative-seed A1 leg: 1138480 words, every prefix in [1, 3^D - 1] with X = 3^D - t_N`.
Each exits nonzero on the first failing prefix. Both ran green from these
paths at filing. The eleven planted controls the report describes are
one-edit copies of the frozen `evidence/main.py`; the edits are listed in
the report's "Planted controls" section and are not filed as files. The
grader's third-route check of A1 -- pure brute force, no modular inversion
and no MASTER identity -- is filed unchanged from the grade's appendix as
`grader/bruteforce_a1.py`; it exits 0 in under a second, printing
`PASS grader brute-force A1: 161 words, 370 prefixes, ...`.

**What the record covers and does not.** A refutation-charge whole-claim
review of the mathematics: parts (a)-(e) of the report contract, the
checklist, three re-derived weakest steps, the strongest attack, the
premises read as `statement:` fields only. L647 has no Lean declaration, so
no fidelity audit or clean gate is in question. The reviewer disclosed
reading the whole card file, including its standing prose describing an
earlier unfiled review; the grader weighed the exposure and ruled that the
report qualifies, its attacks being formed from the statement, the proof
and the reviewer's own derivations.

**Filing edits.** `report.md` and `grade.md` are the reviewer's and the
grader's texts with wiki front matter prepended; the edits inside the text
replace scratch locations by this folder's paths (the grade's citation of
the report, the legs, the grader's script) and name the review worktree
neutrally instead of by a path outside the repository. Reviewer and grader
are identified by role and model only.
