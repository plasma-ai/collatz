---
name: theory/g1_tower/L3581_canonical_record_window/_proof
desc: "Canonical residue identity, its inverse, and the positive-toll cutoff."
tags: []
sources: []
created: 2026-10-26T16:47:02Z
updated: 2026-10-26T16:47:02Z
---

# theory/g1_tower/L3581_canonical_record_window/_proof

***

Fix kappa>0 and one actual positive odd original bank M and a composed prefix


```text
2^K M'=3^D M+A,       A>0.
```

All exponents and precisions below are integers. A record at (E,L,c) is
strong when L-log2(c)-kappa*E>1. For E>=0,L>=1 define


```text
c_M(E,L)=(2^L-3^E M) mod 2^(L+1),  0<c_M(E,L)<2^(L+1).  (P1)
```

It is odd and v2(3^E M+c_M(E,L))=L. For a local query (a,k), put
c=c_(M')(a,k), C=3^a A+2^K c, E=D+a and L=K+k. Then


```text
C mod 2^(L+1)=c_M(E,L).                                  (P2)
```

This follows because
3^E M+C=2^K(3^a M'+c), whose odd quotient after division by 2^L
is exactly 1 modulo 2. Conversely every (E,L) with E>=D,L>=K+1
comes from a unique (a,k) and its unique local least positive offset.
Thus the canonical image of ALL local queries is exactly the upper-right
window of the original table. Restricting to strong local records adds a
filter; it does not improve the original offset's quality. Finite tests
retain this distinction; local strength is an additional condition,
not part of the unrestricted query-window identity.

A stronger exact obstruction to raw transport follows just from positive
carry. Write a composed prefix as


```text
2^K_j M_j=3^D_j M+A_j.
```

If its first reset has exponent d_1 and positive toll A_1, every later
positive toll gives A_j/3^D_j >= A_1/3^d_1. A positive future offset c
at exponent a pulls back to C=3^a A_j+2^K_j c. With
L=v2(3^(a+D_j)M+C), ordinary positivity gives


```text
L-log2 C-kappa(a+D_j)
  <=log2(1+3^d_1 M/A_1)-kappa(a+D_j).                (B27)
```

Indeed 2^L<=3^(a+D_j)M+C, while
3^(a+D_j)M/C<=3^d_1 M/A_1. Thus once D_j is large enough no raw
positive pullback is a strong record, uniformly in the future exponent
and offset. This is a theorem about every positive-toll integer chain,
not an H1 exclusion and not an impossibility result for all arithmetic
matching. It sharpens the exact failure of naive positive transport.

The immediate repair is to reduce C to the least positive offset preserving
its exact valuation:


```text
c_bar=C modulo 2^(L+1),   0<c_bar<2^(L+1).           (B28)
```

Then v2(3^(a+D_j)M+c_bar)=L. A nonnegative integral multiple of 2^(L+1) is removed. When this
reduction is large, (B27)'s lower bound on the raw offset supplies no
corresponding lower bound on the reduced offset. The quality gain is log2(C/c_bar). If it exceeds the raw loss,
canonicalization recovers a strong original record. It is injective on
surviving pairs within a fixed prefix, since their (a+D_j,L) coordinates
recover (a,L-K_j), but records from different prefixes may coincide.
A useful global argument therefore needs a quantitative H1-specific
bound on these actual carry remainders. Cofinal survival would already
give distinct records because their exponents are at least D_j, which
tends to infinity. This is the precise remaining arithmetic input; the
full prefix cannot simply be discarded by taking a residue.
The window identity quantifies over all local queries, without a strong-record
filter. Within a fixed prefix it is a bijection of pairs. Across cofinal
prefixes, E>=D_j tends to infinity, which proves distinctness whenever
cofinal survivors are supplied. Nothing in the identity supplies that survival.
