---
name: theory/models_computation/non_well_founded_loop_exclusion/L5368_contracting_remainder_obstruction/_proof
desc: "An integrable boundary limit and observable Perron conservation force exact semantics and exclude a subcritical remainder."
tags: []
sources: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T00:00:00Z
---

# theory/models_computation/non_well_founded_loop_exclusion/L5368_contracting_remainder_obstruction/_proof


Author proof. No independent review or Collatz conclusion is claimed.

Let F,T,A,B,C be nonnegative matrices with

    AF>=FA, BF>=TA, CF>=FB, AT>=TB, BT>=FC, CT>=TC;
    Aa>=Ta, Ba>=F^2a, Ca>=TFa;
    e=rF-r>=0, o=rT-rC>=0.

All comparisons are entrywise. Assume a>0, r>=0 nonzero, and
positive row sums of F,T. Suppose

    F = ((1,p0),(0,U0)), T = ((1,p1),(0,U1)),
    rho(U0)<1, rho(U0+U1)<2.

Then e=o=0. In fact, the accumulator cannot binary-depend on any other
coordinate in a weak certificate of this form.

Read a binary word from its leading unit, applying its digits in that
order. Thus X(1)=a and X(2n+b)=M_b X(n), with M_0=F and M_1=T.
The six carries and three boundaries in the
[[research/models_computation/non_well_founded_loop_exclusion/_index|canonical normalization argument]]
give X(3n+d)<=N_d X(n) for n>=1, where N_0=A,N_1=B,N_2=C.
Consequently H(2n)>=H(n) and H(2n+1)>=H(3n+2). Each is strict for
all its inputs when the corresponding row e or o is nonzero, since
every canonical state is positive. The odd comparison excludes n=0,
so it makes no demand on the terminal integer 1.

## 1. The integrable boundary limit is constant almost everywhere

Put H(n)=rX(n). If r1=0, then H(2^k)=r_O U0^k a_O tends to zero,
but even weak descent makes it nondecreasing and H(1)>0. Thus r1>0.

For x in [0,1), read its first k binary digits after the leading unit,
so n_k(x)=2^k+floor(2^k x). Let f_k(x)=X_1(n_k(x)) and
z_k(x)=X_O(n_k(x)). All functions are constant on dyadic cells.
Set U=U0+U1 and p=p0+p1. Then

    integral z_k(x) dx = (U/2)^k a_O,
    f_(k+1)-f_k >= 0,
    integral (f_(k+1)-f_k) dx = (p/2)(U/2)^k a_O.

The spectral bound rho(U)<2 makes the last series summable and the
first vector tend to zero exponentially. Therefore f_k increases to
an integrable phi, with convergence in L1, and

    H(n_k(x)) -> r1 phi(x) in L1.

The same limit holds when the last input bit is forced to 1: the value
there is r1*f_(k-1)+(r1*p1+r_O*U1)z_(k-1). This handles the odd-input
sampling without claiming uniform convergence or continuity of phi.

Here is the corresponding justification for the odd images. Let

    R(x) = (1+3x)/2, if x<1/3;
    R(x) = (3x-1)/4, if x>=1/3.

This is multiplication of the mantissa 1+x by 3/2 followed by binary
renormalization. Partition [0,1) into cells of length 2^(1-k), and
assign the odd integer n=2^k+2j+1 to cell j. Its image is
m=3*2^(k-1)+3j+2. Map that input cell linearly onto the dyadic cell of
the normalized mantissa of m, of level k or k+1; call the resulting
map R_k. Its slope is 1/2 or 1/4. Its image cells are disjoint, so its
pushforward of Lebesgue measure has density at most 4. Except on the
single input cell crossing 1/3, R_k is uniformly O(2^-k) from R.

These properties imply phi composed with R_k tends to phi composed
with R in L1. To see this without regularity of phi, approximate phi
in L1 by a continuous function. The pushforward density bound controls
both approximation errors, and uniform continuity handles the composed
continuous functions away from the shrinking exceptional cell. The
map R itself also has bounded pushforward density.

Pulling back the level-k and level-(k+1) L1 errors through R_k now shows
that H(m) on the input cells tends to r1*phi(R(x)) in L1. The exact
integer odd comparisons therefore imply phi(x)>=phi(R(x)) almost
everywhere. The map R preserves dx/((1+x) log 2), and under
theta=log2(1+x) it is irrational rotation by log2(3/2). This measure
has a bounded positive density, so phi is integrable for it. Integrate
the inequality and then use ergodicity of irrational rotation, or its
Fourier coefficients, to conclude

    phi(x)=c0 almost everywhere, with c0>0.

Only actual odd integers greater than one were used in this passage.

## 2. An observable left Perron vector

Write S=F+T=((2,p),(0,U)), p=p0+p1, U=U0+U1. Set

    h = (1, p(2I-U)^(-1)),       hS=2h.

The inverse is nonnegative. Averaging all k-letter continuations of
any fixed word gives (S/2)^k X(n). Its first coordinate tends both to
hX(n) and to the conditional expectation of phi on that word's dyadic
cylinder. The latter is c0: monotone L1 convergence passes to each
fixed positive-measure cylinder. Consequently

    hX(n)=c0 for every n>=1, in particular ha=c0.

Let K be the support of h, equivalently the coordinates reachable from
coordinate 1 in the row graph of S. It contains 1 and is closed under
binary row transitions. Let J be its complement. The even row gives

    r_O <= r1 p0 (I-U0)^(-1),

so r is supported in K. This also shows why an unobserved contracting
component cannot be made visible by changing only the output.

## 3. The ternary top diagonal and return edges

Let V=A+B+C and D=VS-SV>=0, the sum of all carry slacks.
For every k>=1,

    VS^k-S^kV = sum_(i=0)^(k-1) S^i D S^(k-1-i) >=0.

Its (1,1) entry is -sum_(j in O) (S^k)_(1,j) V_(j,1), because S_O1=0.
Hence V_j1=0 for every j in K other than 1. Each individual carry's
(1,1) comparison is therefore just the scalar comparison of diagonal
entries. With F11=T11=1 these imply A11=B11=C11=c>=0.
The odd row at column 1 gives r1(1-c)>=0, so c<=1.

Put w=hV. The support and return-edge observation gives w1=3c.
The inequality hD=wS-2w>=0 in the O coordinates gives

    w_O(2I-U) <= 3c p,
    w_O <= 3c p(2I-U)^(-1).

Thus w<=3c h componentwise. On the other hand, summing the boundary
inequalities and using hX(n)=c0 gives

    hVa >= h(T+F^2+TF)a = 3c0.

Since ha=c0>0, this forces c>=1. Hence c=1. Equality on a>0 then
forces w=3h componentwise, not merely on the reachable-vector span.

## 4. Exact carries and boundaries on K

Now hD=3hS-6h=0. D is nonnegative, and h is positive on K, so every
row in K of D vanishes. The same holds for each individual carry
slack. Moreover hV=3h and h_J=0 imply V_KJ=0; nonnegativity gives
A_KJ=B_KJ=C_KJ=0. K is therefore closed under every letter.

The sum of the three nonnegative boundary residuals has h-weight zero:

    h[Va-(T+F^2+TF)a]=0.

Each residual vanishes on K. Thus, restricting all letters and a to K,
all six carries and all three boundary comparisons are equalities.
The restricted binary letters still have positive row sums and a_K>0.

## 5. Exact semantics and the simultaneous-base contradiction

Auxiliary normalization now gives, for every n>=1 and d=0,1,2,

    X_K(3n+d)=N_d X_K(n),

alongside the binary recurrence. Assign arbitrary values at n=0; at
most a delta_0 term is required in either finite kernel span. Every
scalar coordinate and H are therefore both 2-regular and 3-regular.

For completeness, finite k-kernel span implies k-Mahler: the generating
series of a kernel basis satisfy a finite system G(z)=A(z)G(z^k).
Choose a basis over C(z); substituting z^k into the rational expressions
for the remaining series gives a square A. A must be invertible,
otherwise a left null row yields a rational dependence among the chosen
series. Thus all iterates G(z^(k^j)) lie in one finite-dimensional
C(z)-space and each coordinate is k-Mahler.

[[../library/adamczewski_bell_2017_mahler_functions/theorem_1_3|Adamczewski--Bell's Theorem 1.3]]
in *A problem about Mahler functions*, Annali SNS Pisa 17 (2017),
applies with coefficient field C and independent bases 2 and 3.
Every such generating series is rational. Theorem 1.3 and Definition
1.1 were checked against printed pages 1306 and 1303 of the held
edition. The published theorem is invoked, not reproved.

A rational k-regular sequence with a finite limit is eventually equal
to that limit. Here is a sufficient proof for this use. Subtract the
limit. The rational series gives an eventual finite exponential-polynomial
form sum P_beta(n) beta^n with 0<|beta|<1, unless it is eventually zero.
Finite k-kernel span has a finite basis of rational sequences and hence a
finite set B of nonzero exponential ratios. For sufficiently large j,
every ratio beta^(k^j) occurring in any section f(k^j n+s) has modulus
smaller than min_(b in B)|b|. It also must belong to B, since the section
is in the basis span. Consequently every one of the k^j sections is
eventually zero. Their finite union says f is eventually zero.

For any j in K other than 1, the scalar sequence q(n)=X_j(n) is
nonnegative and bounded by c0/h_j, since hX(n)=c0. Its average on
[2^k,2^(k+1)) tends to zero, by (U/2)^k a_O -> 0. It is rational and
2-regular by the preceding argument.

A bounded rational sequence is eventually a finite sum of terms
c_beta*beta^n with |beta|=1 plus an exponentially decaying polynomial
remainder. This is the partial-fraction form; boundedness removes
ratios of modulus greater than one and nonconstant polynomials on
unit-modulus ratios. Since 0<=q<=B, its dyadic mean square is at most
B times its dyadic mean, hence tends to zero. In the displayed
unit-modulus expansion that mean square tends to sum |c_beta|^2:
each cross term is a bounded geometric sum divided by 2^k. Thus every
c_beta vanishes and q(n)->0. The rational-regular finite-limit argument
above makes q eventually zero. This contradicts positivity of every
canonical state. Consequently K={1}, so p0=p1=0.

The output is supported in K by Section 2, and Section 3 gives C11=1;
Section 4 gives C_KJ=0. Hence r=(r1,0), rF=r, rT=rC, and e=o=0.
This proves the statement. QED.

## An observed source without even contraction

The assumption rho(U0)<1 is used only to prove r1>0 and to put r in
the support K of h. If r1>0 is assumed directly, the boundary-limit
argument, hX(n)=c0, and the return-edge and exactness arguments remain
valid without this spectral assumption. In Section 3 the odd row gives
r1(1-c)>=0 even if output outside K contributes further nonnegative
terms to rC. Section 5 therefore still proves K={1}, and hence
p0=p1=0. The final conclusion about e and o is not asserted when
output outside K remains. This proves the additional statement on the
claim card.

## Joint contraction as a special case

If every k-letter product of U0,U1 has norm at most K lambda^k with
lambda<1, then U0^k has that bound and U^k is the sum of the 2^k
products. Thus rho(U0)<=lambda<1 and rho(U)<=2lambda<2. The theorem
therefore includes an arbitrary jointly contracting remainder. The
larger scope matters: row sums 1/2 for U0 and 5/4 for U1 give spectral
radii 1/2 and 7/4 for U0 and U, while repeated U1 expands.
