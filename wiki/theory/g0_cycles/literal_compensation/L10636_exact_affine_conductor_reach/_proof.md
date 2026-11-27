---
name: theory/g0_cycles/literal_compensation/L10636_exact_affine_conductor_reach/_proof
desc: "Complete author argument and exact scope for L10636."
tags: []
sources: []
created: 2026-10-29T16:25:13Z
updated: 2026-10-29T16:25:13Z
---

# theory/g0_cycles/literal_compensation/L10636_exact_affine_conductor_reach/_proof

***

Put L_w(X)=(3^K X+N(w)b)/2^A and D=2^A-3^K.
Composing the individual rows gives
N(w)=sum over 0<=i<K of 3^(K-1-i) 2^(e_0+...+e_(i-1)).
Its cyclic unit-forcing point is N(w)/D; D and every rotated
cyclic numerator are odd and coprime to three in the denominator.

## Exact reach and interfaces

Necessity follows prime by prime outside two and three: evaluating an
affine map over Z[1/6] cannot introduce another denominator prime or
increase its valuation. For sufficiency write x=n/q in lowest terms
and y=M/q, choose a power s of two larger than q, and solve
a*n=s*M modulo q with 1<=a<=q (a=1 if q=1). Then

    alpha=a/s, beta=(s*M-a*n)/(s*q)

are dyadic, 0<alpha<1, and alpha*x+beta=y.

If w,v have equal counts, both return multipliers agree. The two sides
of T L_w=L_v T have equal slopes and agree at the source fixed point;
their constant terms therefore agree. Setting

    T_i=L_(v[:i]) T L_(w[:i])^(-1)

gives T_(i+1) L_(e_i)=L_(f_i) T_i and T_K=T_0. Every coefficient
is in Z[1/6]. With D shared, the reach condition is exactly
gcd(N(w),D) dividing N(v). Unequal counts retain the point-reach
equivalence, but do not automatically give the same uniform intertwiner.

The argument consumes v. It is an admission and representation theorem,
not a supplier of a useful target. In particular it is not an obstruction
on an ordinary source, whose conductor is one.

## Exact counterexamples to stronger assertions

Smooth affine reach need not preserve the conductor. For w=13, v=22,
D=7 and N(w)=5,N(v)=7, the positive chart (7X+3b)/8 maps 5/7 to 1.
Its slope is not a unit of Z[1/6]. This trivial target is not a
nontrivial ordinary descent.

For w=(1^12,2,3,7) the target 111311111212125 has conductor 13,
start 131/13 and maximum 1853/13. The source conductor is
2428309=13*186793 and its maximum is 2188171493/2428309. The exact chart

    T_b(X)=(933965X+15573069b)/2097152

has 933965=5*186793 and intertwines the full fifteen-letter returns.
Writing its coefficients as alpha,beta, the first four actual phases
with prefix 111 give the signed dyadic law
(alpha-3,-1,8-3beta,2beta-4). All four entries are nonzero; their
sum is not asserted to be one. Every adjacent interface is checked.
This is an explicit complete certificate for an already specified word.

Congruence of transported charts modulo D does not imply a literal
seam. At forcing b=5 the native cycle through 347 has word
11113111122412122 and maximum 3397; the lower cycle through 187 has
word 11111211212321115 and maximum 2773. D=5077565. Starting with the
identity chart, full transport gives X-(D/2^22)b, congruent to the
identity modulo D but with actual seam defect -25387825/4194304.
The exact repair (3X+91b)/8 intertwines both whole words and maps
347 to 187. It still consumes the selected target word.

Two corresponding positive controls are 3x+59 through 181 to 217,
chart (25X+41b)/32, maxima 751 to 559, and 5x+1 through 13 to 17,
chart (X+21b)/2, maxima 83 to 43. The latter uses Z[1/10].
They do not lower the least native cycles in the reverse direction.

A rank-decreasing compatible construction cannot cover a least
compatible native source at its counts. This tautological exclusion
does not characterize the missing ordinary selector. There are at most
tau(D) nonempty divisibility classes to minimize, including the g=D
ordinary class; dropping that class assumes the target conclusion.
Nor is a repeated balanced presentation necessarily coprime: w=(122)^4
has D=517135, N=2378821, gcd=103427 and conductor 5.
