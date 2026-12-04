---
name: research/spine_potential/late_source_green/terminal_prefixes/evidence
desc: "Exact rational upper-box obstructions, capped-price controls and a complete compulsory-prefix packet; diagnostics are separate."
tags: []
sources: []
created: 2026-10-29T15:01:32Z
updated: 2026-12-04T04:00:12Z
---

# research/spine_potential/late_source_green/terminal_prefixes/evidence

[[research/spine_potential/late_source_green/terminal_prefixes/_index|..]]

[[research/spine_potential/late_source_green/terminal_prefixes/evidence/main.py|main.py]]: ...

[[research/spine_potential/late_source_green/terminal_prefixes/evidence/produce.py|produce.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/terminal_prefixes/evidence/main.py
```

The default and `--quick` run the same exact domain: N615 and h12 through20
for the upper-box obstruction; N615,h88,L16 with every clock m<104 for the
compulsory-prefix packet; and the odd all-odd family M1 through41 for the
capped-price and block controls. Expected runtime is under a minute on an
ordinary machine, single threaded and below 1 GiB. Python integer and
`fractions.Fraction` arithmetic carry every proof-critical check. Checks
remain active under `python -O`.

The scripts reconstruct the guarded source pools, actual trajectories and
full 1,2 cycle tails. Fourth roots are enclosed by integer square roots
applied twice, with the inequalities checked as exact fractions. Rational
allowances and integer domains are explicit in the code. No success log or
generated numerical table is read as an input. Disposable output goes only
to ignored `output/`.

`util/exact_box_obstruction.py` reconstructs all nine early-cut witnesses.
`util/exact_prefix_floor.py` checks the translated support packet and its
complete earlier window. `util/transfer_obstruction.py` checks the finite
capped-price, CRT and native arithmetic controls. The separate analytic
proofs establish their infinite or conditional conclusions at author scope.

The optional diagnostic command is:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/terminal_prefixes/evidence/produce.py
```

It compiles `assets/ball_profile.c` with a C compiler, reconstructs complete
Green intervals below2^21, runs the residue-profile and nested-support panel,
and compares compulsory prefix floors. The profile uses outward-rounded
binary64 arithmetic and checked coefficient brackets. The support searches
are floating diagnostics; only the separate exact checker certifies the
successful packet. The binary and generated Green table stay in `output/`.

Neither command proves the actual uniform residue profile, the all-interval
signed supplier, L529, or the original fixed-v Green norm. Artificial
terminal vectors disprove only their declared comparison relaxation.

`util/README.md` describes the files in `util/`.
