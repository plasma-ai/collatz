---
name: research/spine_potential/source_record_rank/evidence
desc: "Retained ordinary trajectories, arithmetic shadow sources and a deterministic exact checker for finite source-rank certificates."
tags: []
sources: []
created: 2026-10-27T15:48:00Z
updated: 2026-10-27T17:07:11Z
---

# research/spine_potential/source_record_rank/evidence

[[research/spine_potential/source_record_rank/_index|..]]

[[research/spine_potential/source_record_rank/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/spine_potential/source_record_rank/evidence/main.py
```

The default run checks all retained instances in seconds using exact integers
and fractions, with memory below 2 GiB. There is no reduced mode and no network
or private-path input. Failed obligations return nonzero even under Python -O.

`assets/certificates.json` retains the ordinary distinct-prefix trajectories
and their repeated endpoint for every source in twelve complete proper-height
pools, their complete record graphs, two sparse residue-table certificates,
and four exact positive sources with prescribed arithmetic signatures.
The trajectories and sources are mathematical witnesses, not saved success
logs. The checker replays them from the map and derives their claimed roles.

The retained `assets/diagnostics.json` additionally supplies the exact inputs and outputs of thirty original-budget lifts, ten complete one-burst donor comparisons, the first-burst fold on odd sources below 16384, literal A/B replenishment families, the complete A/B escape test through 65536, and inverse-center words through twelve letters. The local helper programs regenerate these data into ignored `output/`; they fail on an unresolved trajectory instead of treating a horizon as completion. Counts and witnesses certify only their declared domains.

The recurrence check covers endpoints through 16384 and independently tests
all first-record edges and every possible source for endpoints through 512.
The cohort checks exhaust the stated source pools and validate actual repeats,
so their maxima describe complete sublevels. The shadow checks replay every
literal A/B first-record edge, all selected valuations and residues, and all
word-boundary identities. Native minus/five controls are included.

These checks support the finite instances in
[[theory/spine_potential/L1561_original_source_record_cuts/_index|L1561's cut and table construction]]
and
[[theory/spine_potential/L1562_fixed_arithmetic_signature_obstruction/_index|L1562's arithmetic shadow construction]].
They do not prove the universal assertions by extrapolation; those use the
respective written proofs. They supply neither an all-source cut nor an
infinite positive shadow. Verification remains author-recorded.
