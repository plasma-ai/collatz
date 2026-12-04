---
name: theory/g1_tower/L3988_terminal_derivative_price_bounds/evidence
desc: "Rebuild complete shifted pencils for N=2,3,4,6,10 and a=1,2,5, testing both terminal degrees and the positive exception; normally seconds. --quick uses N=2,3,4."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3988_terminal_derivative_price_bounds/evidence

[[theory/g1_tower/L3988_terminal_derivative_price_bounds/_index|..]]

[[theory/g1_tower/L3988_terminal_derivative_price_bounds/evidence/main.py|main.py]]: ...

***

The finite replay is author-recorded and does not confer independent
verification. It uses Python and python-flint from the repository environment.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3988_terminal_derivative_price_bounds/evidence/main.py
```

Rebuild complete shifted pencils for N=2,3,4,6,10 and a=1,2,5, testing both terminal degrees and the positive exception; normally seconds. --quick uses N=2,3,4.

The executable rebuilds its inputs and writes only to ignored `output/`.
Its explicit failure checks survive `python -O`. The owning proof supplies
the all-order argument; these checks do not replace it.

`assets/README.md` and `util/README.md` describe the files in those
folders.
