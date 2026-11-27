---
name: theory/models_computation/L9546_injective_signed_gap_spectrum/evidence
desc: "Exact signed-coordinate injectivity checks and a translated suffix control with the original source budget retained."
tags: []
sources: []
created: 2026-10-28T05:32:03Z
updated: 2026-10-28T05:32:03Z
---

# theory/models_computation/L9546_injective_signed_gap_spectrum/evidence

[[theory/models_computation/L9546_injective_signed_gap_spectrum/_index|..]]

[[theory/models_computation/L9546_injective_signed_gap_spectrum/evidence/main.py|main.py]]: ...

***

From the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/L9546_injective_signed_gap_spectrum/evidence/main.py
```

For every word of lengths one through six, the checker enumerates all
signed digit choices, checks distinct residues and compares their support
against direct native replay at every source in one full period. All
arithmetic is integral. The Fourier product follows from the exposed proof,
without floating FFT tests.

For $S_4S_4$ and original source bound 45321, the checker computes 176
eligible prefix-image phases and verifies the suffix intersection empty.
Translating the normalized suffix residues by 420514 modulo 531441
produces a hit whose least original source is 19683. It also verifies
that 19683 is not a native survivor of $S_4S_4$. Thus the translated set
is an information control, not a proposed native realization. Translation
preserves Fourier magnitudes and cyclic spacing by the proof.

The only implementation dependency is the retained native helper under
`wiki/theory/models_computation/L9541_exact_guarded_composition_certificates/evidence/util/`.
Expected output is two successful checks, usually in a few seconds.
`--quick` restricts the complete word test to lengths through four and
keeps the exact split example. Failure exits nonzero under `python -O` too.
No independence hypothesis, limit theorem, or infinite hard floor is checked.
