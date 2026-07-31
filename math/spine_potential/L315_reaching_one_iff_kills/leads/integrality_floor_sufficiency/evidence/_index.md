---
name: spine_potential/L315_reaching_one_iff_kills/leads/integrality_floor_sufficiency/evidence
desc: |
  Exact standard-library base and rigidity censuses, cylinder checks,
  signed-cycle controls, integer-power sign battery, and fail-closed
  planted-mutation audit for the integrality-floor sufficiency lead.
tags: []
sources: []
created: 2026-07-31T00:00:00Z
updated: 2026-07-31T22:00:10Z
---

# spine_potential/L315_reaching_one_iff_kills/leads/integrality_floor_sufficiency/evidence

[[spine_potential/L315_reaching_one_iff_kills/leads/integrality_floor_sufficiency/_index|..]]

[[spine_potential/L315_reaching_one_iff_kills/leads/integrality_floor_sufficiency/evidence/main.py|main.py]]: ...

[[spine_potential/L315_reaching_one_iff_kills/leads/integrality_floor_sufficiency/evidence/mutation_audit.py|mutation_audit.py]]: ...

***

Run the full deterministic battery from this directory with

```sh
python main.py
```

or direct all generated output to a disposable directory with

```sh
python main.py /tmp/integrality-floor-output
```

The default exhaustive base cycle census is \(p\le18\), while the independent
primitive-necklace rigidity census reaches \(p\le22\); `--quick` lowers those
caps to 14 and 16 respectively. Every comparison deciding a criticality sign
uses integer powers. The displayed truncation \(1.5849\) occurs only in a
control deliberately required to disagree with the exact decision at
\((p,k)=(1054,665)\).

`mutation_audit.py` is run by `main.py`. It plants thirteen defects across all
five top-level checks and requires each mutated subprocess to fail through an
exit-determining assertion. Generated JSON and Markdown live only under the
chosen output directory and carry no evidentiary weight.
