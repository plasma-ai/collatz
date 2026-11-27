---
name: theory/g0_cycles/L9041_fixed_one_run_modular_core/_proof
desc: "A modular return supplies a full-identity target for every fixed one-run length."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# theory/g0_cycles/L9041_fixed_one_run_modular_core/_proof

***

Let q_r=3^r-2^r. Choose a nonbinary positive balanced word Z of length d,
sum 2d, satisfying

    q_r divides N(Z)-D(Z).

Put V=Z 1^r and

    lambda=(N(V)-D(V))/(2 q_r 3^d),   mu=1-lambda.

For every n>=d, replace

    1^r 2^n -> V 2^(n-d).

The cells agree and, because

    N(1^r 2^n)-D = 2 q_r 3^n,
    N(V 2^(n-d))-D = (N(V)-D(V))3^(n-d),

this is the full identity N_t=lambda N+mu D. The numerator N(V)-D(V)
is divisible by 2q_r: use

    N(V)-D(V)=3^r(N(Z)-D(Z))+4^d*2q_r.

Consequently lambda and mu have only powers of three in their denominators.
The replacement saves at least one block, since a nonbinary balanced Z
has fewer than d exponents above one. The common identity composes through
arbitrarily many blocks with the same r and independently varying n>=d.
For r>=2 the coefficient lambda is positive: N(Z)>0 and
2q_r-3^r=3^r-2^(r+1)>0 give the required lower bound. The r=1 instance
can use Z=13 explicitly.

Existence of such a Z is elementary. The affine map

    F(x)=(9x+5)/16 mod q_r

is a permutation of the finite residue ring. Its orbit of one returns,
say after m>=1 steps. Then Z=(13)^m, d=2m, has the required property.
This is a genuine unbounded construction, not an extrapolated census.
It may have a poor threshold and it does not align different r through
one common map.


For r=3 a short core is Z=(1,5,1,1), with N(Z)-D(Z)=190=10q_3.
It gives, for every n>=4,

    111 2^n -> 1511111 2^(n-4),
    81 N(t)=391 N(w)-310 D.

The evidence replays r=1,...,8 using the permutation return, mixed lengths
within each fixed r, and double/triple presentations. It also checks the
short r=3 identity for n=4,...,40. The existence proof, rather than this
finite range, supplies arbitrary r. Its threshold need not be small and
different r values need not share a common affine map.

The [[research/g0_cycles/recursive_denominator_targets/algebra|full-source algebra]] gives the following
consequence. When a literal target has the same K,A and
N(t)=lambda N(w)+mu D with lambda,mu in Z[1/6], ordinary closure transfers
because D is prime to six. Every rotation is then integral. For a
primitive binary source a nonbinary same-cell target has smaller primitive
rank: either its root is shorter, lowering A-K, or its count b decreases.
The positive unit-three hypothesis excludes the cycle of one, since a
nontrivial ordinary source has A<2K. For lambda=a/s reduced with s supported
on two and three, the full rational gcd is

    gcd(N(t),D)=g gcd(a,D/g),    g=gcd(N(w),D).

These statements do not preserve exact gcd for every rational source and
do not cover ordinary sources outside the specified language. The native
3x-1 and 5x+1 cycles, negative 3x+1 cycles and positive one are retained in
the evidence. Their sign, forcing or multiplier hypotheses differ from
this positive unit-three descent.
