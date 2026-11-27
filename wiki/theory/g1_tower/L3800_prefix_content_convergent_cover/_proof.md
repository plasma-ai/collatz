---
name: theory/g1_tower/L3800_prefix_content_convergent_cover/_proof
desc: Every sufficiently cheap full-content prefix center in the main valuation case comes from an explicit power-ratio convergent.
tags: []
sources: []
created: 2026-10-28T11:10:47Z
updated: 2026-10-28T11:10:47Z
---

# theory/g1_tower/L3800_prefix_content_convergent_cover/_proof

***

## Conventions

Write the complete normalized path as

```text
2^K_i m_(i+1) = 3^D_i m_i + C_i,
N_j = sum_(i<j) K_i,  S_j = sum_(i<j) D_i,
U_j = 2^N_j m_j / 3^S_j = M + sum_(i<j) t_i,
t_i = 2^N_i C_i / 3^S_(i+1).
```

All banks and tolls are positive integers prime to six. The source M is
one fixed ordinary integer on an infinite path. The pointwise floor is
`log2 C_i <= .951 K_i`, and the real envelope has one fixed constant c.
All identities below are finite. Any use of an infinite path keeps this one-source quantifier.

For reduced rational q0,qj with A=M+q0>0 and B=m_j+qj>0, put

```text
b=den(q0), d=den(qj), L=lcm(b,d),
alpha=b*A, beta=d*B, U=L*A, V=L*B,
R=2^N V-3^S U != 0, g=gcd(3^S U,R),
P=3^S U/g, Q=R/g,
H(u/v)=max(|u|,v),
W=(M+1)H(q0)H(qj)out(Q), J=log2 W,
delta'=|B-3^S A/2^N|.
```

Here N=N_j, S=S_j, a=log2(3), and E_j=log2(U_j/M).
Every gcd is the full integer gcd; `out` removes only 2 and 3.
The desired, but unproved, cofinal supplier is

```text
W <= 2^((1-delta)N_j) for some fixed delta>0.          (C)
```

Every mention of a cheap cofinal center below refers to (C); it is not
an existence conclusion of these formulas.

## A further repair: impose the full source content in the lattice

The preceding lattice minimized a real/ternary error, while the outside
source gcd was merely measured afterward. The strongest immediate
repair is to impose that gcd in the same vector, rather than hope it
occurs. If alpha=num(M+q0) and c=out(alpha), use the lattice

```text
Lambda = {(d,u) in Z^2:
          2^s divides d, c*3^w divides m_j d+u}.       (P12)
```

Here s,w are nonnegative integers. The determinant is exactly `2^s c 3^w`.
A reduced primitive vector in this lattice has denominator coprime to
c*3^w (and hence to three when w>0), and its
outside common content with alpha is exactly c. The lattice is reduced
toward the same real target slope as before, with its integer vectors
carried through every operation. There is no separate optimization of
content and precision. Coherent transport retains
[[theory/g1_tower/L3799_primitive_direction_transport/_index|L3799's exact denominator price]], so
each index is allowed a newly chosen direction here.

For a prefix source A=U_e, c=m_e. When 3 does not divide d, in the main valuation case of
[[theory/g1_tower/L3798_two_boundary_primitive_price/_index|the endpoint-lattice calculation]], full source content makes the lower estimate an equality:

```text
kappa_e=(M+1)H(U_e-M)/(2^N_e m_e) >= 1,
Theta=H(u/d)|u-delta0*d|/(2^s 3^w),
W=2^N_j kappa_e Theta.                              (P13)
```

Here delta0=3^S_j U_e/2^N_j-m_j, and s and w are the actual denominator and shifted-bank valuations,
not just the minimum valuations specified in the search. Formula
(P13) follows from the exact main-case identity in [[theory/g1_tower/L3798_two_boundary_primitive_price/_index|the two-boundary price]] by setting
out(g)=m_e; the factor kappa_e retains the full original source price.
The larger lattice determinant strengthens the two-direction comparison
to

```text
c <= (H_1/H_2)Theta_2+(H_2/H_1)Theta_1.              (P14)
```

Thus imposing maximal content is not free. It enlarges the lattice
determinant by exactly the common factor being requested. An exceptional
direction can still occur; (P14) does not exclude it.

`endpoint_source_content.py` tested this construction on prefix centers
and a spread of current-prefix convergents, including the whole outside
source factor rather than selected convenient primes. It performed
13,229 nonzero exact evaluations and checked (P13) in 3,370 main cases.
The source-one minima at j=8,16,32 were respectively 1.144057,
1.449327,1.503683 times N. At j=16 the best center is the prefix at
e=12 with about 112.809 bits of outside source factor imposed; at j=32
it is e=16 with about 267.612 bits. Thus the experiment does realize
large compatible outside gcds and pay them exactly. It does not turn
that content into the required real accuracy. The actual regular and
burst endpoint-8 minima were 2.053355 and 2.078195 times N, with their
entire varying finite source paid. Both cyclic controls remain admitted.

Standing: (P12)--(P14) are proved; the numerical construction is a finite
test. The cofinal existence of a direction satisfying
`kappa_e Theta<=2^(-delta N_j)` is unknown. This is a precisely priced
supplier in the prefix/full-content class, not a new theorem against
L527 or a claim that the class exhausts all useful centers.

## Complete convergent reduction for a cheap full-content prefix center

The imposed-content construction has a further exact reduction, which
removes the finite search bound on the outside denominator part. Fix
e<j and write L=N_j-N_e, T=S_j-S_e. In the main case,

```text
d=2^s 3^z r, 0<=s<L, gcd(r,6)=1,
beta=m_j d+u=m_e 3^w b, w=v3(beta),
z,w>=0, z*w=0, T+z-w>0.
```

Here b denotes the remaining shifted-bank numerator factor.
Primitivity gives gcd(b,r)=1 and gcd(r,6m_e)=1; b is prime to three
and is odd when s>0. Clearing the common denominator
`2^s 3^max(S_e,z) r` and taking the entire gcd gives
`g=2^(N_e+s) 3^(max(S_e,z)-z+w) m_e`. Its outside part is exactly
m_e; its binary and ternary valuations follow from s<L and
T+z-w>0. Every source and endpoint denominator has therefore been
eliminated exactly. The global primitive pair is

```text
P=3^(T+z-w)r,
Q=2^(L-s)b-3^(T+z-w)r,
W=(M+1)H(U_e-M) H(u/d) |Q|.                         (P15)
```

In particular Q is odd and prime to three. This is a global primitive
pair, not the unnormalized residual of a local edge. The entire source
bank m_e has been removed by the actual common gcd, and it is still
charged through `(M+1)H(U_e-M)>=2^N_e m_e`.

Since H(u/d)>=2^s 3^z r, any candidate with W<2^(N_j-1) obeys

```text
r |Q| < 2^(L-s-1)/(m_e 3^z) <= 2^(L-s-1),
|b/r - 3^(T+z-w)/2^(L-s)| < 1/(2r^2).               (P16)
```

Therefore b/r must be an ordinary continued-fraction convergent of the
**pure power ratio** `3^(T+z-w)/2^(L-s)`. This is not an assumption that
the center approximates an unknown algebraic limit. The ratio is an
explicit rational number obtained after complete bank elimination.

For clarity, the elementary convergent criterion used here can be
proved without a Diophantine black box. Take consecutive convergents
p_n/q_n,p_(n+1)/q_(n+1) with q_n<=r<q_(n+1). Their column determinant
is a unit and their errors q_n x-p_n have opposite signs. Express
(b,r) as an integral combination of those two columns. Unless b/r is
p_n/q_n, the coefficient of the second column is nonzero. Positivity
and the bound r<q_(n+1) force the coefficients to have opposite signs,
so the two error contributions have the same sign and
`|q_n x-p_n|<=|r x-b|`. The nonzero determinant then satisfies

```text
1 <= |b q_n-r p_n|
  <= (q_n+r)|r x-b| < (q_n+r)/(2r) <= 1,
```

a contradiction. If x is rational and r is at least its reduced
denominator, the elementary separation of unequal reduced rationals
already contradicts the proposed error bound. This also handles
termination of the continued fraction. Equality with x would give
Q=0, which is excluded independently here by the valuation case.

Every linearly cheap cofinal center eventually satisfies the one-bit
threshold in (P16). Thus this class can be tested at a finite endpoint
by enumerating all prefix cuts e, s<L, and the convergents of the
displayed rational powers. When z=0, use 0<=w<T; when z>0, w=0 and
the necessary source-height bound
`(M+1)H(U_e-M)3^z<2^(N_j-1)` bounds z. Thus every ternary denominator
part is paid too. There is no omitted arbitrary denominator height or
outside factor in that enumeration. Binary/ternary saturated
cases and unsaturated source gcds remain outside this particular cover;
they are not silently discarded from the whole-pillar problem.

This is a necessary condition on a useful center, not an existence
statement. Positivity and the toll floor have not been shown to select
a useful convergent. The distinction is essential: (P16) alone does
not imply a nonzero residual of sufficiently low charge.

### Complete finite cover test

`endpoint_convergent_cover.py` verifies the elementary criterion in a
small rational box, then runs the complete cover just described. At
source-one endpoints j=8 and j=16 it covers every prefix cut, every
main-case pair s,w, and every outside denominator part, by the
convergent reduction, including all ternary denominator parts. It
checked 3,354,476 and 41,261,315 convergents respectively, pricing
119,918 and 1,630,400 candidates that survived the
immediate height bounds. Neither endpoint has a candidate in this
class with W<2^(N-1). Late source cuts whose source height alone exceeds
the threshold are excluded by that exact inequality, not sampled away.

The regular and shallow-burst actual controls at j=8 also have no such
candidate; their checks include 7,837 and 88,603 convergents after the
immediate source/denominator bound is applied before enumeration.
Most actual source cuts are already too expensive. These finite sources
still vary and are not evidence of an infinite integer path.

The same code admits the bounded cycles and the actual seed-seven
control. On four repetitions of (D,K,C)=(5,8,13), the best covered price
has J/N=.756700; on the one-edge (46,73) floor cycle it has .822767;
the actual seed-seven endpoint 6 has .619493. A claim that the cover
itself excludes these cyclic controls would be false.

`endpoint_cover_formula_check.py` separately checks 21,384 exact global
pairs, including 9,504 with a positive ternary denominator valuation.
It verifies P,Q and the entire W, rather than just the necessary
continued-fraction condition.

Standing: the cover criterion is proved. The finite empty results are
restricted to the full-content prefix class and those endpoints. The
statement that every hypothetical infinite path has a cofinal useful
convergent remains unknown. The computation gives no dimension-uniform
theorem constant and no fixed-integer path exclusion.

**Verification scope.** Author-recorded argument. The [[research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/two_place/endpoint_directions/evidence/_index|shared finite evidence]] replays the exact controls; no independent tier is inferred.
