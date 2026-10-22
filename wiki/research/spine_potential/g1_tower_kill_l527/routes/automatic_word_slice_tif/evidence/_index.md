---
name: research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence
desc: |
  Exact finite checks of the automatic word, pd records, prefix counts,
  rational-completion errors and four-series decomposition, with firing
  controls and explicit failure exits. The linked infinite proofs carry
  the DIV*, H1 and seed-irrationality conclusions.
tags: []
sources: []
created: 2026-07-31T15:26:17Z
updated: 2026-10-20T17:48:44Z
---

# research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence

[[research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/automatic_word_probe.py|automatic_word_probe.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/automatic_word_proof|automatic_word_proof]]: Exact word-side DIV* and H1 proofs for the ceil-defined dyadic block
witness, with exact prefix counts, all late pd positions identified,
and a five-state automaton recognizing its binary threshold.

[[research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/main.py|main.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/nu_witness_mahler.py|nu_witness_mahler.py]]: ...

[[research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/verify/_index|verify/]]: Independent examinations of the literal automatic-word seed and membership argument.

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/main.py
```

The deterministic entry point uses exact Python integers, `Fraction`,
and the repository's `tools.Checker`. It writes no files and takes
about ten seconds. All obligations remain active under `python -O`;
exit 0 means the finite checks passed.

The domain is word indices below `2^17`, pd positions below `2^14`,
rational completions at `r = 4^J` for `J = 1..7` with 32768-bit
precision, and the four-series identity with 16384-bit precision.
The word is generated literally and by the five-state machine;
finite block sums are compared with the literal cylinder recurrence.
The floor mutation at index `3` and the numerator mutation by `2^17`
at `J = 3` must be detected. The latter changes the error valuation
from `107` to `17`.

[automatic_word_probe.py](automatic_word_probe.py) runs the word and
pd portion alone. [nu_witness_mahler.py](nu_witness_mahler.py) runs
the four-series portion alone; its functional equations are checked
after clearing powers of 2. Neither command supplies an independent
verification or an infinite lifting theorem.

[[research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/evidence/automatic_word_proof|The exact membership argument]]
and
[[research/spine_potential/g1_tower_kill_l527/routes/automatic_word_slice_tif/seed_irrationality|the rational-completion proof]]
are the infinite arguments. A passing finite run is not their warrant.
