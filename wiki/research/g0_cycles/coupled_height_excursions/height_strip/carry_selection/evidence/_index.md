---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence
desc: "Exact signed-carry and source-graph checks, full-conductor counterexamples, twisted seams and size, parity and conjugation tests."
tags: []
sources: []
created: 2026-10-27T03:11:31Z
updated: 2026-10-27T04:08:23Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/evidence/main.py
```

The default entry point checks the exact witnesses and finite
illustrations attached to L2130-L2134. It uses only exact integers,
fractions and the repository's Checker and evidence_parser. Checks
remain active under Python optimization and failures return a
nonzero exit. There is no quick mode or reduced default domain.
Expected runtime is a few seconds on a typical workstation.

The retained input assets/near_source_words.txt lists nineteen
denominator-and-word pairs. Each row is a mathematical input;
the checker recomputes its cycle, primitive word, exact denominator,
ordinary S, nonordinary U and every local screen inequality.
These words arose as finite control examples; their discovery
search is not needed to check them. Every one of their twelve
half cells is excluded using the exact minimum bound described in
[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/near_sources|the near-source analysis]].
For cells with t<=11, exhaustive positive compositions give an
independent calibration. Repeated fixed-point cells at t=1,2,3,5
check positive occupancy.

The carry helper retains the source words for forcing 47,103427,
2617,5063 directly, recomputes every orbit and enumerates every
admissible q in their full height boxes. It checks literal target
recurrences, positivity, the complete signed error and cyclic carry
equations, and the exact integral-target counts. The forcing-5063
uniqueness proof's three-block residue table is checked separately.
The denominator-1753 unit control is also fully enumerated.

The graph helper independently enumerates every ordinary state
0<R<S at the first cut and its complete partial return. It checks
the forcing-59,47,5063 graphs, both normalized unit controls,
the ordinary boundary pair starting at 731 and 31, and the unit
fixed point 1. For closed ordinary sources its fixed states must
equal the complete q-word result, both in the full strip and with
the optional bound R<=max(P,Q). The 1753 strip's separate-prime
counts and explicit witnesses are checked without a search cutoff.
The signed-flow repair is tested on the stated abstract two-cycle
plus three-cycle graph; no Collatz realization is asserted.

The helpers write diagnostic JSON under ignored output/. No cached
success, private file, external source, literature cycle floor or
large search database is a premise. The code's finite checks
support the displayed examples and counts. The general identities
and graph theorem have separate proofs on their claim pages.
This is author evidence and does not certify an open unit-source
supplier or confer independent verification standing.

The full-conductor helper util/full_m_checks.py reads sixteen
distinct words from assets/full_m_words.json, mathematical inputs
retained from finite rational control tests. It reconstructs each
orbit and both coordinates and checks the zero product defect.
Two explicit words in the helper check L2134's stronger bound and
its supplementary lower-bound example, including ordinary S,
the exact missing prime and source primitivity. Their empty half
cells are checked through all 5005 and twenty positive compositions.

The same helper checks the twisted-versus-periodic seam example,
four complete half-swap parity cells, and both unit and scaled
negative-multiplier conjugations at (3,5) and (9,17). The latter
scaled half cell uses all binomial(16,8)=12870 compositions.
No discovery search or probability model is a premise. These finite
tests illustrate the identities and locate missing hypotheses;
they do not establish the full ordinary-source selector.
