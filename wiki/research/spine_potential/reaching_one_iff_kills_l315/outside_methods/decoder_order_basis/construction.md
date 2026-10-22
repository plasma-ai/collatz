---
name: research/spine_potential/reaching_one_iff_kills_l315/outside_methods/decoder_order_basis/construction
title: Primitive rational-input order bases and exact transport
desc: |
  A complete rational-discrepancy recurrence with integer contents,
  determinant and weighted-height accounting, and the exact lift from
  a tail decoder back to its original natural seed.
tags: []
sources: []
created: 2026-10-21T21:22:44Z
updated: 2026-10-21T21:22:44Z
---

# Primitive rational-input order bases and exact transport

The [research account](_index.md) states the exclusion target and the failed
height suppliers. All arguments here are author-recorded by Plasma AI. They
adapt the
[[research/spine_potential/g2_prime_top_density_kill_l528/leads/sum_modulus_selection/primitive_order_basis/_index|G2 primitive recurrence]]
by re-deriving it for the actual rational decoder. No outside feasibility or
coefficient-height theorem is assumed.

## Decoder and the same evaluated integers

Fix a positive natural seed \(n\), its shortcut orbit \(x_t=T^t(n)\), and
its parity word \(w_t=x_t\bmod2\). Set

\[
 O_t=\sum_{k<t}w_k,\qquad
 Z(X)=\sum_{k\ge0}(1-w_k)3^{-O_k}X^k,\qquad B_t=3^{O_t},
 \quad A_t(X)=\sum_{k<t}(1-w_k)3^{O_t-O_k}X^k.
\]

The centered branch laws are \(x_{t+1}+1=3(x_t+1)/2\) on an odd
step and \(x_{t+1}+1=(x_t+2)/2\) on an even step. Induction gives

\[
 B_t(n+1)+A_t(2)=2^t(x_t+1).                         \tag{1}
\]

All coefficients of \(A_t\) are nonnegative integers. Dividing (1) by
\(B_t\), its right side tends to zero in \(\mathbb Q_2\): \(x_t+1\) is
an integer and \(B_t\) is odd. Thus \(Z(2)=-(n+1)\) in that field.
This argument retains the \(+1\) and makes no real-value identification.

For \(V=(Q,P)\in\mathbb Z[X]^2\), define

\[
 h_n(V)=H_2(P)+(n+1)H_2(Q),\qquad
 H_2(F)=\sum_k|[X^k]F|2^k,\qquad I_n(V)=P(2)+(n+1)Q(2).
\]

If \(QZ-P\in X^R\mathbb Z[1/3]\llbracket X\rrbracket\), evaluation at 2 is
convergent in \(\mathbb Q_2\) and gives \(I_n(V)\in2^R\mathbb Z\).
Also \(|I_n(V)|\le h_n(V)\). If two such columns have determinant
\(D_RX^R\ne0\), put \(J_i=I_n(V_i)/2^R\in\mathbb Z\). Then

\[
 Q_1(2)J_2-Q_2(2)J_1=D_R.                            \tag{2}
\]

In particular the same two evaluated integers cannot both vanish.
Two strict height bounds \(h_n(V_i)<2^R\) would contradict (2).

## Construction over the rational polynomial module

Let \(\mathcal A_s=\{(Q,P)\in\mathbb Q[X]^2:QZ-P=0\pmod{X^s}\}\).
Start with \(V_1=(1,0),V_2=(0,1)\) and \(\nu_1=\nu_2=0\).
Maintain primitive integer columns, positive diagonal leading coefficients
\(\ell_j\), and the conditions

\[
 \deg V_j[j]=\nu_j,\quad
 \deg V_i[j]<\nu_j\ (i\ne j),\quad
 \deg V_j[r]\le\nu_j,\quad \deg P_1<\nu_1.           \tag{3}
\]

Here rows 1 and 2 mean \(Q\) and \(P\), respectively, and
\(\deg0=-\infty\). At order \(s\) compute the *rational* discrepancies

\[
 e_j=[X^s]\bigl(ZQ_j-P_j\bigr),\qquad
 b_s=\operatorname{lcm}(\operatorname{den}e_1,
                         \operatorname{den}e_2),\qquad E_j=b_se_j.
\]

The denominator of zero is 1. The positive \(b_s\) is a power of 3
dividing \(3^{O_s}\); the latter also clears both discrepancies, including
every term in their convolutions. Choose a nonzero \(E_i\) with least
\(\nu_i\), breaking ties in favor of column 1. Write \(j=3-i\) and
\(c=[X^{\nu_j-1}]V_i[j]\), with a negative coefficient index meaning zero.
Form the integer columns

\[
 W_j=E_iV_j-E_jV_i,\qquad
 W_i=\ell_jE_iXV_i-cW_j.                              \tag{4}
\]

For each whole column let
\(\kappa_a=\gcd\{|[X^k]W_a[r]|:r=1,2,\ k\ge0\}>0\).
With \(\sigma=\operatorname{sign}(E_i)\), set
\(V'_a=\sigma W_a/\kappa_a\) and increase only \(\nu_i\) by one.
This divides both coefficient rows together, not just an evaluation.

Both columns have approximation order at least \(s+1\): the discrepancy
of \(W_j\) cancels and \(XV_i\) has that order. Their transformation
determinant is \(\ell_jE_i^2X\), so

\[
 \det(V_1,V_2)=D_sX^s,\qquad D_s=\ell_1\ell_2>0,
 \qquad D_{s+1}=\frac{\ell_jE_i^2D_s}{\kappa_i\kappa_j}.
                                                               \tag{5}
\]

Here is the degree check, including the correction in (4). The nonpivot
diagonal leading coefficient is \(E_i\ell_j\); the pivot diagonal has
coefficient \(\ell_jE_i\ell_i\) at degree \(\nu_i+1\). In row \(j\),
the degree-\(\nu_j\) coefficient of the shifted pivot is
\(\ell_jE_ic\), canceled by \(cW_j\). The other off-diagonal row stays
strictly below the new pivot degree. If \(E_j\ne0\), the pivot rule gives
\(\nu_i\le\nu_j\), so \(W_j\) has column degree at most \(\nu_j\);
if \(E_j=0\) it is a scalar multiple of the old column. When \(c\ne0\),
(3) gives \(\nu_j-1\le\nu_i\), so the correction has degree at most
\(\nu_i+1\). For pivot 1, the strict bound on \(P_1\) sharpens this to
\(\nu_j\le\nu_i\), preserving that strict bound. For pivot 2 with
\(E_1\ne0\), the tie rule gives \(\nu_2<\nu_1\), which preserves it
in the nonpivot column; for \(E_1=0\) that column only scales. This proves
(3), nonzero columns, and \(\nu_1+\nu_2=s\). It also proves the positive
leading determinant coefficient in (5).

These columns form a basis of \(\mathcal A_s\) over \(\mathbb Q[X]\),
not necessarily over \(\mathbb Z[X]\). Indeed the coordinates of any
\((Q,P)\in\mathcal A_s\) in their span are

\[
 \frac{P_2Q-Q_2P}{D_sX^s},\qquad
 \frac{-P_1Q+Q_1P}{D_sX^s}.
\]

Each numerator vanishes modulo \(X^s\). Both discrepancies cannot be
zero: otherwise the whole module would lie in \(\mathcal A_{s+1}\), whereas
\((0,X^s)\in\mathcal A_s\setminus\mathcal A_{s+1}\).
This completes the induction without an existence theorem for order bases.

Replacing \(b_s\) by \(m b_s\) multiplies *both* raw columns and their
contents by \(m\); it leaves the primitive columns unchanged. Thus using
the larger clearing denominator \(3^{O_s}\) cannot remove a cost.

## Heights, contents and evaluations

Write \(h_a=h_n(V_a)\) and
\(F_s=|E_i|h_j+|E_j|h_i\). The valid upper estimates are

\[
 h'_j\le F_s/\kappa_j,\qquad
 h'_i\le(2\ell_j|E_i|h_i+|c|F_s)/\kappa_i.            \tag{6}
\]

The factor 2 is required because \(H_2(XF)=2H_2(F)\). The exact
evaluated integers undergo precisely the same normalization:

\[
 I'_j=\frac{\sigma(E_iI_j-E_jI_i)}{\kappa_j},\qquad
 I'_i=\frac{\sigma(2\ell_jE_iI_i-c(E_iI_j-E_jI_i))}{\kappa_i}.
                                                               \tag{7}
\]

The new order proves divisibility by \(2^{s+1}\) *after* these divisions.
The contents can have factors of 2 and primes other than 3; they cannot be
discarded from only a height or only a modulus. At the seed 3, the
transition from order 7 to 8 has

```text
(b_s,E_1,E_2,i,ell_j,c) = (3,2,10,2,12,27),
(kappa_1,kappa_2) = (8,48),      D_7=48, D_8=150,
(h_1,h_2): (1168,1664) -> (1840,1408),
(I_1,I_2): (512,512) -> (512,256).
```

The [evidence](evidence/_index.md) retains and regenerates the complete
columns. Clearing with \(3^{O_7}=27\) instead gives contents \(72,432\)
and the identical primitive result.

There is also an unavoidable determinant boundary for this basis:

\[
 h_n(V_1)h_n(V_2)\ge(n+1)D_s2^s.                       \tag{8}
\]

This follows just from its two diagonal leading coefficients in (3).
Consequently two strict bounds require \((n+1)D_s<2^s\), as well as
control of the individual columns. A bound on a determinant-normalized
height does not supply either the determinant boundary or column balance.
For example, the displayed seed-3 order-8 basis already fails this necessary
condition: \((n+1)D_8=600>256\). This is a statement about that prescribed
basis, not an optimum over other integer approximation pairs.

## Exact lift of tail forms

Let \(Z^{(t)}\) be the decoder of the tail starting at \(x_t\). Then

\[
 Z(X)=B_t^{-1}\bigl(A_t(X)+X^tZ^{(t)}(X)\bigr).
\]

A tail column \((q,p)\) of order \(r\) lifts to

\[
 L_t(q,p)=(B_tq,A_tq+X^tp).                            \tag{9}
\]

Its order is at least \(t+r\), and a pair with tail determinant
\(D_rX^r\) has lifted determinant \(B_tD_rX^{t+r}\). The unchanged
integer identity and the honest height comparison are

\[
 I_n(L_t(q,p))=2^t\bigl(p(2)+(x_t+1)q(2)\bigr),\qquad
 h_n(L_t(q,p))\le2^t h_{x_t}(q,p).                    \tag{10}
\]

The second assertion uses (1), nonnegativity of \(A_t\), and the triangle
inequality for its convolution with \(q\). Primitive normalization divides
the complete lifted column, the same integer, and the determinant by the
corresponding contents. At a run start, \(t=0\) or \(w_{t-1}=0\), the
prefix column \((B_t,A_t)\) is primitive: for \(t>0\), the leading
coefficient of \(A_t\) is 1. This fact makes the failure of the
whole-future reset supplier in the research account exact.
