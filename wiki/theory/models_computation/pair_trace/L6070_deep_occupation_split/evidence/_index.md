---
name: theory/models_computation/pair_trace/L6070_deep_occupation_split/evidence
desc: "Exact canonical endpoints, finite conductor partitions, and original-source collision controls."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T11:36:44Z
---

# theory/models_computation/pair_trace/L6070_deep_occupation_split/evidence

[[theory/models_computation/pair_trace/L6070_deep_occupation_split/_index|..]]

[[theory/models_computation/pair_trace/L6070_deep_occupation_split/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6070_deep_occupation_split/evidence/main.py
```

Full and quick modes coincide; expected runtime is under a minute with
2 GiB. The standard library supplies exact integers and fractions;
the repository supplies Checker and evidence_parser. All obligations
remain active under optimized Python. Required inputs are the explicit
integers, words and enumeration domains in main.py and util/. Products
are written only to ignored output/ and are never read as certificates.

The checks cover every binary word through length 12 for p=3,5 and
nine boundaries, giving 147420 entry identities and 2398 nontrivial
collision classes. Six finite partitions use B=10,30,4616 and depth
12 at s=2, a rational boundary-value test rather than evidence of
subcriticality. They also check original 27's time-45 head, the
signed (110)^j twins for j=1..8, and the exact 115/57 fair-model
inequality using its all-prefix count barriers.

The collision checks support the linked self-offset research note:
all binary shifts of widths 1..8 for p=3,5; every suffix width
1..16 through time 59 on 27 and time 56 on 31; complete small-source
orbits certifying the first JOIN and the equal-time/count cycle tail;
the 39/34-symbol witness; minus-cycle windows through time 100;
and five-map starts 7,9 through time 600. All finite claims retain
those limits. No limiting collision frequency or five-map divergence
is inferred. Infinite conclusions use the written proofs.
