---
name: theory/g1_tower/L3986_formal_h1_ramp_density/evidence
desc: "Check all pd offsets and depth bounds in blocks 2 through 100; under one second. --quick has the same coverage."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3986_formal_h1_ramp_density/evidence

[[theory/g1_tower/L3986_formal_h1_ramp_density/_index|..]]

[[theory/g1_tower/L3986_formal_h1_ramp_density/evidence/main.py|main.py]]: ...

***

The finite replay is author-recorded and does not confer independent
verification. It uses Python and python-flint from the repository environment.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3986_formal_h1_ramp_density/evidence/main.py
```

Check all pd offsets and depth bounds in blocks 2 through 100; under one second. --quick has the same coverage.

The executable rebuilds its inputs and writes only to ignored `output/`.
Its explicit failure checks survive `python -O`. The owning proof supplies
the all-order argument; these checks do not replace it.

`util/README.md` describes the files in `util/`.
