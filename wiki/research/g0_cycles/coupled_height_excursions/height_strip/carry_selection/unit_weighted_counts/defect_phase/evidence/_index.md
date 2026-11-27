---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence
desc: "Exact witnesses, independent path counts, cyclic residues and certified finite-control inputs for the defect-phase argument."
tags: []
sources: []
created: 2026-10-27T12:59:00Z
updated: 2026-10-27T13:11:42Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/main.py|main.py]]: ...

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/produce.py|produce.py]]: ...

***

`main.py` checks the finite evidence for L2834–L2841 and the open
joint-defect continuation. It uses Python integers and `Fraction`,
with the shared `tools.Checker`; failed obligations exit nonzero under
normal or optimized Python. It requires no network, held source or
private working path. Run from the repository root:

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/evidence/main.py
```

The default checks the following complete declared domains:

- Exact forward valuations, inverse residues, full distinctness, word
  primitivity and nonconstant height for the two counterexamples and
  the unit and forcing-187 defect controls. The two halves of a
  counterexample are always checked as actual ordinary paths.
- The exact terminal progression against an independent enumeration of
  all positive odd initial values for every ordinary-sum word pair in
  $(t,a,d)=(3,5,1),(3,5,59),(4,7,1),(4,7,11),(5,8,1)$.
  When $h=0$ it keeps only $e\ge f$ lexicographically. This quotient
  differs from the rooted orientation table on the parent page.
  It checks the strict interval, quantitative ceiling, collapse and
  corrected modular sign, including zero closing defect.
- Every rooted full word in the four weighted cells on the owning
  page, and all 14736 word/forcing combinations for the all-cut
  characterization: all words in $(3,5),(4,7)$, at forcings
  $1,5,7,11,13,17,19,59$.
- The variable-sum witness and native $3x-1$, $5x+1$ controls, with
  their exact primitive totals. The sum coordinates are allowed to be
  even and are not mislabeled as odd-map iterates.
- The 504 retained changed-forcing source witnesses, 13884 certified
  minimum cutoffs and all 82 distinct mixed reduced half cells.
  This checks the repeated-cell analysis, not global leastness of
  every retained source. That additional exploration is separately
  reproducible and is not a premise of the retained count argument.

The driver normally takes seconds and writes no outputs. `--quick`
omits the 14736 characterization sweep and the 504-source collection
audit; all counterexamples and complete terminal/full weighted cells
remain. The helper implementation is `util/arithmetic.py` and the
finite-search helper is `util/finite_controls.py`.

`assets/witnesses.json` retains the exact words and starts found by
word and forward-path searches, plus exact expected finite cell counts.
`assets/controls.json` retains only mathematical input triples and
reduced cells, not success logs. `produce.py` optionally replays the
bounded forward-path, multiplier and forcing-coprime leastness searches;
its scopes and limitations are on
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/unit_weighted_counts/defect_phase/finite_controls|the finite-control page]].
It writes discovery output under ignored `output/` by default. Accepted
witnesses are checked independently of that output by `main.py`.

**Standing and limits.** Author checks only. The algebraic proofs are
on the claim pages. No bounded empty search or exact identity here
establishes L2831, a nonzero unit target count, or the restricted
source-to-target implication. These checks award no independent tier.
