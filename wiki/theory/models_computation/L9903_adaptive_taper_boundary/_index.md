---
name: theory/models_computation/L9903_adaptive_taper_boundary
desc: "Changing the parity-window length with binary height creates a nonvanishing taper correction."
tags: []
sources: []
id: L9903
statement: |
  Let p_t(x) be the odd indicator before the halt and zero afterwards, and
  W_L(x)=B sum_(t=0..L-1)(1-t/L)p_t(x), B>0. For n=2^H-1, H>=3,
  m=T(n)=3*2^(H-1)-1, L=2H and L'=2H+2, one has
  W_(L')(m)-W_L(m)>=B(H-2)(H-1)/(4H(H+1)), tending to B/4.
  Thus this adaptive-window correction is not uniformly O(B/L), even when
  restricted to the unit subsequence with H odd. This does not exclude
  all adaptive-window reserves.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T12:42:04Z
updated: 2026-10-28T16:52:31Z
---

# theory/models_computation/L9903_adaptive_taper_boundary

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9903_adaptive_taper_boundary/_proof|_proof]]: Author proof with exact integer compatibility and explicit scope.

***

The [proof](_proof.md) gives the complete author argument and its
exact scope.

**Standing: author-recorded, tier 0.** No independent examination or Lean
warrant is claimed. The result does not prove the Collatz conjecture.

## Verification

The [[research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/_index|shared exact evidence]]
recomputes the actual integer inputs and every required certificate.
Run from the repository root:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/main.py
```

The relevant components are `diagnostics`; `--part` selects one component.
The default and `--quick` both perform the full check. The verification
record is author-only: the mathematical reductions are in the proof,
and successful execution does not constitute independent review.

## Roadmap

No mathematical gap is asserted in this scoped result. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/_index|construction with additional profile information and all-input payment]]
remain open.
