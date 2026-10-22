---
name: theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_proof
desc: |
  An elementary jump calculation gives the complete real annihilator
  of paired carry circulations. Rational rank gives finite lattice
  index; periodic binary words give integral input surjectivity.
tags: []
sources: []
created: 2026-10-21T11:55:37Z
updated: 2026-10-21T11:55:37Z
---

# theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_proof

Use the graphs and projections on the
[[theory/g2_divergence/L957_odd_multiplier_circulation_lattice/_index|statement card]].
A circulation has zero outgoing-minus-incoming balance at every vertex.
It may have negative entries. All vector spaces in the annihilator
argument are finite dimensional.

## Graphs, projections and a positive circulation

For `N=M` or `N=aM`, the two outgoing edges at vertex `r` lead to
`floor(r/2)` and `floor((r+N)/2)`. Repeated zero digits reach zero.
From zero, a word of length `t` reaches `floor(Np/2^t)` for a suitable
integer `0<=p<2^t`. When `2^t>=N`, every vertex occurs. Thus both
graphs are strongly connected.

The two incoming edges at vertex `r` are `2r` and `2r+1`. Hence
the all-one edge vector is a circulation. Each input edge has exactly
`a` preimages under `R -> floor(R/a)`, and each output edge has
exactly `a` under `R -> R mod 2M`. Its two projections are therefore
the same constant vector `a`.

The displayed vertex and edge projections commute with incidence.
For the input target, for example,

\[
 \left\lfloor\frac{\lfloor R/2\rfloor}{a}\right\rfloor
 =\left\lfloor\frac{\lfloor R/a\rfloor}{2}\right\rfloor.
 \tag{1}
\]

The output assertion follows because `M` is even and reduction by
`aM` changes the input bit as prescribed by the carry. Equivalently,
`floor(R/2) mod M = floor((R mod 2M)/2)`. Total edge count is preserved
by each projection, so the joint circulation image lies in `D`.

## The complete real annihilator

Let real edge costs `u_I,v_I` on `G_M` annihilate every projected
`H_(a,M)` circulation. A real edge cost on a connected directed graph
annihilates its circulation space exactly when it is a vertex gradient:
this is the row-space/kernel orthogonality for the incidence matrix.
Consequently there is a potential `w_r` such that

\[
 u_{\lfloor R/a\rfloor}+v_{R\bmod 2M}
 =w_{R\bmod aM}-w_{\lfloor R/2\rfloor}.
 \tag{2}
\]

Regard `u,v` as step functions `U,V` on the circle, constant on
intervals of length `1/(2M)`, and `w` as a step function `W` on
intervals of length `1/(aM)`. Equation (2) is precisely

\[
 U(x)+V(\{ax\})=W(\{2x\})-W(x),
 \tag{3}
\]

away from the partition endpoints. Braces denote fractional part.
We prove that there are step functions `G,H` on the mesh `1/M`
and a constant `c` with

\[
 U=G\circ2-G-c,\qquad V=H\circ2-H+c.
 \tag{4}
\]

This is proved here, not imported as a cohomology theorem.

Let `A_i,B_i` be the cyclic jumps of `U,V`, and let `Z_r` be the
cyclic jumps of `W`. Taking the jump of (3) at `R/(2aM)` gives

\[
 \mathbf1_{a\mid R} A_{R/a}+B_{R\bmod2M}
 =Z_{R\bmod aM}-\mathbf1_{2\mid R}Z_{R/2}.
 \tag{5}
\]

Indices on each jump array are cyclic with its stated length.
Fix `j modulo M`. Among `j,j+M,...,j+(a-1)M`, exactly one is
divisible by `a`, since `gcd(a,M)=1`. We show that `Z_r` has one
common value on the other `a-1` indices.

For any two of those indices `r,s`, choose lifts `R` of `r` and
`S` of `s` to `0,...,2aM-1` with `R=S modulo 2M`. Such lifts
exist: adding `aM`, which is `M modulo 2M`, switches the two
possibilities. Neither lift is divisible by `a`. Subtract (5).
If `j` is odd, both lifts are odd and it gives `Z_r=Z_s`.
If `j` is nonzero and even, it gives

\[
 Z_r-Z_s=Z_{R/2}-Z_{S/2}.                            \tag{6}
\]

The two half-indices are not divisible by `a` and have the same
residue `j' modulo M`, with `j'=j/2 modulo M/2`. Thus
`v_2(j')=v_2(j)-1`. Induction on this valuation proves equality
for every nonzero `j`. For `j=0`, select the common lifts to be
`M modulo 2M`; their halves have residue `M/2`, already covered.
This proves the assertion also at zero.

Call the common value `h_j`. For every `i modulo 2M`, one can
choose `R=i modulo 2M` not divisible by `a`. Equation (5) now says

\[
 B_i=h_{i\bmod M}-\mathbf1_{2\mid i}h_{i/2}.         \tag{7}
\]

Summing (7) and using `sum B_i=0` gives `sum h_j=0`. Hence there
is a periodic step function `H` on the mesh `1/M` with jumps
`h_j`. The jumps of `W-H\circ a` vanish except at multiples of
`1/M`; its remaining jumps sum to zero. Therefore
`W=G+H\circ a` for another step function `G` on that mesh, after
absorbing a constant in `G`.

Subtract the resulting coboundaries from (3). The residual functions
`U_0,V_0`, both on the mesh `1/(2M)`, satisfy
`U_0+V_0\circ a=0`. Every jump of `V_0` has a preimage under
multiplication by `a` outside that dyadic mesh. At such a point
`U_0` has no jump, so the jump of `V_0` is zero. Thus `V_0=c`
and `U_0=-c`, proving (4).

On a `G_M` circulation, the coboundaries in (4) sum to zero.
The only remaining relation between two circulations is equality
of their total edge counts. Conversely those coboundaries and that
length relation annihilate `D`. Equality of annihilators therefore
proves that the real joint image is all of `D` over the reals.
All matrices have integer entries, so the same rank holds over the
rationals. A full-rank subgroup of a free abelian lattice has finite
index: choose a rational basis from its integer generators and clear
the finitely many basis denominators. Hence the integral image has
finite index in `D`.

## Integral input surjectivity

Every integral circulation of `G_M` is an integer combination of
directed cycles. One direct proof adds enough copies of its positive
all-one circulation to make it nonnegative, decomposes the result
into directed cycles, and subtracts the added cycles.

A directed cycle with successive bits `e_0,...,e_(t-1)` has a
periodic real realization under `x -> (x+e)/2`. Its fixed starting
point is `x=p/(2^t-1)`, where `p=sum e_i 2^i`. For `0<x<1`, lift
each point of this periodic trajectory to the vertex
`r=floor(aM x)`. The next vertex is exactly

\[
 r'=\left\lfloor\frac{r+aM e}{2}\right\rfloor.      \tag{8}
\]

Its input projection is `floor(Mx)`, the original cycle vertex.
Indeed a nonconstant periodic bit word gives a point whose reduced
denominator is odd, so it lies on no dyadic partition boundary.
Iterating the fixed digits contracts the real interval by `2^-t`;
its only periodic window itinerary is therefore the stated one.
The orbit returns after the same `t` digits, so its edge-count
vector is an integral `H_(a,M)` circulation projecting to the
given cycle once, not to a multiple of it. The all-zero and
all-one cycles lift respectively to the self-loops at zero and
`aM-1`. These also handle the endpoints `x=0,1`.

This proves surjectivity onto the entire integral circulation
lattice and completes the claim. No nonnegative flow, positive
integer or Collatz itinerary was inferred from a signed flow here;
those additional requirements belong to the consuming construction.
