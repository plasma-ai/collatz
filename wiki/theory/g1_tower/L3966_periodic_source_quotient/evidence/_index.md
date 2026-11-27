---
name: theory/g1_tower/L3966_periodic_source_quotient/evidence
desc: "Exact complete hulls, periodic replacement matrices, source images, full primitive witnesses and signed controls."
tags: []
sources: []
created: 2026-10-28T07:31:25Z
updated: 2026-10-28T07:31:25Z
---

# theory/g1_tower/L3966_periodic_source_quotient/evidence

[[theory/g1_tower/L3966_periodic_source_quotient/_index|..]]

[[theory/g1_tower/L3966_periodic_source_quotient/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python wiki/theory/g1_tower/L3966_periodic_source_quotient/evidence/main.py`.
Add `--quick` for the reduced range stated in its module docstring.
The deterministic calculation uses python-flint, sympy and existing exact
elimination/minimum helpers under L3965. No external files are needed.
The default takes seconds on a typical workstation; its calculations use
small exact rational matrices.

All columns, circuit supports, image hulls, local source images, original
prefix pullbacks, coefficient gcds, image contents, actual valuations and
roots are recomputed. Products go to ignored `output/`; cached output is
never read as evidence. The code retains its guards under `python -O`.
The seed-seven, signed-seventeen and multiplier-five controls keep their
actual zero forms. Finite positive gains supply no cofinal theorem.
