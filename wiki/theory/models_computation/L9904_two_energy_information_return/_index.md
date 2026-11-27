---
name: theory/models_computation/L9904_two_energy_information_return
desc: "Two literal even-exit paths return all local data and both profile energies, excluding every recovery of that observation."
tags: []
sources: []
id: L9904
statement: |
  Let f=(q,H,v2(n),v2(n+1),v2(n+10)) use L9883's terminal machine,
  and let Q_p=sum_(h>=2) h^p P_h(n)^2 use L9893's complete signed
  width-one profile, aligned at the most significant end. On even
  positive ternary units let J(n)=E(n/2), with E the exact odd-run exit.
  The literal paths 27310706 -> 20483030 -> 23043410 and
  370208114 -> 277656086 -> 312363098 each return F0=(f,Q0,Q1),
  with odd-run clocks 1,2 and five native steps. Consequently no
  real-valued function of F0, nor fixed finite lexicographic tuple of
  such functions, strictly decreases on every J edge. The endpoint
  Q2 values differ in both paths, so this exclusion does not include Q2.
status: proved
tier: 0
depends_on: [L9883, L9893]
created: 2026-10-28T16:40:00Z
updated: 2026-10-28T16:52:31Z
---

# theory/models_computation/L9904_two_energy_information_return

[[theory/models_computation/_index|..]]

[[theory/models_computation/L9904_two_energy_information_return/_proof|_proof]]: Actual returned observations give a coefficient-independent contradiction to strict descent.

***

The [proof](_proof.md) gives actual positive-integer paths, not independently
realizable feature assignments. The returns exclude arbitrary nonlinear
recovery; they are not integer cycles and do not refute Collatz.

**Standing: author-recorded, tier 0.** No independent review or Lean
warrant is claimed.

## Verification

From the repository root, run the exact `returns` component:

```sh
uv run --no-sync python wiki/research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/main.py --part returns
```

It recomputes every native guard and observation, including both stated
paths and seventeen further returns. It uses retained exact inputs and
integer arithmetic, with no optimizer. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/evidence/_index|evidence contract]]
states the complete coverage and limitations.

## Roadmap

The scoped exclusion is complete at author standing. The
[[research/models_computation/nonlinear_divisibility_reserves/joint_energies/information_refinements|Q2 and adjacent-profile repairs]]
use additional information and remain open as global constructions.
