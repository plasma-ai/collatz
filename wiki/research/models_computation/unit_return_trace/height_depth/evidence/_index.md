---
name: research/models_computation/unit_return_trace/height_depth/evidence
title: Height, word, and first-visit evidence
desc: Exact integer witnesses, source-height bounds, repetition tests, and explicitly numerical diagnostics.
created: 2026-10-28T00:12:00Z
updated: 2026-10-28T00:12:00Z
---

# Height, word, and first-visit evidence

[[research/models_computation/unit_return_trace/height_depth/_index|..]]

[[research/models_computation/unit_return_trace/height_depth/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/unit_return_trace/height_depth/evidence/main.py
```

The default is the complete check, expected to take under three minutes on one
thread and use less than 4 GiB. Python integer and Fraction arithmetic verify
the exact clauses. NumPy only fits the labelled diagnostic Padé approximants.
The repository environment supplies the dependencies; nothing is downloaded.
All products go to ignored `output/`. Checks remain active under `python -O`.
The optional `--only` restricts coverage and is not the full certificate.

The exact stages check the four source cutoffs 255, 1023, 4095, 16383 with
their complete ordinary-height excursions; the explicit coefficient bounds
for targets 19 and 25; the ladder's integer contraction comparison; the
composition law including its upper term; literal dyadic, production-five,
minus-sign, rational, and threshold-ten controls; the prescribed heavy
first-descent words; 42,786 contracting-word/repetition cases; and the
infinite-tail-certified moving-cut reversal at 1079->1619. The density
control stage imports the rational profile solver from the adjacent
`arithmetic_boundary/evidence/util/density.py`, an ordinary corpus file.

The finite pole stage retains exact congruence pairs and forward paths to 1;
its fitted poles are floating diagnostics. The first-visit scans use sources
up to 200001 and 1000001 respectively. Their drift counts and small reversals
are floating diagnostics, not certified signs for the infinite potentials.
None of the stages establishes L8138 or L8144, a uniform first-visit sign,
or cycle exclusion. Infinite results use the accompanying proofs, not
extrapolation from these finite tests.

The exact assets are mathematical inputs:

- `assets/height_edges.json` contains the complete literal edges needed by
  the four finite source cuts. The checker verifies every edge and follows
  every source to 1, preserving maximum ordinary height.
- `assets/excursion_witnesses.json` contains the two constructed profiles
  (r,A)=(306,485),(4096,6493), their rational poles, original integer inputs,
  endpoints, and maxima. Every valuation and first-descent condition is replayed.
- `assets/equal_slope_witnesses.json` contains full paths and two different
  block words of equal total slope. All witnesses are checked; ten have their
  complete paths above 1025.
- `assets/first_visit_profiles.json` contains the exact source-depth/exponent
  profiles for the moving-cut reversal and rational interval data. The
  checker regenerates the profiles from integer paths before checking the
  interval comparison and infinite-source tail.

These inputs are constructed by the corresponding retained deterministic
programs and checked by `util/assets.py`; no cached success result is used as
evidence. Each failed obligation propagates a nonzero exit through the shared
Checker. The stage logs are disposable and are never mathematical premises.
