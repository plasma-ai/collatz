---
name: research/g0_cycles/ordered_gap_transport/evidence
desc: >-
  Exact arithmetic diagnostics for ordered transport, rounded gap cuts,
  the bounded-weight obstruction, locally lifted integer matchings, residue
  refinement, shared-value propagation, and the prescribed affine controls.
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T07:17:24Z
---

# research/g0_cycles/ordered_gap_transport/evidence

[[research/g0_cycles/ordered_gap_transport/_index|..]]

[[research/g0_cycles/ordered_gap_transport/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/g0_cycles/ordered_gap_transport/evidence/main.py
```

The driver uses integer and rational arithmetic and normally finishes within
one minute. It writes no cache. Required inputs are `assets/cases.json` and
the named `critical_word` in the neighboring
`changing_mass_trace/evidence/assets/witnesses.json`. The 306-state fixture
is generated from its floor formula; all affine rows and all states are
checked anew. Distinct states certify the primitive odd period. No source
PDF or private artifact is required.

Coverage includes the exact gap counts in the research page, the coefficient
formula for every adjacent modulus-two cut, every interval sum on the small
integer controls at moduli 2 through 64, and the exact hypotheses of L2160
at multiplier bound eleven. Structured signed aggregates are sampled at
small, large and full-denominator moduli as implementation checks; L2160's
infinite conclusion rests on its proof, not those samples. A deliberately
unbounded full-cycle elimination cut separates the fixed rational fixture
and checks the boundary of the asserted obstruction.

For L2161 the driver constructs every matched integer edge at moduli 1, 4
and 12, checks positivity, oddness, both domain memberships, both residues,
the exact multiplier and offset, and the original exponent. It checks the
disjoint width-96 rank intervals in the harder fixture. The fixed-width
refinement computes maximum matchings at moduli 1, 4, 12, 24 and 48; the last
also has the explicit certificate of 127 isolated source ranks.

The two value-propagation repairs retain or delete actual integers: one fixes
the original rank successor and exponent, and the other allows every exact
edge among the domains. Both empty the rational fixture domains. Every
prescribed integer control retains its original cycle, including the offset-59
clearing. Those finite results neither search all cycles nor establish a
uniform domain or termination bound for cycle exclusion.
