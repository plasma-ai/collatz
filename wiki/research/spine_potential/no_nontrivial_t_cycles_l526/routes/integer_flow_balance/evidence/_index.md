---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/integer_flow_balance/evidence
title: "Evidence for integer flow balance"
desc: |
  Exact replay of three finite arithmetic-balance certificates, including
  a set of 22 injective integer transitions. Checks full products,
  sums, exponents, state boundaries and the disjoint paths, with
  mutations and a trivial-cycle control.
tags: []
sources: []
created: 2026-10-20T17:10:34Z
updated: 2026-12-04T04:00:12Z
---

# Evidence for integer flow balance

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/integer_flow_balance/_index|..]]

[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/integer_flow_balance/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/integer_flow_balance/evidence/main.py
```

The default is the full deterministic check, normally under one second.
Python's exact integers, the standard library and the repository's
`Checker` are its only dependencies. The checker also runs under
`python -O`. It writes no output files.

`assets/certificates.json` contains every input, output, exponent and
multiplicity for the eight-edge multiplicative control, the weighted
prime-and-size certificate and the 22-edge injective certificate.
The last fixture also supplies the twelve displayed disjoint paths.
The mathematical account explains their discovery; the optimizer and
any optimality claim are not dependencies.

The checker reconstructs all prime-valuation balances by comparing
the full integer products. It checks ordinary sums, total multiplicity,
exponent sums, exact valuations, the nonzero state boundaries and the
specified cut crossings. The injective certificate additionally checks
distinct sources and targets, the unit multiplicities, and all paths
against the literal odd map.

Mutations change an exponent, an output and a multiplicity, exercising
the transition and balance predicates. A separate \(1\to1\) control
checks that an actually closed flow has zero state boundary and zero
cost \(e-2\). These controls do not establish an infinite exclusion.
The finite witnesses refute the statements specified on the owning
page; no large-cutoff or whole-cycle conclusion is checked.

`assets/README.md` describes the files in `assets/`.
