---
name: theory/g0_cycles/L8648_common_tail_forcing/evidence
desc: "Exact reconstruction of shared-tail counterexamples, formulas, and native signed controls."
created: 2026-10-29T17:20:00Z
updated: 2026-10-29T17:20:15Z
---

# theory/g0_cycles/L8648_common_tail_forcing/evidence

[[theory/g0_cycles/L8648_common_tail_forcing/_index|..]]

[[theory/g0_cycles/L8648_common_tail_forcing/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/g0_cycles/L8648_common_tail_forcing/evidence/main.py
```

The default checks all 64 tails with $1\le r\le64$, $1\le z\le3r+2$
and $1\le2^{4z+18r}/3^{2z+12r}<16/9$, including the two exact witnesses.
It checks full native rational closure, positive conductor, primitive word,
paired parsing, the actual excursion, residues, both paid-bound identities
and their constants. It also reconstructs the rational cone counterexample
at labels $0^72^3$ used by the research argument and preserves the seven
native signed and multiplier control cycles. There are no random inputs.

Arithmetic uses Python integers and `Fraction`; the only project dependency
is the shared `Checker` and argument parser. Failed obligations raise or
record failure even under `python -O`. Runtime is normally under a minute.
`--quick` reduces the tails to the two named witnesses and explicitly
reports that reduced coverage. Outputs are disposable JSON under `output/`.

The exact inputs are literals in `main.py`; helpers are in `util/core.py`.
The code is author evidence, not an independent proof check. The all-tail
conclusion is supplied by the algebra in the proof, not the finite replay.
