---
name: theory/g0_cycles/L1113_auxiliary_height_criterion/_proof
desc: "For a fixed unit-forced cyclic word, the optimal normalized nonzero auxiliary height tends to the reciprocal reduced denominator."
tags: []
sources: []
created: 2026-10-24T00:00:00Z
updated: 2026-10-24T00:00:00Z
---

# theory/g0_cycles/L1113_auxiliary_height_criterion/_proof

***

Let \(g=\gcd(|D|,|\rho_0|)\), \(q=|D|/g\), and
\(n_i=q\rho_i/D\). The recurrence

\[
2\rho_{i+1}-m^{w_i}\rho_i=fDw_i
\]

and coprimality of \(2m\) with \(D\) show that every coordinate has
the same reduced denominator. Thus the \(n_i\) are integers and
\(\gcd(q,n_0)=1\). An odd row gives
\(2n_{i+1}-mn_i=fq\), so a divisor of all the \(n_i\) also divides
\(q\), and hence is one. This is the place literal unit forcing is used.
The argument holds for both forcing signs and for every stated odd multiplier.

The removed common factor \(\operatorname{sign}(D)g\) is odd, so for
every dyadic \(M\),

\[
M\mid c\mathbin{\cdot}\rho\quad\Longleftrightarrow\quad
M\mid c\mathbin{\cdot}n.
\]

The dot product is nonzero on one side exactly when it is on the other.
Put \(A=\max_i|n_i|\), so \(X=A/q\). An eligible vector has
\(|c\mathbin{\cdot}n|\ge M\); the triangle inequality gives
\(\|c\|_1 X/M\ge1/q\).

Choose a Bezout vector \(b\in\mathbb Z^N\) with
\(b\mathbin{\cdot}n=1\), and write \(C=\|b\|_1\).
Choose \(s\) with \(|n_s|=A\). For \(M=kA+r\), \(0\le r<A\),
set \(c=k\operatorname{sign}(n_s)e_s+rb\). It has
\(c\mathbin{\cdot}n=M\) and \(\|c\|_1\le k+rC\). Therefore

\[
\frac1q\le\mu_M\le\frac1q+\frac{A^2C}{qM}.
\]

The limit follows for this fixed word. If \(q>1\), the sufficient
condition \(M(q-1)>A^2C\) eventually holds. If \(q=1\), the lower
bound is one for every modulus. This proves both directions of the
existence criterion.

More generally, any integer upper bound \(H\ge X\) gives the
sufficient separator conditions

\[
M\mid c\mathbin{\cdot}\rho,\qquad
c\mathbin{\cdot}\rho\ne0,\qquad \|c\|_1H<M.
\]

If the cyclic coordinates were integers, \(D(c\mathbin{\cdot}x)
=c\mathbin{\cdot}\rho\) and oddness of \(D\) would force
\(M\mid c\mathbin{\cdot}x\). The strict height bound forces that
integer to be zero, contradicting the nonzero numerator.

A generic small-vector theorem cannot omit the nonzero condition.
For \(m=3,f=1\), let \((Lz)_i=2z_{i+1}-3^{w_i}z_i\), so
\(L\rho=Dw\). The matrix is invertible because
\(2^N\ne3^K\). Its even rows, and differences between any odd row
and one fixed odd row, give \(N-1\) independent homogeneous relations
on \(\rho\). Their l1 norms are at most 3 and 10 respectively.
They span its rational kernel. Producing a short relation alone therefore
does not establish a separator.
