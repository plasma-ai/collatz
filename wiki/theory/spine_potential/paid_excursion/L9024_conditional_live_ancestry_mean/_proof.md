---
name: theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/_proof
desc: "Integer carry intervals bound cylinder multiplicity; an exponential word-mass tail gives the conditional mean and finite moments."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/spine_potential/paid_excursion/L9024_conditional_live_ancestry_mean/_proof

***

Let W have length t, h odd letters, and affine data P=3^h, Q=2^t,
B. Its prefix coefficients are lambda_j, with lambda_0=1. Expanding
the affine recurrence gives

    B/P = sum_(0<=j<t, W_j=1) 1/(3 lambda_j).

Every live prefix has lambda_j>=1. Thus 0<B/P<=h/3 for every
nonempty live word. The complete carry, not its sign or congruence
alone, is used here.

## Uniform cylinder multiplicity

Fix h,t and an endpoint residue modulo P. Choose any positive
integer z in that residue. Every admitted word has the integer
predecessor

    n=(Qz-B)/P,       Qz/P-h/3 <= n < Qz/P.

The endpoint congruence admits the whole native inverse word.
This follows by successively peeling its last letter: the even
inverse is 2z, and an odd inverse is (2z-1)/3 with the remaining
congruence divided by three. Every intermediate is positive. At
an admitted odd inverse the positive input is 2 modulo 3, hence
at least 2, so its predecessor is at least 1.

Different admitted words of this fixed length give different n:
the deterministic forward orbit of an integer has only one length-t
parity word. An interval of length h/3 contains at most
floor(h/3)+1 integers. Therefore the endpoint-cylinder multiplicity
at fixed (h,t) is at most floor(h/3)+1.

For live words, h<=t< h log_2 3<2h. There are at most h possible
lengths. For z in Z_3, choose a single positive representative of
z modulo 3^K and apply the preceding argument at every h<=K.
It follows that

    H_K(z) <= 1 + sum_(h=1)^K h(h/3+1)
           = 1+K(K+1)(2K+1)/18+K(K+1)/2 = F(K).

This bounds words, including possible repeated visits from one
source at different lengths. No disjoint-ancestry hypothesis or
positive-cycle exclusion has been inserted.

## The complete Haar tail

A word with h odd letters has an endpoint cylinder of normalized
Haar measure 3^(-h). For a fixed length t, terminal expansion gives

    sum_(W live, |W|=t) 3^(-h(W))
      <= sum_(W in {0,1}^t) 3^(-h(W)) lambda_W^(3/2)
       = ((sqrt(3)+1)/(2 sqrt(2)))^t < a^t,
    a=483/500<1.

For the displayed strict rational bound, squaring reduces it to
sqrt(3)<108289/62500, and 108289^2>3*62500^2. A word with more
than K odd letters has length at least K+1. Nonnegative summation
therefore gives

    integral (H-H_K) <= sum_(t=K+1)^infinity a^t
                     = a^(K+1)/(1-a).

This also proves that H is integrable and finite almost everywhere.
It does not assert finiteness at every 3-adic point.

## Conditional means

The class z=c modulo 3^o has measure 3^(-o). For every K,

    E[H | z=c mod 3^o]
      <= F(K)+3^o a^(K+1)/(1-a).

Take K=32o. The exact inequality 3*483^32<500^32 gives
3^o a^(32o)<=1, including o=0. Consequently

    E[H | z=c mod 3^o] <= F(32o)+a/(1-a)
                       = F(32o)+483/17.

The full tail is included; no limit over positive ordinary endpoint
averages is interchanged with the word-length limit.

## Every finite Haar moment

Put D_h=H_h-H_(h-1). The multiplicity argument gives
0<=D_h<=d_h=h(h/3+1). The word-mass argument gives
integral D_h<=a^h/(1-a). For finite p>=1,

    ||D_h||_p <= d_h^(1-1/p) (a^h/(1-a))^(1/p).

The right side is summable in h. Minkowski's inequality bounds
the L^p norms of all partial sums uniformly. Their monotone limit
is H, so monotone convergence proves H in L^p.

## Scope and controls

For the native negative sign, reflection changes the endpoint
cylinders by z -> -z; the word coefficients and Haar bounds are
unchanged. In particular H(-1)=infinity is allowed: every all-odd
word is admitted there. Finite moments do not exclude that cycle.
For multiplier five the coefficients, cylinder masses and tail
constant must all be recomputed; the specific constants here are
for multiplier three.

The use of positive ordinary representatives proves the finite
multiplicity bound. It does not select an ordinary integer with a
small value of the infinite H. That remaining implication requires
additional arithmetic.
