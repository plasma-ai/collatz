---
name: theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/evidence
desc: "Exact return, all-discount sign, positive shadow, valuation energy and cyclic-control certificates."
tags: []
sources: []
created: 2026-10-24T14:56:03Z
updated: 2026-10-24T14:56:20Z
---

# theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/evidence

[[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/_index|..]]

[[theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/evidence/main.py|main.py]]: ...

***

Run from the repository root:

~~~sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L1401_discounted_potential_obstruction/evidence/main.py
~~~

Expected runtime is a few seconds with negligible memory compared with 1 GiB.
The program uses Python exact integers and fractions, the shared Checker,
and no external solver or source data. It writes no files. All inputs are
small explicit integers and parity words retained in the program and explained
on [the witness page](../return_witnesses.md). The full check is the default;
there is no reduced mode. Failed obligations return nonzero under Python -O.

The theorem-critical finite certificate checks the two length-22 parity
words, their affine coefficients and return, the exact entry times 104 and
150 into {1,2}, every double cumulative coefficient before entry, and their
nonpositive maxima and negative final values. The witness page's elementary
summation proves the sign for every discount from this certificate. The
program also checks the twelve-term rational bounds at theta=1/2.

Further checks cover positive shadows at K=4,5,8,12,30,60,120,300;
translated-interval telescopes at J=0,1,2,4,6 and
K=J+6,J+18,J+60; two-step residual examples at K=5,12,60,120;
common-odd segments for j=1,...,60; the N=2 and N=16 energy and reset
identities through H=33; both control cycles and their unequal frequencies;
and the first control failures of the unit bound. Delayed-pole positive
integer returns are checked for all z in {-5,-8,-3}, j=2,...,8 and
K=20,40,80.

These additional finite checks detect arithmetic errors in displayed formulas.
The all-parameter identities, anchor limits, coefficient exclusions and
finite-pole theorem require the written proofs. The check does not certify
them independently, prove an estimate at arbitrarily late times, or establish
positive convergence. The owning claims remain author-recorded, tier 0.
