---
name: theory/models_computation/source_elimination/L5487_fixed_excess_return
desc: "A literal relative return gives an unbounded separated-even merger family with fixed excess twelve and canonical rank payment."
tags: []
sources: []
id: L5487
statement: "Let T(n)=n/2 for even n and (3n+1)/2 for odd n. For every j>=0 and positive n congruent to 116251 modulo 531441 whose literal parity prefix is w_j=(OOOE)^j(OOE)^3O, set m=(524288n+369679)/531441. Then m is a positive odd integer, m<n, and its literal word u_j=O^12(OOEO)^j OOEOOOEOO E^8 satisfies T^(4j+10)(n)=T^(4j+29)(m). Its odd count exceeds that of w_j by exactly twelve. For rho(x)=(2/3)^v3(x_odd+1)(x_odd+1), rho(m)<rho(n)=n+1. Every j has infinitely many such n. If the literal source prefix additionally contains O immediately after w_j, no source rank through the meeting is below rho(n). Also 2^(4j) divides 11n+19, so the total word length is at most 2log2(11n+19)+39."
status: proved
tier: 0
depends_on: []
created: 2026-10-27T02:20:00Z
updated: 2026-10-27T02:29:44Z
---

# theory/models_computation/source_elimination/L5487_fixed_excess_return

[[theory/models_computation/source_elimination/_index|..]]

[[theory/models_computation/source_elimination/L5487_fixed_excess_return/_proof|_proof]]: Exact loop conjugacy, a literal terminal and an original ternary guard prove the fixed-excess family.

***

The [proof](_proof.md) is author-recorded at tier 0. The unbounded
parameter counts literal OOOE blocks before a changing meeting. A fixed
relative, rather than a fresh independent inverse tree at each meeting,
cancels those blocks. This is one complete guard family, not a catalogue
covering every positive source.

[[research/models_computation/recursive_source_guards/_relative_languages|The relative-language construction]]
explains the equal-odd cut and the exact complement of this family.
[[theory/models_computation/source_elimination/L5484_separated_even_reserve/_index|The separated-even barrier]]
is compatible with the result: the companion spends twelve extra odd
letters, beyond the original allowance on this ternary class.

[[research/models_computation/recursive_source_guards/evidence/_index|Executable evidence]]
checks the two affine identities, native paired gaps, and eighteen exact
CRT witnesses, including j=20. The infinite parameter statement follows
from the identities and literal guards in the proof, not the finite panel.

## Roadmap

The stated family and its finite threshold are closed at author standing.
The [same-source complement](_proof.md) still requires another guard or
relative; global fixed-original coverage remains open in the linked research.
