---
name: research/models_computation/native_offset_descent/closed_decoders/transient_states/evidence
title: "Exact evidence for transient-state descent and uniform recurrence"
desc: "Rerunnable affine identities, half-line production certificates, complete bounded-minimum paths and retained cyclic parse witnesses."
tags: []
sources: []
created: 2026-10-28T15:47:34Z
updated: 2026-10-28T15:47:34Z
---

# Exact evidence for transient-state descent and uniform recurrence

[[research/models_computation/native_offset_descent/closed_decoders/transient_states/_index|..]]

[[research/models_computation/native_offset_descent/closed_decoders/transient_states/evidence/main.py|main.py]]: ...

[[research/models_computation/native_offset_descent/closed_decoders/transient_states/evidence/produce.py|produce.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/models_computation/native_offset_descent/closed_decoders/transient_states/evidence/main.py
```

The driver uses exact integers and `Fraction`, the repository's `Checker`
and `evidence_parser`, and local helpers. It normally finishes in under
one minute. Default and `--quick` cover the same obligations; failed
checks return nonzero even under `python -O`. No private files, network
access, cached success output or source hashes are inputs.

It checks the six finite H68 identities and all production coefficients;
the seven H/K edges, loop fixed point and complete loop/exit envelopes;
the H46 coupled-exit recurrence; the H70 rational fixed-point counterexample;
all seventeen possible minima after L9701's proved bound; all seven
uniform maps and the restricted 54-map enlargement; and the exact
middle-A test for lengths 1 through 24. Finite recurrence calibrations
supplement the written all-parameter proofs. They do not replace induction
or establish a universal source selector.

The assets `parses_17.json` and `parses_23.json` retain exact successful
cyclic parses from the bounded graph construction. For each stored path,
`main.py` checks source consumption, state closure, number of source
laps, exact affine decoding and every production envelope. The files'
aggregate edge counts describe their discovery domains; this driver does
not certify absence of other paths by reading those counts.

The optional `produce.py` reconstructs three exploratory profiles:

- `--profile tails`: all even scales 2 through 72 and both offsets
  -5 and -7, for B, BB, BBB and BBBB, deciding every trailing A tail.
- `--profile scales`: cores 17 and 23 with scales $c2^i/3^j$,
  $1\leq i\leq14$, $0\leq j\leq17$, in the exact intervals on the
  owning page, for B, BB, BBB and BBAAB.
- `--profile graph`: transient offsets -31 through 31 by twos, scale
  sets {34,68,102} and {46,92}, and all nonempty A/B blocks through
  length eight. It checks full piecewise-affine envelopes and parses
  closed state paths over arbitrarily many source laps in each finite graph.

These profiles may take several minutes. They write proposed graph
witnesses only under ignored `output/`, or an explicit `--outdir`.
No unresolved trajectory cap is interpreted as a nonreturn. The bounded
omissions are word-language diagnostics, not ordinary countercycles.
The [[research/models_computation/native_offset_descent/closed_decoders/transient_states/_index|owning page states their exact implications and remaining gap]].
