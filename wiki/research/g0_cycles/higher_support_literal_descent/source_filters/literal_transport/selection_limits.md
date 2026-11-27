---
name: research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/selection_limits
desc: "Conductor inheritance does not forbid a selector; exact positive-window subfamilies and formal polynomial returns have narrower tested limits."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/selection_limits

***

The open input is a changed positive ordinary literal target below one least
hypothetical source. The following statements locate restrictions on proposed
suppliers; they do not establish impossibility of an ordinary-source supplier.
All standing is author-recorded.

## Whole-determinant inheritance

For a source w with length K, total A and extended prefix S, put
D=2^A-m^K and N_w=sum_j m^(K-1-j)*2^S(j). Its root with forcing b is
b*N_w/D. For the window matrix M_(j,t)=2^S(j-t), permitted target labels
sigma(j)=j-c_j and U_j=m^c_j*2^H(sigma(j)), the identity MB=U gives

    N_v = (sum_t m^(-t)*B_t)*N_w (mod D)

whenever every B_t can be reduced modulo D. This is the distinguished
left-row identity already in
[[theory/g0_cycles/L2542_joint_source_projection_transport/_index|L2542's joint projection proof]].
It holds modulo every divisor and prime power where the coefficients are
local. For forcing b, multiply both sides by b; ordinary closure requires
D/gcd(D,b) to divide N_v. The native offset-59 word 121213 has D=295 and
unscaled N_w=200 modulo 295: ordinary native closure uses the b factor.

Coefficientwise locality is sufficient, not necessary for actual joint
projection locality. Arbitrary rational finite-lap splitting in
[[theory/g0_cycles/L2544_finite_lap_projection_repair/_index|L2544's fixed-target repair]]
cannot be reduced termwise at a prime where its atoms are nonintegral.
The six retained convolution certificates satisfy the distinguished identity
at every coefficient-local prime power, while the excluded factors are named
by the checker. Native 5x+1 word 115 reaches 133 with B=(1/2,4,0) and carries
(1,1,1), giving ordinary maximum 83->43. Inheritance can coexist with descent.

At fixed coprime counts, a nonempty finite class of p-ordinary positive
rational words has a minimum maximum. A p-local certificate cannot take that
minimum to a smaller maximum within the same counts. This restricts a
supplier demanded on every rational word. It does not refute a rule conditioned
on full ordinary source integrality, or show that integrality cannot help
construct coefficients. The full word already determines the arithmetic;
an informal distinction between using its shape and using its divisibility
does not define a no-go theorem.

Prime-only repetition tests must retain multiplicities. For u=113 and v=u^5,

    D_u=5, N_u=19, D_v=19205525, N_v=72980995.

Five divides both repeated quantities although it does not divide N_u; the
literal target still has conductor 5. The exact full repair is
N_v=N_u*(D_v/D_u), so D_v divides N_v exactly when D_u divides N_u.

## Source-first positive windows

One can choose coefficients without a target word. Define the positive
self-line vector

    s_0=m^(K-1)/2^A,  s_t=m^(t-1) for 1<=t<K,
    (M*s)_j=(D/b)*x_j*2^(S(j)-A).

In the pencil B=s+lambda*e_t, select the first row whose ratio to row zero
varies. For every ratio 2^h*m^c with -A<=h<=A and -9<=c<=9, solve for lambda
and retain B>=0. All remaining window ratios must also be (2,m)-smooth.
The decoder checks label bijection, positive exponent differences including
the seam, actual conductor, change and original rank.

The eight-phase and fifteen-phase sources have 117 and 301 nonnegative
candidates respectively, all failing at unequal smooth cores. A repair lets
two coordinates vary, fixes the others at s, chooses two independent rows,
and solves for two smooth ratios in the same finite box. Positive-cone slope
bounds reduce the box exactly. Singular ratio systems in this domain are
checked to be inconsistent; no free positive solution is silently discarded.

| Source | Nonnegative candidates | Literal candidates | Accepted candidates |
| --- | ---: | ---: | ---: |
| 3x-1 through 17 | 3826 | 0 | 0 |
| 5x+1 through 13 | 1001 | 180 | 57 |
| 5x+1 through 17 | 300 | 66 | 0 |
| offset-59 | 795 | 0 | 0 |
| 11311213 | 4139 | 0 | 0 |
| (1^12,2,3,7) | 38826 | 0 | 0 |

The negative controls have conjugate counts. Counts are candidate parameter
choices, not distinct cycles. Both main sources again fail at unequal cores.
The known positive eight-phase crossed-label certificate lies outside these
subfamilies. More coordinates or larger coefficients are not ruled out.

## Formal degree and evaluated source values

[[theory/g0_cycles/L2548_formal_polynomial_return_counts/_index|L2548 restricts coefficientwise polynomial returns]]:
a nonconstant degree-e intertwiner forces target displayed counts (e*K,e*A).
In particular a quadratic formal intertwiner cannot keep the same counts.
Equality only at the actual source values is different. The proof gives
P_i(z)=z+(D*z-N_i)^2, whose nonzero polynomial edge defect vanishes at x_i.
It closes only the original source, but suffices to expose that distinction.

Directly selected products also need literal target equations. The complete
quadratic product-difference test, repaired by adding one signed phase gap,
has 304734 distinct bounded seeds on the fifteen-phase source (1913 without
the gap), yet none removes 186793. On the eight-phase source the repair reaches
ordinary seeds without an admitted nontrivial return. The
[[research/g0_cycles/higher_support_literal_descent/source_filters/literal_transport/arithmetic_seeds|source-congruence CRT repair]]
instead cancels the prime and reaches closed targets; its ordinary trapping
gap remains separate from arithmetic reach.

Reproduce these exact finite scopes with the `source-algebra`,
`source-windows` and `arithmetic-seeds` groups of `evidence/main.py`.
No claim is made about all heights of an unspecified infinite count census,
all positive coefficient vectors, or all evaluated-source polynomials.
