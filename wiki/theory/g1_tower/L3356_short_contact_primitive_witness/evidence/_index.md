---
name: theory/g1_tower/L3356_short_contact_primitive_witness/evidence
desc: "Full integer replay, exact restricted quotients and finite modular support-rank checks with actual controls."
tags: []
sources: []
created: 2026-10-27T13:06:38Z
updated: 2026-10-27T13:15:33Z
---

# theory/g1_tower/L3356_short_contact_primitive_witness/evidence

[[theory/g1_tower/L3356_short_contact_primitive_witness/_index|..]]

[[theory/g1_tower/L3356_short_contact_primitive_witness/evidence/main.py|main.py]]: ...

***

Run `uv run --no-sync python -O wiki/theory/g1_tower/L3356_short_contact_primitive_witness/evidence/main.py`.
The full check takes about twenty seconds and uses python-flint for exact kernels and rational matrices. `--quick` retains the entire n=181 witness, its quotient recomputation and all three actual controls, while omitting n=485 and the larger modular rank grid.

`assets/short_contact_n181.json` contains the full parity prefix, complete source coefficients, 182 integer polynomial coefficients, both raw endpoint values, full odd content, normalized endpoint values and the exact rational norm and price. `util/replay.py` regenerates and checks these quantities using only integers, fractions and gcd; no lattice output or cached verdict is trusted.

The full driver independently computes the complete quotient at (n,N)=(181,289) and (485,776), checking image rank two and a strict rational paid margin. At N=floor(9n/5), modular rank over the prime 65521 proves rational independence of anchor, end-aligned and thirty-before-exit supports at stages 20,24,28,32,40,60. It also checks all long-run points at stages 20,24,28,32,40, with support sizes 60,330,648,1014,1890. No later-stage rank is inferred.

The actual controls use full source and bank for seed 27 at a=3, eta=1; seed 7 at a=5, eta=1; and seed 17 at a=3, eta=-1. Each must avoid a strict exclusion.

`util/kernel.py` implements saturation at two, restricted images and real quotient metrics, loading L3353's retained core by a relative path. Other helpers support the linked L3355, L3357 and L3358 evidence. All checks remain active under `python -O`; displayed logarithms never decide a mathematical inequality.
