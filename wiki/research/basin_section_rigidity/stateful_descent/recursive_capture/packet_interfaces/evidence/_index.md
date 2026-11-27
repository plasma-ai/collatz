---
name: research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/evidence
desc: "Re-runnable exact author evidence for L5858--L5866, with complete finite domains and explicit unresolved scopes."
tags: []
sources: []
created: 2026-10-28T08:30:00Z
updated: 2026-10-28T08:45:38Z
---

# research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/evidence

[[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/_index|..]]

[[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/evidence/main.py|main.py]]: ...

***

From the repository root run:

```sh
uv run --no-sync python wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/evidence/main.py
```

The default executes every claim-check leg in the
[[research/basin_section_rigidity/stateful_descent/recursive_capture/packet_interfaces/finite_domains|finite-domain specification]],
normally in a few minutes. It uses the repository Python environment, exact
integers and `Fraction`, with no network or external theorem. A leg can be
selected with `--section decoder`, `companion`, `suppliers`, `coupled`,
`packet`, `guards`, `anchors`, `stress` or `controls`. All failed obligations
raise an explicit exception or a `Checker` failure, including under Python-O.

The retained input for the symbolic original is
`wiki/research/basin_section_rigidity/stateful_descent/recursive_capture/variable_runs/evidence/assets/joint_stress.json`.
It specifies the thirty original classes and literal 96-cost checkpoints.
The procedures independently regenerate longer prefixes and check that
checkpoint. Other exact domains and guards are explicit in the local source;
complete positive paths, native classifications and accepted words are
recomputed. No private path, cached success or uncompleted trajectory is an
input. Disposable products go only to ignored `output/`.

The fixed binary residue is computed without constructing the huge exponent:
for D>=2 and h>=D-2,

\[
 A_h\bmod 2^D=
 \frac{9^{2^{D-2}}-1\bmod 2^{2D+1}}{2^{D+1}}\bmod 2^D,
 \qquad A_h=(9^{2^h}-1)/2^{h+3}.
\]

Indeed A_(h+1)-A_h=2^{h+2}A_h^2, so the residue is stable from h=D-2.
When h is smaller, a direct modular power supplies the exact residue. Actual
ternary digits use modular exponentiation with the unit period 2*3^(D-1).
Every accepted word is replayed on a sufficiently guarded ordinary integer
and checked against its affine coefficients and the original threshold.

The written proofs carry all unbounded quantifiers. These finite tests
neither prove coverage nor independently verify the author claims. The
supplementary capped and beam probes are documented separately and warrant
no absence beyond their actual exhaustive domains.
