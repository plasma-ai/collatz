---
name: research/g0_cycles/source_context_carries/evidence
desc: "Portable exact replay for context carries, finite stopping induction and complete declared mean graphs."
tags: []
sources: []
created: 2026-10-29T20:48:16Z
updated: 2026-12-04T04:00:12Z
---

# research/g0_cycles/source_context_carries/evidence

[[research/g0_cycles/source_context_carries/_index|..]]

[[research/g0_cycles/source_context_carries/evidence/main.py|main.py]]: ...

***

The canonical entry point is `main.py`. Run the full check from the repository:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/source_context_carries/evidence/main.py
```

It also resolves every input from its own location when invoked elsewhere with
the repository environment. Dependencies are the Python standard library and
the shared `tools.Checker` and `tools.evidence_parser` harness. All decisions
use arbitrary precision integers or exact fractions. Floating-point values
printed by the discovery helpers are descriptive only. The entry point reads
no result cache and writes no products into the corpus.

The default checks the complete declared domains. The `--quick` option omits
the stopping induction, both block catalogs, compressed guarded delay, complete
relation selection, full mean graphs and weighted graphs. It verifies selected
witnesses only and cannot warrant the omitted clauses. Unfinished orbit caps
fail; they are never accepted as exits. The retained functions return newly
computed data, and the entry point checks each stated count, named witness,
maximum and graph classification. Checks remain active under `python -O`.

## Checked clauses

| Entry functions | Domain and mathematical use |
| --- | --- |
| `finite_replay`, `context_refinement`, `raw_refinement.examples` | Exact logarithm margins; forty distinct ordinary local rows showing the necessary affine count; the 1224-phase relation; every named delayed prefix; the nonbinary prefix; ordinary base-five and signed/multiplier controls. |
| `first_test` | All phase pairs of the five specified short sources, including all 136 pairs and 70 distinct inputs of the 17-phase source; exact exits or cycles. |
| `raw35_replay` | The complete 15601-letter source after the two stated exchanges, the selected paid pair, all eleven actual rows, and its embedded three-row near-return. No large all-pair census is asserted. |
| `short_period.run` | Every K from 1 through 8191 for the exact minimum bound, then all 2343925 odd starts through 4687852 by decreasing-start induction. This is L12550's entire finite reduction. |
| `raw_refinement.search`, `carry_fates` | Both stated canonical block catalogs: 12627 presentations in cell (10,16), 86152 in (12,20). All 5323 normalized carry orbits of the smaller catalog are resolved. Only the named 23-row repair is asserted for the larger catalog. |
| `guarded_delay` | Exact ingredients of the uniform family and the compressed 831216-phase source at L=679. The complete native constructor supplies intermediate rows; the checker verifies the block equations, seam and first differing row. The boundary subunit pair is explicitly retained. |
| `relation_selection` | All eligible four-distinct-phase relations on the four closed sources and the specified 94-row ordinary path, with its actual constant continuation at one. Every selected carry path resolves. |
| `mean_graph` | All integral means with repetition: arities three and five on the 40-phase large-carry source and arity three on the 306-phase source. Every vertex's actual successor and every recurrent component are checked. Also the exact row-eight convex-hull exit. |
| `five_switch` | All 8001 exponent-one pair identities, their integral means and exact dual witness; every weighted two-point mean for denominator unions through 3,5,7,9; all actual graph components and signed/multiplier/sharp-native controls. This is not all five-term means on 306 phases. |

## Inputs and limitations

`assets/words.json` retains three exact complete exponent words, each a
mathematical input rather than a success record: `graph306`, `relation40` and
`tall1224`. Their words also occur in the normalized quotient-coupling owner;
this replay reconstructs all native numerators, least integral forcings,
positivity, literal rows and seams independently in its own implementation.
The native large-carry 40-phase word and all smaller constructions are given
literally or generated exhaustively in the code. The large raw-pair replay
reuses the existing canonical `mod12_word.json` under the phase-local-interval
owner, modifying exactly the two stated positions in memory.

The run is single threaded; allow several minutes and up to 2 GiB for the full
mean graphs. No Lean build or network access is needed. Repository lint does
not run these mathematical computations. Passing evidence records the exact
finite domains, not an independent review of their reductions or the infinite
arguments. The published Rhin bound remains an external premise of L12549;
no computation here verifies it. Useful ordinary selection and L526 remain open.

`assets/README.md` and `util/README.md` describe the files in those
folders.
