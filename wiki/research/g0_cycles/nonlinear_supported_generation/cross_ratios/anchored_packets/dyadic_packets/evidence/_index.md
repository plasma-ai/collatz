---
name: research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence
desc: "Self-contained exact packet, conductor, support and control witnesses, with full bounded clock enumeration and integer descent checks."
tags: []
sources: []
created: 2026-10-28T17:30:58Z
updated: 2026-10-28T17:30:58Z
---

# research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/_index|..]]

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence/main.py|main.py]]: ...

[[research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence/produce.py|produce.py]]: ...

***

The deterministic `main.py` checks L9111 and L9112, using only embedded
integer starts and exponent words. It reconstructs ordinary windows,
their prime-support failures, native and signed controls, exact affine
maximum certificates, the rational bounded-half obstruction, the
primitive doubled native witness, all stated changed-clock parameters,
and descent of all odd integers below 25944094. Arithmetic uses Python
integers and fractions. All guards remain active under `python -O`.

Run from the repository root:

    uv run --no-sync python -O wiki/research/g0_cycles/nonlinear_supported_generation/cross_ratios/anchored_packets/dyadic_packets/evidence/main.py

Default and `--quick` perform the same complete check, normally in less
than a minute. Output under `output/` is disposable. The written proofs
supply the finite-to-universal reductions within the stated domains.
No external height premise, private scratch, universal source-cover
theorem, or independent verification is assumed.
