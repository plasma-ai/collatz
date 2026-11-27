---
name: theory/spine_potential/L1541_resonance_pair_noncontraction/_proof
desc: |
  Exact recombination and a source-specific family rule out uniform contraction of the exceptional pair.
tags: []
sources: []
created: 2026-10-26T06:20:00Z
updated: 2026-10-26T06:20:00Z
---

# theory/spine_potential/L1541_resonance_pair_noncontraction/_proof

***

Use H and its exact Green source from [[theory/spine_potential/L1540_strict_pole_green_classification/_index|L1540]], whose nonnegative expansion supplies the finite lower sums below.

Use

\[
a=9/25,\quad b=63/100,\quad c=59/20,\quad
d=bc=3717/2000,\quad q=a+b=99/100.
\]

The conclusions below concern the specified potential and source. They do
not establish an arbitrary-zero bound.

## The exceptional pair collapses exactly

The elementary equations, valid in extended nonnegative values, are

\[
H(x)=64+aH(2x)\quad(x\not\equiv2\pmod3),
\]

\[
H(x)=c^{v_3(x+1)}+aH(2x)+dH((2x-1)/3)
\quad(x\equiv2\pmod3).
\tag{1}
\]

Put \(P(r)=dH(r)+aH(3r+2)\). For an exceptional argument

\[
r=R(n)=2^{t+1}u-2,\qquad n+1=3^t u,\quad t\ge1,
\]

one has \(r\equiv2\pmod4\) and \(r\not\equiv1\pmod3\). Thus

\[
v=r/2\text{ is odd and }v\not\equiv2\pmod3,
\quad z=\frac{3r+2}{4}=\frac{3v+1}{2}\in\mathbb N_{>0},
\quad v_3(z+1)=1.
\]

Both \(v\) and \(3v+1\) obey the nongated equation in (1). They are
the odd and even preimages of \(z\). Therefore

\[
\begin{aligned}
H(z)
&=c+aH(3v+1)+dH(v)\\
&=c+64(a+d)+a^2H(3r+2)+adH(r)\\
&=C+aP(r),
\qquad C:=c+64(a+d)=72467/500.
\end{aligned}
\tag{2}
\]

This equality uses no subtraction of infinite quantities. The correlation
of the two exceptional arguments is exactly the correlation between the
two integer preimages of one depth-one target.

For the original \(n\),

\[
z=3\cdot2^{t-1}u-1=I^{t-1}(n),\qquad I(x)=(2x-1)/3.
\]

In particular, when \(t=1\), \(z=n\). The last-zero recurrence then
becomes precisely (2) again. Treating the two exceptional terms as a new
contracting pair would count an identity as an estimate.

## Complete reduction to depth one

Let \(D=\{x\ge1:v_3(x+1)=1\}\). For \(x+1=3^t u\), \(t\ge1\),
define

\[
M_k(x)=\frac{2^{k+2}(x+1)}{3^k}-4,
\qquad Z_t(x)=3\cdot2^{t-1}u-1.
\]

Then \(Z_t(x)\in D\), and \(M_k(x)\in D\) for \(0\le k\le t-2\).
Suppressing the nongated intermediate values gives

\[
H(x)=Q_t(x)+d^{t-1}H(Z_t(x)),
\tag{3}
\]

where

\[
Q_t(x)=\sum_{k=0}^{t-2}d^k
\left(c^{t-k}+64a+a^2H(M_k(x))\right),
\qquad Q_1(x)=0.
\tag{4}
\]

This follows either from (2) in the last-zero expansion or by iterating
the inverse odd branch only until its valuation reaches one. Every
remaining unknown in (3) lies in \(D\).

For the full recursion on \(D\), take \(n\in D\), put

\[
r=(4n-2)/3,\qquad \delta=v_3(r+1),
\]

and note that \(3r+2=4n\). The equation is

\[
H(n)=C+adH(r)+a^2H(4n).
\tag{5}
\]

If \(\delta=0\), then \(3\mid r\), so

\[
H(n)=C+100ad+a^2H(4n),\qquad4n\in D.
\tag{6}
\]

If \(\delta\ge1\), write \(r+1=3^\delta v\) and put
\(z=3\cdot2^{\delta-1}v-1\). Applying (3) to both correlated children
in (5) gives the closed depth-one recursion

\[
\begin{aligned}
H(n)={}&C+ad\,Q_\delta(r)+a^2Q_{\delta+1}(3r+2)\\
&+ad^\delta H(z)+a^2d^\delta H(2z+1).
\end{aligned}
\tag{7}
\]

Here \(z,2z+1\in D\), and every unknown inside both \(Q\)'s is also
in \(D\). Equations (4), (6), and (7) therefore give the complete
positive recursion, with no unclassified high-valuation remainder.
It is a return recursion for the same integer inverse tree, not a new
independent branching process.

For example, \(n=2\) gives

\[
H(2)=C+a^2(c^2+64a)+a^4H(32)+adH(2)+a^2dH(5).
\]

Its self term is the known \(1,2\) cycle with \(ad=abc<1\); the other
depth-one branches remain.

## A counterfamily for the actual source and actual pair

Let

\[
n_j=\frac{3^{2j}-1}{4},\qquad j\ge1.
\]

These are positive integers in \(D\), and

\[
R(n_j)=3^{2j-1}-1,\qquad4n_j=3^{2j}-1.
\tag{8}
\]

Use the actual integer Green source

\[
G(x)=c^{v_3(x+1)}+63\mathbf1_{x\not\equiv2\ (3)}
\]

and its finite two-step sum \(H_2=G+AG+A^2G\), where
\(Af(x)=af(2x)+d\mathbf1_{x\equiv2\ (3)}f((2x-1)/3)\).
The two intermediate preimages of a depth-one target are nongated and
have source 64. Consequently, for every \(n\in D\),

\[
H_2(n)=C+adG(R(n))+a^2G(4n).
\]

At (8), both children are gated, so the exceptional-pair contribution is

\[
E_j=ad\,c^{2j-1}+a^2c^{2j}
=a q c^{2j},
\qquad H_2(n_j)=C+E_j.
\tag{9}
\]

Thus this explicit finite-source calculation gives

\[
\frac{E_j}{G(n_j)}=a q c^{2j-1}\longrightarrow\infty,
\qquad
\frac{E_j}{H_2(n_j)}=\frac{E_j}{C+E_j}\longrightarrow1.
\tag{10}
\]

In particular, the actual source is not a supersolution for the two-step
pair operator, even with an arbitrarily large fixed multiplication
constant. A uniform contraction fraction below one also fails already
for these finite Green sums.

There is a corresponding statement for the full potential, not merely
for a test function. Either some \(H(n_j)\) is infinite, defeating the
desired finiteness, or \(H(n_j)\ge C+E_j\to\infty\) and (2) gives

\[
\frac{aP(R(n_j))}{H(n_j)}
=1-\frac{C}{H(n_j)}\longrightarrow1.
\tag{11}
\]

Hence a proof cannot obtain both finiteness and a uniform estimate
\(aP(R(n))\le\kappa H(n)\), \(\kappa<1\), on depth-one targets.
This is an obstruction for the specific source and potential. It does
not exclude a different estimate which weights the forcing and subsequent
branches together.

## A long depth-one family

For checking fixed-block estimates, an exact family is

\[
n_L=2+4\cdot3^L,\qquad
R^i(n_L)=2+4^{i+1}3^{L-i}\quad(0\le i\le L).
\tag{12}
\]

For \(i<L\), the displayed value has depth one, including \(i=L-1\)
because \(1+4^L\not\equiv0\pmod3\). The endpoint is divisible by 3.
The coefficient 2 in place of 4 produces an extra valuation at
\(i=L-1\), so it only supplies \(L-1\) consecutive depth-one steps.

For the strict coefficients, the ordinary polynomial normalization along
a depth-one \(R\) edge has limiting factor
\(ad(4/3)^{3/2}>1\). Exactly, its square is

\[
(ad)^2\frac{64}{27}
=\frac{71622605376}{67500000000}>1.
\]

At the critical coefficients the limiting factor is 1. This separate
fixed-block obstruction is consistent with (10)–(11); neither supplies
an arbitrary-zero bound. The pair calculation's positive result is the
exact reduction (6)–(7), while its decisive limitation is the actual-source
counterfamily (8)–(11).
