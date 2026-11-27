---
name: theory/models_computation/L9697_neighbor_predecessor_obstruction/_proof
title: "Proof of L9697"
desc: "The forced predecessor, two modulo-three exclusions, the ordinary cut lattice and the exact limit of repetition."
tags: []
sources: []
created: 2026-10-28T13:45:00Z
updated: 2026-10-28T13:45:00Z
---

# Proof of L9697

From $2^a x=3p+1$ and the required incoming exponent $b=a+v-1$,

$$
3q+1=2^b y=2^{a-1}(x+1),\qquad
q=\frac{p+(2^a-1)/3}{2}.
$$

For ordinary p this is integral only if $3\mid2^a-1$, that is, a is
even. For even $a\geq2$, both $p$ and $(2^a-1)/3$ are 1 modulo four,
so q is an odd integer. Positivity is immediate. If $x>1$,

$$
3q+1=2^{a-1}(x+1)<2^a x=3p+1,
$$

and $y=(x+1)/2^v\leq(x+1)/2<x$.

The incoming equation at p gives $p\equiv(-1)^{a_0}\pmod3$.
For $a=2h$, $(2^a-1)/3\equiv h\pmod3$. Reducing the formula for
q now gives exactly the two stated cases of $3\mid q$.
For odd a, $x\equiv-1\pmod3$, so $3\mid y$. No label of a native
closed 3x+1 cycle is divisible by three.

In the cyclic A/B language, every 2 is preceded by 1, and every 4
is preceded by 2. Thus each even incoming exponent fails the q test,
and every odd incoming exponent fails the y test. Repeating the word
does not change either local pair.

## The ordinary cut lattice

Every macro cut begins with the exact native exponents $(1,2)$.
The first equation and the exact valuation at the next phase give
$x\equiv11\pmod{16}$. The incoming macro exponent is 2 or 4, so
$x\equiv1\pmod3$. Therefore $x=48w-5$, with positive integer w.
Substitution into the two affine maps gives

$$
F_A(x)=\frac{9x+5}{8},\qquad F_B(x)=\frac{27x+23}{128},
$$

and hence $w\mapsto9w/8$ and $w\mapsto(27w+11)/128$.
Integrality of the ending w is respectively $8\mid w$ and
$w\equiv47\pmod{128}$. In particular every A input has $w\geq8$
and every B input has $w\geq47$.

## Why repetition gives prefixes but not closure

Fix a positive odd integer y and positive n,E with $2^E>3^n$.
Let $y_j$ be its actual native trajectory, with exponents $b_j$ and
prefix sums $B_j$. For the proposed type $(kn,kE-1)$ define

$$
R_j=2^{kE-1-B_j}y-3^{kn-j}y_j.
$$

For any fixed finite prefix length, all sufficiently large k make the
relevant exponents of two positive and all these residuals positive odd.
This follows from $(2^E/3^n)^k\to\infty$, with j fixed. Moreover

$$
R_j-3^{kn-j-1}=2^{b_{j+1}}R_{j+1}.
$$

Thus the positive-word numerator decoder takes exactly that finite
prefix. There is no uniform conclusion at $j=kn-1$. For example y=5
enters 1 and never returns, while at $(n,E)=(3,5)$ its first
1,10,50,100 decoder steps succeed for $k=5,20,88,173$.
This example is not asserted to be a neighbor of a closed nonterminal
source.

If y is periodic of primitive type $(m,F)$, a successful complete
decoder instead requires $kn=\ell m$ and $kE-1=\ell F$, hence

$$
k(mE-nF)=m,\qquad \gcd(k,\ell)=1,\qquad \ell\mid n.
$$

For that fixed target cycle there is at most one positive k. If it
also lies below an ordinary source maximum odd label X and is
nonterminal, then $m\leq(X-3)/2$ and $k\leq m$. Neither this finite
restriction nor arbitrarily long successful prefixes supplies existence.

## Controls

For an incoming edge of $mx+c$, the corresponding predecessor is
$(p+c(2^a-1)/m)/2$. When $\gcd(m,c)=1$, its integrality needs
$m\mid2^a-1$. The requirement is even a for coefficient three and
$4\mid a$ for coefficient five. The ordinary cut lattice above uses
positive offset one and coefficient three; it is not a premise for
the signed 3x-1 control cycles. Terminal 3x+1 repetitions have exponent
ratio two and cannot return with type $(kn,2kn-1)$.
