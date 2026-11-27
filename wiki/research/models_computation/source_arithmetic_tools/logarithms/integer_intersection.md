---
name: research/models_computation/source_arithmetic_tools/logarithms/integer_intersection
title: "Exact native exit distance and short-interval intersections"
desc: "The dyadic exit distance includes residual bits; a sufficient cofinal count bound remains open after exact finite cylinder tests."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T00:00:00Z
---

# Exact native exit distance and short-interval intersections

***

Put p=243,q=128,R=115 and u=q/p. The native recurrence is
q y_(i+1)=p y_i+R e_i with e_i in {0,1} and y_0=106 modulo115.
All assertions on ordinary paths keep one positive original. Define
the compact dyadic set

    E={-(R/p) sum_(k>=0)e_k u^k : e_k in {0,1}} subset Z_2.

Its two first-letter cylinders have residues 0 and -1 modulo128;
their contractions are 2^-7. There are exactly 2^l level-l residue
classes modulo q^l. Their elementary dimension 1/7 does not exclude
any particular ordinary integer.

## Exact exit distance

If a positive integer y has L legal transitions and first illegal
endpoint y_L, put t=max(v2(y_L),v2(y_L+1)). Then 1<=t<=6 and

    dist_2(y,E)=2^(-(7L+t)).

The legal prefix is forced: a different digit at position k<L
has difference valuation exactly 7k. At the exit the next two
cylinders give y_L and y_L+R/p modulo q. Since R/p=1 modulo q,
their valuations are v2(y_L) and v2(y_L+1), both below7. Later
digits cannot change either valuation. All-zero and one-initial-one
tails attain those two distances. Pulling back the legal prefix
multiplies the distance by 2^-7L. This proves the formula.

Consequently effective termination on each bounded native source set
is equivalent to effective separation of that set from E, with
the exact residual term retained. Conditional on termination, finite
simultaneous simulation computes the separation. It does not produce
a linear bound in source bit length.

## Formal real errors do not supply the common integer orbit

For any binary word, its real tail
delta_n=(R/p)sum_(k>=0)e_(n+k)u^k gives formal errors
x_n=(delta_n-e_n)/q with |x_n|<=1/p and

    p x_n-q x_(n+1)=e_(n+1)-e_n.

This identity alone places no new restriction on a binary word.
It is a different condition to require a common eta>0 and ordinary
integers m_n with x_n=eta(p/q)^n-m_n. For example 0101... gives
x_(2k)=1/371 and x_(2k+1)=-1/371, satisfying the whole formal
error recurrence. Its forced source is -128/371, which is not an
ordinary integer. Periodic affine divisibility also rules it out.
Thus neither a blanket impossibility of real methods nor a necessity
of a particular dyadic proof follows from the formal error identity.

## A sufficient count bound with an open cofinal step

Let E_l be the 2^l least representatives in [0,115q^l) satisfying
the native class 106 modulo115 and one legal binary prefix of length
l. Put N_l=|E_l intersect [1,64^l]|. An infinite positive native
path has distinct endpoints and y_i+1<=r^i(y_0+1), where r=p/q.
Every endpoint has another legal length-l prefix and remains in the
native class. Hence for sufficiently large l,

    N_l >= floor((6l-log2(y_0+1))/log2 r)+1.

Indeed the endpoints up to the displayed index lie in [1,64^l],
which is below the full modulus, so they are distinct least
representatives. An effective cofinal bound N_l<=c l+C with
c<6/log2 r would therefore exclude an infinite native path. This
upper bound is open. A small mean-density heuristic does not prove it.

Exact meet-in-the-middle enumeration gives N_l=0 at
l=4,8,12,16,20,24,28,30,32,36. The respective minimum bit lengths
are 30,56,79,102,125,151,176,187,197,224. These finite zeros do not
establish a cofinal estimate. The enumeration uses modulus M=115q^l,
base q^l(106(q^l)^(-1) modulo115), and subset coefficients

    -115 q^k p^(-k-1) modulo M,  0<=k<l.

The [evidence](evidence/_index.md) retains the exact minima and
recomputes every listed level, the first-exit formula on 20000
positive native originals, and the formal alternating counterexample.
Run the research evidence with `--part integer_intersection` for
these checks alone. The
[[research/models_computation/source_arithmetic_tools/logarithms/homogeneous_contacts|mixed useful-height construction]]
is an independent repair; neither open input is proved by the other.
