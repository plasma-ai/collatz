---
name: research/g0_cycles/trace_integrality/ordinary_cofactor/evidence
desc: "Complete exact evidence for the five arithmetic results and their finite integer-return controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T20:13:17Z
---

# research/g0_cycles/trace_integrality/ordinary_cofactor/evidence

[[research/g0_cycles/trace_integrality/ordinary_cofactor/_index|..]]

[[research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/ordinary_cofactor/evidence/main.py
```

The default checks every retained clause; there is no quick mode.
Allow ten minutes and two GiB. Dependencies are the prepared Python
environment, SymPy and a C++17 compiler. There is no network input,
external checkout, local source archive or disposable scratch input.
The shared Checker and evidence_parser report failure by nonzero exit.
Every helper obligation explicitly raises on failure under optimized
Python; no mathematical check depends on a stripped assert.

`assets/least_sources.json` holds the three accepted exact cycle
words and states, replacing their discovery searches. The checker
validates all rows, shape and coprimality hypotheses, the ordinary
period-at-most-41 product reduction and small-state return check,
then enumerates all odd graph vertices up to each proposed maximum.
This complete graph comparison certifies same-period least maximum;
the separate product reduction certifies smaller-period exclusion
at arbitrary maximum. Graph arithmetic has explicit uint64 bounds.

`assets/window.json` holds the full endpoint-modulus counterexample;
`assets/norm_mode.json` holds the literal norm false positive. These
are witnesses, not saved success reports. Every quotient, norm,
permutation, gap and row is recomputed from them. The monomial orbit
is checked for each of the three least sources. The ordinary 27
trajectory and the b=31 far control are regenerated directly.

The integer-return domain is every coprime 2<=K<=80,
bit_length(3^K)<=A<2K, together with (306,485): 817 cells and
232962 initial integers. Both direct forward enumeration and exact
monotone forward/inverse propagation run. Their generalized versions
retain the specified sign and multiplier controls. The completed-map
and finite-precision rational controls are also regenerated.

The entry point runs all dependent producers sequentially and writes
only ignored `output/`. It never reads a saved success file as a
certificate. The C++ graph is rebuilt there before use. The finite
tests support the stated instances; the written arguments carry the
algebraic and decision-procedure theorems. No period-uniform cycle
exclusion or independent verification is claimed.
