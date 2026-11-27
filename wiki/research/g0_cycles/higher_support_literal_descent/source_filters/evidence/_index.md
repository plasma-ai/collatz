---
name: research/g0_cycles/higher_support_literal_descent/source_filters/evidence
desc: "Exact literal constructions, complete declared finite searches and native controls for bounded potentials, four-phase returns and window descent."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T14:52:42Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/evidence

[[research/g0_cycles/higher_support_literal_descent/source_filters/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/source_filters/evidence/main.py|main.py]]: ...

***

This shared evidence belongs to the
[[research/g0_cycles/higher_support_literal_descent/source_filters/_index|source-filter argument]]
and supports the finite clauses of
[[theory/g0_cycles/L2538_bounded_exponent_potential_closure/_index|L2538]],
[[theory/g0_cycles/L2539_four_phase_cyclotomic_return/_index|L2539]] and
[[theory/g0_cycles/L2540_two_level_window_descent/_index|L2540]].
The general theorems also have self-contained written proofs.
The checks confer author standing only and do not prove a uniform
ordinary-source selector or L526.

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/higher_support_literal_descent/source_filters/evidence/main.py
```

The default is the full declared check, taking several minutes.
All decisions use Python integers, `Fraction`, or SymPy exact
matrices from the repository environment. No external service,
private file or cached success output is read. The checker writes
no files and fails explicitly under both normal and optimized
Python. Use `python -O` in the command to check the latter.

`--quick` runs the small potential-cell comparison, literal guard
witness replay, both four-phase returns and their control searches,
and all 188 two-level-window constructions. It omits the complete
(15,24) cell, complete rotation census and the other exploratory
finite searches. It does not certify those omitted counts.

An optional `--only` selects one of these groups. Without it every
group runs, except the documented omissions under `--quick`.

| Group | Checked mathematical domain |
| --- | --- |
| potentials | 54 small source words and 266 lower vectors against complete height feasibility; all 817190 words in (15,24); native control cells; the two stated binary-potential cells; G=91 and G=497 witnesses; all 764411904 one-three rotation choices via two 27648-element halves; the actual G=2435041 repair and missing ordinary factor. |
| cyclotomic | Both four-phase coefficient identities and complete literal returns; the exact first successful correction with all 419 preceding eligible candidates rejected; native fixed-law and full signed-correction controls. |
| windows | Every primitive canonical source of length 2 through 6 with K<A<=2K and positive D, every proper two-level window and each interior z; 202 sources and 188 constructions; four explicit arithmetic boundary cases. |
| mixing | Full positive polynomial tests on the declared small cells; the eight-phase signed certificate and full signed certificates on the fifteen-phase and repaired 58-phase sources, including actual denominator coprimality. |
| stencils | All normalized basis assignments for shifts 0,...,4 with span<=6 on the declared source list, plus three four-shift supports with span<=4 on the 58-phase guard. The full matrix reconstruction and all literal and arithmetic conditions are checked. |
| rounding | Integer carries near 49 slopes, with widths 1,2,4, on thirteen sources; odd half-affine carries through bounds 1,3,7,15,31, stopping at the first success on each source. Cyclic edges, exponent positivity, height and full conductor are required. |
| phase_graph | Reconstruction of the 182-state, 681-edge strong component; every formal edge at two exact inputs; all 38 small primitive label words; height-filtered paths on two guards; 182 component seeds and 23387 expanded seeds per guard. |
| affine | The explicit primitive two-turn return with cancellation of 337; every stated simple-pole residue-cut library and its original-rank outcome. |
| minima | Eleven rational conductor-class minima, each certified by an integer cutoff covering every competing period up to its primitive period, with all phases at least three. |

## Exact retained inputs

`assets/guard_witness.json` contains the source s-list, least-maximum
rotation choices, and complete repaired source word, potential and
target word. The full `potentials` group rediscovers the residue
repair and compares it with that witness; the quick run checks
every literal edge and rank directly from it. The witness does
not replace the exhaustive rotation census.

`assets/paired_sources.json` contains the complete G=91 and G=497
source lists and choice vectors also used by L2537. These exact
mathematical inputs are retained locally so the checker does not
depend on another checker or a working-directory lookup.

`assets/phase_sources.json` contains the two complete s-lists for
the independent height and seed tests of the phase graph. Its
generator in `util/phase_graph.py` defines the state ranges and
formal edge equation; `util/phase_height.py` independently checks
every edge before applying the actual source-height filter.

`assets/class_minima.json` contains eleven positive exponent words,
their exact conductors and asserted maxima. The checker recomputes
their conductors, literal cycles, integer search cutoffs and all
competing cycles. The fields are mathematical input assertions,
not saved success records or byte pins.

All remaining finite inputs, including the native maps and source
words, are explicit in the helper modules. A helper's conductor
field is the conductor of the normalized unit-forcing word; the
native forcing parameter and directly reconstructed phase values
are also retained in every relevant result. For the offset-59
control, multiplying the normalized word by 59 gives an ordinary
offset-59 cycle. No unit-forcing ordinarity is inferred from it.

## Limits

Finite failure is only for the displayed domain. The positive-cone,
bounded-stencil, rounding and graph failures do not classify every
source-dependent operation. The eleven minima do not classify all
conductors. Rational-source full-G success does not supply G=D.
Every successful candidate is checked for all incident equations,
full closure and rank against the original primitive source.
