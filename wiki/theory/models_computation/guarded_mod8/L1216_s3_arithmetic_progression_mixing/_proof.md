---
name: theory/models_computation/guarded_mod8/L1216_s3_arithmetic_progression_mixing/_proof
desc: "Uniform sublinear discrepancy for the S3 digit action against every integer congruence. Complete argument at author standing."
tags: []
sources: []
created: 2026-10-24T22:18:40Z
updated: 2026-10-24T22:18:40Z
---

# theory/models_computation/guarded_mod8/L1216_s3_arithmetic_progression_mixing/_proof

Use the shortcut map T(n)=n/2 for even n and T(n)=(3n+1)/2
for odd n. Put E4={n: T^i(n)=7 modulo 8 for some 0<=i<=4}, and
Omega_H={n>=H: 3 does not divide n and n is outside E4}. A guarded
segment has all its points in Omega_H. Words are canonical finite
binary numerals, read most significant first, unless padding is specified.

If (U,Y) is lexicographically weak on every guarded step, weakness
composes along a segment. Every segment with an increase of Y forces
a strict drop of U. If U has B+1 values there are at most B such
segments. This elementary observation is denoted PA below.

All arguments on this page are author-recorded. The finite evidence
checks the stated arithmetic and examples; it is not independent review.

## S3 arithmetic-progression mixing

**Standing: PROVED at author standing.** Let g(w) be the ordered
permutation product with digit 0 acting by S=(01) and digit 1 by
R=(012). For every interval I of integers represented at a fixed
binary width, or in canonical binary, and every arithmetic
progression n=r modulo M, the deviation from uniformity on S3 is

    | #{n in I: n=r mod M, g(n)=h}
        - (1/6) #{n in I: n=r mod M} | <= C |I|^alpha,

    alpha=(2+log_2 3)/4 < 1.                               (S3-AP)

The constant is independent of I,M,r,h and of fixed prefix/suffix
group products. The resulting relative error, when |I|/M is large,
is O(M |I|^(-delta_0)), delta_0=1-alpha>1/10.

### Exact Fourier contraction

For an irreducible unitary representation rho, define

    B_rho(z)=(rho(S)+z rho(R))/2, |z|=1.

The full length-k binary Fourier sum, divided by 2^k, is an ordered
product of these matrices at phases z,z^2,...,z^(2^(k-1)). Prefix
and suffix factors are unitary and do not change its norm.

For the sign representation the two-factor norm is
|sin(theta/2) sin(theta)|, whose squared maximum is 16/27<3/4.
For example, with x=cos(theta), the square is
(1-x)^2(1+x)/2 and its maximum on [-1,1] is at x=-1/3.

For the real two-dimensional standard representation, S is a
reflection and R a rotation by 120 degrees. Put H=SR and K=RS.
Both are reflections, tr(H)=tr(K)=0 and tr(HK)=-1. Direct expansion
gives, for z=e^(i theta),

    B(z)* B(z) = (I+cos(theta) H)/2,
    B(z) B(z)* = (I+cos(theta) K)/2.

Here * denotes conjugate transpose. For ANY two phases theta,phi,

    ||B(e^(i theta)) B(e^(i phi))||_F^2
        = 1/2 - cos(theta)cos(phi)/4 <= 3/4.

The operator norm is at most the Frobenius norm. Thus every
nontrivial representation contracts each consecutive pair of
Fourier factors by q=sqrt(3)/2<1. A length-k Fourier sum has norm
at most 2^k q^floor(k/2) <= C (2^k)^alpha. These are exact matrix
identities, not numerical spectral estimates.

Split at binary-length boundaries when using canonical words, then
decompose into maximal dyadic intervals. There are O(1) at each scale,
so the sum of their |block|^alpha bounds is O(|I|^alpha). The same
proof works for zero-padded words:
the extra prefix is fixed on each dyadic piece. Use

    1_[n=r mod M] = (1/M) sum_(t=0,...,M-1) exp(2 pi i t(n-r)/M)

and average the uniform Fourier bounds. Finally finite-group Fourier
inversion, using the trivial, sign, and two-dimensional standard
representations of S3, gives (S3-AP). No independence between a
state and the integer residue has been assumed.

### Scope and the arithmetic counterexample

The assertion is about the digit assignment S=(01),R=(012), not
about an abstract group being named S3. For the value-modulo-3
tracker, BOTH digits act by reflections r->2r+e. That assignment
has a Fourier resonance at phases cycling between 1/3 and 2/3.
Equivalently its output state records the integer's residue exactly,
and is constant on a progression of modulus 3. It cannot satisfy
(S3-AP). Thus L1214's counterexamples remain valid and the
unrestricted L1214 candidate is not restored.

More generally, an analogous uniform Fourier-contraction condition
would suffice for a given finite permutation group. It has not been
proved for arbitrary support automata; arithmetic quotient factors
and killed support remain substantive exceptions.
