---
name: research/spine_potential/g1_tower_kill_l527/price_transport/ranked_birth_capacity/evidence
desc: Exact ranked sums and formal pd comparisons check the diffuse-birth resource.
tags: []
sources: []
created: 2026-10-27T03:17:04Z
updated: 2026-10-27T03:30:17Z
---

# research/spine_potential/g1_tower_kill_l527/price_transport/ranked_birth_capacity/evidence

[[research/spine_potential/g1_tower_kill_l527/price_transport/ranked_birth_capacity/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/price_transport/ranked_birth_capacity/evidence/main.py|main.py]]: ...

***

The default check evaluates geometric, harmonic and logarithmic weights at j=4,16,64,256,1024, verifies the geometric formula and global-maximum sign calculation, and checks every position in the first one hundred formal runs. Arithmetic is exact Python integers and Fraction; no external data or infinite integer orbit is assumed. Runtime is ordinarily under a second. The infinite diffuse-limit statement is the written proof; this is finite author evidence.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/price_transport/ranked_birth_capacity/evidence/main.py
```

The entry point uses the shared Checker and fails on any violated obligation, including under `python -O`. The default covers every declared input; there is no reduced quick mode. Disposable results go only to the ignored `output/` directory. Successful execution does not raise a verification tier.
