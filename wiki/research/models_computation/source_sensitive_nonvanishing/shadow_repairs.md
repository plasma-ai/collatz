---
name: research/models_computation/source_sensitive_nonvanishing/shadow_repairs
title: "Local shadows and variable return times"
desc: "Convex-hull widths, rational local-shadow separation and exact zero-return identities retain all costs but do not force a word property of one ordinary source."
tags: []
sources: []
created: 2026-10-29T07:00:00Z
updated: 2026-10-29T09:18:19Z
---

# Local shadows and variable return times

***

All statements below are author-recorded and concern explicitly local
word-uniform extractions unless a single actual source is specified.
Put p=243,q=128,R=115,lambda=p/q,mu=q/p and y=115t-9. For an actual
infinite native source,

```text
q y_(n+1)=p y_n+R epsilon_n,
xi=lim y_n lambda^(-n),
tau_n=(R/p)sum_(j>=0)epsilon_(n+j)mu^j,
xi lambda^n=y_n+tau_n.
```

N_n=(y_n+epsilon_n)/q is integral only on the actual native orbit.
With eta=xi/q and e_n=eta lambda^n-N_n,

```text
e_n=(-mu epsilon_n+(1-mu)sum_(j>=1)epsilon_(n+j)mu^j)/q,
q N_(n+1)-p N_n=epsilon_(n+1)-epsilon_n.
```

Every formal binary word supplies this real error series, with
e_n in [0,1/p] for epsilon_n=0 and in [-1/p,0] for epsilon_n=1.
It does not supply integral N_n for an infinite ordinary source.

For any nonzero C(z)=sum c_i z^i in Z[z], the error in the integer-linear
recombination is sum c_i e_(n+i). Its real convex-hull width is
||h||_1/p, where h(z)=C(z)(z-1)/(1-mu z). The coefficient sum h(1)=0.
After removing an initial power of z, |h_0|=|c_0|>=1; the positive and
negative masses agree and each is at least one. Hence ||h||_1>=2.
This proves a width bound for the convex hull, not that the image fills it.

For C(z)=z-2 the first coefficients are 2,-473/243 and the remaining
negative geometric tail has mass 13/243. Since mu>1/2 that geometric
binary tail fills its interval. The entire image of h is

```text
[-2,-473/243] union [-13/243,13/243] union [473/243,2].
```

The error image is this set divided by p. This also explains why a
real-span bound alone does not handle rational scaling modulo one.

## Rational scaling modulo one


Let tau_n=(R/p)sum_(j>=0)epsilon_(n+j)mu^j, so
xi*lambda^n=y_n+tau_n. A formal tail supplies a real-shadow completion of a
finite integer prefix; it is never asserted to continue that integer
orbit. The past and future constraints are

    y_n == R q^(-k) sum_(j<k)epsilon_(n-k+j)p^(k-1-j)q^j (mod p^k),
    y_n == -R p^(-m) sum_(j<m)epsilon_(n+j)p^(m-1-j)q^j (mod q^m),
    y_n == 106 (mod R).

These are jointly realized by ordinary positive finite sources, using CRT
and an explicit positive lift. The lift is retained in each test.

Consider any fixed nonzero rational c. Shifting the observation forward h
times replaces c by c*mu^h. Choose h so the reduced denominator is odd,
and write that reduced coefficient as A/(m*3^s), gcd(m,6)=1.

If m does not divide R, varying the permitted integer lift gives a full
cycle of m/gcd(m,R)>=2 residues. Its circular hull has width at least1/2.
If m divides R and s>0, set k=ceil(s/5). Choose two k-letter pasts that
differ only in the oldest symbol. Their permitted y residues differ with
exact 3-valuation 5(k-1). After scaling, their circular displacement has
reduced denominator3^(s-5(k-1)), at most243 and greater than1. Its shorter
circular distance is at least1/243.

Keep the same future and perturb it far enough out to obtain a common,
strictly positive, arbitrarily small tail increment. The two displaced
copies of that increment have circular hull strictly wider than1/243.
These examples can have runs at most two: choose an alternating common
future, swap a distant 01 to10, and choose the shared part of the past
alternating as well. The tail increment is exactly

    (1-mu)^2 mu^L,

for an even distant L. All past/future guards are compatible. The test
uses 120 such four-source fixtures, s=1,...,10, m=1,5,23,115 and
A=1,2,17, with every entire original and endpoint retained. Every width
is strictly greater than1/243.

For completeness, the remaining case s=0,m|R has |c|>=1/R. On the full
binary language tau ranges over [0,1], since mu>1/2, so this case is
immediate. It also fails on the bounded-run language. That language has
extreme tails (001)^infinity and (110)^infinity with tau difference

    D=(1+mu-mu^2)/(1+mu+mu^2), D/R>1/p.

If 1/R<=|c|<=1/[p(1-mu)^2], the two extremes have circular distance
|c|D between1/p and1/2. For larger |c| choose a distant even-L swap so
|c|(1-mu)^2 mu^L lies in (1/p,1/(p*mu^2)], which is below1/2 here.
An exact boundary equality can be made strict by another, more distant,
disjoint swap. Thus bounded-run formal shadows also cannot be forced
into a fixed closed arc of length1/p by uniform rational rescaling.


These are local countertests, not restrictions on all source-dependent
normalizations. A restriction forced by one unchanged ordinary source
could rule out the combinations used here; no such restriction is proved.

## Zero-digit return sampling


This repair does attain the proposed one-sided width. Let n_k be successive
positions with epsilon=0, g_k=n_(k+1)-n_k, and

    N_k=y_(n_k)/q,  e_k=(xi*lambda^(n_k)-y_(n_k))/q.

All N_k are positive integers on an ordinary source, and 0<=e_k<=1/p.
For run cap two, g_k is 1,2 or3; consecutive g=1 are forbidden. Exact
composition, retaining the whole time interval, gives

    q^g N_(k+1) = p^g N_k + p^(g-1)-q^(g-1),
    q^g e_(k+1) = p^g e_k - (p^(g-1)-q^(g-1)).

For z_k=p e_k, this is the inverse system

    z_k=1-mu^(g-1)+mu^g z_(k+1).                 (RET)

Every allowed infinite gap word has its own bounded real solution of RET
in [0,1], obtained by contraction. Conversely it is just the binary word
obtained by concatenating 0 followed by g-1 ones. The no-consecutive-1
rule is exactly the remaining zero-run cap. Thus the narrow window still
imposes no extra condition on the formal return word. It is natural for
this variable-multiplier system.

The three inverse images of [0,1] are exactly

    [0,128/243],
    [115/243,44329/59049],
    [42665/59049,12464747/14348907].

The first two and the last two overlap. All 705 admissible gap words of
lengths1 through6, with 3833 return edges, were realized from positive
native finite sources. Every native guard, integer N_k, full return
identity, and exact rational error identity passed.

Dubickas's constant-base closed-window theorem assumes all consecutive
powers in a fixed closed interval of width 1/p when 1<q<p<q^2; its
Sturmian conclusion is in Theorems 1 and 3 of *Powers of a rational
number modulo 1 cannot lie in a small interval*, Acta Arith. 137 (2009),
[published text](https://www.impan.pl/shop/publication/transaction/download/product/82938).
The return sampling does not give that hypothesis:
the observations occur at n_k, and the multiplier is lambda^g_k. The
deposits are 0,R,R(p+q), not two consecutive integers. An illicit transfer
that discards these multiplier/deposit costs is refuted as an extraction
from the displayed window. No infinite ordinary counterexample is claimed.

For an equal gap block, the composed multiplier is lambda^G where G is the
sum of its gaps. Subtracting the two actual identities gives the same
q^G divisibility as applying (D) to the underlying binary block. This is
an exact return-time reformulation, not an independent repetition gain.
The full source, not just the error window, would have to supply additional
structure. A new variable-system height theorem remains unproved here.


## Factor counts and the reset price

For the triple-sum code epsilon'_i=epsilon_i+epsilon_(i+1)+epsilon_(i+2)-1
on the no000/no111 language, a length-m output factor has at most three
length-(m+2) preimages. Its first triple has prescribed sum 1 or 2,
giving three possibilities, and subsequent symbols are determined.
Therefore p_e(m+2)<=3p_image(m). A single early collision in the image
does not bound the entire factor count of the input. A full-shift affine
classification also does not classify iteration on a smaller image
language with new source information. Such information is still missing.

For the reset tape d_i=6+i+Thue(i), equal length-m factors separated by D
do not have a common multiplier: their k-th expanded deposit terms are
twisted by 3^((m-k-1)D)2^(kD). The weights depend on k. Thus the simple
constant-multiplier cancellation fails. The exact reset recurrence
2^T_i M_i=3^S_i M+E_i, E_(i+1)=3^d_i E_i+2^T_i,
T_i=S_i+i+d_i-6 still keeps all i unit terms and the entire odd 3-free
M_i of quadratic logarithmic height. A variable-multiplier argument
with those costs is open; low Thue complexity alone supplies no such tool.

Run the evidence entry point with `--part shadow_identities`,
`--part shadow_returns`, and `--part triple_code`. Exact inputs are fixed
in the local helper functions. The first two parts include the frozen
direct fixture and all 40 reset endpoints with terminal oddness checked.
The control cycles remain in the [evidence index](evidence/_index.md);
these local calculations exclude no ordinary source on their own.

The [coupled-price analysis](coupled_prices.md) retains L10919's exact
prefix bounds and L10920's separated periodic comparisons. Neither supplies
a uniform source-conditioned upper estimate. The full common-past gain
is spent by the original-coordinate primitive content in the tested family.
