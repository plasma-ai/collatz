---
name: theory/models_computation/L11861_quadratic_positive_filter_delay/_proof
desc: "A binary family with no adjacent zeros has exact quadratic delay for positive filters at one length, while shorter certificates remain affordable; proof."
tags: []
sources: []
created: 2026-10-29T10:15:00Z
updated: 2026-10-29T10:15:00Z
---

# theory/models_computation/L11861_quadratic_positive_filter_delay/_proof

***

**Standing.** Author-recorded.

Put r=9/8, Q_(i,j)=e_(i+j+1)-e_(i+j) for 0<=i<m, j>=0.

For odd a>=3 put

    b=a+2, t=(a-1)/2, m=a+b-1=2a+1, D=tb.

Start e_0,...,e_(a-1)=101...101 and extend by

    e_(n+a)=e_n+1_{n=ell*b-1 for some 1<=ell<=t}.

The pulse residues mod a are 1,3,...,a-2, so each zero residue flips
exactly once to one. The word stays binary, has no 00, and is all ones
from position D onwards. Its length-a block counts satisfy

    S_n=sum_(i<a)e_(n+i)=(a+1)/2+min(t,floor(n/b)).

Let a_i be the m triangular coefficients of
A(x)=(1+...+x^(a-1))(1+...+x^(b-1)). Then

    V_n=sum_(i<m)a_i e_(n+i)=sum_(j<b)S_(n+j),
    V_(n+1)-V_n=S_(n+b)-S_n
                       =1 for n<D, and 0 for n>=D.

Thus a dot Q_j=1 for j<D and zero afterwards. If Qc=0 and c>=0,

    0=a dot Qc=sum_(j<D)c_j.

Every such filter is supported at positions >=D. Conversely x^D works
on the all-one suffix. The exact least integer evaluation at this m is

    C_m(e)=min_{0!=c in Z_{>=0}[x], Qc=0}c(r)=r^D,
    D=(a^2+a-2)/2.

Consequently the necessary degree can be quadratic in m, and C_m has
no universal exponential-in-m upper bound. Its best positive-cone floor
8^(m+1)/r^D-1 tends to -1. At a=71, m=143, D=2555 it is already negative.
This is an optimal-cost counterexample, not an inefficient search.


## An alternate length

Before its first pulse,

    e_i=e_(i+a), 0<=i<b-1=a+1.

Hence c_alt=1+x+...+x^(a-1) has constant output for ell+1 positions,
where ell=a+1. On the same original source its positive-cone floor is

    8^(ell+1)/c_alt(r)-1 = 8^ell/(r^a-1)-1 -> infinity.

Thus the family has affordable certificates at other lengths. This is a
statement about these words, not a universal choice-of-length theorem.
