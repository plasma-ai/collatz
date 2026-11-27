---
name: research/models_computation/exact_invariants_and_burst_ranks/source_elimination/exit_transfer
desc: Exact first-unforced branch maps retain the original rank debt and later head valuations.
tags: []
sources: []
created: '2026-10-26T20:00:00Z'
updated: '2026-10-26T20:00:00Z'
---

# research/models_computation/exact_invariants_and_burst_ranks/source_elimination/exit_transfer

***

These are exact transfers on one positive packet input. Use the
coordinates of [[theory/models_computation/source_elimination/L5258_shifted_exit_inverse_reserve/_index|L5258 the shifted exit bound]]:

    K=2r+1, A=3^K w, Z=2^e A-5,
    R=n+1=4(8/9)^ell*2^(3r+e)w-2(8/9)^ell-4,
    Z+1=(3/4)(9/8)^(ell+r)(R+2(8/9)^ell+4)-4.

Here ell>=3,r>=1,e in {1,2,3}; w is the actual positive odd free unit,
prime to three. The original binary and ternary guards are retained in
that claim. Local contraction is always compared with R. The following
algebra is author-recorded; it supplies no global selection theorem.


The following formulas are complete shortcut bursts where described as forward
maps; a B fold is a separate literal merger from the held elementary rule.
Each resulting canonical rank must still be compared with R using the displayed original-rank identity.

### e=1

Now Z=2A-5 is an A state. Set

    k=v2(3A-7),   m=(3A-7)/2^k,
    s=v3(3A-7+2^k).

Its complete burst is OE^k and its exact endpoint rank is

    rho(pi(m))=2^s(3A-7+2^k)/(3^s 2^k).            (P5)

The first cases are useful because their rebates are forced by the renewed
ternary reserve K>=3:

| k | s | canonical endpoint | canonical rank |
| --- | --- | --- | --- |
| 1 | 0 | (3A-7)/2 | (3A-5)/2 |
| 2 | 1 | (A-3)/2 | (A-1)/2 |
| 4 | 2 | (A-9)/12 | (A+3)/12 |

For other k, formula (P5) keeps the exact valuation and the excluded next
ternary digit. There is no assumed bound on k or s.

The rank comparison is an explicit terminal test:

    9*2^s(3A-7+2^k) <= 8*3^s*2^k R.               (P6)

Even the factors 1/4 at k=2 and 1/24 at k=4, relative to the current large
endpoint, need not repay the original factor in the displayed accumulated-debt identity.

### e=2

Let a=v2(A-1)>=1, j=a+2 and v=(A-1)/2^a. Then Z+1=2^j v and
the full forward burst is O^j E^k, where

    F=3^(a+2)v-1,  k=v2(F),  m=F/2^k,
    rho(pi(m))=2^s(F+2^k)/(3^s 2^k),
    s=v3(F+2^k).                                   (P7)

If 3^j v=1 mod4, the source is B and its elementary fold instead gives the
D state with canonical representative p=2A-3 and rank 2A-2. The parity guard
can be written v=(-1)^a mod4. The opposite residue is D and requires the
forward branch (P7), or another explicitly constructed merger. This is a
genuine split of the actual quotient v, not a choice of a favorable residue.

### e=3

Here Z=8A-5 is B with j=2. The actual forward burst has

    F=18A-10, k=v2(F)>=2, m=F/2^k,

and its rank is given by the same expression as (P7). A simpler certified
merger is the B fold to 4A-3 followed by its A step to

    p=3A-2,   rho(pi(p))=3A-1.                     (P8)

This need not be an actual forward endpoint of Z. Its literal attachment is
T^4(Z)=T(p), verified directly from OOEE at Z and O at p. Its leading ratio
to the original rank is approximately (9/32)(9/8)^(ell+r), which can exceed
one for large ell+r. Again a local rank reduction alone does not settle the
original-source comparison.

## Incoming heads after the transfer

The low-k branch shows why merely reapplying the two new formulas is not yet
an arithmetic recursion. For e=1,k=2, the canonical endpoint is

    m_c=(A-3)/2=3u_c,
    u_c=(3^(K-1)w-1)/2,  v3(m_c)=1.

When r>=2, its M-head expression is

    64u_c+5=32*3^(K-1)w-27,

with exact valuation 3. Its X_1 expression is

    384u_c+33=192*3^(K-1)w-159,

with exact valuation 1. Both ranks exceed the local rank, hence cannot repay
any still-positive original debt. The corresponding values in the two long
retained complementary examples have exactly these valuations. For r=1 the first
valuation is 2, also insufficient.

The merger identity for these heads only needs a canonical source m_c=3 mod4,
not specifically 3 mod8: T(m_c) is then odd and belongs to pi(m_c), while the
last trunk burst from 4m_c+1 is still OEE. This mild guard extension was checked
on the actual later endpoints; it does not repair their inadequate valuations.

At e=1,k=1, the d=0 M expression remains 24A-51 and has valuation one. At
e=2 on its B-fold branch, the new canonical source 2A-3 has valuation one
in itself; for r>=2 the M head is illegal and the X_1 head has valuation 3.
At the e=3 B/A endpoint 3A-2, the d=0 expression 48A-27 has valuation 3.
These last identities are exact where the source's literal merger guard holds;
they provide no uniformly paying head.

The live repair must retain the debt in the original-rank identity and
the exact residue transfer of the recursive map. It then needs a head
crossing the renewed affine reserve, or a distinct later meeting with a
proved original-rank payment.
Reindexing at Z with d=v3(Z)=0 discards the large shifted reserve K and is
not such a repair. No decreasing arithmetic parameter or complete selector
has been proved here.
