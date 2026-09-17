---
name: theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates
desc: |
  Forced-prefix DIP/BUDGET partitions of the complete retained 2^50, 2^54
  and 2^55 corner slices, with a binary-refinement producer, separate exact
  checker and planted-fault controls. All three residual occupancies are
  zero; 161, 37027 and 122317 certificate objects represent 332, 581384 and
  3841302 candidates. Author-recorded checks inside L369's held 2^58
  exclusion; no larger exclusion or tier is asserted.
tags: []
sources: []
created: 2026-09-12T04:28:47Z
updated: 2026-09-13T12:52:54Z
---

# theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/_index|..]]

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/_index|checker/]]: Exact validation of symbolic finite-prefix partitions for h50/h54 wire v1
and h55 wire v2, with self-made controls, complete input-stream checks,
isolated endpoint and depth controls, and explicit residual accounting.

[[theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/producer/_index|producer/]]: Exact finite-prefix producers for the retained h50/h54 slices and the h55
extension: uniform DIP/BUDGET certificates, exact PINCH and residual
accounting, sufficient manifests, and discriminating author controls.

***

The [producer](producer/_index.md) constructs forced odd-orbit cylinders
inside the kept exact-z classes. The [separate checker](checker/_index.md)
validates their prefixes, uniform DIP/BUDGET predicates, exact occupancy,
clipped disjointness and complete membership of the retained witness stream.
Three manifests are retained. The [2^50 manifest](assets/producer_2e50.json)
and [2^54 manifest](assets/producer_2e54.json) use wire v1; the checker reads
the bounded scanner's retained h50/h54 witness pairs from the repository tree
by path. The [2^55 manifest](assets/producer_2e55.json) uses wire v2 and is
bound to the
[[theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/_index|complete h55 input pair, whose 3841302 exact witnesses the checker replays in full]];
the caller supplies that pair, and the
[h55 measurements file](assets/producer_2e55_metadata.json) retains its
binding and the separate discovery and replay costs. All three manifests
return `ACCEPT COMPLETE`, exit 0, with residual occupancy zero. Their
certificate counts are 161, 37027 and 122317 (14 DIP and 122303 BUDGET
objects at h55); each includes a further 73 PINCH entries.

[[research/g0_cycles/corner_slice_2e58_l369/doors/rung_2e60/leads/symbolic_prefix_certificates/_index|The programme lead composes the extremal-member proof, exact finite coverage, measured compression and bounded extension proposal]].
The exclusion implication uses L369 proof sections 3--5; numerical checks
re-execute the bounded scanner's retained constant derivation. The three
products are author-recorded checks: all three slices lie inside L369's
already-held 2^58 exclusion, so they add no exclusion beyond it, and they
confer no tier. Conditional ALPHA annotations, if present in another valid
v1 manifest, remain residual and depend on provisional L620(B); h55 wire v2
forbids them.

Run the production checker from the repository root. A wire v1 command takes
one manifest path; the wire v2 command also takes the complete h55 input
pair, whose bytes it hashes against the manifest's binding before replaying
every candidate record and witness:

```sh
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/check.py collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/assets/producer_2e50.json
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/check.py collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/assets/producer_2e54.json
uv run --no-sync python collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/checker/check.py collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/symbolic_certificates/assets/producer_2e55.json --input-meta collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/assets/case_2e55.json --input-witnesses collatz/theory/g0_cycles/L369_corner_slice_2e58/evidence/bounded_scanner/h55_inputs/assets/case_2e55.tsv.gz
```

Each command prints the single line `ACCEPT COMPLETE` and exits 0. The h50
and h54 checks take seconds; the h55 check takes about a minute. The
[producer's own replay](producer/_index.md) rechecks the same manifests
through its author validator (`producer/main.py` for h50/h54, and
`producer/check.py` with the same two input options for h55); it is an
author check, not a substitute for the separate checker.

The checker index and its [h55 contract](checker/h55_contract.md) document
the fixed wire contracts, ordered rejection checks, control-suite command,
shared premises and limitations. Acceptance requires the retained
per-integer input files; cached verdicts are not acceptance evidence.

The h55 wire format `symbolic_prefix_certificates/2` carries an
`input_binding` object whose `metadata_sha256` and `witnesses_sha256` fields
are SHA-256 digests of the numerical input pair. These two fields stay in the
certificates by design: a v2 manifest is a statement about one finite input,
and the digests are how the checker knows which input pair it certifies. It
refuses a manifest paired with a different pair, including the mathematically
different self-made pair under `checker/assets/h55/`. No other digest
identifies a repository file in this evidence; the retained inputs and the
constant derivation are read from the repository tree by path.
