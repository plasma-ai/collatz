# Counterexamples to the printed general source statements

This is an exact mathematical attack, not a finite experiment. The subject is
Corvaja–Zannier, *S-unit points on analytic hypersurfaces*, Ann. Sci. ENS (4)
38 (2005), 76–92, [DOI](https://doi.org/10.1016/j.ansens.2004.09.003):
the notation on p.77, Theorem 1 on p.78, Lemma 3 on pp.86–87, and
Proposition 3 on pp.88–91. The decisive formulas were checked against the
supplied primary journal print on 2026-10-20. No claim about a later correction,
another version, or the wider literature is made.

## A fixed field, set of places and sequence

Work over \(K=\mathbb Q\), at \(\nu=2\), with \(S=\{\infty,2\}\). For each
integer \(m\ge2\), set
\[
 A_m=2^{24m},\qquad
 z_m=(A_m,\;mA_m,\;-(m+1)A_m).
\]
All coordinates are nonzero. With the source's absolute height normalization,
their scalar heights are
\[
 24m\log2,\quad 24m\log2+\log m,\quad
 24m\log2+\log(m+1).
\]
They are integers, so their outside-\(S\) heights vanish. The outside-\(S\)
heights of their inverses are respectively
\[
 0,\quad\log\operatorname{oddpart}(m),\quad
 \log\operatorname{oddpart}(m+1).
\]
Thus each coordinate satisfies the printed near-\(S\)-unit condition:
the sum of its two outside-\(S\) heights is \(O(\log m)=o(m)\), whereas its
scalar height is bounded below by \(24m\log2\).

The maximum 2-adic norm of the coordinates is exactly \(2^{-24m}\).
Consequently
\[
 \widehat h(z_m)=72m\log2+\log m+\log(m+1)
     =O(-\log\|z_m\|_2).
\]
The points tend to zero in all three coordinates. Their *projective* height is
\[
 h(z_m)=h(1:m:-(m+1))=\log(m+1).
\]
The common \(S\)-unit scale disappears from this last quantity.

## Every proper torus coset has finite intersection

For a nonzero integer row \(u=(u_1,u_2,u_3)\), the corresponding character is
\[
 z_m^u=(-1)^{u_3}
       2^{24m(u_1+u_2+u_3)}m^{u_2}(m+1)^{u_3}.
\]
If \(u_1+u_2+u_3\ne0\), its real magnitude tends to zero or infinity;
exponential growth or decay dominates the fixed powers of \(m\) and \(m+1\).
It therefore equals any fixed nonzero value only finitely often.

If \(u_1+u_2+u_3=0\), the remaining rational function of \(m\) is
nonconstant. Indeed, constancy would force its orders at \(0\) and \(-1\)
to vanish, giving \(u_2=u_3=0\), and then \(u_1=0\). A nonconstant rational
function takes a fixed value at only finitely many arguments. A constant
attained at one of these rational points is itself rational.

A proper coset of a connected subtorus has a nontrivial character constant
on it. Hence every such coset meets \(\{z_m:m\ge2\}\) finitely. No finite
union of proper cosets covers the sequence or any infinite subsequence.

## Theorem 1: refuted-as-stated

Use the rational power series
\[
 f(X_1,X_2,X_3)=\frac{1+X_2+X_3}{1-X_1}.
\]
It has rational coefficients and converges in a neighborhood of zero over
\(\mathbb C_2\). Every \(z_m\) lies in its convergence domain, and
\[
 f(z_m)=\frac{1+mA_m-(m+1)A_m}{1-A_m}=1.
\]
The values are nonzero and belong to \(K\); their scalar and outside-\(S\)
heights are zero. Thus the source's conditions (3) and (4) hold, including the
little-\(o\) comparison with \(h(z_m)=\log(m+1)\). The preceding calculations
verify conditions (1) and (2).

The source conclusion would cover the sequence by finitely many torus cosets
on which \(f\) is polynomial. The character argument forces one coset to be
the full torus. But \(f\) is not polynomial, even as a formal power series:
setting \(X_2=X_3=0\) gives \(1/(1-X_1)\). This contradicts the printed
conclusion. No convention about the height of a zero value is involved.

## Proposition 3: refuted-as-stated

Use the same sequence and \(g(X)=X_1+X_2+X_3\). Then \(g(z_m)=0\) for
every \(m\), so its local smallness condition holds for every fixed exponent.
The preceding calculations verify its two height assumptions.

A finite coset cover on which \(g\) vanishes is impossible: proper cosets have
finite intersection with the sequence, while \(g\) does not vanish identically
on the full torus. This refutes the proposition's first conclusion, without
addressing its additional uniformity assertion.

## Lemma 3: refuted-as-stated

Set the source's \(N=3\) and \(d=1/24<1/(3+3^2)\), and take
\((w_1,w_2,w_3)=z_m\). Their sum is zero and no proper nonempty subsum
vanishes. Since \(2^m>m+1\) for \(m\ge2\), each outside-\(S\) sum is
strictly less than \(m\log2\), which is at most \(d\,h(w_i)\).
All three required strict inequalities hold.

The possible ratios with \(r<s\) are
\[
 \frac1m,\qquad-\frac1{m+1},\qquad-\frac m{m+1}.
\]
Each is injective on the allowed indices. A fixed finite set can contain one
of these ratios for only finitely many \(m\). It cannot capture a pair ratio
for every solution, as Lemma 3 asserts.

The proof on p.87 replaces control by individual scalar heights with control
by projective tuple height. The common scale \(A_m\) makes the former large
without changing the latter. This is the failed inference. The separate
reciprocal error involving \(C_6\) on p.88 does not account for, or remove,
this counterexample.

## Effect on the reviewed claim

These are counterexamples to the *general near-\(S\)-unit* source formulations.
They are not counterexamples to L765: their coordinates are not exact
\(S\)-units for one fixed finite \(S\). For example, as \(m\) ranges through
odd primes, the second coordinate has a new prime divisor outside
\(\{\infty,2\}\).

Publication alone cannot justify the false general invocation. The restricted
exact-unit implication can instead be examined against the explicitly imported
Subspace-Theorem and exact-unit-equation inputs. The third derivation in
[derivations.md](derivations.md) states those assumptions and the conditional
argument in full. It neither certifies these general source statements nor
changes the frozen proof.
