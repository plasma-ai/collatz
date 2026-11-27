---
name: theory/g0_cycles/L2988_residue_circuit_affine_selector/_proof
desc: "Balanced two-prime residue circuits give paid affine exclusion criteria with exact packing, content and local-lift costs."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L2988_residue_circuit_affine_selector/_proof

***

## Residues and the integral circulation

Let \(x_i\) denote actual shortcut labels, with phase zero the root
\(m\). A prescribed forward window of \(h\) rows and \(k\) odd rows
has equation

\[
2^h x_{i+h}=3^k x_i+S_+.
\]

Its ordinary starting residue is \(R_2(i)=-3^{-k}S_+\pmod{2^h}\).
A past window of \(b\) rows and \(t\) odd rows has equation

\[
2^b x_i=3^t x_{i-b}+S_-,
\]

so \(R_3(i)=2^{-b}S_-\pmod{3^t}\). Zero precision means modulus one.
These are literal finite contexts, with any crossing of a cyclic seam
included. An edge indexed by \(i\) joins its two residues.

Suppose integers \(c_i\) sum to zero at every vertex on each side of
the bipartite multigraph. Then

\[
F(m)=\sum_i c_i x_i\equiv0\pmod{2^h},\qquad
F(m)\equiv0\pmod{3^t}.
\]

Every label is integral, so \(F(m)\in M\mathbb Z\), where
\(M=2^h3^t\). Oriented graph cycles have the required balance. A simple
cycle has coefficients \(\pm1\); subtracting two fundamental cycles
gives coefficients in \(\{-2,-1,0,1,2\}\). Repeated edges are retained
as separate phases, with their contributions added in the final form.

## Affine height and nonvanishing

Forward and backward rows give
\(x_i=\alpha_i m+\beta_i\) with denominators supported at two and three.
Clear these denominators exactly to write

\[
F(X)=\frac{aX+b}{d},\qquad a,b\in\mathbb Z,\quad d=2^u3^v>0.
\]

For a justified interval \(I=[l,H]\), affine convexity gives

\[
\sup_{X\in I}|F(X)|
=\frac{\max(|al+b|,|aH+b|)}d.
\]

If this is below \(M\), then \(F(m)\in M\mathbb Z\) forces
\(F(m)=0\). It is contradictory precisely when the selected form
cannot vanish at an allowed ordinary root. Sufficient exact tests are
\(a=0,b\ne0\), or \(a\ne0\) and \(-b/a\notin I\cap\mathbb Z\).
The zero polynomial is never a certificate. In norm notation, a nonzero
integer satisfies

\[
1\le |F|_\infty |F|_2 |F|_3\le |F|_\infty/M<1.
\]

Here \(|\cdot|_p=p^{-v_p(\cdot)}\). The denominator, coefficients,
root interval, support, and complete residue windows are all costs of
the certificate.

## Endpoint packing

Choose a finite phase set and any spanning forest; the order may depend
on the transported interval midpoint. Let \(F_0=0,F_1,\ldots,F_n\)
be its fundamental-cycle affine forms, and associate

\[
P_j=(F_j(l)/M,F_j(H)/M)\in\mathbb R^2.
\]

Two points in the same half-open unit square have coordinate differences
strictly below one. Their form difference therefore has absolute value
below \(M\) throughout \(I\). Apply the nonvanishing test above.

Alternatively, suppose three candidates in one square have noncollinear
affine coefficient vectors \((\alpha_j,\beta_j)\), where
\(F_j(X)=\alpha_jX+\beta_j\). The two differences from the first
candidate are linearly independent affine forms. Ordinarity and the
strict bounds would make both zero at \(m\); their nonzero coefficient
determinant makes this impossible. This alternative needs no individual
integer-root test.

Use grid translations \(0\) or \(1/2\) independently in each coordinate.
Two real numbers strictly less than \(1/2\) apart share a unit interval
in one of the two one-dimensional grids: crossing a boundary in both
would require distance at least \(1/2\). Consequently four grids detect
every pair with endpoint sup distance below \(1/2\). This is completeness
only inside the declared finite family. It proves no density, direction
distribution, or uniform existence theorem for closed sources.

## Primitive content with its changed modulus

For a nonzero polynomial numerator put

\[
g=\gcd(a,b)>0,\quad e=\gcd(g,dM),\quad
G(X)=(a/g)X+b/g,\quad N=dM/e.
\]

The assertion \(dM\mid gG(m)\) is equivalent to \(N\mid G(m)\),
by cancelling the greatest common divisor. Thus \(G(m)\) is an integer
divisible by \(N\), and its normalized height bound is exactly

\[
\frac{\max(|G(l)|,|G(H)|)}N
=\frac{\max(|F(l)|,|F(H)|)}M\frac eg.
\]

This is an integer polynomial at the ordinary root. It is not permission
to divide the graph's edge coefficients by \(g\), or to keep the old
modulus after cancelling its two-three part. Nonvanishing remains required.

## The complete local class

Let the union of all affine and divisor windows be contained in
\([L,R]\), with \(L\le0\le R\). Row starts are \(L,\ldots,R-1\);
the terminal label's parity is not an extra prescribed row. Let \(s\)
be the number of past odd rows and \(S_-\) their affine numerator. The
past condition is

\[
m\equiv2^L S_-\pmod{3^s},
\]

where \(2^L\) means the inverse of \(2^{-L}\) modulo \(3^s\). The
future rows give one class modulo \(2^R\). Chinese remaindering gives
one class

\[
m\equiv r\pmod Q,\qquad Q=2^R3^s,\qquad0\le r<Q.
\]

These conditions are also sufficient for integral labels of the specified
row parities in the finite window. Forwards, the aggregate condition
modulo \(2^R\) implies each successive division by two, and the odd
multiplier makes the incoming parity equal to the prescribed bit.
Backwards, an even inverse row is \(2x\); an odd inverse row is
\((2x-1)/3\), which is odd whenever integral. Reducing the aggregate
past condition successively modulo the remaining powers of three proves
each inverse division is integral. This proves necessity and sufficiency;
it does not assert positivity of every lift.

Every supported circuit form is therefore divisible by \(M\) on every
integer lift \(r+Qk\). In particular its quotient at \(k=0\) and
the difference of the quotients at \(k=1,0\) are integers. Hence

\[
\frac{F(r+Qk)}M=uk+v,\qquad
u=\frac{aQ}{dM}\in\mathbb Z,\quad
v=\frac{ar+b}{dM}\in\mathbb Z.
\]

The same reasoning applies to \(G/N\). Any compatible lift in the
paid interval satisfies every correct local divisibility criterion; a
strict bound can then force only a zero value. This is a limit on what
the local information alone can prove, not an obstruction to selecting
a source-conditioned window whose class misses its paid closed height.

## Clearing and native controls

For forcing \(c\), every constant term above is linear in \(c\).
Literal clearing \((x,c)\mapsto(qx,qc)\) multiplies each affine form by
\(q\). The reduced denominator \(q\) of a unit cyclic source is coprime
to six, so the two-three norm scales by \(q\), exactly the degree-one
cost. Keeping the constant term fixed would not be literal clearing.
For native multiplier five, replace every three by five, including the
past modulus and native norm. Signed forcing and negative labels are
retained in the evidence; the algebraic divisibility still holds and
nonzero ordinary values never have subunit native norm.
