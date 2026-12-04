---
name: theory/models_computation/pair_trace/L6066_green_source_flux/evidence
desc: "Exact executable checks and scope for L6066."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T08:11:19Z
---

# theory/models_computation/pair_trace/L6066_green_source_flux/evidence

[[theory/models_computation/pair_trace/L6066_green_source_flux/_index|..]]

[[theory/models_computation/pair_trace/L6066_green_source_flux/evidence/main.py|main.py]]: ...

***

Run from the repository root:
`uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6066_green_source_flux/evidence/main.py`.
Full and quick modes coincide; expected runtime is under one minute and
memory below 1 GiB. Required inputs are the explicit finite parameters
and witnesses in the checker, not private files or cached outputs.
The checker uses integers and fractions for every decisive comparison;
decimal displays are diagnostics. It writes disposable output only under
ignored `output/`. Failed obligations raise exceptions under `python -O`.
No independent verification or infinite-range conclusion is claimed by
the finite calculation; see the owning mathematical argument.

Coverage: s=2,a=0; p=3,5; containing cutoff255 and inner cutoffs
16,31,64,127. Exact resolvent rows, signed balances and first-exit
mass identities are compared. The two return families use j=1,2,20,
10^6; the all-odd scale family uses k=2,4,10,32,64. Original27 is
checked at cutoffs27,32,64,256,1024,2048,4096,4615,4616. The exact
word-entry identity uses p=3,5, depths1,3,8 and B=31,256. Multiples
of p through255 also check the dyadic terminal formula.
