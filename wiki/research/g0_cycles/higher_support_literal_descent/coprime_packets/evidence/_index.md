---
name: research/g0_cycles/higher_support_literal_descent/coprime_packets/evidence
desc: "Exact affine interfaces, native and rational witnesses, controls, fixed-chart failure and two finite binary bridge searches."
tags: []
sources: []
created: 2026-10-29T13:59:38Z
updated: 2026-10-29T13:59:38Z
---

# research/g0_cycles/higher_support_literal_descent/coprime_packets/evidence

[[research/g0_cycles/higher_support_literal_descent/coprime_packets/_index|..]]

[[research/g0_cycles/higher_support_literal_descent/coprime_packets/evidence/main.py|main.py]]: ...

***

From the repository root, run the full deterministic check:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/higher_support_literal_descent/coprime_packets/evidence/main.py
```

It uses Python integers and `fractions.Fraction`, plus the repository's
`Checker` and argument parser. Every mathematical guard remains active
under optimization. Expected runtime is about fifteen seconds. It writes no
files and reads no scratch state, cached success or external service.

`assets/fixtures.json` contains two complete native source/target
witnesses, the parameters for two rational large-minimum examples,
19 control anchors and the six cyclic binary edge words. The native
witnesses were constructed from the displayed exponent words by the
cyclic carry formula; their values are checked by every literal row,
full closure and reconstruction from those words. They are mathematical
inputs, not captured success output.

The entry point checks all seven affine interfaces, expanding and
exponent-two parameters 0 through 40, and positive primitive mixed words
through five blocks over $C,E_0,E_1,G_0,G_1,G_3$ containing a G block,
up to block rotation. That finite domain has 1867 words, 965 with coprime
counts. It checks original primitive rank, every native row, the seam
and equal rational conductors. The two high examples both have counts
$(4443,7042)$ and exact rational minimum strictly between 783 and 784.

The controls include positive 3x-1 through 5 and 17, 5x+1 through 13
and 17, negative 3x+1 cycles, offset-59 through 181 and 217, the ordinary
fixed cycle, and further native fixtures. They all lie outside the full
primitive packet grammar. Explicit multiplier-five affine defects show
where its identities use multiplier three; parity of total counts is
not used to dismiss a control.

The scope checks reconstruct all seventeen rotations of native 53,
the seven integer seeds without completion, the changed-count native-5
residual, and the signed nonsmooth synchronous vector of a paid packet.
They also check all dyadic exponent triples in [-8,8] for the local
three-value lemma. Finally they regenerate the complete 35-state binary
graph and the eight-state second-centre search in the
[[research/g0_cycles/higher_support_literal_descent/coprime_packets/scope|scope analysis]],
including exact whole-ray maximum comparisons and closed-path detection.
The two bounded three-phase law searches use source letters 1 through 6,
primitive coefficient triples with even first coefficient, and discard
physical rotations. The positive coefficients lie in [1,128], with
primitive source length at most 10 and minimum above forcing; the signed
nonzero coefficients lie in [-48,48], with positive total slope, the
stated interval guards, source length at most 12 and minimum above three
times forcing. The precise predicates are in `util/local_laws.py`.

The universal packet theorem and fixed-law obstruction rest on their
separate mathematical proofs. Finite success does not prove source
coverage; finite failure does not exclude other charts or source-conditioned
laws. This is author evidence and gives no independent tier.
