---
name: theory/g0_cycles/L2915_integral_rotation_carry_expansion/_proof
desc: "Literal integer conjugacy, its essential division-count guard, distinctness, and the exact nested-carry obstruction."
tags: []
sources: []
created: 2026-10-26T00:00:00Z
updated: 2026-10-26T00:00:00Z
---

# theory/g0_cycles/L2915_integral_rotation_carry_expansion/_proof

Use the [claim's](_index.md) notation. Every assertion of integrality
below concerns ordinary integers.

## The integral expansion

For one return write h for the source, y for the target, l for the
old landing, q=k-1 and s=r+2. A closed source cannot land at one,
so l>=3. The literal equations give

\[
 h=(2^{q+2}l-5)/9,\qquad l+1=2^st,\qquad
 y+1=4\,3^{s-2}t.                                             \tag{1}
\]

The terminal hole has exponent one, so t is a positive ordinary
integer. Every departing W source is three modulo eight. Thus in a
closed W source, y is also three modulo eight and t is odd.
An unclosed W path may have even t.

Define

\[
 Z=9(h+1)/4,\quad X=Z-1=(9h+5)/4=2^ql,
 \quad Y=X+2^q=2^{q+s}t,\quad Z'=9(y+1)/4=3^st.                \tag{2}
\]

The source Z is an odd multiple of nine and v2(X)=q. All four
coordinates lie in I_H=[3b,6b). Indeed the hole bounds imply
3b<X<=(9/2)b-1, and Y=X(1+1/l)<6b because l>=3.
The corresponding bounds for Z,Z' are immediate.

On I_H use F_H(u)=3u/2 below 4b and F_H(u)=3u/4 at or
above 4b. Its real logarithmic coordinate is rotation by log(3/2)
modulo log2. Integrality is a separate assertion, proved as follows.
For j=0,...,s let e_j be the unique integer such that
u_j=3^jY/2^e_j lies in I_H. The interval has ratio two,
e_0=0, and each increment is one or two. Since Z' lies in I_H,
(2) gives e_s=q+s. Hence

\[
                    u_j=3^j2^{q+s-e_j}t
\]

is integral for every j. Exactly q of the s increments are two.
When t is odd, every u_j with j<s is even and Z' is the first
odd endpoint. The initial row is precisely

\[
                 C_q(Z)=Z-1+\operatorname{lowbit}(Z-1).
\]

This retains its actual integer carry 2^q-1, rather than replacing
it by a formal bounded-carry row.

## Guarded converse

The ordinary hole boundary with residue three modulo eight is exactly

\[
 J'_H=\{Z\text{ an odd multiple of nine}:
                   3b+3/2\le Z\le9b/2\}.
\]

Start there, put q=v2(Z-1), apply C_q, and follow integral F_H
rows to the first odd endpoint Z' in J'_H. Suppose s>=2, exactly
q rows divide by four, and l=(Z-1)/2^q>=3. The total denominator
exponent is s+q. Thus Y=2^{s+q}t with t odd and Z'=3^st.
Consequently l=2^st-1, and (1) reconstructs h and y.
Starting from h, the first two odd steps have exact exponents 1,q+1.
They land at l, followed by s-2 exponent-one steps ending at y.
Those old states increase and end below 2b. No earlier one is a
hole, since its next iterate is still below 2b. The first top state
lies in [2b,3b). This is precisely the literal W(q+1,s-2) return.

The division-count guard is essential. At H=7 the integral segment

\[
                405\xrightarrow{C_2}408
                   \xrightarrow{U}612\xrightarrow{D}459
\]

has both odd endpoints in J'_H, but only one D row. Its physical
source is h=179, whose first states are 179,269,101, not a return
to the abstract target 203. The larger graph obtained by omitting
the count guard is not the claimed conjugate graph.

## Distinct endpoints and complete contexts

In a primitive ordinary closed W source, the expanded graph is
deterministic. Even vertices use their unique F_H row, when that
row is integral. Odd vertices use their uniquely determined carry.
Each bulk segment stops at its first odd vertex. If two different
segments shared a bulk vertex, their deterministic tails would
reach the same physical hole, contradicting primitive return order.
A single bulk segment cannot repeat a vertex, since 3^a is never
a positive power of two. Odd boundary vertices cannot equal even
interior vertices. All expanded vertices are therefore distinct.

Each physical return has s odd steps and expands to s+1 edges.
Thus N=K+n and K<N<=3K/2. For two equal complete contexts,
subtract their exact affine equations. A context with J homogeneous
rows and total division exponent E gives

\[
                    2^E(v-v')=3^J(u-u').                       \tag{3}
\]

Distinct ordinary endpoints force a nonzero terminal difference
divisible by 3^J. Every q label is part of a complete context;
a bare undecorated carry symbol does not determine its translation.
Carries are separated by at least two bulk rows, so a length-L
context contains at least floor(2L/3) homogeneous rows.
Writing p_H(L) for the complete-context count in this one cycle,
a sufficient contradiction would be

\[
                  p_H(L)<N,\qquad3^{\lfloor2L/3\rfloor}>3b.  \tag{4}
\]

No sufficiently strong bound on p_H(L) is proved. The W-family
size argument in
[[theory/g0_cycles/L2912_fixed_division_path_bound/_index|L2912]]
gives b<2^14 K^23 with its qualified L328 input. This supplies
a polynomial range for (4), not its missing language estimate.

## The precise failure of a carry-order argument

The carry interval [X,X+lowbit(X)] is dyadic. Such intervals
have disjoint interiors or nest, but their right endpoints need
not preserve the order of their left endpoints. At H=19 two
actual ordinary unclosed returns are

\[
 W(7,8):786403\longmapsto708587,\qquad
 W(2,0):786427\longmapsto884731.
\]

Their intervals are [1769408,1769472] and [1769462,1769464].
The second lies strictly inside the first. Both have odd t; even
their four-hole set satisfies 4min(h)-3max(h)=180155>0.
They refute pathwise monotone carry order, not ordinary closure.

Following an inner path below an outer homogeneous guide does
not give monotone gap descent either. Write its gap as d=u-z
and suppose the guide has v2(u)>v2(d+1) at an odd inner z.
Then v2(z-1)=v2(d+1), and the inner reset changes the gap to
d+1-lowbit(d+1). Shared bulk rows multiply it by 3/2 or 3/4.
The same ordinary example begins with

\[
                      8\xrightarrow{U}12
                       \xrightarrow{D}9
                       \xrightarrow{\text{inner reset}}8.
\]

This is the negative-reset form of the 3x-1 cycle through five.
The positive inner path later leaves the W domain; no positive
cycle is asserted. The guide has only finitely many powers of two.
The unresolved interaction is what happens when that clock expires
or the guides lie on opposite sides of the normalization cut.
Neither laminarity nor monotone shadow descent controls it.

The evidence also reconstructs the ordinary H14 path
27299 to 29159, whose bulk word is UDDUDUD and t=30 is even,
and both full words W(12,17),W(14,20) of the rational H18
control. Every bulk vertex of that control remains nonintegral.
It supplies no ordinary spacing in (3). The 3x-1 and 5x+1
ordinary cycle controls are checked separately. No universal
acyclicity or strictly weaker keystone claim follows here.
