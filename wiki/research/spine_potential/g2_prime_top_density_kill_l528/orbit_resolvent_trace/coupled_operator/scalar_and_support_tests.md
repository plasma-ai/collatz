---
name: research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/scalar_and_support_tests
title: Support gaps and the cost of scalar damping
desc: Integer support has a spatial dilation gap without endpoint control; scalar blending defeats an unweighted radial error norm but is controlled by the logarithmic radial weight.
tags: []
sources: []
created: 2026-10-26T15:30:00Z
updated: 2026-10-26T15:30:00Z
---

# Support gaps and the cost of scalar damping

These are author-recorded supporting arguments for the
[[research/spine_potential/g2_prime_top_density_kill_l528/orbit_resolvent_trace/coupled_operator/_index|coupled
operator construction]]. Their counterexamples test specified functional
inequalities or nonzero-error series, not L528. All finite first tests
are rerunnable through the sibling evidence entry point.

## Integer support gives a dilation gap, but not endpoint control

### A genuine integer-orbit restriction

Let T be shortcut a*x+c, where a>=3 is odd and c is odd. Work on positive
states for which the gauged exponents below are positive. On a divergent
integer orbit, T is injective on the orbit's set S: two different states
with the same image would repeat a later state and make the orbit periodic.

Put m(x)=(a-1)x+c. The affine spatial dilation R(x)=a*x+c satisfies
m(R(x))=a*m(x). If x is odd, R(x) is even and

```text
T(x)=T(R(x)).
```

Consequently S cannot contain both x and R(x) for odd x. Since parity
alternates along x,R(x),R^2(x), S cannot contain three consecutive vertices
of any R-chain. The gauged support m(S) therefore has components of at
most two adjacent vertices in each multiplication-by-a chain.

For any finitely supported coefficients on this support let
H(w)=sum_m c_m w^m and C_a H(w)=H(w^a). Each cross product in
<H,C_a H> belongs to a disjoint two-vertex component. Hence

```text
|<H,C_a H>| <= (1/2)||H||_H2^2,
||H-C_a H||_H2^2 >= ||H||_H2^2.                 (P10)
```

The second constant is sharp in this support class. For example the
admissible two-state support {4,13} for 3x+1 has gauged support {9,27};
equal coefficients give equality. These are statements about the
spatial circle norm, not a time-arc bound.

There is also a uniform radial version. On a two-vertex component with
exponents m,a*m, discard the nonnegative outgoing coefficient at a^2*m
in ||H(rw)-H((rw)^a)||^2. After setting
u_0=r^m c_m, u_1=r^(a*m)c_(a*m), the retained contribution is

```text
|u_0|^2+|u_1-alpha*u_0|^2,
alpha=r^((a-1)m)<=1.
```

Its matrix has least eigenvalue at least (3-sqrt(5))/2>3/8. Isolated
vertices are simpler, so

```text
||H(rw)-H((rw)^a)||_H2^2 >= (3/8)||H(rw)||_H2^2,
0<r<=1.                                         (P11)
```

The tests include actual finite prefixes with injective images, complete
basin sources before the repeated-image obstruction, the positive 3x-1
cycles, and finite 5x+1 histories. There are 45 exact circle checks and
180 radial checks. The forbidden support {1,4,13} is a negative control:
its first two states have the same image. The proof does not assume that
a finite quinary history diverges.

### The proposed endpoint implication is false

Consider the positive-integer polynomial

```text
f_L(u)=L^(-1) sum_(j=1)^L (u^(16^j)-u^(16^j+1)).
```

Its support has depths at most one, and contains no pair x,3x+1 at all.
Thus its gauged polynomial H_L(w)=w f_L(-w^2) has disjoint support from
C_3 H_L, the strongest version of the orthogonality used in (P10).
Nevertheless

```text
f_L(1)=0,     f_L(-1)=2,
||H_L||_H2^2=2/L,     ||H_L-C_3 H_L||_H2^2=4/L.
```

The Frullani kernel
J_b(X,Y)=log(1+(b-1)^2*X*Y/[b*(X+Y)^2]) is bounded by
C_b*16^(-|j-k|) on these exponents. For each fixed b>1, its
radial dilation energy is
therefore O(1/L), including b=2 and b=3 together. Thus neither the
support gap, the shallow support, nor their combination repairs the
unrestricted endpoint inequality. The example has no orbit forcing
equation and makes no assertion about an actual fixed-source orbit.

**Post-mortem.** Integer collision exclusion gives a valid spectral gap
in the spatial norm. The failed link is the embedding of that norm, or
of the unweighted radial difference energy, into evaluation at the
parity boundary. The logarithmic radial weight must still be paid.
All odd multipliers have the collision argument, so this gap supplies
no base-three discriminator by itself.

### A scoped extension of the positive-multiplier obstruction

The source-pole observation is not limited to diagonal class weights.
Let Q_j be positive semidefinite Hermitian forms on positive-integer
polynomials, with

```text
Q_1(p)>=c*|p(-1)|^2,
Q_(j+1)(p)>=Q_j(Lp),       c>0.
```

Iterating on the actual source gives

```text
Q_j(u^n)>=Q_1(u^(x_(j-1)))>=c.
```

The source diagonals of this positive telescope have total at least
c*sum_(j=1)^M rho^(2(j-1)), even when the forms have arbitrary off-diagonal
entries and retain literal integer exponents. Thus this larger class
still needs cancellation of its source contribution.

This does not cover indefinite multipliers, forms without the displayed
descent inequality, or an observation controlled only after subtracting
a mass term. In the latter case the displayed lower bound c for every
monomial need not hold. Nor does the result prohibit cancellation by
the retained cross terms. L4402's coupled Hilbert construction
imposes no such descent-monotone inequality.

## Scalar damping and the radial weight

The sparse-error sequence N_t in
[[theory/g2_divergence/L4401_sparse_integer_resolvent_errors/_index|L4401,
whose construction supplies the integer lifts and reset estimates]],
has fixed source 767, positive distinct integer states, exponential
lower growth, an exponential upper
bound, and resets at k_i with

```text
log k_i asymptotic in size to i,
v_i=v2(N_(k_i)-T(N_(k_i-1))) asymptotic in size to k_i.
```

Here and below 'asymptotic in size' means two positive constant bounds,
not a claimed limiting ratio. Its first 110 in every stage is a literal
depth-two pd time. The retained proof supplies all these statements,
including summable weighted radial norms for the reset differences.

Let b_t=T^t(767). Exact iteration reaches 2 at time 39 and thereafter
alternates 2,1. For any bounded scalar sequence lambda_t define

```text
G_lambda(s,u)=sum_(t>=0) s^t
       [lambda_t*u^(N_t)+(1-lambda_t)*u^(b_t)].          (P12)
```

The original source is exactly u^767, since N_0=b_0=767. Also
G_lambda(s,1)=1/(1-s). For 0<=lambda_t<=1 its coefficients are convex
combinations of two positive integer monomials. They are generally not
one monomial: this is an inhomogeneous linear-space test, not an actual
orbit or a counterexample to L528.

Every original depth-two anchor after time 39 retains the full polynomial
projector restriction

```text
Pi_(3+floor(2h/3)) [s^(k+h)]G_lambda=0    for all h>=0.  (P13)
```

Indeed the N_t term satisfies it by L4401, and the b_t term has depth at
most one. This is an equality of polynomials, not just their values at
u=1. It does not restore the missing one-monomial condition.

Put Y_t=T(N_(t-1)), and lambda_t-lambda_(t-1)=Delta lambda_t. Directly
subtracting successive coefficient polynomials gives

```text
(1-sL)G_lambda=u^767+P_lambda+Q_lambda,
P_lambda=sum_i lambda_(k_i)*s^(k_i)*(u^(N_(k_i))-u^(Y_(k_i))),
Q_lambda=sum_(t>=1) Delta lambda_t*s^t*(u^(Y_t)-u^(b_t)). (P14)
```

This is the exact extra term that a damping proposal must retain. The
evidence reconstructs 1204 integer states and 402 resets, checks (P14)
with rational lambda_t=1/(t+2) and its finite terminal term, and checks
ten anchors against the entire retained future. The infinite statement
(P13) follows from the proof just given, not from this finite window.

### The radial price of changing a high-state coefficient

For beta=0 or 2 write

```text
I_beta(X,Y)=integral_0^infinity
    (1+|log z|)^beta |exp(-Xz)-exp(-Yz)|^2 dz/z.
```

If b ranges over a fixed bounded positive set and log X is large, then

```text
I_beta(X,b) asymptotic in size to (log X)^(beta+1).       (P15)
```

For the lower bound integrate from K/X to a fixed small constant, where
the difference has a fixed positive lower bound. For the upper bound
split at 1/X and 1; use |exp(-Xz)-exp(-bz)|<=min(1,Xz)exp(-bz).
This proves (P15), including the cubic cost at beta=2. In the sequence
above, log Y_t is bounded above and below by positive multiples of t
for all sufficiently large t, so I_beta(Y_t,b_t) has size t^(beta+1).

Define the *time-averaged* radial squared error norm

```text
R_beta(E)=sup_(rho<1) integral_theta integral_(z>0)
   (1+|log z|)^beta |E(rho*exp(i theta),exp(-z))|^2 dz/z dtheta/(2pi).
```

Time Parseval and (P15) give

```text
R_beta(Q_lambda) finite iff
        sum_t t^(beta+1)|Delta lambda_t|^2 finite.       (P16)
```

Finite initial terms are harmless. The original reset radial estimate
implies R_2(P_lambda)<infinity for bounded lambda, so finiteness of
R_2(P_lambda+Q_lambda) is equivalent to the beta=2 condition in (P16).
This norm is weaker than L4401's supremum over the time disk. A failure
for R_0 below is not a failure for that stronger supremum norm.

### A real counterexample to the unweighted, time-averaged repair

Take

```text
lambda_t=1/log(log(t+exp(e))).
```

It decreases to zero and has derivative of size
1/[t log(t) (log log(t))^2]. Write D_alpha(E) for the global
time-average of sum_(q>=1) alpha_q E_q(E), with the supremum
over the time Abel radius as in L4401. For the critical dyadic weights
alpha_q=1/[(q+1)(log(q+1))^2], q>=1, the norm of P_lambda is

```text
2 sum_i |lambda_(k_i)|^2 sum_(q>v_i) alpha_q,
```

which is finite: its large-i terms have size 1/[i(log i)^2]. The dyadic
norm of Q_lambda is at most 2*(sum alpha_q)*sum|Delta lambda_t|^2,
also finite. Equation (P16) gives R_0(P_lambda+Q_lambda)<infinity, but

```text
sum t^3|Delta lambda_t|^2
   has terms of size t/[(log t)^2(log log t)^4]
```

and diverges. Thus R_2(P_lambda+Q_lambda)=infinity.

The parity trace of (P12) still has no local L2 arc. Here is a direct
proof, since its coefficients are no longer in a finite alphabet.
Let a_t=(-1)^(N_t). Multiplication of sum lambda_t*a_t*s^t by 1-s^3
gives, up to an l2 coefficient error,

```text
sum_t lambda_t*(a_t-a_(t-3))*s^t.                       (P17)
```

The error is l2 because Delta lambda is l2. For D=j+8 the explicit stage word in L4401 is
(1^D 0)(1^(D+1)0)(1^(D+2)0)(1^(D+3)0)(110)^(D+1)0^D,
starting at t_j=4j^2+73j. The filter a_t-a_(t-3) vanishes inside
every constant segment and the 110 plateau. Its nonzero clusters
have the following centers relative to t_j and polynomials:

| Center offset | Cluster polynomial |
| --- | --- |
| 0 | -2(1+s+s^2) |
| D | 2(1-s^3) |
| 2D+2 | 2(1-s^3) |
| 3D+5 | 2(1-s^3) |
| 4D+9 | 2 |
| 7D+13 | 2(1+s) |

The zero-offset row applies for j>=1; the first stage has only the
finite initial endpoint discrepancy. At each isolated deep zero the
filter gives +2, then -2 three times later unless the 110 plateau
has begun. At the final zero block it gives +2 twice. At the next
deep start it gives -2 three times. These cases prove the table for
every j. In particular the four cluster polynomials are

```text
2(1-s^3),  2,  2(1+s),  -2(1+s+s^2).
```

The last occurs at every stage start t_j=4j^2+73j. Cluster widths are at
most three. The successive center gaps within and across stage j
are D,D+2,D+3,D+4,3D+4,D. There are six centers per stage and
D grows linearly, so summing these gaps gives
c_r-c_l >= c*(r-l)*(r+l) for sufficiently large l<r. Replacing lambda_t within each short cluster by its value
at the center changes (P17) by another l2 series.

For any nonzero smooth eta>=0 on any arc, each of the four polynomials
has strictly positive eta-weighted square norm. These norms have a
uniform positive minimum also for s=rho*exp(i theta), 1/2<=rho<=1.
All cross-cluster terms have an absolutely summable bound, uniformly
in rho, because |eta_hat(h)|<=C/(1+|h|)^2 and

```text
sum_(r>l) [(r-l)(r+l)]^(-2) < infinity.
```

The diagonal contribution from the stage-start clusters alone is at
least c_eta*sum_j rho^(2*t_j)*lambda_(t_j)^2, which tends to infinity.
Hence (P17), and therefore the damped parity series, has unbounded
localized Abel L2 energy on every arc. The baseline series for b_t and
its lambda-weighted version are bounded on arcs away from 1 and -1:
the baseline is eventually periodic and lambda is monotone of bounded
variation, so summation by parts applies. Removing these terms proves
the assertion for (P12).

This disproves the proposed inhomogeneous bound using only the strong
dyadic norm and R_0 in this linear-space class, even with the common
positive-integer-exponent function, fixed monomial source, mass at 1, and all
the projector equalities (P13). It does not refute an estimate restricted
to one monomial per time, E=0, or a stronger radial error norm.

### The logarithmic radial weight survives the same repair

More is true than failure of this particular lambda. Suppose lambda is
any bounded complex sequence and both the critical dyadic norm and R_2
of P_lambda+Q_lambda are finite. Then lambda is in l2.

Proof: (P16) gives sum t^3|Delta lambda_t|^2<infinity. Weighted
Cauchy-Schwarz gives a limit ell and

```text
|lambda_t-ell|^2 <= [sum_(r>t) r^3|Delta lambda_r|^2]/(2*t^2).
```

Thus lambda-ell is in l2. Q_lambda has finite dyadic norm, so P_lambda
does too. But sum_(q>v_i)alpha_q has size 1/i; if ell were nonzero,
the dyadic reset sum would dominate a divergent harmonic series.
Therefore ell=0 and lambda is in l2. The parity trace of G_lambda
differs from the bounded baseline trace by a global H2 function with
squared norm at most 4*sum|lambda_t|^2. This proves the claim.

**Post-mortem.** The logarithmic radial factor is not optional in this
repair. Its derivative cost prevents the obvious damping escape from
the stronger dyadic norm. This is a positive estimate for the displayed
scalar family, not a proof for every H2 resolvent. It supports keeping the coupled radial and dyadic data; it does not
exclude other error constructions or prove a zero-error bound.


## The scalar test in the coupled space

For the norm X of
[[theory/g2_divergence/L4402_coupled_resolvent_space/_index|L4402]],
finite global time-X norm of the error in (P14) also implies lambda is
in l2. The q=0 corrected radial component of an error coefficient is
its ordinary radial value, since every error has mass zero. The radial
reset term P_lambda has finite R_2 norm for bounded lambda by L4401.
Thus the q=0 part of the total error forces
sum t^3*|Delta lambda_t|^2<infinity, as in (P16). This gives a limit
ell and lambda-ell in l2.

The full X norm of Q_lambda is finite: its coefficient norm squared
is at most C*t^3*|Delta lambda_t|^2 by the monomial bound and the
exponential upper height bound. Therefore P_lambda also has finite
time-X norm. If ell were nonzero, L4402's uniform separation at the
infinitely many resets would make that norm infinite. Hence ell=0.
The scalar parity correction is globally H2. This is a result for
the displayed two-monomial family, not arbitrary completion vectors.
