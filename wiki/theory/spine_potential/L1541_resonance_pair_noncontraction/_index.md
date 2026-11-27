---
name: theory/spine_potential/L1541_resonance_pair_noncontraction
desc: |
  The exceptional pole pair is another depth-one inverse equation; its actual source rules out a uniform contraction fraction.
tags: []
sources: []
id: L1541
statement: |
  Use H, G, L and a,b,c from L1540, and put d=bc, q=a+b,
  C_*=c+64(a+d). If n+1=3^t u with t>=1 and 3 not dividing u,
  set r=2^{t+1}u-2 and z=(3r+2)/4. Then z is a positive
  depth-one integer and H(z)=C_*+ad H(r)+a^2 H(3r+2), in
  extended nonnegative values. For n_j=(3^{2j}-1)/4, j>=1,
  and H_2=G+LG+L^2G, the two-step pair contribution is
  E_j=aqc^{2j} and H_2(n_j)=C_*+E_j. Thus E_j/G(n_j) tends
  to infinity and E_j/H_2(n_j) tends to one. If all H(n_j)
  are finite, [ad H((4n_j-2)/3)+a^2 H(4n_j)]/H(n_j) also
  tends to one. Finiteness therefore cannot coexist with a uniform
  pair contraction fraction less than one on all depth-one targets.
status: proved
tier: 0
depends_on: [L1540]
created: 2026-10-26T06:20:00Z
updated: 2026-10-26T06:31:38Z
---

# theory/spine_potential/L1541_resonance_pair_noncontraction

[[theory/spine_potential/_index|..]]

[[theory/spine_potential/L1541_resonance_pair_noncontraction/_proof|_proof]]: Exact recombination and a source-specific family rule out uniform contraction of the exceptional pair.

***

**Dependency role.**
[[theory/spine_potential/L1540_strict_pole_green_classification/_index|L1540]]
defines H and supplies the exact nonnegative Green expansion used for
the finite lower sum and full-potential comparison.

**Standing.** Author-recorded at tier 0, without independent examination
or Lean verification. The complete algebra is in [_proof.md](_proof.md).
It also reduces the recurrence to depth-one arguments without omitting
any high-valuation remainder.

**Scope.** This refutes one uniform estimate for the specified source and
potential. It does not refute a nonuniform estimate of forcing and return
depths together, or the full potential bound in L1540. The
[[research/spine_potential/integer_flux/nested_resonance|nested-resonance
calculation]] explains why this pair arises in the proof attempt.

**How to verify.** Read the exact formulas for all j. The finite checks
also compare Green sums at correctly shifted truncation depths. Run from
the repository root:

```sh
uv run --no-sync python wiki/research/spine_potential/integer_flux/evidence/main.py
```

## Roadmap

The stated obstruction is proved at author standing. A nonuniform bound
on the complete actual integer inverse tree remains missing.
