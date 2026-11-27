---
name: research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/excursions
title: "Exact coupled-excursion evidence"
desc: "Clone-contained exact checks for exponent precision, sparse bursts, paired return cones, original records and changing-center counterexamples."
tags: []
sources: []
created: 2026-10-26T23:00:00Z
updated: 2026-10-26T23:08:33Z
---

# Exact coupled-excursion evidence

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/excursions/main.py|main.py]]: ...

***

The entry point is main.py. From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/evidence/excursions/main.py
```

The full suite normally takes a few seconds. The --quick option runs the
same full suite. It uses only Python integer and Fraction arithmetic and
the shared Checker; failures are nonzero, including with python -O.
Every input is an explicit constant or a deterministic construction in
the local util modules. It reads no cached output and writes no output.

- precision.py checks the odd exponent bijections for K=1,...,14,
  exact sibling parity-prefix lengths, six-burst symbolic numerators for
  odd r=3,...,1201, opposite-parity blocks and the complete strict
  prepayment return panel j=3,...,80, v in {1,5,7,11,13}, all
  eligible odd d. It retains the two scalar-fuel counterexamples,
  800 growing-return cases, a primitive fractional-head replay and the
  literal native cycles.
- adjacent.py checks the integer cone at 37972 transitions, the 10000
  even adjacent starts through X=20000, the original-prefix witness,
  and the two native control counterexamples. Every tested trajectory
  either returns or repeats an exact (X,Y,h) state; no cap is reported
  as a negative result.
- meetings.py reconstructs all compatible original prefixes in the two
  stated captured-phase prepayment windows. It tests actual numerical
  meetings, quotient clocks, smaller-original payment and closed-return
  sites. Its zero results exclude only those windows and that grammar.
- closed.py checks both word polynomials for k=7,...,80, ten entire
  original-source families, every literal guard and original-rank
  comparison, shifted ternary compatibility, the single and compound
  period reserve identities and exact changing-center counterexamples.

The finite counts and named witnesses are checked explicitly, so omitting
part of a declared domain fails. Bare assert is not used. These checks
support the author-recorded arguments in
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/symbolic_limits|the symbolic-precision analysis]] and
[[research/models_computation/exact_invariants_and_burst_ranks/sparse_transport/pair_returns|the coupled-return construction]], including
L5168--L5171. They do not prove a universal claim by sampling, establish
all-source production or bound the positive occupation energy.
