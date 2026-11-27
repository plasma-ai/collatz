---
name: research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/source_comparison
desc: |
  Exact quantifier comparison with Levin's fixed-polynomial gcd theorem,
  its fixed-K specialization, and a self-contained effective K=2 bound
  off A=2b. A determinant-to-gcd bridge identifies the next arithmetic
  input that the unbounded-run route would need.
tags: []
sources: []
created: 2026-10-20T01:20:58Z
updated: 2026-11-25T14:43:37Z
---

# research/spine_potential/no_nontrivial_t_cycles_l526/routes/s_unit_ascent_path/parse_collapse/source_comparison

The source question is whether a fixed collection of primes, or the literal
two-block identity, puts the growing word family inside Levin's theorem.
The answer is no. The theorem does apply at each fixed \(K\), with an
exceptional set that must still be handled. The elementary \(K=2\)
calculation below gives a complete effective gcd estimate off its explicit
exceptional line.

## What the source fixes

[[../library/levin_2019_gcd_vojta_blowups/_index|Levin, Theorem 1.1, printed page 494]],
fixes the dimension \(n\), finitely generated group \(\Gamma\), and
nonconstant coprime polynomials \(f,g\), with at least one nonzero at the
origin. For each \(\epsilon>0\), it supplies finitely many translates
of proper algebraic subgroups, forming \(Z\), and bounds the generalized
logarithmic gcd at every \(u\in\Gamma\setminus Z\) by
\(\epsilon\max_i h(u_i)\). Theorems 3.1 and 3.2 on printed page 513
give the S-unit and outside-\(S\) versions. The latter drops the origin
condition. The source prints no effective threshold or explicit list of
the required exceptional translates.

The hypotheses and these conclusions were compared on the page images of
the publisher's edition. Source standing is claims checked; its proof is
not verified here. The following specialization is an author derivation
conditional on that source theorem.

## Fixed K and moving A

Fix \(K\ge2\). In \(K\) variables \((Y,X_1,\ldots,X_{K-1})\), put

\[
f_K=Y-3^K,\qquad
g_K=3^{K-1}+\sum_{i=1}^{K-1}3^{K-1-i}X_i,
\qquad \Gamma_K=\langle2\rangle^K.
\]

Both polynomials are nonconstant. They are coprime: the irreducible polynomial
\(Y-3^K\) cannot divide the nonzero polynomial \(g_K\), which is
independent of \(Y\). Both values at the origin are nonzero. For any
positive-integer word with \(0<E_1<\cdots<E_{K-1}<A\), evaluate at

\[
u_w=(2^A,2^{E_1},\ldots,2^{E_{K-1}})\in\Gamma_K.
\]

Then \(f_K(u_w)=\Delta\), \(g_K(u_w)=\rho(w)\), and
\(\max_i h((u_w)_i)=A\log2\). These values are nonzero integers, so
the generalized logarithmic gcd equals the logarithm of their ordinary gcd.
Thus for each fixed \(K\) and
\(\epsilon>0\) there is a finite exceptional union \(Z_{K,\epsilon}\)
such that

\[
\log\gcd(\Delta,\rho(w))<\epsilon A\log2
\quad\text{when }u_w\notin Z_{K,\epsilon}. \tag{L}
\]

The exceptional set cannot be silently omitted: at \(K=2,A=2b\), the
gcd is \(2^b+3\), as proved below. In exponent coordinates a monomial
equation defining an exceptional translate becomes an affine integer
relation among \(A,E_1,\ldots,E_{K-1}\), whenever it meets this group.
Which such relations matter is a further question.

## The missing quantifiers at unbounded rank

| Proposed encoding | Fixed data and remaining problem |
| --- | --- |
| The displayed \(f_K,g_K\) | Dimension, coefficients, and exceptional union vary with \(K\). |
| \(X^A-Y^K\) and the carry polynomial, evaluated at \((2,3)\) | Dimension is two, but polynomial degrees and supports vary with the word; the evaluation point is fixed. |
| One coordinate for each carry monomial | The polynomial can be linear, but the number of coordinates and terms grows. |
| A bounded number of normalized runs | A possible fixed-dimensional specialization, once bounded complexity, exact normalization, polynomial coprimality and exceptional-locus control are proved. |

A fixed prime set \(\{2,3\}\) supplies none of these missing complexity
bounds. The source's quantifier order is fixed data, then \(\epsilon\),
then \(Z\), then the points. It gives no single effective threshold or
classified union covering all \(K\). For \(K\le K_0\) fixed in
advance, finitely many applications of (L) are legitimate, but effectivity
and treatment of their exceptional sets remain separate obligations.

When a normalized pair vanishes at the origin, Theorem 3.2 is the appropriate
comparison. For the integer cycle pair \(\gcd(\Delta,6)=1\), so its
gcd has no contribution at 2 or 3; removing the places
\(S=\{\infty,2,3\}\) loses no common-divisor mass. This repairs that
particular hypothesis mismatch, not the growing dimension or exceptional
set.

[[../library/bugeaud_corvaja_zannier_2003_gcd_upper_bound/_index|BCZ's theorem]]
instead has fixed multiplicatively independent bases and a shared exponent;
its Remark (5) says its method does not compute a threshold. It does not
accept the varying carry sum. The separate
[[../library/bajpai_bennett_2024_effective_sunit_equations/theorem_1|Bajpai--Bennett five-term theorem]]
has fixed nonzero coefficients and bounds projective heights of
nondegenerate S-unit solutions. An unrestricted quotient in \(C=t\Delta\)
need not be an S-unit and supplies no fixed coefficient. Also
[[theory/g0_cycles/L184_cycle_subsum_nondegeneracy/_index|L184's nondegeneracy theorem]]
concerns proper subsums of an actual cycle equation; it does not establish
nondegeneracy for a newly collapsed equality. These source comparisons use
their recorded statement standing and import none of their unchecked proofs.

## Effective K=2 template

Let \(A\ge2\), \(1\le b<A\),

\[
d=\gcd(2^b+3,2^A-9),\qquad n=|A-2b|.
\]

The gcd is positive and prime to 6. If \(n>0\), then

\[
d\mid 2^n-1,
\qquad d<6^{\lfloor\sqrt{2n}\rfloor}. \tag{K2}
\]

If \(n=0\), then exactly

\[
d=2^b+3. \tag{E}
\]

**Proof.** Modulo \(d\), \(3=-2^b\) and \(2^A=9=2^{2b}\).
Canceling powers of the unit 2 proves the divisibility in (K2). If
\(d>1\), the group generated by 2 and 3 modulo \(d\) lies inside
\(\{\pm2^j\}\), and \(\operatorname{ord}_d(2)\mid n\); hence
the group has at most \(2n\) elements. Put \(H=\lfloor\sqrt{2n}\rfloor\).
There are \((H+1)^2>2n\) distinct positive integers
\(2^i3^j\), \(0\le i,j\le H\), by unique factorization. Two agree
modulo \(d\). Their nonzero difference has absolute value less than
\(6^H\) and is divisible by \(d\), giving (K2). For \(d=1\) the
same bound is immediate. When \(A=2b\), factor
\(2^A-9=(2^b-3)(2^b+3)\) to obtain (E).

Since \(n\le A-2\), this gives
\(\log d<(\log6)\sqrt{2(A-2)}\) off the diagonal, uniformly in \(b\).
For every rational \(\varepsilon>0\), the explicit condition
\(A\ge8/\varepsilon^2\) implies \(\log d<\varepsilon A\), using
\(\log6<2\). This is an effective fixed-\(K\), moving-\(A\) instance
of the desired sublinear shape. The exceptional line really has linear
logarithmic gcd; removing it changes the theorem.

As a cycle exclusion, \(K=2\) is complete. For \(A\ge18\),
\((A-1)^2\ge18(A-2)\), so off the diagonal (K2) gives

\[
d<6^H<8^H=2^{3H}\le2^{A-1}<2^A-9.
\]

At \(A=2b\ge4\), divisibility of \(2^b+3\) by \(2^{2b}-9\)
is equivalent to \(2^b-3\) dividing 1, which leaves \(b=2\).
The finite range \(4\le A\le17\), \(1\le b<A\), has only
\((A,b)=(4,2)\) as a divisibility hit. The checker exhausts that range
and corroborates all formulas through \(A=256\). The survivor is the
word \((2,2)\), a power of the trivial odd fixed-point word.

This base case is not claimed as a new cycle-length frontier. Its value for
the route is the exact exceptional family and the effective gcd bound,
with every constant independent of \(b\) and \(A\).

## The arithmetic input worth testing next

The group argument has a general form. Let \(d>1\) be prime to 6, and
suppose

\[
2^A3^{-K}=1\pmod d,\qquad 2^a3^b=\sigma\pmod d,
\qquad \sigma\in\{1,-1\},\quad D=Ab+Ka\ne0.
\]

The exponent lattice generated by \((A,-K)\) and \((2a,2b)\) lies
in the kernel of \(\mathbb Z^2\to\langle2,3\rangle\pmod d\) and
has index \(2|D|\). Therefore

\[
|\langle2,3\rangle\pmod d|\le2|D|,
\qquad d<6^{\lfloor\sqrt{2|D|}\rfloor}. \tag{R}
\]

For \(\sigma=1\), \(|D|\) replaces \(2|D|\) by using the
undoubled vector. Thus a second independent relation with determinant
\(o(A^2)\) would give \(\log d=o(A)\). Formula (K2) obtains exactly
such a relation from its two-term carry; at \(A=2b\) the determinant
vanishes, explaining the exceptional line.

Already for \(K=3\), write
\(d=\gcd(9+3\,2^b+2^c,2^A-27)\), \(0<b<c<A\). Setting
\(X=2^b,Y=2^c,Z=2^A\), the two congruences imply
\(Z-XY=3(X^2-Y)\) and hence

\[
Z^2+X^3Z-3XYZ+Y^3=0\pmod d.
\]

This follows by multiplying \(9+3X+Y=0\) by \((X^2-Y)^2\)
and substituting \(3(X^2-Y)=Z-XY\); it divides by nothing and so keeps
the exceptional case \(X^2=Y\). The result has four terms. It does
not itself produce the second multiplicative relation that (R) needs.
Extracting such a relation, or proving a different group bound outside
explicit exceptional exponent planes, is the next discriminating question.
No small-group conclusion for \(K\ge3\), and no global rank/run bound,
is asserted here.

The useful export to link 7 would have to be uniform in the number of runs.
For example, let \(d_w=\gcd(\rho(w),2^A-3^K)>1\). A sufficient new
interface is: outside explicitly classified exceptional families, construct
integers \(a(w),b(w)\) and \(\sigma(w)\in\{1,-1\}\) such that

\[
2^{a(w)}3^{b(w)}=\sigma(w)\pmod{d_w},\qquad
0<|A b(w)+K a(w)|\le C A^{2-\delta}, \tag{G}
\]

with effective \(C,\delta>0\) independent of \(K\), the cell, the
number of runs and the word. Then (R) gives the effective bound
\(\log d_w<(\log6)\sqrt{2C}\,A^{1-\delta/2}\). This would control
the entire unbounded-run family through a second kernel relation, providing
an alternative to a bounded-term S-unit representation. The exceptional
families and the final comparison with the conductor would still need
their own proofs. An integral word of a cell with \(K<A<2K\) cannot
satisfy (G) once \(A\) passes a threshold that depends only on \(C\) and
\(\delta\): there \(d_w=2^A-3^K\), and on qualified L328 every signed
relation modulo the conductor with positive determinant at most \(AK\) has
determinant above \(AK-(22+28\log_2K)K\), by (9) of the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/integral_lattice/relation_margin|relation-margin
page]]. For integral words the content of this interface therefore lies in
the exceptional classification, as the
[[research/spine_potential/no_nontrivial_t_cycles_l526/routes/order_carrier_omission_path/post_mortem|post-mortem
of the order-carrier route's relation plan]] records for that plan.

A \(K=3\) argument is useful here only if it reveals a way to obtain
(G) from the whole carry congruence that can persist under the general
1-run collapse. The gcd of a whole word need not divide the carry of a
three-letter subword, so applying a fixed-\(K=3\) theorem to consecutive
pieces supplies no such mechanism. Likewise, a relation with determinant
merely \(O(A^2)\), or constants growing without control with the number
of runs, does not give this sublinear bound. The proposed test is to find
the relation-producing step and its exceptional case, then determine whether
that step has this uniform whole-word interface. Without that export, a
fixed-\(K=3\) estimate would remain another base case and link 7 would
not advance.
