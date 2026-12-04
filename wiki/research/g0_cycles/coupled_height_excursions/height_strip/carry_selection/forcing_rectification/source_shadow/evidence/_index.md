---
name: research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence
desc: "Exact replay of denominator controls, source-built targets, local unit shadows and bounded nonzero seam tests."
tags: []
sources: []
created: 2026-10-28T01:50:00Z
updated: 2026-10-28T01:59:46Z
---

# research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/_index|..]]

[[research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence/main.py|main.py]]: ...

***

From the repository root, run

```sh
uv run --no-sync python wiki/research/g0_cycles/coupled_height_excursions/height_strip/carry_selection/forcing_rectification/source_shadow/evidence/main.py
```

The same command with `python -O` retains every check. The entry point calls
helpers in the parent rectification evidence owner, reads its exact fixtures
and `sum_cycle.json`, and writes only ignored output there. It verifies:

- complete positive and signed half-cell decisions for the named sources;
- every edge, conductor, denominator and primitive rank of the large source;
- complete numerator matching in (11,19);
- source-built quotient candidates, exact finite radii and full cyclic seams;
- every positive-height source cut in the denominator-lattice tests;
- the local unit prefix lemma's finite lattice and both boundary directions;
- cyclic gap-shadow corrections and all minimum one-sided exponent repairs;
- the stated nonzero-kick domain, compiled from `assets/near_cycle.cpp`,
  followed by arbitrary-precision replay of all thirteen hits.

The compiled check needs a C++17 compiler. Its executable and output are
recreated; they are not evidence inputs. Source words are reconstructed from
the specified forcing and start; the large sum construction uses its retained
arrays. No result depends on a discovery transcript or cached PASS.

These are author checks. Unit target existence, general non-reversal and
whole-pillar exclusion remain open.
