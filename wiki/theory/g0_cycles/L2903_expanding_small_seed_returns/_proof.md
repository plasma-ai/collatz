---
name: theory/g0_cycles/L2903_expanding_small_seed_returns/_proof
desc: "Exact paired words, complete ordinary residue classes, arbitrary expanding lifts and CRT valuation resets."
tags: []
sources: []
created: 2026-10-26T08:54:00Z
updated: 2026-10-26T09:02:55Z
---

# theory/g0_cycles/L2903_expanding_small_seed_returns/_proof

Use the two paired words on the claim card, with the physical update
\(x'=(3x+1)/2^e\), \(y'=(3y+1)/2^f\), \(h'=h+f-e\).
Orient the difference by h as in the statement. The orientation concerns
the dyadic weight, not necessarily the numerical ordering when U is negative.

## Literal block identities

Starting at \((8Y+1,Y,3)\), iterating affine functions gives

\[
 (x_{12},y_{12},h_{12})=(A(Y),8A(Y)+1,-3),\qquad
 A(Y)=\frac{pY+c}{q},
\]

where \(p=531441=3^{12}\), \(q=131072=2^{17}\), and \(c=607537\).
The complete height/difference lists are

\[
\begin{aligned}
h_A&=(3,2,2,1,1,0,-1,0,-2,-2,-2,-3,-3),\\
U_A&=(1,-1,-3,-3,-5,-4,3,-2,3,3,3,3,1).
\end{aligned}
\]

These lists follow by substituting the displayed affine recurrences; their
coefficients of Y in U cancel identically. They show integral differences,
height at most three, and no intermediate small seed. Every noninitial
coordinate has positive constant term and slope greater than one. More
explicitly its slopes are \(8\cdot3^j/2^{E_j}\) and
\(3^j/2^{F_j}\), where E and F are the prefix sums of e_A and f_A;
the twelve comparisons against one are direct integer comparisons.

For example, Y=703 gives the following entire path.

| j | x | y | h | U |
| --- | --- | --- | --- | --- |
| 0 | 5625 | 703 | 3 | 1 |
| 1 | 4219 | 1055 | 2 | -1 |
| 2 | 6329 | 1583 | 2 | -3 |
| 3 | 4747 | 2375 | 1 | -3 |
| 4 | 7121 | 3563 | 1 | -5 |
| 5 | 5341 | 5345 | 0 | -4 |
| 6 | 2003 | 4009 | -1 | 3 |
| 7 | 3005 | 3007 | 0 | -2 |
| 8 | 1127 | 4511 | -2 | 3 |
| 9 | 1691 | 6767 | -2 | 3 |
| 10 | 2537 | 10151 | -2 | 3 |
| 11 | 1903 | 15227 | -3 | 3 |
| 12 | 2855 | 22841 | -3 | 1 |

The first sign reversal has U=3 at height one, outside small-endpoint
descent. The later arrival at a small seed does not restore that guard.

The analogous computation for B yields

\[
 (x_{10},y_{10},h_{10})=(B(Y),8B(Y)+1,-3),\qquad
 B(Y)=\frac{rY+s}{q_B},
\]

where \(r=59049=3^{10}\), \(q_B=65536=2^{16}\), \(s=70025\).
Its complete lists are

\[
\begin{aligned}
h_B&=(3,2,2,1,1,0,1,1,0,-3,-3),\\
U_B&=(1,-1,-3,-3,-5,-2,-3,-5,-2,3,1).
\end{aligned}
\]

Thus all intermediate affine differences are integers, the absolute heights
are at most three and no intermediate small seed occurs. These finite facts
are reproduced directly from the ten displayed pairs by the exact evidence;
no word search or numerical solver is a premise.

## Complete ordinary lift classes

For any fixed positive exponent word, integer start and integer endpoint
force every prefix coordinate to be integral. Indeed, the complete affine
numerator reduced modulo a prefix denominator is the prefix numerator
multiplied by an odd power of three. The omitted terms are divisible by that
prefix denominator. If the endpoint is odd, the equations read backwards
also make each preceding integer odd, so every exponent is its exact
2-adic valuation. Positivity follows directly from the forward affine maps.

Thus both paired words are ordinary precisely when their common light
endpoint is odd integral. For A this is

\[
pY+c\equiv q\pmod{2q},\qquad Y\equiv703\pmod{262144}.
\]

Put \(d=p-q=400369\) and \(N(Y)=dY+c\). For odd Y this condition
is equivalent to \(2^{18}\mid N(Y)\), and

\[
A(Y)=Y+N(Y)/q,\qquad N(A(Y))=(p/q)N(Y). \tag{1}
\]

Consequently k successive A blocks are ordinary if and only if
\(2^{17k+1}\mid N(Y)\). Necessity follows from the exact valuation loss
17 at each step. For sufficiency the condition for the first block holds,
(1) leaves the condition for k-1 blocks, and induction applies.
Since d is odd and c is odd, this congruence has a unique odd representative
\(b_k\in\{1,\ldots,2^{17k+1}-1\}\). Every
\(b_k+j2^{17k+1}\), j nonnegative, is a positive ordinary start.

All physical values within a block except the initial light value exceed
that starting light value by the slope computation. A itself strictly
increases positive Y. Hence all values after the initial pair, over all k
blocks, exceed the first Y. No one positive Y supports infinitely many
blocks: that would force N(Y)=0, whereas N(Y)>0. The compatible 2-adic
start \(-c/d\) is negative rational and is not an ordinary positive start.

For B the endpoint condition gives precisely
\(Y\equiv31\pmod{131072}\). Its least positive ordinary input returns
to 29. This residue condition again concerns the entire paired path.

## Arbitrary resets of the A clock

Set \(d_B=q_B-r=6487\). Direct substitution gives

\[
q_B N(B(Y))=rN(Y)+C,\qquad
C=ds+d_Bc=31976931744,\qquad v_2(C)=5. \tag{2}
\]

For any t at least 18, require

\[
N(z)\equiv2^t\pmod{2^{t+1}},\qquad
z\equiv s/q_B\pmod r.
\]

The first is one odd residue class, since d is odd. The second is well-defined
because r is odd. Their coprime moduli give arbitrarily large positive odd
solutions by the Chinese remainder theorem. Put \(Y=(q_Bz-s)/r\).
For sufficiently large z, Y is positive odd, and B(Y)=z. The complete-endpoint
argument makes this an actual ordinary B path. From (2), since
\(v_2(q_BN(z))=16+t>5\), one gets

\[
v_2(N(Y))=5,\qquad v_2(N(B(Y)))=t.
\]

Thus the clock which measures the finite exit of repeated A blocks is not
monotone under all literal seed returns. This says nothing about a more
informative quantity involving a whole closed source.

## Controls and standing

The finite formulas specifically use multiplier three and forcing plus one.
Changing either changes their affine constants and their residue classes.
The evidence separately closes the accepted positive 3x-1 and 5x+1 cycles,
the trivial positive cycle, and the negative 3x+1 cycles; it excludes none of
them. The theorem uses ordinary integers in its endpoint parity and CRT
arguments, but does not infer global periodic closure from local lifts.
This is an author-recorded proof only.
