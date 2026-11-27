---
name: research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/evidence
title: Exact evidence for first-return images
desc: |
  Reconstructs complete image conductors, paid lifts, full contents and higher-delay failures for L4344–L4347.
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T17:24:46Z
---

# Exact evidence for first-return images

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/_index|..]]

[[research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns/fixed_seed_content/cross_level/primitive_windows/first_return_images/evidence/main.py
```

The same command with `python -O` retains every check. The entry point uses
`Checker` and exits nonzero on a failure. Three sequential helper programs
reconstruct all inputs using exact integer and rational arithmetic. Every
result file is regenerated under ignored `output/`; no cached report is an
input. The small saturated-kernel comparisons import the existing portable
kernel code from the enclosing primitive-window evidence. No private path,
external file or source download is needed. There is no reduced quick mode.

| Group | Exact scope |
| --- | --- |
| Span and content controls | 78624 complete-content identities; fixed-raw-precision supremum witnesses; the constrained two-row image; prefix-gcd correction; 540 signed/quinary checks; four certified convergent strict-ascent shadows. |
| Conductors | Twelve support chains, 689 CC and 722 ECE pivot identities, 250 globally pd single-C returns with full index, 66 signed/quinary controls; finite CRT realizers at moduli 5, 25 and 125 over 100, 500 and 2500 branches. |
| Paid first returns | 2868 short paid lifts, 280 long-C images, 61 large-target cases, 15360 arbitrary short preimages, 1176 long-C paid targets, 5292 arbitrary-preimage distortion comparisons and six growing-C controls. |
| First failures and controls | 168 signed/quinary short rows, 44 CC-E rows, the signed vanishing fixed point, both explicit control cycles, 41 delayed ternary boundary circuits, 270 signed/quinary boundary identities and two complete higher-delay witnesses. |

The long-C target minimization enumerates the finitely many breakpoints of
the exact one-dimensional convex objective. It is a complete canonical
minimum at a specified raw target, with the proved bounded distortion to
the entire kernel minimum. It is not an optimum over primitive directions.
Other finite examples carry no extremality claim.

All histories are actual finite integer histories or explicitly certified
eventually cyclic controls. Global formal H2 statements concern the indicated
formal tapes; their finite CRT realizers vary. No ordinary divergent source
or unbounded same-source quality is inferred. These are author checks,
without an independent verification warrant.
