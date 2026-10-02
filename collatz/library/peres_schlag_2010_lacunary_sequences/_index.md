---
name: library/peres_schlag_2010_lacunary_sequences
title: "Two Erdős problems on lacunary sequences"
desc: |
  Quantitative integer-avoidance multipliers and the free-parameter limitation for Collatz.
tags: []
sources: []
license: reserved
created: 2026-09-05T00:00:00Z
updated: 2026-09-17T09:26:49Z
---

# Two Erdős problems on lacunary sequences

[[library/_index|..]]

[[library/peres_schlag_2010_lacunary_sequences/peres_schlag_2010_lacunary_sequences.pdf|peres_schlag_2010_lacunary_sequences.pdf]]: ...

[[library/peres_schlag_2010_lacunary_sequences/theorem_1_1|theorem_1_1]]: A lacunary positive-integer sequence admits a quantitatively separated multiplier.

***

Yuval Peres and Wilhelm Schlag, *Two Erdős problems on lacunary sequences:
chromatic number and Diophantine approximation*, Bulletin of the London
Mathematical Society **42** (2010), 295–300,
[DOI](https://doi.org/10.1112/blms/bdp126). Statement numbering here uses the
inspected nine-page [arXiv:0706.0223v1](https://arxiv.org/abs/0706.0223v1),
June 1, 2007, rather than asserting comparison with the final journal text.
Public PDF: [arXiv:0706.0223v1](https://arxiv.org/pdf/0706.0223v1). Held as
[peres_schlag_2010_lacunary_sequences.pdf](peres_schlag_2010_lacunary_sequences.pdf):
159,080 bytes, SHA-256
`f0c0870c3c678bb3362b50f2895ac92b3fab5872354561c7786dcec9fdb8f6fc`. The arXiv
abstract page reads "assumed 1991-2003 license"
(https://arxiv.org/abs/0706.0223v1, read 2026-10-02): arXiv's assumed license,
every other right reserved.

**Read status: claims checked for Theorem 1.1, preprint p. 2**, including
the positive-integer sequence and difference-graph definitions on p. 1.
The proof is not verified. Its use of the Lovász local lemma is a method
pointer, not imported proof evidence.

The extracted [[library/peres_schlag_2010_lacunary_sequences/theorem_1_1|Theorem 1.1]]
constructs a real multiplier that keeps every term of a lacunary integer
sequence a uniform distance from the integers. Its separation scale is
proportional to the relative gap divided by its logarithm. Coloring integers
by the intervals containing their rotated positions converts separation into
a finite coloring of the associated difference graph.

For Collatz research, this is a useful adversarial model for arguments which
expect exponential spacing alone to force visits to a forbidden residue
window. Lacunarity can coexist with avoidance when the multiplier is free.
The comparison with [[library/dubickas_2006_fractional_parts_lacunary/_index|Dubickas]]
separates a stronger quantitative bound for integer frequencies from a theorem
allowing arbitrary positive real frequencies.

The missing interface is arithmetic: an integer Collatz origin prescribes
its orbit data and any multiplier derived from them. Existence of a favorable
real rotation neither selects that prescribed multiplier nor constructs an
integer orbit. A useful application would have to preserve this restriction
while proving the required lacunarity and translating modular avoidance into
an actual dynamical condition.
