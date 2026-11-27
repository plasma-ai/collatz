---
name: research/g0_cycles/trace_integrality/source_selection/evidence
desc: "Exact source-law censuses, normalized generators, unit choices and nonword product witnesses."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T23:38:58Z
---

# research/g0_cycles/trace_integrality/source_selection/evidence

[[research/g0_cycles/trace_integrality/source_selection/_index|..]]

[[research/g0_cycles/trace_integrality/source_selection/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/trace_integrality/source_selection/evidence/main.py
```

The default runs all nine helpers sequentially. It regenerates the direct
binomial census, nine exact cofactor generators and their selected-ideal
certificates, the source-only binomial suppliers, all 281955 bounded
nonword products on 40 inputs, the source-rank interval rule, sparse-unit
adjustments, exact ray-height minima, adjacent-power repairs and the
seven composition inputs. It checks every constructed literal closing
row and original primitive rank. All arithmetic is integer or rational;
height signs use rational isolating intervals. Python, SymPy and the
repository tools are the declared dependencies. Allow several minutes
and four GiB; no Lean or external source files are required.

The two assets contain the explicit nine coprime cofactor inputs and the
near-source input census. Their roles are input specifications; reported
outcomes are recomputed. The three least changed-forcing input words are
read from the sibling ordinary_cofactor evidence assets. The retained
mathematical witnesses are displayed in the argument and regenerated in
ignored output. No cached output supplies a pass.

The generator searches on periods 23,29,41 try at most 80 reduced-basis
vectors. A failure is reported as unresolved, not nonprincipality; the
five successful small control generators and nine chosen generators are
checked exactly. The stated product and interval tests do cover those
three large controls. Unit normalization tests are coprime-field tests;
the product and direct-binomial tests preserve the full noncoprime algebra.

The entry point uses the shared Checker with checks active under -O.
Finite results do not establish ordinary-source coverage. The unbounded
three-point, divisibility, convexity, unit-norm and positivity arguments
are written proofs and are not inferred from their finite samples.
