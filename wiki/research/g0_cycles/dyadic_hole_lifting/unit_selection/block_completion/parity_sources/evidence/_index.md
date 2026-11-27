---
name: research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence
desc: "Optimization-safe exact replay of literal PS words, original-family witnesses and declared finite domains."
tags: []
sources: []
created: 2026-10-27T16:52:22Z
updated: 2026-10-27T16:52:22Z
---

# research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence/main.py|main.py]]: ...

***

## Command and scope

From the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/evidence/main.py
```

The default runs the complete finite domains described in
[[research/g0_cycles/dyadic_hole_lifting/unit_selection/block_completion/parity_sources/finite_tests|finite tests]]:
all thirty period-15601 same-height pair scans, seven full canonical
triangle scans below height forty, all retained strict bounded witnesses,
two streamed period-190537 sources and their declared legal bounded
samples, every retained close-gap witness, finite phase certification,
the structural samples, all 2048 short PS words, response identities and
four integer controls. The full replay takes several minutes on a single
core and uses less than 1 GiB. It uses the installed gmpy2 package.

The optional `--quick` omits the seven triangle censuses, the 400000
large-source bounded samples and the larger structural samples. It prints
that coverage is reduced. It is not a substitute for the full declared
finite evidence. Every mathematical decision uses tools.Checker through
an explicit require function; Python optimization does not disable checks.
MPFR's directed endpoints are converted to exact rationals before deciding
phase inequalities. Floating summaries make no decisions.

## Inputs and limitations

The assets retain complete exponent words, not only generation seeds.
word_K_j.json labels the j-th fixed input at period K; its exact contents
are the input. strict_witnesses.json retains the original triangle,
attached pair and multipliers, or a pair with its explicit embedding.
gap_witnesses.json retains both canonical presentations. Every row and
closure is recomputed. Large sources retain only the states below height
forty in memory; their entire word is traversed and checked.

The helper modules implement the literal recurrence, canonical and bounded
coefficient rules, cluster collapses, fresh-residue grid, exact response
and specified witness searches. Output files are ignored and disposable.
No cached success result is accepted as evidence.

This replay supports finite examples and first tests for L2317-L2321.
It does not check Matveev's theorem, the uniform proof of L2320, a numerical
asymptotic threshold, all canonical norm gaps, or the Collatz conjecture.
The author argument and independent-review standing are on the claim cards.
