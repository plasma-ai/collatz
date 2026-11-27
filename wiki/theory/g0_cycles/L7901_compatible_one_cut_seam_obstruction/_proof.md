---
name: theory/g0_cycles/L7901_compatible_one_cut_seam_obstruction/_proof
desc: "Opposite one-cut descriptions meet only at a donor, forcing any closed reset protocol onto the original cycle."
tags: []
sources: []
created: 2026-10-27T09:25:43Z
updated: 2026-10-27T09:25:43Z
---

# theory/g0_cycles/L7901_compatible_one_cut_seam_obstruction/_proof

***

For nonnegative integers A,B and a nonnegative cut b, define
$$\operatorname{sp}(A,B;b)
 =2^b\lfloor A/2^b\rfloor+(B\bmod 2^b).$$
First observe that for distinct A,B,
$$\operatorname{sp}(A,B;b)=\operatorname{sp}(B,A;c)
\quad\Longrightarrow\quad
\operatorname{sp}(A,B;b)\in\{A,B\}.$$
Indeed every bit where A and B differ must lie between b and c.
If b<c the common value agrees with A at every disagreement bit;
if c<b it agrees with B there. At agreement bits it agrees with
both. Equal cuts would require A=B.

At a source row, let A,B denote either ordered orientation of P,Q,
and let their valuations be p,q. A high cut b>H exceeds p and q,
so $R=\operatorname{sp}(A,B;b)$ is positive with $\nu_2(R)=q$.
Write $A=2^bA_h+A_l$, $B=2^bB_h+B_l$, and
$$C_A=\left\lfloor\frac{3A_l+d2^p}{2^b}\right\rfloor,\qquad
C_B=\left\lfloor\frac{3B_l+d2^q}{2^b}\right\rfloor.$$
The source edges are divisible by $2^\alpha$. Since $b\ge\alpha$,
so is the spliced numerator. Direct division gives
$$\frac{3R+d2^q}{2^\alpha}
 =\operatorname{sp}(A_{\rm next},B_{\rm next};b-\alpha)
 +(C_B-C_A)2^{b-\alpha}.$$
Thus equal complete carries transport the orientation unchanged.
A cut reset preserving R changes no target value. An orientation
reset preserving R has opposite one-cut descriptions and therefore,
by the bitwise observation, makes R a source donor.

The source P and Q are distinct at every phase. Equality would
force H=0 by their valuations and then equality of odd source values
separated by t, contrary to primitive period 2t.

A closed positive integral literal target normalizes to an ordinary
odd cycle of period dividing t: its exponents are
$\alpha_i+\nu_2(R_{i+1})-\nu_2(R_i)$, positive by the numerator
valuation. If it reaches a source donor, its odd part is a source
odd value. Determinism makes its cycle the source cycle, impossible
for a period dividing t versus primitive period 2t.

Consequently a putative closed target cannot change orientation.
But P and Q exchange after t. Closure then gives opposite one-cut
descriptions of R_0 in terms of P_0,Q_0. The same observation makes
R_0 a source donor, giving the contradiction.

The proof works at a common forcing d. It does not distinguish the
unit problem from its changed-forcing controls, and asserts no
exclusion of the source itself. A cut which changes the injection,
a nonzero carry correction, or several interfaces need not transport
one fixed orientation and is outside the theorem.
