---
name: harness/README
desc: |
  Rerun inventory for the five independent frozen-package audit legs.
tags: []
sources: []
created: 2026-07-30T22:40:31Z
updated: 2026-07-30T22:40:31Z
---

# harness/README

Run each command from the repository root:

```sh
python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_a_transport.py
python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_b_barrier.py
python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_c_stepcl.py
python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_d_drift.py
python3 .fractal/main.collatz.research.verify_postrepair/memory/harness/lot_e_floor.py
```

All five scripts use only the Python standard library and exact integer or
`Fraction` arithmetic.  They read the frozen mathematical artifacts through
`git show cfc37e3c8924eb6e78bffca9d633a8fa09be3c10:<path>` and do not invoke
the author checkers.  Their distinct algorithms and explicit failing inputs
are recorded per lot in [[verify_report]].

***
