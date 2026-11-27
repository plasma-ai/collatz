---
name: theory/models_computation/L9244_phase_correct_capture_clocks
title: "Phase-correct clocks and the limits of formal absorption"
desc: "The literal index map is conjugate to the shortcut microclock after a phase correction; convergent pairs need not absorb formally."
tags: []
sources: []
id: "L9244"
statement: "For the literal S map o(x)=(3x+1)/2 on odd x, u(x)=3x/4 on x=0 mod4, p(x)=(x-2)/4 on x=2 mod4, split even letters into two binary microsteps with phase p as in the table below. F_p(x)=3x+3-p conjugates these microsteps to Tprime(y)=3y/2 on even y and (y+1)/2 on odd y. At a complete S word of binary count b, Tprime^(b+1)(2x+2)=3(S^w(x)+1). Formal absorption of a relative state y_v=3^k y_u+d implies equality, but is not necessary for convergence or synchronous equality: starts 10 and 90 first meet at time 20, at 3, with k=1,d=-6 and never formally absorb."
status: "proved"
tier: 0
depends_on: []
created: 2026-10-28T11:10:00Z
updated: 2026-10-28T11:10:51Z
---

# Phase-correct clocks and the limits of formal absorption

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9244_phase_correct_capture_clocks/_proof|_proof]]: The literal index map is conjugate to the shortcut microclock after a phase correction; convergent pairs need not absorb formally.

***

The extra phase and initial step are necessary. For example, \(p(2)=0\),
whereas \(T'^2(6)=5\), not \(2\).

| Phase | Parity of \(x\) | Next value and phase |
| --- | --- | --- |
| 0 | even | \((x/2,1)\) |
| 0 | odd | \(((3x+1)/2,0)\) |
| 1 | even | \((3x/2,0)\) |
| 1 | odd | \(((x-1)/2,0)\) |

The [[research/cofactor_approximation/donor_extensions/clocks|clock account]]
distinguishes formal absorption, synchronous equality, and arbitrary-clock
meeting. Only the last is needed when a smaller ordinary donor is known to
converge. A formal affine identity is a stronger sufficient certificate.


**Standing.** Author-recorded proof, tier 0. No independent review or formal
verification is claimed. Finite executable checks do not certify the
infinite argument or universal convergence.

## How to verify

Read [_proof.md](_proof.md). The
[[research/cofactor_approximation/donor_extensions/evidence/_index|donor-extension evidence]] replays the stated
finite examples and identities, using actual cofactor residues and exact
affine equalities. From the repository root:

```sh
uv run --no-sync python wiki/research/cofactor_approximation/donor_extensions/evidence/main.py
```

## Roadmap

The conjugacy and counterexample are complete at author scope. The [[research/cofactor_approximation/_index|whole capture sketch]] still requires a paying encounter for each actual original.
