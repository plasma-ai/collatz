---
name: theory/spine_potential/L11962_fourier_absolute_norm_obstructions
desc: "Primitive fixed-block sup-norm contraction and complete absolute Fourier control lose the arithmetic needed by a fixed positive source."
tags: []
sources: []
id: L11962
statement: |
  Fix q>0, z=3^q, a=(1+z)/2, p=z/(1+z), and
  f_n(x)=z^o_n(x)/a^n on Z/(2^n), with mean one. Let
  phi_n(k)=2^(-n)sum_x f_n(x)exp(-2 pi i kx/2^n).
  Then phi_n(k)=(1-p)phi_(n-1)(k)+p exp(2 pi i k3^(-1)/2^n)
  phi_(n-1)(k3^(-1)), with inverses and frequencies at the indicated moduli.
  For every fixed block length b, the supremum over n and primitive k
  of this b-step operator's infinity norm is one; no uniform contraction
  factor below one acts on arbitrary incoming coefficient vectors.
  For any fixed finite positive probability h with an atom of mass w,
  write H_n(k)=sum_x h(x)exp(2 pi i kx/2^n). Then
  sum_k |phi_n(k)H_n(k)| >= w(2z/(1+z))^n.
  Multiplication by kappa^n=(a/2^q)^n makes this lower bound
  w(3/2)^(qn), which diverges. These norm statements do not refute FF.
status: proved
tier: 0
lean: Collatz.L11962.claim
depends_on: []
created: 2026-10-29T07:10:00Z
updated: 2026-12-01T19:17:33Z
---

# theory/spine_potential/L11962_fourier_absolute_norm_obstructions

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L11962_fourier_absolute_norm_obstructions/_proof|_proof]]: Complete author argument for L11962 at its stated scope.

***

**Standing.** Proved, author tier 0. The declaration named in the `lean:`
field, `Collatz.L11962.claim`, exists in the Lean corpus and passes the axiom
audit (propext, Classical.choice, Quot.sound; no sorry, no native_decide). No
`Fidelity.lean` pins and no independent whole-statement fidelity audit of that
declaration are retained, and no independent review is claimed, so the tier
stays as recorded.

The complete argument is [[theory/spine_potential/L11962_fourier_absolute_norm_obstructions/_proof|the author proof]].

**Significance.** [[research/spine_potential/late_source_green/band_renewal/_index|The complete band-renewal sketch]] locates this claim, its controls, and the remaining global comparison. The same atom gives a lower bound for the sum itself: [[research/g1_tower/mixed_mass_past_bit_length/_index|on the interval `[-2^h, -1]` the start `-1` alone makes the sum of `z^(o_n)` over `2^h` consecutive starts exceed its free-letter value by the factor `(2z/(1+z))^n / 2^h`]], so a bound that holds for every such interval stops at `n = h / log2(2z/(1+z))`.

**How to verify.** Read the argument and [[research/spine_potential/late_source_green/band_renewal/evidence/_index|the exact evidence scope]], then run:

```sh
uv run --no-sync python wiki/research/spine_potential/late_source_green/band_renewal/evidence/main.py
```

## Roadmap

The stated claim is resolved at author standing. [[theory/spine_potential/L11958_uniform_band_future_comparison/_index|The global actual-future comparison]] and the adaptive cut supplier remain open.
