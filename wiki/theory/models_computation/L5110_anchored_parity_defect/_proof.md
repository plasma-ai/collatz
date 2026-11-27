---
name: theory/models_computation/L5110_anchored_parity_defect/_proof
desc: "A formal-series parity identity determines the odd part of the fitted denominator and forces its later defect."
tags: []
sources: []
created: 2026-10-26T06:09:39Z
updated: 2026-10-26T06:09:39Z
---

# theory/models_computation/L5110_anchored_parity_defect/_proof

***

Reversing the columns of H=(b(i+j))_(0<=i,j<=m) gives a lower triangular
integer matrix with diagonal b(m)=1. Thus det H=(-1)^(m(m+1)/2), and the
fitted coefficients exist uniquely and are integers.

Write B(z)=sum_(n>=0)b(n)z^n and

\[
Q(z)=1-\sum_{j=0}^m c_jz^{m+1-j}.
\]

The fitting equations and the first m zero coefficients give

\[
Q(z)B(z)=z^m+O(z^{2m+2}). \tag{1}
\]

These are formal power series over the integers; no convergence or regularity
is assumed. Doubling invariance gives B(z)+B(-z)=2B(z^2). Multiply by
Q(z)Q(-z) and use (1). Since m is odd and the product Q(z)Q(-z) is even,

\[
z^m\{Q(-z)-Q(z)\}=2z^{2m}+O(z^{2m+2}).
\]

The polynomial Q(-z)-Q(z) has degree at most m. Consequently it equals
2z^m exactly. The odd part of Q is -z^m, so c_1=1 and every other odd-indexed
c_j vanishes. Put Q(z)=P(z^2)-z^m.

Let g=k-m. It is even and satisfies 0<g<m. All coefficients b(n) with
m<n<k vanish: odd indices vanish by the definition of k; even indices halve
to indices below m. Comparing coefficients in (1) therefore gives

\[
[z^j]Q=0\quad(0<j<g),\qquad [z^g]Q=-1.
\]

The coefficient of z^(m+k) in Q(z)B(z) has an even-even and an odd-odd
contribution. Since the even part of B(z) is B(z^2), the first contribution is

\[
[z^{m+g/2}]P(z)B(z)=[z^{g/2}]P(z)=-1.
\]

Only the B-index m contributes, because m+g/2<k. The odd-odd contribution
is -b(k)=-1. Their sum is -2, which by definition is
b(m+k)-sum_j c_j b(k-1+j). This proves the statement.

## Scope for a hypothetical Collatz invariant

Suppose additionally b(1)=0 and b(2n+1)=b(3n+2). If b is nonzero, its first
nonzero index m is odd and m=3 mod 4: an even m halves below itself, while
m=1 mod 4 would satisfy b(m)=b((3m+1)/4) with (3m+1)/4<m. Now
(3m+1)/2 is odd, is between m and 2m, and has b-value one. Hence k exists
and k<=(3m+1)/2. The forced defect occurs at coefficient m+k<=(5m+1)/2.

This does not construct a nonzero invariant. The implication from the exact
Collatz identities to a global recurrence would have to exclude that invariant,
not propagate a generally valid finite fit. The same doubling lemma applies
to the controls 3x-1 and 5x+1; no cycle exclusion follows from it.

## Exact finite model and bordered repair

On indices 0,...,64, set b=1 exactly on

    {15,23,30,35,46,53,60}.

Every equality b(2n)=b(n) or b(2n+1)=b(3n+2) with both endpoints in this
range holds. The fit has m=15, c_0=-1, c_1=c_8=1, and all other c_j zero.
Its residuals at rows 19 and 22 are respectively 1 and -2. Adding the
missing edge 53->80 and the edge 80->40 contradicts the assigned bits.
The complete shortcut path is 53,80,40,20,10,5,8,4,2,1. Thus the model
refutes a finite continuation inference, not the Collatz conjecture.

If A is the fitted Hankel matrix, v its right-hand side, w_n the row
(b(n),...,b(n+m)), and R(n) the recurrence residual, row elimination gives

\[
\det\begin{pmatrix}A&v\\w_n&b(n+m+1)\end{pmatrix}
=\det(A)R(n).
\]

Retaining these borders records the exact defect. It supplies no bound on
the ranks of all later Hankel matrices.
