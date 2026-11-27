---
name: research/g0_cycles/coupled_height_excursions/joint_word_kernel/evidence
desc: "Complete legal-word cells and exact negative joint-kernel minors at three changed forcings."
tags: []
sources: []
created: 2026-10-26T20:18:01Z
updated: 2026-10-26T20:22:06Z
---

# research/g0_cycles/coupled_height_excursions/joint_word_kernel/evidence

[[research/g0_cycles/coupled_height_excursions/joint_word_kernel/_index|..]]

[[research/g0_cycles/coupled_height_excursions/joint_word_kernel/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/coupled_height_excursions/joint_word_kernel/evidence/main.py
```

The default run is full. [main.py](main.py) uses integer arithmetic and
the shared Checker, and enumerates every positive word in the four
stated cells. It counts equality classes modulo M, tests reflection
modulo D, and checks the absence of full ordinary source pairs and
target words in those finite cells.

The forcing-59 source is embedded. The other inputs are read from
[L2113's retained controls](../../../../../theory/g0_cycles/L2113_forcing_covariant_half_cell_descent/evidence/assets/controls.json)
using a path relative to this script, not the working directory. It
reconstructs every source, verifies exact valuations and primitivity,
locates a zero cut and checks the reduced negative minor and the
ordinary status of each unit coordinate.

The run takes less than a second, writes no files and remains active
under optimized Python. It does not decide positivity for every full
unit kernel or provide zero-height cuts for arbitrary sources.
