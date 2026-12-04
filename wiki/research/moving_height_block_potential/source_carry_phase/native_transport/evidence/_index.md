---
name: research/moving_height_block_potential/source_carry_phase/native_transport/evidence
desc: |
  Fresh native exchange populations, exact flow certificates, retained cut replay, full carry and high-height supplier competition checks.
tags: []
sources: []
created: 2026-10-29T11:29:23Z
updated: 2026-12-04T04:00:12Z
---

# research/moving_height_block_potential/source_carry_phase/native_transport/evidence

[[research/moving_height_block_potential/source_carry_phase/native_transport/_index|..]]

[[research/moving_height_block_potential/source_carry_phase/native_transport/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/moving_height_block_potential/source_carry_phase/native_transport/evidence/main.py
```

The default run regenerates complete native cores at h=12,16,20, checks
simultaneous supplier allocations and optimal flows with matching cuts,
and independently replays the 54 depth/mode flows at h12 using Python
integers. It replays the retained 57-positive-source shared-supply cut
against its complete 68-source negative neighborhood. It also checks
greedy payments of complete cores h=20,22 and the full original-source
carry payment at h20. Both first-block families and every native guard
are retained. These are author checks, not an independent review.

For the selected high-height sources at (h,r)=(75,72),(90,83), the run
enumerates every admitted negative exchange neighbor and every admitted
positive competitor of each such donor. It encloses the globally defined
supplier-sharing ratio using exact type multiplicities. Separate local
Hall checks cover every reveal depth of the retained four-source panels;
they do not pay other panels that compete for the same suppliers.

Signed edge-energy certificates on outward capacities at h12,16 and
the failure of the specified unsigned scalar expression on true capacities
use integer square-root bounds. The
paired-source check certifies terminal residues, base inequalities,
exact radical constants, and finite native examples. The infinite family
and the general allocation inequalities require their written proofs.
All seven retained originals and all five native control sources undergo
exact affine and terminal-identity replay. The scope check reconstructs
the x383 final-overshoot counterexample and the separate horizon constants.

All stated comparisons use integers or outward rational enclosures.
Floating values display results only. The final table checker compares
fresh exact capacities against the numerical intervals printed in the
mathematical pages. No cached success report is an input.

The run needs the project's Python environment, NumPy, NetworkX, and a
C++17 compiler supporting unsigned `__int128` (`CXX`, default `c++`).
It takes one to several minutes on one CPU and uses less than 2 GiB.
The `--quick` option explicitly reduces coverage to h12 moment and
energy checks, the shared cut, paired constants, controls and scope
examples. It omits the larger populations, full-carry payment and
high-height competition. Checks remain active under `python -O`.

Generated populations, capacities, histograms, executables and diagnostic
reports go to ignored `output/`, or to the directory given by
`--output-dir`. The only retained data input is
`assets/shared_supply_cut.json`, which names the original sources of the
cut. Necessary high sources and complete finite domains are literal
inputs in the code. Helper imports resolve repository paths relative to
this entry point, including the existing source-moment interval utilities.

The checked conclusions are exactly the
[[research/moving_height_block_potential/source_carry_phase/native_transport/finite_payments|finite payments and counterexamples]]
and finite identities supporting the
[[research/moving_height_block_potential/source_carry_phase/native_transport/paired_sources|paired-source theorem]].
No finite run proves an all-height transport estimate, HIGH, later block
payment, TAIL, D16 or convergence.

This page owns the shared evidence for
[[theory/models_computation/moving_height_blocks/L12603_native_exchange_transport/_index|L12603]],
[[theory/models_computation/moving_height_blocks/L12604_finite_native_transport/_index|L12604]],
[[theory/models_computation/moving_height_blocks/L12605_paired_source_drift/_index|L12605]], and
[[theory/models_computation/moving_height_blocks/L12606_zero_sharing_deficit/_index|L12606]].

`assets/README.md` and `util/README.md` describe the files in those
folders.
