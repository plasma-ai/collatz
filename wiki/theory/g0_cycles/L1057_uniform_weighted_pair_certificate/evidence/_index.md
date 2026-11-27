---
name: theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence
desc: "Exact author evidence: the word, all exponent-tail reductions, finite remainders, and integer sign/multiplier controls for L1057."
tags: []
sources: []
created: 2026-10-24T11:59:31Z
updated: 2026-10-24T11:59:31Z
---

# theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence

[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/_index|..]]

[[theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g0_cycles/L1057_uniform_weighted_pair_certificate/evidence/main.py
```

The default run is complete and takes about thirty seconds, depending on
the host. There is no quick mode. It uses the standard library and the
repository's checker, integer arithmetic and certified rational logarithm
intervals. [The sole input](assets/word.json) is the exact exponent word;
its discovery search need not be replayed.

The checker validates the domain and height bounds, finite pair and weight
remainders, discrete logarithms modulo $3^{80}$ and $2^{96}$, a real
logarithm reduction for every distinct pair, the resulting mixed remainder,
and the norm-one boundary. It checks integer sign/multiplier controls and a
positive detector control. Failed obligations exit nonzero under ordinary
or optimized Python.

The infinite coverage rests on the source-specialization argument in
[the refutation](../_refutation.md). The program does not verify the proofs
of Bugeaud–Laurent or Matveev and confers no independent verification tier.
