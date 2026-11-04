---
name: research/models_computation/ct_finite_orbits/coupled_headers
title: Coupled headers for four class transpositions
desc: |
  Four individual class transpositions implement an exact mixed-base
  instruction that retains a consumed run as digit history. Signed growth
  reduces orbit finiteness to uniform halting; a universal scanner is missing.
tags: []
sources: []
created: 2026-11-04T00:00:00Z
updated: 2026-11-04T00:00:00Z
---

# Coupled headers for four class transpositions

***

This author-recorded argument gives a closed arithmetic instruction using
four individual canonical class transpositions. It has finite exact checks
and no independent examination. It does not establish universality or
improve an undecidability bound. The
[[research/models_computation/ct_finite_orbits/four_generators|finite-helper
argument identifies group orbits with components of an endpoint map]]. Here
the delimiter and converted run are coupled so that the affine offset
retains their geometric sum.

## Parameters and finite helpers

Let p,q be integers satisfying

    p>=2,       p divides q-1,       q>=2p,

and put k=q-1 and D=kq. Choose distinct headers c_0,c_1 and output digits
d_0,d_1 with

    0<c_i<k,       p does not divide c_i,       p<=d_i<=q-p.

The output digits may coincide. No primality assumption is made; p and q
are coprime because p divides q-1. With tau denoting a canonical class
transposition, take exactly four letters:

    J = tau_{0(2),1(2)},
    A = tau_{0(2p),1(2q)},
    G_i = tau_{(2qc_i)(2D),(2kd_i+1)(2D)},       i=0,1.

All residues are canonical, and each letter swaps disjoint classes by
parity. The even class of A has payload divisible by p, whereas those of
G_i have payload qc_i, which is not divisible by p. The two headers give
different source classes, and none of these letters has J's full even
support. Thus the four letters are distinct, even when d_0=d_1.

After J's pairs are contracted, A gives pt <-> qt. Every nonzero payload
has a unique expression x=u p^a q^b with neither p nor q dividing u. Its
helper component is the finite chain

    u p^(N-j) q^j,       0<=j<=N,       N=a+b.

The exponents count whole powers, so partial factors of composite p or q
remain in u. For N>=1, the endpoints are n=u p^N and R(n)=u q^N. The
letters G_i give the payload maps

    F_i: qc_i+Dt -> kd_i+Dt.

Their sources are divisible by q and not by p; their targets are divisible
by p and not by q. Hence they attach only to the corresponding endpoints.
Source classes are disjoint; target classes are disjoint exactly when d_0!=d_1.
Contracting the chains therefore gives a deterministic partial map P on

    X_{p,q}={n in Z: p divides n and q does not divide n}.

Singleton helper components have no gate attachments. Zero contributes
only {0,1}, where J and A agree and both G_i act trivially. Consequently
all four-CT orbits are finite exactly when every weak component of P is
finite, with negative integers and partial factors included.

## The coupled instruction

For n in X_{p,q}, write uniquely

    n=p^a(kz+c),       a>=1,       0<c<k,       p does not divide c.

Here a is the maximal whole-p exponent and z is an integer. The instruction
halts if c is neither chosen header. Otherwise q=1 modulo k gives the
exact source test R(n)=qc_i modulo D, and the return is

    P(n)=q^a(kz+c_i)+kd_i-qc_i
        =k [q^a z+c_i(q+q^2+...+q^(a-1))+d_i]
        =k B_{d_i}(B_{c_i}^{a-1}(z)),       B_j(z)=qz+j.

The sum is empty when a=1. The output is divisible by p, and modulo q it
equals -d_i, so it again belongs to X_{p,q}. It has another unique
decomposition of the same form; a wrong next header is an actual halt.

For z>=0, the bracketed quantity appends a-1 copies of digit c_i and then
digit d_i to the base-q representation of z. The consumed run is retained
as digit history, with an independently chosen last digit. For
k=2^L and p=2^h, the input reads whole groups of h binary zero bits,
then an L-bit header and the remaining binary tail. Any leftover zero bits
stay inside the header. The output supplies L binary zero bits before
the new integer is read again in binary. This is an exact mixed-base
operation, not an ordinary binary appendant.

For example, p=4,q=9,k=8 allows c in {1,2,3,5,6,7} and d in {4,5}.
The header c=2 retains a leftover factor of 2. With rules (2,5),(5,4),
the instruction gives

    416=4^2(8*3+2) -> 2128=4^2(8*16+5) -> 10760=4(8*336+2).

## Growth and all signed inputs

The canonical maps preserve sign. Put u=kz+c. If n>0 then u>=c, and
q^a-p^a>=q-p gives

    P(n)-n >= (q-p)c+kd-qc = kd-pc > 0.

If n<0 then |u|>=k-c, and

    |P(n)|-|n| >= (q-p)(k-c)-kd+qc
                    =k(q-p-d)+pc > 0.

The stated output-digit range supplies both strict inequalities. Thus
every permitted return increases absolute value and there are no directed
cycles. Every predecessor of a terminal value has smaller absolute value,
so its entire predecessor component is finite. In a deterministic partial
graph whose forward orbits all halt, each weak component has one terminal
value. Therefore all four-CT orbits are finite if and only if every signed
header configuration halts.

Negation replaces each pair (c,d) by (k-c,q-d), preserving its allowed
ranges. Choosing distinct complementary headers with

    (c_1,d_1)=(k-c_0,q-d_0)

makes the negative and positive machines agree after exchanging rule names.
For a general pair, the all-integer condition requires uniform halting of
both the positive machine and its reflected pair.

## Executable scope and the missing scanner

From the repository root, run

    uv run --no-sync python wiki/research/models_computation/ct_finite_orbits/evidence/coupled_headers.py

The checker uses exact integers and the shared evidence harness. It takes
seconds and compares the digit instruction with literal CT paths on signed
tails, including terminal headers, coincident targets, composite bases,
reflection, the displayed example, and zero. Its failures remain active
under Python optimization. These finite checks concern the correspondence
and do not decide global halting.

The attempted direct binary-tag connection fails at the representation of
the retained digits: a fixed binary prefix acts with slope 2^j on an
affine binary word code, whereas B_i acts with slope q. In the binary
specialization q=2^L+1, these slopes cannot agree on infinitely many tail
codes. The next construction must supply an unbounded scanner that reads
the retained q-ary runs through their binary reparse, implements a known
universal source instruction, and keeps unintended signed configurations
terminating in the halting case. The formulas above supply the coupled
instruction and its orbit correspondence, but not that scanner.
