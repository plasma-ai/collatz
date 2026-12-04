---
name: theory/models_computation/annular_gluing/L9322_weighted_comparison_price/_proof
title: "Weighted source price and exact reuse of a comparison: argument"
desc: "Exact author-recorded argument with its hypotheses and limitations."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Weighted source price and exact reuse of a comparison: argument

***

Iteration of the integer recurrence gives
y_0+(R/P)F_N(Q/P)=0 modulo Q^N in rationals with denominators coprime
to Q. Multiplying by B and clearing powers of P proves Q^N divides D.
Equivalently, for b_j padded through r and
s_k=sum_(j=0)^r b_j y_(k-j), c_k=(b*epsilon)_k,

\[
Q s_{k+1}=P s_k+R c_k,\qquad D=Q^{r+1}s_{r+1}.
\]

The zero coefficients c_k for r<k<N carry the divisibility through the
whole window. Integer states of one original are essential to this step.

Since A is the low-degree part of BF_N and 0<=epsilon_i<=1,

\[
|A(u)|\le \frac{\sum_j|b_j|u^j}{1-u},\qquad u=Q/P.
\]

Here R=P-Q=P(1-u). Hence
|D|<=P^(r+1)(y_0+1)sum|b_j|u^j=T(y_0+1).
If D!=0 its integer divisibility gives |D|>=Q^N, proving the price.
Two rows with U1 V2-U2 V1!=0 cannot both have zero dividend, because
U1 D2-U2 D1=R(U1 V2-U2 V1). Their maximum T therefore supplies a
valid common lower bound. A positive ratio V/U with U!=0 is another
sufficient nonvanishing condition after orienting U>0.

## Future-failure certificate

Suppose a row instead has c_k=0 for r<k<K and c_K not divisible by Q,
and the actual integer path is legal through K+1. Put b=v2(c_K)<7.
From Qs_(K+1)=Ps_K+Rc_K and odd P,R, one obtains v2(s_K)=b:
a smaller or larger valuation could not cancel modulo 128. Transporting
back across the homogeneous window gives

\[
v_2(D)=7K+b,\qquad
y_0+1\ge\frac{Q^K2^b}{T}.
\]

Replacing T by P^(r+1)||B||_1 weakens this to the height-only price.
A norm at most 127 makes any nonzero c_K qualify, but uniform existence
of such a row is not supplied. The code-word obstruction concerns a
different, full-window supplier and does not refute this conditional lemma.

## Exact reuse accounting

Let F_N=F_L+X^L G with N=L+ell. Multiplying the old row by X^ell
makes its residual a multiple of X^N regardless of the new digits.
Its degree becomes r+ell, and direct evaluation gives

\[
U_{new}=Q^\ell U,\quad V_{new}=Q^\ell V,\quad
D_{new}=Q^\ell D,\quad T_{new}=Q^\ell T.
\]

Therefore D_new/Q^N=D/Q^L and Q^N/T_new=Q^L/T. Rewriting the
old comparison supplies no additional source bound. If one also keeps
degree at most floor(3N/4), reuse is limited to N<=4(L-r).

The adaptive missing input is a sequence of certified nonzero comparisons
or independent pairs for the **same** alleged infinite native positive
source, with Q^N/T unbounded. It is not established by large rational
rank, a single cheap row or repeated shifts. Arbitrary exchanges and the
other native languages also remain outside this restricted consumer.

The positivity hypothesis cannot be dropped. The all-one digit sequence
has fixed source y=-1 and A=1,B=1-X. Its ratio at u is positive but
U=P-Q, V=P and D=0. This is not a positive native source.
