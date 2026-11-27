---
name: theory/models_computation/L11856_native_nearest_integer_bridge/evidence
desc: "Exact finite original-source replays of the nearest-integer bridge, its residue selectors and endpoint exceptions."
tags: []
sources: []
created: 2026-10-29T05:35:00Z
updated: 2026-10-29T05:35:35Z
---

# theory/models_computation/L11856_native_nearest_integer_bridge/evidence

[[theory/models_computation/L11856_native_nearest_integer_bridge/_index|..]]

[[theory/models_computation/L11856_native_nearest_integer_bridge/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L11856_native_nearest_integer_bridge/evidence/main.py
```

The script uses exact integers and fractions, explicit failure checks,
the shared Checker and evidence_parser, and no external files. It runs
single-threaded in about a second. The quick mode has identical coverage;
Python optimization does not disable any check.

At each of the three native parameter triples, all words of lengths one
through eight are tested with terminal tails 1/100, 1/2 and 99/100:
4590 cases. Each word is realized at one original positive integer and
its entire tested path is recovered from one real progression. Additional
small coprime parameter cases test the general statement. Two wrong
residue examples reject recovery in the intended source lattice. The
boundary eta=64/9 has errors 1/9,0,0,1/8, showing why a finite closed
band is insufficient. Complete 3x-1 and 5x+1 control cycles are replayed.

The infinite equivalence follows from the written proof, not from these
finite tests. The script does not decide the existence of an infinite
avoiding progression or an infinite positive native integer path.
