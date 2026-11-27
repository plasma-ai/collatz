---
name: theory/models_computation/L5201_compensated_carry_reassembly/_proof
desc: "Subtracting the old and new tile equations gives the exact compensation rule; terminal carry signatures recover original labels."
tags: []
sources: []
created: 2026-10-26T12:16:17Z
updated: 2026-10-26T12:16:17Z
---

# theory/models_computation/L5201_compensated_carry_reassembly/_proof

Use [[theory/models_computation/L5200_finite_carry_cylinder/_index|L5200's finite diagram and reconstruction]],
with the selector convention on
[[theory/models_computation/L5201_compensated_carry_reassembly/_index|L5201]].
The copied fields have a uniform zero top. The chosen bottom carry is
exactly s times the new parity.

For a tile at (t,j), put u=t+j. Its input and output digits are
A_(phi(u))(j) and A_(phi(u))(j-1), respectively. Its incoming carry for
j>=1 is D_(phi(u))(j); its outgoing carry is D_(phi(u+1))(j+1).
The old tile on antidiagonal phi(u) has multiplier
1+(m-1)e_(phi(u)-j) and outgoing carry D_(phi(u)+1)(j+1).
Subtracting its known equality from the new equality gives exactly

    (m-1)(e_(phi(u-j))-e_(phi(u)-j))A_(phi(u))(j)
      =2(D_(phi(u+1))(j+1)-D_(phi(u)+1)(j+1)).

At j=0 the lower output digit is zero. Its equation is
2D_(phi(u+1))(1)=(m+s)e_(phi(u)). Thus the displayed conditions
are necessary and sufficient for every tile, including the bottom.
L5200 then gives a literal nonnegative integer cycle with these carries.

It is sufficient to match outgoing carries separately and keep each active
multiplier. Separate matching is stronger than the local equation:
for m=3 a parity change can compensate an outgoing carry change of one.
This local observation makes no assertion about whether a complete cyclic
reassembly with such compensation exists on a given source.

Now specialize to a positive 3x+1 source. No old D_u is identically zero,
since the reconstruction in L5200 would give n_u=0. If the output cycle
contained zero, determinism and T(0)=0 would make the entire output zero.
Its unique carries would all be zero, contradicting the selected nonzero
chains. The output is therefore positive.

The incoming chains of the literal terminal cycle are

    D_at_2=(2,0,0,...),       D_at_1=(0,1,0,0,...).

For any source with D_u=D_at_2 the reconstruction gives n_u=2.
For D_u=D_at_1, its first entry is c_(u-1,1)=2e_(u-1)=0,
so a_(u-1)=1 and the reconstruction gives n_u=1.
A positive source containing either label is the terminal orbit,
because an orbit of a deterministic map is fixed by one of its labels.
Hence a nonterminal source contains neither chain.

If a valid output were terminal, uniqueness of its carries would require
exactly these chains, which could not have been selected from the source.
It is therefore nonterminal. This step uses both the unit first-carry
relation and the actual zero high boundary; no quotient interpretation
or untouched row is used.
