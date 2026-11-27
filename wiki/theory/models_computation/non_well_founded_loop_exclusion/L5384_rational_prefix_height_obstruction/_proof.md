---
name: theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction/_proof
desc: "Exact prefix heights, a constant binary limit, and rational dyadic-tail rigidity."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction/_proof

***

This proves both parts of
[[theory/models_computation/non_well_founded_loop_exclusion/L5384_rational_prefix_height_obstruction/_index|L5384]].
Every inequality on a function argument below is required only at positive
integers. The functions may have either sign except where the hypotheses
explicitly constrain them.

## 1. Exact integer heights and normalization

Set H(1)=0 and define the canonical binary height recursively by

    H(2n)=H(n)+f(n),
    H(2n+1)=H(n)+t(n),  n>=1.

More generally, start at numerical value one and height zero. A binary
or ternary digit updates its numerical value to 2n, 2n+1, 3n, 3n+1 or
3n+2 and adds f(n), t(n), a(n), b(n) or c(n), respectively.

Each of the six carry rules has the same final numerical value on both
sides. Its height comparison is exactly the corresponding hypothesis.
An unchanged suffix therefore makes identical further height additions
on the two sides. The leading-unit comparisons have the same property.
Moving a ternary digit to the leading unit and replacing it by binary
digits terminates: each carry decreases the number of binary-before-ternary
pairs, and each leading-unit replacement decreases the ternary count.
The resulting binary numeral is the unique numeral of its numerical value.
Consequently, for every positive integer n,

    H(3n)<=H(n)+a(n),
    H(3n+1)<=H(n)+b(n),
    H(3n+2)<=H(n)+c(n).                         (1)

The dynamic hypotheses imply the actual integer comparisons

    H(2n)>=H(n),
    H(2n+1)>=H(3n+2).                           (2)

Moreover, the difference in the second comparison is at least t(n)-c(n).
This implication uses one finite positive integer and its canonical
normalization, rather than a rational or 2-adic itinerary.

## 2. Rational costs cannot have a growing polynomial part

For part (i), suppose the largest degree of a polynomial part at infinity
among the five rational functions is D>=1. Write f_D,t_D,a_D,b_D,c_D
for their coefficients of n^D, allowing zero coefficients. Put

    u=2^D>1, v=3^D>u, kappa=(v-1)/(u-1)>1.

Eventual nonnegativity of each inequality makes its coefficient of n^D
nonnegative. The dynamic conditions give f_D>=0 and t_D>=c_D. The
last carry gives c_D>=kappa*t_D. Thus t_D<=0 and c_D<=t_D.
The third and fifth carries give

    b_D<=u*c_D-(v-1)*f_D,
    0<=t_D+u*b_D-c_D-v*f_D
      <=t_D+(u^2-1)*c_D-[u*(v-1)+v]*f_D
      <=u^2*t_D-[u*(v-1)+v]*f_D<=0.

Hence t_D=f_D=c_D=b_D=0. The first carry gives a_D>=0 and
the second gives a_D<=0. All five leading coefficients vanish,
contrary to the choice of D. Every cost is therefore a constant plus
O(1/n) along the positive integers.

## 3. Rational constant terms also vanish

Let f_0,t_0,a_0,b_0,c_0 be those constant terms. Four carry inequalities
at infinity are

    f_0+b_0-a_0-t_0>=0,
    c_0-b_0>=0,
    a_0-b_0>=0,
    t_0+b_0-c_0-f_0>=0.

Their sum is zero, so each is equality. There are constants u,v with

    f_0=t_0=u, a_0=b_0=c_0=v, u>=0, u>=v.

If k=floor(log2 n), the binary prefixes before its successive digits
are at least 1,2,...,2^(k-1). The sum of the O(1/prefix) remainders is
bounded independently of n. Thus

    H(n)=u*floor(log2 n)+O(1).

The all-zero ternary encoding of 3^k has height

    sum_(j=0)^(k-1) a(3^j)=k*v+O(1).

By normalization this is at least H(3^k). Dividing by k and taking
the limit gives v>=u*log2(3). Together with u>=v and u>=0 this forces
u=v=0. All five functions in part (i) tend to zero at infinity.

## 4. A constant binary-prefix limit

The following argument applies whenever the two binary costs satisfy
|f(n)|+|t(n)|<=C/n for positive integers n and the actual comparisons
(2) hold. It therefore applies after Section 3 and directly to part (ii).

For 0<=s<1 put

    n_k(s)=floor(2^(k+s)),
    g_k(s)=H(n_k(s)).

The successive integers obey n_(k+1)=2*n_k+epsilon, epsilon in {0,1}.
Since n_k>=2^k, the height recursion gives

    |g_(k+1)(s)-g_k(s)|<=C*2^(-k).

The step functions g_k converge uniformly to a bounded function g on
the circle R/Z. Each g_k is right-continuous. The limit is right-continuous
too, including at zero with the periodic convention. Outside the countable
union of the jump sets of the g_k, every g_k is continuous and uniform
convergence gives continuity of g. In particular g is continuous almost
everywhere.

Define the absolutely convergent dyadic tail

    W(n)=sum_(j>=0) f(2^j*n).

It satisfies |W(n)|<=2C/n. For every positive integer n, choosing its
exact binary mantissa in the definition of g gives

    g({log2 n})=H(n)+W(n).                       (3)

Here the braces denote fractional part. This identity includes powers
of two and all other dyadic endpoints: their continuing binary digits
are zeros, and the right-continuous version of g is the one used.

Let beta=log2(3/2), an irrational number. For a point s where g is
continuous at both s and s+beta modulo one, choose odd positive integers
N_j tending to infinity with binary mantissas tending to 2^s. The actual
odd comparison gives

    H(N_j)>=H((3*N_j+1)/2).

The two logarithmic phases tend to s and s+beta modulo one. Equation
(3), the bound on W, and continuity at these two points imply

    g(s)>=g(s+beta)                              (4)

outside a measure-zero set. Circle translation preserves Lebesgue
measure, so the integral of the nonnegative difference in (4) is zero.
Therefore g(s)=g(s+beta) almost everywhere.

For completeness, a bounded circle function invariant almost everywhere
under this irrational translation is constant almost everywhere. Its
k-th Fourier coefficient is multiplied by exp(2*pi*i*k*beta) under the
translation. For nonzero k this multiplier is not one, so the coefficient
vanishes. Completeness of the trigonometric polynomials in L2 leaves only
the constant coefficient. Right continuity then makes g constant at
every point: a different value at any point would persist on a right
interval of positive measure. Write the constant as gamma. Equation (3)
becomes the exact identity

    H(n)=gamma-W(n),  n>=1.                      (5)

No uniform positive dynamic margin has been used.

## 5. Rational rigidity

For part (i), if the nonnegative rational function f is not identically
zero, its expansion at infinity has a first term

    f(n)=d*n^(-s)+O(n^(-s-1)), d>0, s>=1.

The error bound is uniform at all sufficiently large positive integers.
Summing it on the dyadic progression gives

    W(n)=d/(1-2^(-s))*n^(-s)+O(n^(-s-1)).

Thus W(3n+2)<W(2n+1) for all sufficiently large n. By (5) this is
the strict reverse of the weak odd inequality in (2). Hence f is
identically zero. Equations (3)--(5) give a constant H; since H(1)=0,
H vanishes on every positive integer.

The binary recursion makes t(n)=0 for every positive integer. Equation
(1) gives a(n),b(n),c(n)>=0. The weak odd condition gives c(n)<=0,
so c(n)=0. The third carry then gives b(n)<=0, and the second gives
a(n)<=0. All five functions vanish on infinitely many integers, so their
rational functions are identically zero. This proves part (i).

## 6. Proper rational costs with a finite residue phase

For part (ii), the finite number of proper rational functions gives the
same uniform bound C/n for both binary costs. Sections 1 and 4 apply
unchanged. In particular (5) holds and f(n)>=0.

For each residue r modulo m, let f_r be the rational function that agrees
with f on that residue class. If f_r is nonzero, its first term at infinity
is d_r*n^(-s_r), where s_r>=1 and d_r>0: the sign follows from
nonnegativity at the infinitely many positive integers in that class.

Consider the finite set of residues visited by -1,-2,-4,... modulo m.
If any associated f_r is nonzero, choose the least exponent s_r among
them and call it s. Set d_r=0 for terms of higher order or zero functions.
Uniform rational remainder bounds over this finite set show that, for
positive integers n congruent to -1 modulo m,

    W(n)=K*n^(-s)+O(n^(-s-1)),
    K=sum_(j>=0) 2^(-j*s)*d_(-2^j mod m)>0.       (6)

The remainder can be summed because its absolute value is bounded by
a constant times sum_j (2^j*n)^(-s-1). The coefficient is strictly
positive because some visited residue attains the chosen exponent.

Take a positive integer u congruent to -1 modulo m. Both 2u+1 and
3u+2 are also congruent to -1. Formula (6) makes
W(3u+2)<W(2u+1) for sufficiently large such u, again contradicting
(2) and (5). Therefore every f_r on the doubling orbit of -1 is
identically zero.

It follows that W(n)=0 and f(n)=0 at every positive integer n
congruent to -1 modulo m. If u is in this progression, both actual
odd endpoints have W=0, so H(2u+1)=H(3u+2). Section 1 bounds their
difference below by t(u)-c(u)>=0. Thus t(u)=c(u) as well, proving (ii).

## 7. Scope and controls

The integer prefix is retained exactly throughout the construction. The
obstruction does not arise by replacing positive integers with an arbitrary
2-adic orbit, or by assuming a rational fixed word is a finite rewrite loop.
The functions may be negative, the height has no lower bound in its domain,
and the prohibited strict margins may tend to zero.

For the native 3x-1 and 5x+1 systems, the same typed comparison criterion
would have to hold around their genuine positive integer rewrite loops.
The height differences telescope to zero on each exact same-string return,
whereas a strict parity contributes a positive finite sum. Those systems
therefore reject the criterion, as required. No sign-blind certificate
for their cycles is supplied by this obstruction theorem.

The proof is author-recorded. Its limit and Fourier argument has no
independent review; agreement with finite feasibility probes supplies no
additional verification tier.
