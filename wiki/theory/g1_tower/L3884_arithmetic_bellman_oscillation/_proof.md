---
name: theory/g1_tower/L3884_arithmetic_bellman_oscillation/_proof
desc: Opposed fixed-toll integer families force incompatible height slopes and intersecting continuous logarithmic phase constraints.
tags: []
sources: []
created: 2026-10-27T18:33:15Z
updated: 2026-10-27T18:33:15Z
---

# theory/g1_tower/L3884_arithmetic_bellman_oscillation/_proof

***

All logarithms are base two, and a=log2(3). Vertices are positive
integers prime to six. A legal edge m -> n at integer separation h>=1 is

    2^K n=3^D m+C, D,K>=h, C>0, gcd(C,6)=1.

Its weight, for 0<epsilon<1, is

    w(m,n)=(1-epsilon)K-log C-epsilon log(n/m).        (1)

Edges retain their exponents and toll, even when their endpoints agree.
A finite nonnegative potential V with a finite constant A would obey

    w(m,n)<=A+V(m)-V(n)                              (3)

at every legal edge. These are generalized positive integer relations;
they are not asserted to be shortcut Collatz words.

## The first potential attempt: height and residue data

If (3) holds, its potential must have large relative oscillations
inside every fixed arithmetic progression of admissible banks.
Fix Q divisible by six and r prime to six. Fix a positive bank u.
There are positive constants c_g,c_s prime to six and arithmetic
progressions of arbitrarily large D and G for which

    m_D=(3^D u+c_g)/2^h = r modulo Q,
    n_G=(2^G u-c_s)/3^h = r modulo Q.                 (5)

The first is a legal edge u -> m_D with K=h; the second is a legal
edge n_G -> u with D=h. They are integral, positive and prime to six.

Here is an explicit construction, including the nonunit moduli.
For growth let a_3=v3(2^h Q), choose D_0>=max(h,a_3), and use
the exponent progression D_0+j ord_(2^h Q/3^a_3)(3). Take c_g to
be the positive residue of 2^h r-3^D_0 u modulo 2^h Q. The two
summands show that c_g is odd and prime to three. For contraction
let a_2=v2(3^h Q), choose G_0>=max(h,a_2), use
G_0+j ord_(3^h Q/2^a_2)(2), and take c_s to be the positive
residue of 2^G_0 u-3^h r modulo 3^h Q. Positivity holds for
large j. Both coefficients are nonzero and prime to six.

In (1), growth has w=-epsilon log m_D+O(1), whereas contraction
has w=log n_G+O(1). Substituting in (3) gives

    V(m_D)<=epsilon log m_D+O(1),
    V(n_G)>=log n_G-O(1).                             (6)

In particular every such residue class has

    liminf V(m)/log m <= epsilon,
    limsup V(m)/log m >= 1.                           (7)

No potential of the form alpha_r log m+o(log m) on finitely many
residue classes can supply (3). This is not a conclusion that no
potential exists; it identifies the source arithmetic that a potential
must retain.

For example h=3,Q=6,r=u=1 gives legal families

    m_D=(3^D+29)/8,       D=3 modulo 4,
    n_G=(2^G-143)/27,     G=3 modulo 54,

with positive n_G once G is large. Both banks are 1 modulo six.
The complete coefficients, not an omitted multiplicative constant,
give the two opposite restrictions in (6).

## Repairs with logarithmic phases and fixed valuations

Suppose the potential has a continuous phase profile on one such
progression, in the precise sense

    V(m)/log m = F_r({log2 m},{log3 m})+o(1),           (8)

with F_r continuous on the two-dimensional torus. Growth in (5)
has log2 m_D=D a+log2 u-h+o(1). Its first phase is dense and its
second phase is the constant {log3 u-h/a}. Equation (6) forces
F_r<=epsilon on that horizontal circle. Contraction has
log2 n_G=G+log2 u-ha+o(1), so its first phase is the constant
{log2 u-ha} and its second is dense. Equation (6) forces F_r>=1
on that vertical circle. The circles intersect, a contradiction.
Density follows from the irrationality of a, which in turn follows
from unique prime factorization; the integer exponent progressions
do not change it.

Any finite list of fixed polynomial p-adic valuation tests can also
be held constant on a suitable progression. Choose a positive r prime
to six which is not a zero of the finitely many nonzero polynomials.
Refine Q to include p^(v_p(P(r))+1) for each test. Congruence modulo
Q fixes every tested valuation at its finite value. The two families
in (5) therefore have identical test values. A continuous logarithmic
phase profile depending on these finite tests still has the forbidden
form (8) on that progression. Such finite valuation augmentation does
not repair the potential. This assertion does not cover infinitely
many source-dependent tests or a discontinuous profile on unbounded
arithmetic data.
