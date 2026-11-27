---
name: theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_proof
desc: "The exact arithmetic reader quotient and fixed-length progression law for arbitrary finite digit groups. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T23:53:22Z
updated: 2026-10-24T23:53:22Z
---

# theory/models_computation/guarded_mod8/L1221_finite_digit_group_reader_quotient/_proof

## Setting and exact reader quotient

Use ordinary group multiplication in the order of matrix products. Let
G=<u,v>, with u the 0 action and v the 1 action, and put t=v^{-1}u.
For a unitary irreducible rho, write U=rho(u), V=rho(v), T=rho(t).
Let

    A(theta)=(U+exp(2 pi i theta)V)/2,
    G_n(theta)=A(2^(n-1)theta)...A(theta).

## Spectral dichotomy and chain readers

The norms are at most one and their suprema are
submultiplicative. If every supremum is one, norm equality in every factor
forces Ux=exp(2 pi i theta)Vx. Thus theta is in the finite set whose
denominator divides ord(t). Nested nonempty sets of these phases, followed
by nested compact sets of unit vectors, give one infinite isometric chain.
Conversely such a chain prevents any uniform strict contraction.

For a chain u_j=U^j u_0, one has

    T u_j=exp(2 pi i 2^j theta)u_j.

The span of the u_j is forward invariant under U and V; finite dimension
and their invertibility make it invariant, and irreducibility makes it the
whole representation space. Reading a word from its rightmost letter gives

    rho(A(X))u_j=exp(-2 pi i 2^j theta X)u_(j+ell),

where ell is the number of digits, including any specified padding.
Here A(X) denotes the digit-group product; A(theta) above denotes the
Fourier averaging operator. The notation is distinguished by its argument.

## The finite reader quotient

Define N to be the normal closure in G of

    u^{-1} t u t^{-2},

and let H=G/N. Then the chain readers are EXACTLY the irreducible
representations trivial on N.

For a chain, on every spanning u_j,

    U^{-1} T U u_j=T^2 u_j.

Hence its representation kills the relator and N. Conversely, if the
relator is killed, choose any eigenvector u_0 of T, of eigenvalue e(theta).
The relation T U=U T^2 gives T U^j u_0=e(2^j theta)U^j u_0, and
V=U T^{-1} gives exactly the chain equations. The span is invariant and
nonzero, so it is the whole irreducible space. Intersecting the kernels of
all irreducibles of H gives precisely N.

In H, the order r of t is odd: conjugation carries t to t^2. The subgroup
<t> is normal. Write p for the order of the image of u in H/<t>.
If u^p=t^b, commutation with u gives t^b=t^(2b), hence t^b=1.
Thus u itself has order p and <u> intersects <t> trivially. Consequently

    H = C_r semidirect C_p,    |H|=rp,    2^p=1 modulo r,
    A(X)N = u^ell t^(-X).                              (RQ)

The action convention is u^{-1}tu=t^2. The quotient includes pure length
readers (r=1) and arithmetic readers; no assumption of commutativity is made
about G. The r here is the order in H, not necessarily ord_G(t).
The word identity follows by induction: appending digit e changes
u^ell t^(-X) to u^(ell+1)t^(-(2X+e)), using t*u=u*t^2.

The exact finite test constructs the normal closure and checks (RQ) on all
511 padded words of length at most 8 for each of seven examples:

| G/action | Group order | Kernel order | r | p |
|---|---:|---:|---:|---:|
| S3, 0=(01), 1=(012) | 6 | 6 | 1 | 1 |
| both digits a transposition | 2 | 1 | 1 | 2 |
| Aff(Z/9), x -> 2x+e | 54 | 1 | 9 | 6 |
| S3 x Aff(Z/9) | 324 | 6 | 9 | 6 |
| S3 x length parity | 12 | 6 | 1 | 2 |
| S4, 0=(01), 1=(0123) | 24 | 4 | 3 | 2 |
| S4, 0=(012), 1=(0123) | 24 | 24 | 1 | 1 |

These finite checks test the quotient construction and product orientation.
The group-theoretic argument above is the proof for arbitrary finite G.

### 2.1 Fixed-length progression law

Write r=3^v r', with gcd(r',3)=1. On an interval of fixed binary length ell,
take X in one progression modulo 3^M or 2*3^M, M>=v. If the interval has
length comparable to 2^ell and ell is large enough compared with M, then
the law of A(X) is asymptotic to uniform on

    S_(ell,c) = {g in G: gN=u^ell t^(-x), x=c modulo 3^v}.       (AP)

This set has exactly r'|N| elements. Every atom has probability
1/(r'|N|)+o(1), and every actual output lies in that set, not merely with
high probability. The quotient assertion is the exact identity (RQ);
equidistribution within the set is the analytic assertion.

For a representation not trivial on N, the spectral dichotomy supplies
m_rho and s_rho<1.
Fourier expansion of the progression indicator on a full dyadic block gives
an expectation bound of order

    q s_rho^floor(n/m_rho),     q=3^M,

where n is the free digit length. The exact denominator is the number of
progression points. The normalization factor
1+2q*2^(-n), is valid when q*2^(-n)<=1/2; otherwise use
(1-q*2^(-n))^{-1}, if defined. All applications here lie far in the former
range. Fixed parity can be removed as a fixed final digit before applying
the estimate.

For an arbitrary subinterval of that fixed length range, split into maximal
aligned dyadic blocks. Delete blocks with at most n-a free digits; their
relative total mass is O(2^(-a)) when the original interval has a fixed
positive relative length. On the retained blocks the same bound loses at
most a digits, and fixed prefixes multiply by unitary matrices. Choose
a growing slowly enough that q s^((n-a)/m) tends to zero. This proves the
uniform interval version used here.

On H itself, CRT counting makes X modulo r' uniform, while its residue
modulo 3^v is fixed. Define
the comparison probability measure by lifting this quotient distribution
uniformly to N cosets. Fourier averaging over N kills every representation
nontrivial on N. The preceding contraction estimates bound exactly those
coefficients. This proves convergence to the positive probability measure
in (AP), without asserting that an arbitrary Fourier truncation is positive.

### 2.2 Counterexample to the unconditioned atom bound

Let G=C2 and let both digit actions be its nonidentity element. The output
is binary-length parity. Here r=1, |G|=2, N={1}. Let X be uniform on the
even integers in

    [2^12, 2^13+2^10).

There are 2048 integers of length 13 and 512 of length 14. The two atom
masses are 4/5 and 1/5, violating the claimed lower bound 1/(r|G|)=1/2.
Scaling these interval endpoints gives the same violation at arbitrarily
large lengths. Replacing 2^10 by a much smaller positive fraction of 2^12
makes the smaller mass arbitrarily small. The same construction works for
long progressions of difference 2*3^M, with rounding error tending to zero.

Treating the bit length of a random endpoint as fixed data is invalid.
A mixture of fixed-length laws can give arbitrarily small mixing weights.
This does not refute the spectral dichotomy or the fixed-length progression law.
