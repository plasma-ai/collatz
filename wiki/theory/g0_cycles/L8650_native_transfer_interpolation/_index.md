---
name: theory/g0_cycles/L8650_native_transfer_interpolation
desc: "A sixteen-word exact certificate refutes native input interpolation through positive paired unit transfers, while endpoint return order still holds."
tags: []
sources: []
id: L8650
statement: |
  For every pair of complete paired label words a,b with equal counts, positive conductor, and cumulative label sums of a at most those of b, every pair of positive ordinary native inputs X<Y, both 1 modulo 18, can be joined by an oriented adjacent unit-transfer path a=w0,...,wt=b and strictly increasing positive ordinary native inputs X=z0<...<zt=Y, where zj follows wj. The allowed moves are 01->10, 02->11, 11->20, 12->21; intermediate inputs need not be 1 modulo 18.
status: refuted
tier: 0
depends_on: []
created: 2026-10-30T03:35:48Z
updated: 2026-10-30T03:35:48Z
---

# theory/g0_cycles/L8650_native_transfer_interpolation

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L8650_native_transfer_interpolation/_refutation|_refutation]]: Exact native endpoint and all-path potential certificate refuting transfer interpolation.

***

**Standing.** Refuted at author tier 0. No independent review
or Lean verification is asserted. The exact argument is in
[_refutation.md](_refutation.md).

The counterexample has labels 0012 and 2100 and inputs 1165825 and
2118727. Both inputs have positive ordinary predecessors through 22.
The least possible interpolated final input is 4215879. This refutes
one way of composing the
[[theory/g0_cycles/L8649_paired_unit_transport/_index|single-move order theorem]],
not the open paired return-order statement or an ordinary cycle target.

**Area frame.** [[theory/g0_cycles/_index|The cycle chapter frames the ordinary-source exclusion problem]].
The [[research/g0_cycles/nonone_returns/commutator_sources/_index|commutator-source account]] explains the role and limits of this result.

## How to verify

From the repository root, run the shared exact evidence:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/nonone_returns/commutator_sources/evidence/main.py
```

Its [[research/g0_cycles/nonone_returns/commutator_sources/evidence/_index|evidence account]] states the input domains,
arithmetic, runtime, and the distinction between a witness check and an
infinite mathematical argument.

## Roadmap

The stated result is complete at author standing. The native realization
and payment step for one ordinary closed source remains open; this result
does not settle that step or exclude every paired source.
