---
name: research/g0_cycles/dyadic_hole_lifting/reset_height/evidence
desc: "Complete finite two-run remainder, exact rational height families, full switching cores and ordinary quotient-path controls."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T02:16:03Z
---

# research/g0_cycles/dyadic_hole_lifting/reset_height/evidence

[[research/g0_cycles/dyadic_hole_lifting/reset_height/_index|..]]

[[research/g0_cycles/dyadic_hole_lifting/reset_height/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python -O wiki/research/g0_cycles/dyadic_hole_lifting/reset_height/evidence/main.py
```

The complete default run uses exact integers and fractions and the
repository Checker. It normally takes seconds, writes no files and
uses no cached success. All checks remain active under optimization.

For L2922 it checks all 8191 least positive-defect pairs, the exact
minimum ratio, the analytic-tail constants and direct numerator
identities. The monotonicity and infinite tail are in its written
proof; the L2921 bound is an explicitly consumed premise.

For L2923 it reconstructs every phase and reset of six closed rational
controls with (r,t)=(39,16),(83,34),(188,77),(464,190),(1016,416),
(2120,868), including their minima, maxima, exact valuations and
complete reset products. Ordinary P-runs test the missing binary
divisibility. The infinite family is justified by the written density
argument, not by these six cases.

The switching checks reconstruct (1,2,6,1) in the two-run core
coordinates and the complete primitive K=800,A=1268 source from
`assets/run_quotients.json`. That file contains only its exact run
list and E-length, selected as a mathematical witness. The checker
recomputes every claimed quantity without replaying its discovery
search. The ordinary path 75643 to 71803 distinguishes integer
quotients from a literal target. Seven signed or multiplier-five
cycles check the scope of the exclusion.

The two claim entry points import this retained file by its path and
run their own relevant part plus the cycle controls. The research
entry point additionally runs both switching witnesses. No private
file, source PDF, external solver or mutable network input is needed.
