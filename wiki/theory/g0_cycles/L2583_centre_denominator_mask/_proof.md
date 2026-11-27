---
name: theory/g0_cycles/L2583_centre_denominator_mask/_proof
desc: Summation by parts with the exact end term and common-denominator gcd.
tags: []
sources: []
created: 2026-10-27T09:07:01Z
updated: 2026-10-27T09:07:01Z
---

# theory/g0_cycles/L2583_centre_denominator_mask/_proof

***

Put M_i=3^(K-i)2^S_i, so M_0=3^K and M_K=2^E. The iterated
rows give

    D y_0=sum_(i=0..K-1) M_i/3.

Since M_(i+1)-M_i=M_i(2^e_i-3)/3, the summand equals
(M_(i+1)-M_i)kappa_(e_i). Summation by parts, with the end term
kept, gives

    D(y_0-kappa_(e_(K-1)))
      =sum_(i=0..K-1)M_i(kappa_(e_(i-1))-kappa_(e_i)).

Multiplication by C yields the asserted Q identity. As every C*kappa_e
is an integer, and L2186 gives q dividing D and gcd(n_0,q)=1,

    gcd(D,Q)=(D/q)gcd(q,C*n_0-q*C*kappa_(e_(K-1)))
             =(D/q)gcd(q,C).

Thus D divides Q precisely when gcd(q,C)=q, or q divides C. This
does not require q=1. The positive rational unit cycle
(19,31,49)/5 has word (1,1,3), D=q=C=5 and Q=90, proving the
failure of the stronger inference. When the only labels are 1 and 2,
the two branch denominators are -1 and 1, so C=1 and the original
integrality test is recovered.
