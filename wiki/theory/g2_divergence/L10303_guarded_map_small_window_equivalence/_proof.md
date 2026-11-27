---
name: theory/g2_divergence/L10303_guarded_map_small_window_equivalence/_proof
title: "Guarded ceiling runs and the critical nearest-integer window: argument"
desc: "For coprime q<p<2q, an infinite positive run on residues zero and minus one is equivalent to an all-time nearest-integer window of radius 1/p."
tags: []
sources: []
created: 2026-10-29T00:21:11Z
updated: 2026-10-29T00:21:11Z
---

# Guarded ceiling runs and the critical nearest-integer window: argument

***

Let p,q be coprime, q>=2, q<p<2q, lambda=p/q and rho=q/p. Consider the
guarded map

    h'=(p h+(p-q)e)/q,
    h mod q in {0,q-1}, e=1_(h=-1 mod q).

Since 0<p-q<q it is exactly ceil(p h/q) on that guard. The following are
equivalent:

1. Some positive integer h has an infinite guarded run.
2. Some eta>0 satisfies ||eta lambda^j||<=1/p for every j>=0.
3. Some eta!=0 satisfies that inequality for every sufficiently large j.

This is an author-recorded argument; no external nonexistence theorem is consumed.

**Forward proof.** Set m_j=(h_j+e_j)/q. Then m_j is a positive integer and

    q m_(j+1)=p m_j+a_j, a_j=e_(j+1)-e_j.

The bounded correction gives a limit eta=lim m_j rho^j. It is positive:
h_j>=lambda^j h_0, and m_j>=h_j/q. With
r_j=eta lambda^j-m_j,

    r_j=(1/p)sum_(k>=0) a_(j+k)rho^k
       =(1/p)[-e_j+(1-rho)sum_(k>=1)e_(j+k)rho^(k-1)].  (W1)

The latter tail is a convex combination of zeros and ones, so
|r_j|<=1/p<1/2. Thus m_j is the nearest integer. The identities retain the
actual same integer h_0 throughout; eta is its real asymptotic parameter.

**Reverse proof.** Take the nearest integers m_j and r_j=eta lambda^j-m_j.
Then a_j=q m_(j+1)-p m_j=p r_j-q r_(j+1) is an integer of magnitude less
than 2, hence in {-1,0,1}. If a_j=1, r_j>0 and r_(j+1)<=0. Zeros preserve
this sign until the next nonzero a, which must be -1. The reverse argument
holds after -1. Nonzero a's therefore alternate. They cannot be eventually
absent: an eventual exact positive geometric integer sequence would force
q^k to divide one fixed positive integer for all k. They determine a binary
e by a_j=e_(j+1)-e_j. Then h_j=q m_j-e_j is an integral guarded run.

For completeness, m_0 cannot be 0. If m_0=0, the relation q m_1=a_0 and
|a_0|<=1 force m_1=a_0=0, and inductively all m_j=0, contradicting
eta lambda^j tending to infinity. This uses q>=2. Thus every h_j>=q-1>0.
Eventual windows reduce to all-time windows by one finite shift and a sign.

For an infinite positive run, r_j cannot vanish. If it did, all later
integer a would be zero by |q r_(j+1)|<1. Also |r_j| cannot equal 1/p:
equality forces the next r to be zero. Thus the closed bound in the
statement could equivalently be strict at each finite time. This does not
supply a uniform strict margin below 1/p.

The residual formula and its nonvanishing show that e_j=1 exactly when
r_j<0. This supplies the sign test used in an invariant-class application.
