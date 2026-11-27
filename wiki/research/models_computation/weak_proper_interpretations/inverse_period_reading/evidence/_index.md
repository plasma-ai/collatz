---
name: research/models_computation/weak_proper_interpretations/inverse_period_reading/evidence
desc: |
  Preserved subject extracts and independent exact finite checks for the
  focused inverse-period and critical-entrance reading.
tags: []
sources: []
created: 2026-10-27T01:42:33Z
updated: 2026-10-27T01:42:33Z
---

# research/models_computation/weak_proper_interpretations/inverse_period_reading/evidence

[[research/models_computation/weak_proper_interpretations/inverse_period_reading/_index|..]]

[[research/models_computation/weak_proper_interpretations/inverse_period_reading/evidence/main.py|main.py]]: ...

[[research/models_computation/weak_proper_interpretations/inverse_period_reading/evidence/verify/_index|verify/]]: Independent focused report and standard-library checks for rational periods,
actual inverse segments and reducible critical entrance averaging.

***

`assets/` preserves the seven mathematical extracts identified in the report.
The two author programs are retained as inspection-only text. They are not
executed by the independent checks.

The independent checks use only the Python standard library in isolated,
no-site mode. This deliberately avoids importing the repository's author
tooling. From the repository root, run:

```sh
env -u PYTHONPATH uv run --no-sync python -I -S wiki/research/models_computation/weak_proper_interpretations/inverse_period_reading/evidence/main.py
```

This runs both checks sequentially, fails on any violated obligation, and
normally takes seconds. It is marked manual because its required interpreter
isolation is stricter than the ordinary evidence runner's environment.
No computation certifies an asymptotic conclusion: those conclusions are
supported by the report's mathematical argument. The scripts print their
finite data afresh and consume no cached success output.
