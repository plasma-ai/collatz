---
name: theory/g1_tower/L3984_guarded_supplier_characterization/evidence
desc: "Check the nonprimitive reduced lattice basis and its modular guard; under one second. --quick has the same finite coverage."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3984_guarded_supplier_characterization/evidence

[[theory/g1_tower/L3984_guarded_supplier_characterization/_index|..]]

[[theory/g1_tower/L3984_guarded_supplier_characterization/evidence/main.py|main.py]]: ...

***

The finite replay is author-recorded and does not confer independent
verification. It uses Python and python-flint from the repository environment.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3984_guarded_supplier_characterization/evidence/main.py
```

Check the nonprimitive reduced lattice basis and its modular guard; under one second. --quick has the same finite coverage.

The executable rebuilds its inputs and writes only to ignored `output/`.
Its explicit failure checks survive `python -O`. The owning proof supplies
the all-order argument; these checks do not replace it.

`util/README.md` describes the files in `util/`.
