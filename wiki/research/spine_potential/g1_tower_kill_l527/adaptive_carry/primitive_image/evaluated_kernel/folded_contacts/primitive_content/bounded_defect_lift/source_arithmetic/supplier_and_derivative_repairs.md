---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/supplier_and_derivative_repairs
desc: "Guarded suppliers, full-coefficient content tests, digital identities and derivative divisors isolate the remaining original-source arithmetic."
tags: []
sources: []
created: 2026-10-29T05:20:06Z
updated: 2026-10-29T08:00:06Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/primitive_image/evaluated_kernel/folded_contacts/primitive_content/bounded_defect_lift/source_arithmetic/supplier_and_derivative_repairs

The target remains
[[theory/spine_potential/L527_g1_tower_kill/_index|L527]].
The [whole sketch](_index.md) has two separate open links: arithmetic
for the complete Thue-Morse calibration, and acquisition or replacement
on arbitrary H1 orbits. The results here repair proposed inputs and
price two further constructions. They do not settle either open link.

## The supplier's precise logical strength

[[theory/g1_tower/L3984_guarded_supplier_characterization/_index|L3984]]
proves an exact pointwise equivalence. For xi in Z_2, a sequence of
nonzero integer polynomials with no positive integer roots and

    v2(P_n(xi))-log2||P_n||_1-deg(P_n)log2 B -> infinity

for every fixed B>=1 exists if and only if xi is not a positive integer.
Here v2(0)=infinity. Primitive affine polynomials suffice. For an
irrational xi the short-congruence-basis construction gives actual
nonzero values and a nonzero constant residue class modulo three.
For a rational xi=a/b that is not a positive integer, the exact-zero
form bX-a supplies the alternative. A positive integer source is
excluded by the usual integer value ceiling.

Ambient primitiveness is not a property of every reduced lattice
basis. At source residue 3 modulo 8, (2,2),(3,-1) form a reduced basis
of the congruence lattice, and the first vector has coefficient gcd
two. Dividing a supplier by its full gcd g changes its gain by
log2(g)-v2(g), exactly the logarithm of the odd part of g; no free
binary precision survives division.

The exact-zero convention differs from the actual-nonzero consumer in
[[theory/g1_tower/L3979_guarded_image_value_rank/_index|L3979]]
and the saturated affine image in
[[theory/g1_tower/L3982_affine_mode_image/_index|L3982]].
Their irrationality premise is stronger than mere nonpositive-integrality.
For example xi=-1 admits the guarded zero X+1. No implication from
L527 to irrationality of the TM source has been proved. The universal
sufficient supplier, restricted to actual divergent positive integer
H1 orbits, is equivalent to L527: the ceiling proves one direction,
and the other is vacuous if that domain is empty. It is not classified
as a strictly weaker keystone.

## Full coefficient content, including the failed rank inference

Use the complete word beginning with 1110 and followed by
1^(7+5i+epsilon_i)0(11010)^(5+i), epsilon_i=popcount(i) mod 2.
The notation for its heads A_k(X)=27X+alpha_k and the critical pencil
D_(N,a) is fixed in
[[theory/g1_tower/L3985_full_coefficient_content_test/_proof|the full-coefficient test]].
Let C6 be its complete coefficient content after the two and three
parts are removed, and lambda=3^32/2^40.

For a prime l not dividing six with e=ord_l(lambda), e>=N excludes
l from C6 by the leading Vandermonde coefficient. If e<N, row
differences reduce the pencil modulo l to e affine rows and N-e
constant rows. The top coefficient is 27^e det[V;Delta]. Thus
l dividing C6 forces deficient top rank. It also requires every lower
coefficient to vanish. The converse rank implication is false:
at a=1,N=18,l=5 the top rank is 17 but det K(0)=2 modulo 5.
All coefficients of the original pencil must be tested for prime-power
content; the degree drop modulo l does not automatically lift modulo l^v.

The literal-prefix test checks all relevant primes through 200000.
For N=4,6,10,18 there are 11,15,31,58 such primes, respectively;
all are excluded by a nonzero pencil value, although the final top-rank
test fails once. This bounded prime test is not an all-order content bound.

On the cofinal selection a=1,N=2^m+2 in
[[theory/g1_tower/L3983_cofinal_critical_faces/_index|L3983]],
write l3=log2(3). The exact primitive gain is

    log2 C6-(64l3-80)N^3/3+(67-21l3)N^2
        +(13-107l3)N/3+31l3+V_N-E_N,
    0<V_N<N/100, N<E_N<2N.

The required cubic content rate is (64log2(3)-80)/3, about 7.14587.
A suitable cofinal lower bound would advance the supplier; a subcubic
upper bound would exclude this family. Neither has been proved.

## Digital identities and the arithmetic transfer they do not supply

For t_n=(-1)^popcount(n), set

    Theta_t(Q,Z)=sum_(n>=0)t_n Q^binom(n,2)Z^n.

Even-odd splitting gives the exact finite bivariate equation

    Theta_t(Q,Z)=Theta_t(Q^4,QZ^2)-Z Theta_t(Q^4,Q^3Z^2).

More generally, b=2^J gives

    Theta_t(Q,Z)=sum_(j=0)^(b-1) t_j Q^binom(j,2) Z^j
                     Theta_t(Q^(b^2),Q^(bj+binom(b,2))Z^b).

At each fixed level and the actual rational nome 0<Q<1, the rational
linear branch independence in
[[theory/g1_tower/L3198_automatic_theta_independence/_index|L3198]]
applies with W=Z^b, r0=Q^b, h=b, R=Q^(b^2), and
x=Q^(-b(b+1)/2). Independence over Q(W) extends to Q(Z) by
clearing polynomial denominators and splitting exponents modulo b.
This obstructs fixed-level rational linear compression. It does not
forbid the displayed finite bivariate equation, a moving-nome system,
or a nonlinear functional relation. It says nothing by itself about
the values of those functions at the required rational points.

The ordinary scalar TM product is false here: its coefficient of Z^3
is Q rather than Q^3. The correct operator product is

    A f(Z)=Z f(QZ),
    Theta_t(Q,Z)=product_(j>=0)(1-A^(2^j))1.

[[theory/g1_tower/L3989_signed_theta_operator_price/_index|L3989]]
proves this identity and shows that its finite products give ordinary
truncations. The resulting complete original primitive affine heads
have negative gain for every k>=3. The positive finite exceptions
k=1,2 remain. This is a bound for that scalar consumer, not for all
operator-image directions.

Exact finite relation searches also test nonlinear compression. At
Q=q^4, q=2^10/3^8, the two signed half-shifts are
Theta_t(Q^4,QW) and Theta_t(Q^4,Q^3W); two clean partners can be
adjoined. Write (s,D,K) for s functions, total function degree at
most D and coefficient degree in W at most K. The six boxes
(2,3,4),(2,4,4),(2,5,3),(4,2,4),(4,3,3),(4,4,2) have respectively
50,75,84,75,140,210 columns. Reducing modulo 2^61-1 and checking
32 more coefficient rows than columns gives full rank in each box.
The [[theory/g1_tower/L3989_signed_theta_operator_price/evidence/_index|retained replay]]
also checks 21 ordinary-shift boxes with their exact parameters.
Its clean-theta positive control uses T(z)=1+xRz T(Rz), including
the factor R in this normalization. These are finite rational
nonrelation certificates, not all-degree or special-value theorems.

The missing transfer is specific: a rational value of the one
original source combination does not make each branch value rational.
Dissection preserves v2(Q)/log2 den(Q), so it supplies no denominator
improvement alone. No arithmetic theorem for the bivariate equation
is assumed.

Two further algebraic reorganizations retain their limited scope.
Modulo two the signed Gaussian series is just 1+Z, since all n>=2
terms contain Q. This reduction alone forgets the high-precision sign
data; no obstruction to every lifting method follows. Writing
n=sum_i beta_i 2^i separates a signed term into fields
-Q^binom(2^i,2)Z^(2^i) and pair factors Q^(2^(i+j)) for occupied
digits i<j. Expanding over occupied digit sets recovers the original
series. This identity has not supplied a smaller-height resummation.

## Differentiation: the divisor it guarantees and the residual it leaves

Differentiation removes low coefficients that can obstruct content.
The N=18 mod-five example is a useful first test: its first derivative
acquires content five, although its paid gain stays negative.
[[theory/g1_tower/L3987_gaussian_derivative_divisors/_index|L3987]]
separates this repair's universal algebra from its source arithmetic.
Over R=Z[1/6], the r-minors of G_ij=lambda^(ij) generate F_r R, where

    F_r=product_(d=1)^(r-1)(3^(32d)-2^(40d))^(r-d),
    F_0=F_1=1.

The proof changes the row basis to the Newton polynomials
product_(k<i)(z-lambda^k). Their evaluations are a diagonal matrix
times an invertible Gaussian-binomial matrix. Thus every coefficient
of the r-th Hasse derivative is divisible by F_r away from six.

Normalize the complete pencil as B=C6 P, with B integral and without
common factors two or three, and P primitive. If g is the full gcd
of P^[r], let g3=v3(g), g6=g/(2^v2(g)3^g3), and E=C6 g6/F_r.
Then E is a positive integer and

    E divides binom(N,r)_6 F_N/F_r.

Let Q=P^[r]/g, L_N=log2 lead(B), `V=v2(B^[r](xi))`, and
J=log2(||Q||_1/lead(Q)). At a nonzero source value its exact gain is

    V-L_N+g3 log2(3)+log2 F_r+log2 E-log2 binom(N,r)-J.

The original negative-root guard survives differentiation; when the
roots are in (-3,-1), N-r<J<2(N-r). The predictable divisor satisfies

    log2 F_r=(16log2(3)/3)(r^3-r)
                 +sum_(j=1)^(r-1)(r-j)log2(1-q^(4j)).

It is already part of the bill, not a new source-dependent dividend.
The residual E is neither always one nor confined to small primes:
E_(6,4)=113 does not divide binom(6,4), and E_(18,16)=1235.
All derivatives of orders 0 through N-1 at N=4,6,10,18 have negative
gain in the exact tests. This does not give a bound at all orders.

Returning to terminal degree one or two is now excluded uniformly by
[[theory/g1_tower/L3988_terminal_derivative_price_bounds/_index|L3988]].
For all starts a>=1, the primitive derivative of order N-1 loses
for N>=2, and the derivative of order N-2 loses for N>=3. The proofs
bound source precision and a surviving power of three in the leading
coefficient after every gcd factor is removed. They do not assume a
bound on odd content or nonsingularity of the full-pencil residual.
The positive original quadratic N=2,a=1 is outside the second theorem.

A discriminant estimate supplies a separate upper-bound attempt. If
disc(B) is nonzero, homogeneity gives

    C6^(2N-2) disc(P)=disc(B),
    log2 C6 <= (log2|disc(B)|-v2(disc(B))
                         -v3(disc(B))log2(3))/(2N-2).

At N=4,6,10,18 its diagnostic bounds in bits are approximately
1662,4960,20984,116294, while the content needed to make the observed
gain positive is approximately 84,603,4262,31669. Thus this tested
estimate does not exclude or supply the necessary content. It is not
a universal barrier to more precise discriminant information.

## Arbitrary H1 and the next structured test

[[theory/g1_tower/L3986_formal_h1_ramp_density/_index|L3986]]
refutes a proposed formal density shortcut. The word with blocks
1^(2n)0^n has recurrent pd positions, tending pd depths and DIV*,
but limiting odd density 2/3, below 37/50. Its pd offsets in block
n>=2 are exactly 0 through floor((6n-6)/5), with depth at least
(4n+6)/5. No positive integer realizer is asserted. This counterexample
does not refute any claim restricted to actual integer H1 orbits.

For an actual divergent positive integer orbit the elementary identity

    log2 x_N=log2 M+O_N log2(3)-N
                  +sum_(odd t<N)log2(1+1/(3x_t))

does imply liminf O_N/N>=1/log2(3): the sum is o(N) by divergence,
and log2 x_N is eventually nonnegative. It supplies no strict margin
above that threshold. A stronger arithmetic consequence of H1 would
have to be established separately.

The [[theory/g1_tower/L3990_qualified_derivative_faces/_index|qualified growing-degree block theorem]] settles canonical placement when the actual residual valuations fit its gaps. Singular coefficients admit exhaustive finite displacement comparisons, but the uniform comparison remains open. [[theory/g1_tower/L3991_four_mode_coefficient_replacement/_index|The four-mode theorem]] pays every earlier deposit and all original coefficients under an explicit weighted inverse bound. [[theory/g1_tower/L3992_integral_four_mode_inverse/_index|The stronger integral-inverse assertion fails]]. The [growing-degree sketch](growing_derivative_faces.md) gives the exact remaining coupled-state, six-free content and arbitrary-H1 obligations. No terminal or qualified derivative theorem closes the whole family.

An alternative involving joint two-adic and three-adic windows also
needs quantitative information. The diagonal positive integers are
dense in Z_2 times Z_3, by the Chinese remainder theorem and adding
positive multiples of 2^a3^b. Thus fixed residue windows alone cannot
distinguish that diagonal by a closed condition. A useful refinement
would need growing windows together with an ordinary size bound;
the comparison a+b log2(3)>log2 x is the elementary threshold at
which divisibility by 2^a3^b contradicts 0<x<2^a3^b. No such
H1 selection or measure-rigidity theorem is asserted here.

Even a successful calibrated source exclusion would leave arbitrary-H1
acquisition open. Every final polynomial must evaluate at the same
original positive integer M, with its complete prefix and all deposits.
The exact form Delta(s)=9(s-7)/4096 remains zero at seven. Transport to
multiplier a and sign eta uses y=(a-2)x+eta and
2^(g+d')m'=a^d m+eta(2^g-1). The signed cycle through five and the
multiplier-five cycle through one have bounded depths and fail H1.
No multiplier-three content formula is transferred to multiplier five.
