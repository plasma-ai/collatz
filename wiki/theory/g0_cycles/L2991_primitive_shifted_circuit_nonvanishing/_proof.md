---
name: theory/g0_cycles/L2991_primitive_shifted_circuit_nonvanishing/_proof
desc: "Two odd edges provide joint nonvanishing; even paths parameterize all preserving circulations and expose the transported divisors."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2991_primitive_shifted_circuit_nonvanishing/_proof

***

[[theory/g0_cycles/L2991_primitive_shifted_circuit_nonvanishing/_index|The claim states the hypotheses and scope]]. The proof is author-recorded.

## Primitive source and parity balance


Write the native shortcut rows as

\[
2x_{i+1}=(1+(\mu-1)b_i)x_i+c b_i,
\qquad b_i\in\{0,1\},
\]

where \(\mu,c\) is \((3,1)\) for the target. Take the actual
residue graph with left labels modulo \(2^h\), right labels modulo
\(\mu^t\), and \(h\ge1\). Let \(d_i\) be an integral
circulation, balanced at every left and right vertex. Put
\(M=2^h\mu^t\) and set

\[
F=\sum_i d_i x_i,\qquad
O=\sum_{b_i=1}d_i x_i,\qquad
F^+=\sum_i d_i x_{i+1}.
\]

Vertex balance gives \(F\) congruent to zero modulo each native prime
power; their coprimality gives \(M\mid F\). Each left vertex has a fixed
parity. Its balance implies
\(\sum_{b_i=1}d_i=0\), so the forcing term cancels exactly:

\[
2F^+=F+(\mu-1)O. \tag{1}
\]

Suppose the odd support consists of exactly two phases
\(p,q\), distinct modulo the primitive period, with coefficients \(+1,-1\). Then
\(O=x_p-x_q\). On a primitive ordinary cycle these labels are
distinct, since a repeated state in a deterministic map gives a shorter
period. Consequently \(F,F^+\) cannot both vanish. This does not
require their affine rows in the root to be linearly independent. A common
affine zero can instead be ruled out because it repeats a source phase.
The whole primitive source is part of this nonvanishing proof.

Both forms have degree one. For a rational test source of conductor \(q\),
literal clearing multiplies them by \(q\) and changes \(c\) by the same
factor. Equation \(1\) persists
with that changed forcing; a unit height bound must not be reused for the
cleared source. The proof also holds for the native negative and
multiplier-five controls, so quantitative exclusion must still distinguish
the positive unit target.

## The lost prime is real

The two odd edges share a left vertex: at every odd left vertex, only
these two possible coefficients can cancel its boundary. If
their right residues are \(v_p,v_q\), then

\[
M\mid F,\qquad
M_O=2^h\gcd(\mu^t,v_p-v_q)\mid O,
\]

and \(1\) certifies only

\[
M_+=\gcd\left(M/2,\frac{\mu-1}{2}M_O\right)\mid F^+.
\tag{2}
\]

For \(\mu=3\) this is
\(M_+=2^{h-1}3^d\), where
\(d=\min(t,v_3(v_p-v_q))\). If \(d<t\), every compatible
ordinary lift has \(v_3(O)=d\), hence \(v_3(F^+)=d\) exactly.
Adding any all-even circulation cannot restore the lost three-adic
precision: it changes \(F^+\) by an element of \((M/2)\mathbb Z\).
The analogous statement holds at the native prime five.

If an independently justified interval contains the ordinary root and
the actual affine rows satisfy \(|F(X)|<M\) and \(|F^+(X)|<M_+\)
throughout it, their divisibility forces both values at that root to
vanish. Joint nonvanishing contradicts this. All phases and both seams
used to obtain the rows and congruences must belong to this same source.

An exact closed control is the native \(3x-1\) shortcut cycle

\[
(17,25,37,55,82,41,61,91,136,68,34).
\]

At \(h=2,t=1\), take coefficients \(+1,-1,+1,-1\) on phases
\(0,1,8,9\). They balance modulo four and modulo three. Then

\[
M=12,\quad F=60,\quad O=-8,\quad F^+=22,
\quad M_O=4,\quad M_+=2.
\]

Thus preservation of the three-part of \(M\) is false, even on a
closed native source. Its ordinary nonzero norms remain at least one.

## A basis that preserves the nonvanishing certificate

Fix an odd left vertex and two of its incident odd edges \(p,q\).
Let \(v_p,v_q\) be their right endpoints. A circulation whose entire
odd part is these two edges exists if and only if \(v_p,v_q\) lie
in the same connected component of the graph consisting of even edges.
This subgraph retains every right vertex, including isolated vertices.

Necessity follows by summing the boundary of the required even flow over
each component. For sufficiency, orient an even path from \(v_p\) to
\(v_q\) and add it to the odd edge difference; its boundary cancels
the latter's. The empty path is allowed when the right endpoints agree.
For a fixed connecting path, every other integral solution is that path
plus an integral circulation of the even subgraph. A spanning forest and
its fundamental cycles therefore describe this entire class. Adding any
such even circulation leaves \(O\) unchanged and preserves joint
nonvanishing. This characterizes the class; it is not a claim that every
source graph contains a useful member.

For the unit target and paid interval \(I=[l,H]\), simultaneous
strict graph-divisor bounds require, at both endpoints \(X=l,H\),

\[
F(X)\in(-M,M)\cap(-2O(X)-2M_+,-2O(X)+2M_+).
\tag{3}
\]

The intersection is nonempty only if

\[
|O(X)|<M/2+M_+. \tag{4}
\]

This restriction holds for every even-flow adjustment, regardless of its
coefficient size. Conversely, \(4\) makes the two real intervals intersect;
it does not put the required affine endpoint vector in the even-flow
image lattice. That lattice membership and its paid height are still
selection problems.

## Complete local divisors are paid separately

For the complete context window, compute its ordinary root class
\(r+Q\mathbb Z\), where \(Q=2^R\mu^s\). If the affine row is
\(P(X)=aX+b\), its full integer image on that class is

\[
P(r)+aQ\mathbb Z.
\]

When these two coordinates are integral, their gcd is the largest common
integer divisor of the image. Its \(2,\mu\)-part gives the largest
native-prime divisor justified on this whole class. This also detects
extra powers that \(2\) alone misses. A zero affine form is recorded as
zero and contributes no nonvanishing. All affine denominators and the
complete \(Q\) belong to the charge. No source numerator or evaluation
at \(S/D\) is used to choose the divisor or coefficients.
