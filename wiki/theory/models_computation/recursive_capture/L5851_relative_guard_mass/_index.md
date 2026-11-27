---
name: theory/models_computation/recursive_capture/L5851_relative_guard_mass
desc: "Inverse guard mass depends on the excess ternary count, and retracing defeats an unconditioned decay estimate."
tags: []
sources: []
id: L5851
statement: |
  On nonnegative integers define S by o(x)=(3x+1)/2 for odd x,
  u(x)=3x/4 for x=0 mod 4, and p(x)=(x-2)/4 for x=2 mod 4.
  Inverse letters are P(x)=4x+2, U(x)=4x/3 when 3 divides x,
  and V(x)=(2x-1)/3 when x=2 mod 3. Words are chronological;
  affine evaluations outside literal guards use these same formulas.
  Let f,W be finite words in o,u,p, with a_f,a_W their counts
  of o/u letters and sigma_f the slope of f. The guard
  f(zeta)=W(0) mod 3^a_W has Haar measure either zero or
  3^(-(a_W-a_f)) if a_W>a_f, and either zero or one otherwise.
  For every t>=0, f=o^t and G=V^t U V give endpoint (8n-3)/9
  on exactly zeta=6 mod 9. Their slope is 8/9 and a_W=t+2>a_f=t.
  Thus the union of strictly paying guards with a_W>a_f at prefix
  o^t has measure at least 1/9, and is not O(sigma_f^(-theta))
  for any theta>0. This conclusion concerns the unreduced language.
status: proved
tier: 0
depends_on: []
created: 2026-10-28T01:47:14Z
updated: 2026-10-28T01:47:14Z
---

# theory/models_computation/recursive_capture/L5851_relative_guard_mass

[[theory/models_computation/recursive_capture/_index|..]]

[[theory/models_computation/recursive_capture/L5851_relative_guard_mass/_proof|_proof]]: Exact argument and scope for L5851.

[[theory/models_computation/recursive_capture/L5851_relative_guard_mass/evidence/_index|evidence/]]: Executable author checks for L5851.

***

The [proof](_proof.md) records the exact hypotheses, integer guards
and scope of this result. Standing is author-recorded, tier 0.

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/models_computation/recursive_capture/L5851_relative_guard_mass/evidence/main.py
```

[[research/basin_section_rigidity/stateful_descent/recursive_capture/_index|The recursive-capture sketch states how this result is used and what remains open]].

## Roadmap

The stated result has no remaining author proof gap. Universal
coverage and outer termination are separate open obligations.
