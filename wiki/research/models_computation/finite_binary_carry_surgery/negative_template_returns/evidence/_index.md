---
name: research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence
desc: "Exact block guards, finite cyclic controls, minimum certificates, first-exit tests and literal splice witnesses."
tags: []
sources: []
created: 2026-10-27T23:00:00Z
updated: 2026-10-27T23:01:52Z
---

# research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/_index|..]]

[[research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/main.py|main.py]]: ...

***

From the repository root run

```sh
uv run --no-sync python wiki/research/models_computation/finite_binary_carry_surgery/negative_template_returns/evidence/main.py
```

The program normally takes less than a minute. It uses exact integers and
fractions, the prepared repository package, and the displayed words encoded
in `main.py`. No scratch files, discovery output, cached success or external
source is read. `--quick` runs the same full input domain.

It checks all six constructions' full original-source residue guards,
class identities, physical output words and equal type. It then checks
every block string of lengths one through ten (2046 strings per family),
keeping positive rational fixed points at their original reduced
denominators. The finite census retains low-minimum failures for the
native -1 construction and never counts denominator clearing as unit
integrality.

It also checks the native -1 endpoint and whole-height prefix constants,
the native -5 prefix criterion, all three-block affine minimum certificates
at their stated thresholds, the alternate-return ordinary window at 42827,
the first-tested longer native -1 return, the literal 4079 path and its
139 residual, and all 24 first-exit ordinary-minimum guards. Controls include
the native 3x-1 and 5x+1 cycles, rational 19/5 and 5/7, terminal repeats,
and scaled offsets.

These checks support the exact constructions and finite claims described
on the mathematical pages. The written proofs supply their infinite
conditional scope. No code here proves universal coverage or certifies
an unsearched catalogue. The separate denominator-thirteen exhaustive
minimum certificate is retained with L8421.
