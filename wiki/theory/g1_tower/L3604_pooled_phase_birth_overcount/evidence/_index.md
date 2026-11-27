---
name: theory/g1_tower/L3604_pooled_phase_birth_overcount/evidence
desc: Exact admissible exponent classes, rational shadows, and binary layer gains for the pooled-birth family.
tags: []
sources: []
created: 2026-10-26T23:45:38Z
updated: 2026-10-26T23:45:38Z
---

# theory/g1_tower/L3604_pooled_phase_birth_overcount/evidence

[[theory/g1_tower/L3604_pooled_phase_birth_overcount/_index|..]]

[[theory/g1_tower/L3604_pooled_phase_birth_overcount/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3604_pooled_phase_birth_overcount/evidence/main.py
```

The checker lifts the exponent congruence modulo powers of three, checks
the rational shadow exactly, and verifies the binary offsets, dominant
run lengths and common primitive heads at seven depths. The binary tests
use convenient symbolic lengths. They are not claimed to instantiate
the ineffective eventual positive-integer pd threshold; that certificate
is the proof's sparse-tail argument. Expected runtime is a few seconds
and memory below one GiB. Failures remain failures under Python optimization.
