---
name: research/models_computation/automatic_order_compatibility/joint_word_costs/evidence
title: "Exact word-cost evidence and sparse synthesis inputs"
desc: "Portable integer, fraction and bounded-solver replays retain one literal trajectory and the unresolved sparse templates."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Exact word-cost evidence and sparse synthesis inputs

[[research/models_computation/automatic_order_compatibility/joint_word_costs/_index|..]]

[[research/models_computation/automatic_order_compatibility/joint_word_costs/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/joint_word_costs/evidence/main.py
```

The full replay checks 24 exact two-window distributions, the frozen
32369-step positive integer path, both reading directions of an exact
permutation automaton, a periodic Markov-chain control, the missing-final
counter, a nonsequential minimum, four literal families, seven calibration
paths, four signed/quinary cycles, four finite EOO chains, the complete
paired support graph, 192 phase-sensitive periodic rates, and three
bounded synthesis cores. Exact integers and fractions carry the arithmetic.
The solver cores use exact unsigned bit-vector encodings and have no
independent proof objects. A solver timeout fails their evidence replay;
it never becomes an infeasibility claim. Runtime is normally seconds to
a few minutes, depending on the solver and host.

The --quick option omits periodic-rate enumeration and the three solver
cores. All modes use explicit checks, including under python -O. Finite
replays do not verify the asymptotic arguments or the conjecture.

The exact hexadecimal initial integer and defining block parameters are
in assets/literal_chain.json. The three core files retain source integers,
not cached success verdicts. The four matrix models, full 191-source packet
and seven outside calibration paths are consumed by their existing corpus
paths. Utilities resolve those paths from __file__, not the launch directory.
Reproducible outputs go only to ignored output/.

For the still-open cost-four construction, run:

```sh
uv run --no-sync python wiki/research/models_computation/automatic_order_compatibility/joint_word_costs/evidence/util/reset_synthesis.py --cap 4 --bv --timeout 45000
```

Omit --bv to use the exact integer encoding, or add --packet to request
all 191 literal sources. The retained first tests for cap four are unknown;
this discovery command may report SAT, UNSAT or unknown and is not a
verification leg. A SAT assignment is replayed on its actual word inputs
and searched for additional failed integer edges. No result of a bounded
run certifies global descent.
