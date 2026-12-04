---
name: research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence
desc: "Re-runnable exact evidence for source congruences, finite continuation, literal family vectors and native chart costs."
tags: []
sources: []
created: 2026-10-28T08:02:56Z
updated: 2026-10-28T08:02:56Z
---

# research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/_index|..]]

[[research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence/main.py|main.py]]: ...

***

The entry point recomputes the exact integer and rational checks in all
declared finite domains. Its implementations and deterministic input words,
parameter ranges and random seeds are in `util/`; no cached
success file, external source or Lean build is required. Intermediate JSON
is freshly generated before its consumer runs, and written only under
ignored `output/`. Those generated files are not evidence inputs from a
previous invocation. The shared `Checker` reports failure with nonzero exit,
including under Python optimization.

From the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/constructive_cycle_residuals/nonlocal_energy/source_transfers/evidence/main.py
```

The full run takes about ten seconds on the development machine; allow
longer elsewhere. There is no reduced quick mode. The written proofs, not
the finite censuses, establish the unbounded statements.

## Coverage

| Implementation | Exact mathematical scope |
| --- | --- |
| `counterexamples.py` | Two-block implementation comparison, the false truncation inference and the 313-to-319 local gcd witness |
| `long_sources.py` | Twenty-eight fixed long-word parsings and the positive primitive 40-letter embedding |
| `grammar_tests.py` | Same-type collision repair, relative alphabet failures and bounded straddling-parent tests |
| `parent_grammar.py` | All 8,191 parent pairs through depth twelve, the 3,302 both-contracting pairs, 160 literal mixed sources and 3,900 native tests |
| `joint_classes.py` | Exact integer-edge congruences, eight complete alphabets and native controls |
| `bad_seeds.py` | Complete positive seed ranges below the proved maxima for types (12,20) and (17,27), including fixed points |
| `continuation.py` | All allowed ten-type continuations after the twelve rising seeds; the complete fifteen-vertex, twenty-edge acyclic graph |
| `fixed_weight_saturation.py` | Explicit conditional lookahead bounds, nonintegral relative-zero repair and terminal zero controls |
| `native_controls.py` | Literal calibration vectors, dilute one-block words at lengths 2..100 and the four full native source lists |
| `shared_prefix.py` | Exact tail spans for 48 full alphabets, 38 literal mixed sources, six pure-zero controls and 2,601 native vectors |
| `variable_prefix.py` | All simple cycles of each exact-zero graph and all 5,460 label words of lengths 1..6 |
| `positive_height.py` | Exact two-offset selector at p=3..8, bounds and eighteen original-numerator vectors; p>=6 is the uniform proof's domain |
| `native_charts.py` | All 1,296 primitive positive short-square cases over 1..4 at lengths 2..8 and the nine specified longer/calibration certificates with their finite repairs |
| `chart_costs.py` | Independent author reconstruction of cone costs and literal vectors from the freshly generated words; complete finite bad-pair sets for the two calibration charts |
| `coverage_limits.py` | Buffered parent identities through depth twelve and the coprime-type parsing obstruction |

The scripts `source_core.py` and `relative_core.py` implement the two explicit
source/cylinder calculations. They are author checks, not fresh-context
independent verification. Exact input words and formulas are embedded in the
implementation files; generated search reports alone warrant nothing.
