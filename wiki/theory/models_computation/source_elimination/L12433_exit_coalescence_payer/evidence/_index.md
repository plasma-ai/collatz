---
name: theory/models_computation/source_elimination/L12433_exit_coalescence_payer/evidence
desc: "Exact recomputation of the exit-coalescence payer, its guard, a bounded center panel, two designed sources and the control cycles."
tags: []
sources: []
created: 2026-10-29T11:50:14Z
updated: 2026-10-29T11:50:14Z
---

# theory/models_computation/source_elimination/L12433_exit_coalescence_payer/evidence

[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/_index|..]]

[[theory/models_computation/source_elimination/L12433_exit_coalescence_payer/evidence/main.py|main.py]]: ...

***

## Reproduction and coverage

`main.py` reads the shared
`wiki/research/models_computation/exact_invariants_and_burst_ranks/source_elimination/evidence/late_boundary/assets/fixed_source.json`.
It checks both literal words and the common endpoint's decimal constant
against `assets/payer_words.json`, reconstructing them from the actual source.
It takes about ten seconds, has no quick mode and writes no output files. Every
check is explicit, so `python -O` keeps it, and any failure exits nonzero.
Run it from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/source_elimination/L12433_exit_coalescence_payer/evidence/main.py
```

| Leg | What is recomputed |
| --- | --- |
| Source path | the divisor 3^23 and canonical R for every j, the literal prefix (OOE)^10 EOOO, packet fixtures, R>2^(N-1) |
| Meeting | both 1165-letter words from the actual residues, equal 3-exponent and constant, no earlier meeting using the short-clock size bound |
| Price and guard | Q=2^(A+63)<=2^(N-2), the order of 3 modulo 2^1165, the same words at j*+2^1161 |
| Panel | the two-track chain over centers 1, 5, 7 and 10 and shifts -1100..1100: first merger at clock 1165, and prices of the specified phase-5 entrances |
| Diagnostics | two CRT-designed sources (first meetings in their bounded panels at 1573 and 1663, each with a priced donor), a fixed-seed independent-bit simulation, and the j=25 exit payer at clock 100 |
| Controls | the chain identity on the complete 3x-1 cycles through 5 and 17 and the 5x+1 cycles through 13 and 17, with no merger forced |
