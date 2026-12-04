---
name: theory/g1_tower/L3987_gaussian_derivative_divisors/evidence
desc: "Rebuild N=4,6,10,18, every Hasse derivative, full gcds, two literal cutoffs, discriminants, and Newton minors; about one minute. --quick uses N=4,6 and Newton orders through four."
tags: []
sources: []
created: 2026-10-29T05:13:09Z
updated: 2026-12-04T04:00:12Z
---

# theory/g1_tower/L3987_gaussian_derivative_divisors/evidence

[[theory/g1_tower/L3987_gaussian_derivative_divisors/_index|..]]

[[theory/g1_tower/L3987_gaussian_derivative_divisors/evidence/main.py|main.py]]: ...

***

The finite replay is author-recorded and does not confer independent
verification. It uses Python and python-flint from the repository environment.
From the repository root run:

```sh
uv run --no-sync python wiki/theory/g1_tower/L3987_gaussian_derivative_divisors/evidence/main.py
```

Rebuild N=4,6,10,18, every Hasse derivative, full gcds, two literal cutoffs, discriminants, and Newton minors; about one minute. --quick uses N=4,6 and Newton orders through four.

The executable rebuilds its inputs and writes only to ignored `output/`.
Its explicit failure checks survive `python -O`. The owning proof supplies
the all-order argument; these checks do not replace it.

`assets/README.md` and `util/README.md` describe the files in those
folders.
