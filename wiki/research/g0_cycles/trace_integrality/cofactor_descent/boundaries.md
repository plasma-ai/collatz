---
name: research/g0_cycles/trace_integrality/cofactor_descent/boundaries
desc: "Transversal gaps encode all positive letters; proper affine induction and single-gap deletion do not supply descent."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# research/g0_cycles/trace_integrality/cofactor_descent/boundaries

***

For gcd(K,A)=1 let
alpha^K=2 and P=(alpha^A-3). Use O[1/2] when negative exponents occur.
Modulo P, alpha, two and three are units, and the quotient is Z/D. With
tau the image of alpha,

    rho_e(3) = alpha^(A(K-1)) sum_(n in E) alpha^n modulo P,
    E={K*S_i(e)-A*i:0<=i<K}.

E is a transversal modulo K. Translation of E changes the modular sum by
a unit. In particular, normalize min(E)=0 when studying runs. Multiplying
by alpha-1 preserves admission, because

    (alpha-1)(1+alpha+...+alpha^(K-1))=1.

Thus the signed run-boundary identity is exact, including every prime
power of D. A single run of K consecutive exponents gives a unit modulo
D and forces |D|=1 under unit-forcing admission. The usual ordinary
K>1, K<A<2K case cannot have D=1: A>=3 and D is 5 or 7 modulo eight.

**False identification:** -n_i/K is not log_2(x_i) up to an additive
constant. For positive forcing b the exact formula is

    log_2(x_i/x_0) = -n_i/K + sum_(j<i) log_2(1+b/(3x_j)) - i*(A/K-log_2 3).

For the literal 3x+5 cycle (19,31,49), E=(0,-2,-4); the asserted exact
logarithmic relation would imply (31/19)^3=4, which is false. These are
prefix coordinates, not exact numerical ranks of arbitrary states. The
near-case rank interpretation must come from L2643, separately.

## Induced affine maps

A block w of ell actual odd rows of ax+b, with exponent sum s, gives

    2^s x_end = a^ell x_start + b*rho_w(a).

For ell>1, rho_w(a) is odd and greater than one. Both endpoints may be
integers without this being a single ordinary row. For example, the
3x-1 cycle through 17 induces on endpoints 25 and 55:

    4*55 = 9*25-5,
    512*25 = 243*55-565.

These do not become the (5,7) ordinary cycle just by retaining their
integer endpoints. The latter exists, but a new construction is required
to obtain it from these induced data.

There is a uniform obstruction to an affine normalization of the induced
**maps**. Allow a different nonzero rational scale and translation at
each endpoint, y_j=c_j*x_j+d_j. If the induced blocks could be conjugated
to J ordinary rows with total target exponent A', their product of slopes
would satisfy

    a^K / 2^A = a^J / 2^A'.

The phase scales telescope. For a=3 or 5 this forces J=K and A'=A. Thus a
proper first-return induction cannot be converted by these affine
coordinate changes into fewer ordinary rows. A pointwise or nonlinear
construction lies outside this obstruction, but has not been supplied.
This is a scoped slope obstruction, consistent with functional-identity limitations; it is not a no-selector theorem.

Another exact interface: if (k,a') is a Farey parent of (K,A), so
|A*k-a'*K|=1, then

    gcd(2^A-m^K, 2^a'-m^k)=1  (m odd).

Indeed modulo a common divisor, two and m are units, and eliminating m
gives 2^(+/-1)=1. The common divisor divides one. Therefore old determinant
divisibility is not automatically a congruence at the new parent modulus.
This does not claim that the full integer source has no other information.

Exact test: every contiguous cyclic rank interval of either Farey-parent
cardinality was used for the controls through 5 and 17 of 3x-1, through
13 and 17 of 5x+1, and all three retained changed-forcing sources.
All composite identities were verified exactly. None of these proper
induced boundary lists is a literal cycle of the original map. Composite
forcing and multiplier, not integrality of the existing endpoints, are
the first failed interface.

For the coprime transversals under discussion, **positive 5x+1 has
no one-run unit-forcing cycle**. R=1 requires D=1, but positive D requires
A>=3 and 2^A-5^K is 3 or 7 modulo eight, never one. The actual lower
5x+1 cycle (1,3) has (K,A)=(2,5) and R=2, outside K<A<2K. Thus a
multiplier-independent descent terminating at R=1 is refuted by the
5x+1 controls. A successful 3x+1 argument must keep the multiplier and
its appropriate endpoint conditions.

## Legal simultaneous gap changes

This uses all positive-word
inequalities at once rather than ignoring them in the run sum.

Keep gcd(K,A)=1, normalize E to minimum zero, and set

    S = E + K*N_0,  G = N_0 minus S,  t=A-K>0.

The positive-letter condition is exactly

    n in E implies n+t in S.

Consequently S contains zero and is closed under addition of K and t.
Conversely these properties recover a positive word. G is finite and
downward closed under subtraction of K and t whenever the result is
nonnegative. S contains every aK+bt with a,b>=0; choosing 0<=b<K for each
residue gives max(E)<=(K-1)t. No closure under arbitrary sums of elements
of S is being assumed.

Let U=1+alpha+...+alpha^(K-1). Summing by residue gives the exact identity

    sum_(n in E) alpha^n = U + sum_(g in G) alpha^g.

For residue r with representative r+K*h, its gaps contribute
alpha^r*(1+2+...+2^(h-1))=alpha^r*(2^h-1). Thus this identity is valid
in O itself. The positive-word correspondence, addition closure and bound
on max(E) are checked on all 27626 positive words with coprime K,A,
2<=K<=9, K<A<2K.

A legal deletion replaces G by a proper subset still downward closed.
It preserves an ordinary admitted source iff the **whole sum** of the
removed monomials vanishes modulo D. A single deletion is impossible for
D>1, because a monomial is a unit. A simultaneous deletion or a deletion
plus addition can preserve admission; separate residue tests cannot
replace its full sum. Positivity and original rank must still be checked.

Exact test of this repair: enumerate all legal one- and two-gap deletions
and every legal single deletion/addition exchange on the control gap
sets. For a changed-forcing control, use its actual residual modulus
|D|/gcd(D,b), and reconstruct every admitted rational cycle and all rows.

| Source | Deletions tested | Exchanges tested | Admitted lower rank |
|---|---:|---:|---|
| 3x-1 through 17 | 5 | 1 | none |
| 5x+1 through 13 | 3 | 0 | maximum 83 -> 43 |
| 5x+1 through 17 | 1 | 1 | none |
| b=272927, K=23 | 19 | 47 | none |
| b=39409, K=29 | 60 | 120 | none |
| b=17021, K=41 | 133 | 212 | none |

For the successful control, G={1,2,5}; deleting {2,5} leaves {1} and
produces word (3,3,1), the positive literal cycle with maximum 43. Its
primitive period stays three, so this is a genuine original-rank decrease.
At the three retained changed-forcing sources there are no modular hits at
all in these move families. These failures do not refute a construction
conditioned on an ordinary source, or arbitrary simultaneous changes.
The single-corner failure does rule out a greedy proof based only on
one legal deletion at a time.

The missing input is specific: from the actual ordinary source, construct
a nonempty legal simultaneous change whose full polynomial difference
lies in P, whose decoded word is positive, and whose actual primitive
rank falls. No such guarantee follows from the gap representation. It
is not made true by describing the finite search space.

The negative ordinary controls are retained explicitly: the checker
negates both 3x-1 cycles and verifies every row of 3x+1. They have the
same exponent words and negative D; none of the positive-source bounds
is applied to them. The fixed negative control has the literal row
3*(-1)+1=2*(-1), with D=-1, and is also consistent with the one-run
unit escape.

These are author-recorded arguments and exact control tests. The ordinary
existence of an admitted simultaneous change remains open. The
[[theory/g0_cycles/L2656_two_run_positive_word_obstruction/_index|two-run exclusion]]
removes that branch before any number-theoretic order estimate.
