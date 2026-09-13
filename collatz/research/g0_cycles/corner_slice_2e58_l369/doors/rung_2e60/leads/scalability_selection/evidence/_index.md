---
name: research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/evidence
desc: |
  Deterministic bounded checks for the word and tail resolution bounds,
  retained-manifest endpoint diagnostics, and finite continuation and
  Haar counterexamples; no new symbolic partition.
tags: []
sources: []
created: 2026-09-13T04:54:26Z
updated: 2026-09-13T04:54:26Z
---

# research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/evidence

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/_index|..]]

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/evidence/main.py|main.py]]: ...

***

From the repository root, after the documented local environment setup:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/evidence/main.py
```

Exit 0 checks the finite facts used by the
[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/resolution_bounds|necessary-resolution argument and its counterexamples]].
The script uses Python integers and exact rational arithmetic, rebuilding
the shared L369 constant sandwich. It has a 100000 direct-start ceiling,
depth cap 3000 and a 60-second orbit-probe limit. The fixed run makes 341
direct-start evaluations: the 332 retained h = 50 starts to first firing,
seven of those starts again through depth 48, and the two primitive DIP
controls. Its maximum actual depth is 67. Expected runtime is a few seconds.
The h = 54 diagnostic reads 37027 existing objects and evaluates prefix
algebra and finite endpoints; it performs no h = 54 direct orbit walks.
The larger-slice band populations are checked by floor formulas on the
retained certified edges, with no direct starts in those intervals.

The run checks exact agreement of the 332 retained witnesses with the
safe PINCH keep enumeration, and recomputes their first DIP/BUDGET depths.
At every visited step it compares direct orbit tests with terminal-exponent
thresholds. It verifies the 153/96 incompatible-start lower bounds and
equally sized clique partitions of the necessary-compatibility graphs,
the 107/59 isolated-vertex counts, and the two manifests' grouping counts.
These graph partitions do not supply orbit certificates or a new cover.
Named inputs check the endpoint, absent-continuation and finite/Haar
countermodels; no random sample is used.

Three further checks compare the band populations and dominant phase
endpoints, the eight-root refinement of an existing nine-member support,
and the positive correction from formal all-ones completion under the
finite BUDGET guard. They add no orbit walks and produce no replacement
certificate family. The default run has 20 checks.

The negative control must exit 1:

```sh
uv run --no-sync python collatz/research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/scalability_selection/evidence/main.py --control ignore-endpoint
```

It deliberately evaluates each grouped BUDGET tail at its smallest member.
The expected 16 and 3266 failing groups would both become zero, and the
two endpoint-count checks detect the defect. Checks use explicit exceptions
and the shared Checker, so Python optimization cannot remove them.

Required inputs are retained under the existing L369 evidence home:
`util/corner_kernel.py`, `bounded_scanner/assets/case_2e50.tsv.gz`, and
`symbolic_certificates/assets/producer_2e50.json` plus its h = 54 counterpart.
Their exact SHA-256 identities are pinned in `main.py`; pins detect changed
inputs but are not evidence of their mathematical correctness. Numerical
soundness retains the shared kernel premise described by
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/contract|the bounded scanner's numerical contract]].
The separate retained h = 50 symbolic checker accepts that manifest. This
driver does not rerun the h = 54 separate checker, the billion-candidate
L369 record, L718's band replay, or independent verification of L620/L719.

No output file or success banner is a retained witness. All finite examples
are explicit in the driver and the derivation; the driver reconstructs its
other working data from the named retained inputs. The mathematical limits
are finite model bounds and counterexamples to proposed inferences, with
no 2^60 closure, asymptotic complexity conclusion, or new verification tier.
