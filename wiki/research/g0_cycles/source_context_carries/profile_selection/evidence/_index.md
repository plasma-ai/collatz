---
name: research/g0_cycles/source_context_carries/profile_selection/evidence
desc: "Portable replay of complete triple spans, full-modulus selection, native minima, padding and repeated returns."
tags: []
sources: []
created: 2026-10-30T12:02:00Z
updated: 2026-10-30T12:12:20Z
---

# research/g0_cycles/source_context_carries/profile_selection/evidence

[[research/g0_cycles/source_context_carries/profile_selection/_index|..]]

[[research/g0_cycles/source_context_carries/profile_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/research/g0_cycles/source_context_carries/profile_selection/evidence/main.py
~~~

Default and --quick run the same complete declared finite domains.
Explicit checks remain active under optimized Python. Arithmetic
is integral or rational. Every calculation is regenerated;
cached success is never evidence. Output goes only to the ignored
output directory. Runtime is a few minutes on one process,
dominated by triple spans.

Inputs are [profiles.json](assets/profiles.json), the source words
and calibration heights from the
[[research/g0_cycles/source_context_carries/carry_firing/evidence/_index|carry-firing
fixtures]], and [native_witnesses.json](assets/native_witnesses.json),
which retains the exact repairs, minima and thirty-nine repeated
returns. Every literal row, height, carry and determinant is
checked afresh. Construction stages read source words alone;
only the named residue-orbit calibration uses supplied heights.

| Program in util/ | Exact domain or purpose |
| --- | --- |
| triple_spans.py | Both families, all rotations, shifts and real coefficients on seven sources |
| integer_closure.py | Three policies and declared classes, height cap 24 |
| common_height.py | Those policies with reduction, 1000 rounds each |
| residue_orbits.py | Exact order and complete calibration membership |
| binary_profiles.py | Full native binary supports and source-only witnesses |
| branch_diagnostic.py | Closure supplied a constructed target class; oracle diagnostic |
| structural_checks.py | Independent block counts, 2430 row-space checks and controls |
| rounding_profiles.py | Every admitted binary profile and all-real corridors |
| rounding_census.py | All 58634 primitive binary necklaces, lengths two through nineteen |
| peak_profiles.py | Complete normalized peaks on declared fixtures |
| minplus_profiles.py | Complete normalized optimization, independent small exhaustive cases |
| native_minima.py | Both exact minima and forcing-355 repair |
| padding_barrier.py | Primality, order, forced run bounds and ordinary trajectories |
| repeated_returns.py | Every smaller candidate minimum through four source laps |
| literal_checks.py | Separate masks, direct minima, repeated certificates and controls |

The 24 top-level checks include all witnesses, stages and exact
declared totals. The min-plus executable refuses moduli above
two million; all stated cases pass that guard. The necklace
census omits no modulus cases. Greedy caps are bounded diagnostics.
Large intermediate closure traces are unnecessary for replay.

The evidence supports author tier 0 for
[[theory/g0_cycles/L13140_complete_triple_profile_tests/_index|L13140]],
[[theory/g0_cycles/L13141_normalized_profile_minimum/_index|L13141]],
[[theory/g0_cycles/L13142_native_height_repairs/_index|L13142]],
[[theory/g0_cycles/L13143_native_two_padding_obstruction/_index|L13143]]
and [[theory/g0_cycles/L13144_native_repeated_minima/_index|L13144]].
It establishes neither the ordinary supplier nor an independent
tier. The saturation estimate keeps L328's own qualification.
