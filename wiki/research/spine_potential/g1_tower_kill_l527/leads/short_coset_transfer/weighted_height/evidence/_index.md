---
name: research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/weighted_height/evidence
desc: Retained normalized integer families support exact rank, precision and fully paid source-height checks without LLL.
tags: []
sources: []
created: 2026-10-27T03:17:04Z
updated: 2026-10-27T03:30:17Z
---

# research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/weighted_height/evidence

[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/weighted_height/_index|..]]

[[research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/weighted_height/evidence/main.py|main.py]]: ...

***

The default check reads eight exact normalized families in assets/families.json: four mixed-gap windows and four sparse rational controls. It reconstructs every coefficient constraint and verifies full rational span by exact matrix rank, then checks evaluation at the actual point, both complete norms, the proved global precision floor, coefficient-precision stopping, exact original prefix polynomials and separate finite compatible seeds. It checks the finite table by rational floor logarithms and reconstructs the cyclic controls directly. The rows were produced by integral HNF restrictions and LLL; replay uses no LLL or floating optimizer. Dependencies are Python integers/Fraction and python-flint for exact rank. Runtime is ordinarily under a minute. Neither exact last minima, a cofinal supplier nor an infinite positive-integer realization is claimed.

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g1_tower_kill_l527/leads/short_coset_transfer/weighted_height/evidence/main.py
```

The entry point uses the shared Checker and fails on any violated obligation, including under `python -O`. The default covers every declared input; there is no reduced quick mode. Disposable results go only to the ignored `output/` directory. Successful execution does not raise a verification tier.
