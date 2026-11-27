---
name: research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/generating_functions
desc: "Euler carrying, a conditional Mahler application, and a fixed-endpoint S-unit equation retain their exact scope and missing inputs."
tags: []
sources: []
created: 2026-10-29T00:00:00Z
updated: 2026-10-29T05:24:15Z
---

# research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/generating_functions

***

Let 8v_(n+1)=9v_n+e_n with positive ordinary integer states and
e_n in {0,1}. These representations retain the actual original;
none proves that an infinite such tape is impossible. The
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/evidence/_index|exact first tests]]
are finite checks, not source-theorem verification or asymptotic
evidence. Imported published results below retain their library
claims-checked scope; no independent proof of them is asserted.

## Euler carrying

Put F(z)=sum_(j>=0)e_j z^j. If the integer recurrence persists
forever, its full finite endpoint identity gives

    F(8/9)=-9v_0 in Q_2.                                    (E)

The terminal term tends to zero 2-adically because all v_N are
integers. It does not tend to zero in the real metric. Formally
substitute z=t/(1+t). The coefficients are

    D_0=e_0,
    D_n=sum_(j=1..n)(-1)^(n-j) binom(n-1,j-1)e_j, n>=1,
    F(t/(1+t))=sum_(n>=0)D_n t^n.

The D_n are integers, so evaluation at t=8 is valid in Q_2.
Equation E says that its canonical base-eight digits are eventually
7, the tail of a negative integer. With c_0=0 the carrying rule is

    d_n=(D_n+c_n) modulo 8, in {0,...,7},
    c_(n+1)=(D_n+c_n-d_n)/8.

For e=0101..., F(z)=z/(1-z^2) and the transformed rational
function is t(1+t)/(1+2t). Its coefficients satisfy D_1=1 and
D_n=(-1)^(n-1)2^(n-2) for n>=2. Since the canonical digits
are bounded while these coefficients grow, the carrying rule
precludes bounded carries. The carry after 80 coefficients is
17778320876685723157443. The transformed real Taylor series has
radius 1/2 and diverges at 8, although F(8/9) in the real metric
is 72/17. Thus termwise real substitution and a free bounded-carry
assumption are false at this scope.

The alternating infinite tape has rational original -8/17, not a
positive integer original. Its every finite prefix has a positive
native realization, which is a different statement. For all 510
words through length eight the evidence verifies the full congruence

    sum_(n<N)D_n 8^n+9v_0=0 modulo 8^N

at that word's actual original. Excluding an eventually-seven
Euler tail on one hypothetical positive infinite tape is the
missing input. The transformation alone does not supply it;
assuming the exclusion merely restates this block problem.

## A Mahler application with its functional hypotheses

[[../library/wang_2006_padic_transcendence_mahler_values/_index|Wang's published Theorem 1]]
has scalar-equation, degree, functional-transcendence and
orbit-nonvanishing conditions. Its setting on pages 187-188 and
Theorem 1 on page 188 support the following qualified application.
The word "automatic" alone is not that theorem's hypothesis.

For Thue-Morse t_(2n)=t_n, t_(2n+1)=1-t_n, its generating
function satisfies

    (1-z^2)F(z)-(1-z)(1-z^2)F(z^2)-z=0.                     (TM)

The two digit recursions prove this in every degree; the evidence
also replays coefficients through degree 255. In the notation of
the source take functional exponent rho=2, n_0=m_0=1,
Q_0=(1-z)(1-z^2), Q_1=z-(1-z^2)u. They are relatively prime:
at z=1 or -1 the constant term of Q_1 is nonzero. The degree
condition is M_0 n_0^2=2<4; g=Q_0 belongs to their ideal. At
alpha=8/9, |alpha|_2=1/8 and g(alpha^(2^j)) never vanishes.

For functional transcendence, set

    G(z)=1/(1-z)-2F(z)=product_(j>=0)(1-z^(2^j)).

For 0<z<1 and every J,

    0<G(z)<=2^(J(J-1)/2)(1-z)^J.

The product is positive for each such z, while it vanishes to
every order at 1. A nonzero algebraic function has finite Puiseux
order there, so F is transcendental over Q(z). A polynomial
relation over C_2(z) would, after bounding its two degrees, give
a nonzero kernel of a system of rational linear coefficient
equations. There are finitely many unknowns; finitely many rows
span all its rows. Scalar extension cannot change that rank, so
a rational relation would already exist. Thus F is also
transcendental over C_2(z).

Under the published theorem this gives transcendence of the
2-adic value F(8/9), excluding this tape from (E). This is a
conditional class application of the source theorem. The existing
matching-factor argument already excludes Thue-Morse here. No
functional equation satisfying these conditions is supplied for
an arbitrary actual carry tape. Neither the negative constant
control, with rational F, nor the positive 3/2 ceiling control
is excluded by the missing hypotheses.

## A few-run equation with both endpoints

For a fully admitted word 0^a1^k0^b, k>=1, with actual endpoints
v,z, direct composition gives

    8^(a+k+b)z=9^(a+k+b)v+9^b8^a(9^k-8^k).

Writing rho=9/8 and dividing gives

    v rho^(a+k)+rho^k-z rho^(-b)=1.                          (U3)

For each fixed v,z, this is a three-variable equation in a group
of rank at most three, generated by independent coordinate copies
of rho. It is nondegenerate: single terms are nonzero; the first
two have positive sum; the other pair sums are 1-rho^k<0 and
1-vrho^(a+k)<0. The full sum is one. The exponent triple uniquely
determines a,k,b.

[[../library/evertse_schlickewei_schmidt_2002_linear_equations_multiplicative_group/_index|Evertse, Schlickewei and Schmidt's published Theorem 1.1]]
therefore supplies its uniform solution count for each fixed
coefficient pair v,z, at the source's claims-checked import scope.
The evidence checks all 64 choices 0<=a,b<=3,1<=k<=4, with
literal native original and terminal. For word 010, v=120,z=171,
the terms 1215/8,9/8,-152 sum to one.

On an infinite orbit the endpoints change. A uniform count for
each coefficient pair does not count the union over all pairs.
Absorbing those endpoints into the multiplicative group instead
requires a bounded-rank input not supplied here. A solution count
also does not bound the onset or maximum permitted word length.
Positivity pays nondegeneracy; it pays none of these extra costs.

## What remains usable

The exact representations survive. Their respective open inputs
are an Euler-tail restriction at the actual ordinary source, an
applicable functional equation for its tape, and control of changing
nonunit endpoints. The binary alphabet by itself supplies none of
them. These failures leave room for source-conditioned information;
they do not justify either a block exclusion or the full original
price. The more concrete
[[research/spine_potential/paid_excursion/paid_ancestry/rational_blocks/polynomial_lifts|delayed polynomial attempt]]
separates an explicit integer-lifting cost from its proved consumer.
