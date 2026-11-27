---
name: theory/g0_cycles/L11643_unsaturated_certificate
desc: "An exact divisibility criterion for target identities in the unsaturated dyadic source module, distinct from equality after evaluation."
tags: []
sources: []
id: L11643
statement: |
  Put R=Z[1/2]. For nonzero odd integers D,F and integers C,N,G,
  let M=(R xi + R 1)/(D xi-C 1) and g=gcd(abs(D),abs(F)).
  There exists eta=alpha xi+beta 1 in M with F eta=NG 1 if and
  only if (F/g) divides NG and gcd(C,g) divides NG/(F/g).
  The torsion submodule has order abs(gcd(D,C)); evaluation
  xi -> C/D kills exactly that torsion. If C=Dm for an integer m,
  the certificate criterion reduces to F|NG, and if gcd(N,F)=1
  it reduces to F|G. Literal equality of an evaluated source-derived
  seed and a target need not be an identity in M: the 3x-1 cycle
  (17,25,37,55,41,61,91), with D=-139 and signed row constant
  C=-2363, supplies eta=(5xi-5)/16, evaluated as 5,
  whose period-two target relation eta=5 is not an identity in M.
status: proved
tier: 0
depends_on: []
created: 2026-10-29T03:56:06Z
updated: 2026-10-29T04:06:58Z
---

# theory/g0_cycles/L11643_unsaturated_certificate

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L11643_unsaturated_certificate/_proof|_proof]]: The exact dyadic module criterion, torsion under evaluation, and the scope of determinant-based transfer.

***

**Standing.** Author-recorded proof, tier 0. No independent examination or
Lean warrant is claimed. The [[theory/g0_cycles/L11643_unsaturated_certificate/_proof|proof]]
includes both divisibility directions and the explicit torsion control.

This is a theorem about one specified module. It is not a necessity theorem
for all source-dependent word constructions. In particular, evaluation at
an actual rational or integer source can prove equalities not present in
the unsaturated module. The
[[research/g0_cycles/nonaffine_words/source_coupling/_index|ordinary source-coupling sketch]]
keeps the missing coverage implications separate from this criterion.

**Verification.** The arithmetic controls are reconstructed by
`uv run --no-sync python -O wiki/research/g0_cycles/nonaffine_words/source_coupling/evidence/main.py`.
The general module argument is written in the proof, not inferred from a
finite test.

## Roadmap

The stated criterion is complete at author standing. Its application does
not supply a target word or close ordinary source coverage.
