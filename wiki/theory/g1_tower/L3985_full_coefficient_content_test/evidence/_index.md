---
name: theory/g1_tower/L3985_full_coefficient_content_test/evidence
desc: "Rebuild the literal heads and all relevant primes through 200000 for N=4,6,10,18; normally seconds. --quick checks the exact mod-five counterexample only."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3985_full_coefficient_content_test/evidence

[[theory/g1_tower/L3985_full_coefficient_content_test/_index|..]]

[[theory/g1_tower/L3985_full_coefficient_content_test/evidence/main.py|main.py]]: ...

***

The finite replay is author-recorded and does not confer independent
verification. It uses Python and python-flint from the repository environment.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3985_full_coefficient_content_test/evidence/main.py
```

Rebuild the literal heads and all relevant primes through 200000 for N=4,6,10,18; normally seconds. --quick checks the exact mod-five counterexample only.

The executable rebuilds its inputs and writes only to ignored `output/`.
Its explicit failure checks survive `python -O`. The owning proof supplies
the all-order argument; these checks do not replace it.

`assets/README.md` and `util/README.md` describe the files in those
folders.
