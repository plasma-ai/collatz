---
name: theory/models_computation/L1005_integer_lift_potential_obstruction/_proof
title: "Proof of the integer-lift potential obstruction"
desc: "Convergent lift sums, an exact change of conductor, forced row-ratio failures and a coherent-corridor completion ceiling."
tags: []
sources: []
created: 2026-10-25T00:40:01Z
updated: 2026-10-25T00:40:01Z
---

# Proof of the integer-lift potential obstruction

This is the author-recorded proof of
[[theory/models_computation/L1005_integer_lift_potential_obstruction/_index|the stated potential obstruction]].
Every sum is over ordinary integers. For odd q, center_q takes the
unique representative in [-(q-1)/2,(q-1)/2]. Primitive means prime to
three. All constants may depend on the fixed parameters but not on N
or on the residue. The block operator always uses its intervening
conductors, as defined in the claim.

For a primitive centered r modulo q=3^N and parameters
sigma>1, 0<tau<sigma, set s=sigma-tau and

    E_q(r)=sum_(k in Z) 2^(tau*v2(r+k*q))/|r+k*q|^sigma.    (L1)

No term is zero. The tested potentials are E_q(r)^p, p nonzero,
with any fixed conductor factor exp(kappa*N). The tested repairs are the reciprocal, every fixed block of columns,
a geometric sum over every remaining conductor, and its reciprocal. The bounds below keep every lift;
no finite sum is substituted for (L1).

## Convergence and a uniform bound for the integer-lift sum

The series (L1) converges. Decompose m=r+k*q uniquely as 2^d*u, u odd.
Then

    E_q(r)=sum_(d>=0) 2^(-s*d)
        sum_(u odd, u == r*2^(-d) mod q) |u|^(-sigma).    (L2)

The inner sum is at most 2*zeta(sigma), proving convergence. Within
the intended tau>0 class the conditions sigma>1 and sigma>tau are
necessary as well: if sigma<=1, discard the valuation weight; if
sigma<=tau, the progression contains an infinite sequence 2^(d+j*L)u
with fixed odd u, where L is the order of 2 modulo q, whose weights
do not tend to zero.

Write a=|r|, 1<=a<=q/2, and l=floor(log_2 a). For d<=l, every term
in the inner sum in (L2) has |u|>=a/2^d: otherwise 2^d*u would be a
shorter integer representative of the same residue. Each positive and
negative arithmetic progression has spacing at least q. Therefore its combined
sum is at most

    (2+2*zeta(sigma))*(a/2^d)^(-sigma).

For d>l, use 2*zeta(sigma). The two geometric sums give

    2^(tau*v2(r))*|r|^(-sigma) <= E_q(r) <= C*a^(-s),   (L3)

    C=(2+2*zeta(sigma))*2^tau/(2^tau-1)
      +2*zeta(sigma)/(1-2^(-s)).

This uniform bound is a proof, not a numerical tail estimate. In the
exact test case sigma=2,tau=1, s=1, zeta(2)<2 gives C<20.
In particular

    1 <= E_q(1) <= C,
    2^(-s*D) <= E_q(2^D) <= C*2^(-s*D)              (L4)

whenever 2^D is the centered representative.

## The exact operator exposes the unpaid conductor classes

Use the same actual phase kernel as L1004:

    p(b)=(b-1)*2^(-b), b>=2,
    (K_N f)(r)=sum_(b>=2) p(b)*phi_(N-2)(r_b)*f(r_b),
    r_b=center_(3^(N-2))(r*2^(-b)).                  (L5)

Put phi_N(r)=Phi(r/3^N), choosing consistently either
Phi(x)=exp[-sin^2(pi*x)/4] or Phi(x)=1-sin^2(pi*x)/4.
Both functions are periodic with period one and lie in [3/4,1].
Let q'=3^(N-2). Changing variables x=2^b*y in the lift sum gives
exactly, by nonnegative summation,

    K_N E_(q')(r)
      =sum_(x == r mod q') [2^(tau*v2(x))/|x|^sigma]
        *sum_(2<=b<=v2(x)) (b-1)*2^((s-1)*b)
             *Phi(x/(2^b*q')).                (L6)

The periodic function Phi already represents the centered residue's phase.
For s=1 and with the phase omitted, the inner sum is exactly
v2(x)*(v2(x)-1)/2. For 0<s<1 it tends to
[t/(1-t)]^2, t=2^(s-1)>1/2, which exceeds one.

The congruence in (L6) is modulo q', not q=9q'. It combines nine
different lift classes modulo q. The next proof shows that the extra
classes cannot be charged to the original class with a uniform constant.
Keeping only the old class is a different operator, not an upper bound
on the actual one.

## The direct potential fails for every fixed block

Fix m>=1. Let h grow, q'=3^h, q=3^(h+2m), and set

    D=floor((log_2 q')/2)-2m-4,
    r=2^(D+2m)-q'.                                  (L7)

For all sufficiently large h, D>0, r is a centered primitive integer,
and |r|>=q'/2. The genuine path of m successive increments b=2 has
probability 4^(-m). Its endpoint is exactly 2^D modulo q'. Every phase
factor on this path is at least 3/4. Equations (L3)-(L4) imply

    (K_N^[m] E_(q'))(r)/E_q(r)
      >= (3/16)^m * (|r|/2^D)^s / C -> infinity.     (L8)

Multiplying E_(3^N) by exp(kappa*N) changes this ratio only by the
constant exp(-2m*kappa). The same proof, with s replaced by p*s and
C by C^p, applies to every p>0.

**Direct powers.** No fixed-block uniform contracting
inequality exists for these direct positive powers, with any fixed
conductor renormalization. This is stronger than failure of a
positive net rate: even a uniform finite row bound fails.

The offending output lift is x=2^(D+2m). It differs from r by q',
which is not divisible by q. Thus deleting the new lift classes would
delete the very small representative of an actual fixed-probability
path. Such a deletion does not prove a bound for (L5).

## The reciprocal repair fails on a different genuine path

Keep m fixed and let h tend to infinity through
h=1 modulo 2^(2m-1). Set q'=3^h and q=3^(h+2m). Start at r=1 and put

    k=(2^(2m)-1)/3,
    r'=(1+k*q')/2^(2m).                             (L9)

The congruence q'=3 modulo 2^(2m+1) makes r' an odd integer. It is
positive and centered, and r'/q' tends to (1-4^(-m))/3.
The same genuine all-two path ends at r'. Its probability and phase
lower bound give

    (K_N^[m] E_(q')^(-1))(1) / E_q(1)^(-1)
       >= (3/16)^m * |r'|^s / C -> infinity.         (L10)

The input reciprocal is at most one because its lift m=1 contributes
one. Every negative power p is excluded in the same way, and a fixed
conductor factor again changes only a constant.

**Reciprocal powers.** The reciprocal is not a repair. The
paths in (L7) and (L9) use different initial residues; they are NOT
concatenated into a hypothetical path. Each independently refutes the
all-state inequality for its stated potential.

## Completing the potential over all conductors still pays no rate

A second repair includes every class introduced by successive conductor
reductions. For any fixed w>0 define

    P_N(r)=sum_(j=0)^floor((N-1)/2)
              w^j E_(3^(N-2j))(center_(3^(N-2j))(r)).    (L11)

By (L3),

    P_N(r) <= C sum_j w^j.

Let kappa_*=kappa+max(0,(log w)/2) for W_N=exp(kappa*N)P_N.
The uniform initial size is exp[(kappa_*+o(1))*N]. This exponent
cannot be reduced: when w<=1 use r=1 and the first term; when w>1
use the terminal conductor term, whose finitely many values have a
positive minimum. The factor N at w=1 is subexponential.

Use the original-law coherent corridor from
[[theory/models_computation/L1004_continuous_profile_potential_obstruction/_proof|L1004's coherent-family argument]]. With
alpha=log_2 3 and M=ceil(N^(2/3)), set

    D_N=floor(log_2(3^N))-4M,
    L=m*floor((D_N-2M)/(4m)),
    N'=N-2L, r_0=2^D_N.

Here the independent increments b_j have law p, mean four and variance
four, and B_j=sum_(i<=j)b_i. For sufficiently large N, L is a positive
multiple of m and N'=(1-log_2(3)/2)*N+o(N)>0.

Retain the event B_j>=4j-M for all j<=L and
D_N-3M<=B_L<=D_N-M. Its probability tends to one: the centered walk
has variance 4L, and the maximal-variance bound gives an O(N/M^2)
exception. Its residues are literally 2^(D_N-B_j); their phases are
represented by arguments of absolute value at most 2^(-3M), since
9<16. Indeed D_N-B_j-(N-2j)*log_2(3)
<=-3M-(4-2log_2(3))*j. Each factor is at least
1-(pi^2/4)*2^(-6M), so the total phase factor tends to one.
At the endpoint the depth is between M and 3M and the odd core is one.

If w<=1, (L4) at that endpoint gives
W_(N')>=exp(kappa_* N'-o(N)). If w>1 the terminal-conductor term
gives this lower bound without any depth loss. Meanwhile
W_N(r_0)<=exp(kappa_* N+o(N)). Therefore an all-state certificate

    K_N^[m] W_(N-2m) <= exp(-delta) W_N

would, after L/m blocks, imply

    delta*L/m <= kappa_*(N-N')+o(N)=2*kappa_*L+o(N),
    delta/(2m) <= kappa_*.                          (L12)

**Positive completions.** The contraction cannot
exceed its initial exponential cost. This argument also covers finite
positive sums of the completed potentials, including different fixed
sigma,tau,w and conductor exponents: take the largest kappa_* and
retain the matching term at the endpoint. It does not cover arbitrary
signed combinations or an estimate restricted to a justified reached law.

The proof reuses the coherent corridor with an exact endpoint bound
for the arithmetic lift sum. It does not assert that (L1) has the
continuous profile assumed in L1004.

## Combining the reciprocal and conductor repairs also fails

There is a further natural repair: use P_N^(-1), not E_N^(-1).
This is a different function and requires its own test.

For 0<w<1, start again at r=1 and take m increments equal to two.
At the final conductor 3^h the residue is 4^(-m). Its projection to
EVERY lower conductor 3^t is also 4^(-m). A centered representative
u_t satisfies

    4^m*u_t=1+k_t*3^t, k_t a nonzero integer,
    |u_t|>=(3^t-1)/4^m>=3^t/(2*4^m).

The case k_t=0 is impossible because 4^m does not divide one.
Equation (L3) consequently yields

    P_h(4^(-m))
       <= C_m sum_(j=0)^floor((h-1)/2) w^j 3^(-s*(h-2j))
       <= C'_m(1+h) exp(-eta*h),
    eta=min(s*log3, -(log w)/2)>0.                 (L15)

But P_(h+2m)(1)>=1. Thus the reciprocal row ratio is at least
(3/16)^m/[C'_m(1+h)exp(-eta*h)], which tends to infinity.
Every fixed negative power of P, and any fixed conductor factor,
has the same obstruction.

When w=1, a terminal-conductor term and (L3) give
c<=P_N(r)<=C(1+N) uniformly. Its reciprocal has only polynomial
variation across all states. When w>1, these same bounds give
c*w^(N/2)<=P_N(r)<=C*w^(N/2), with parity-dependent constants
absorbed. In either case the coherent corridor proves that an
exp(kappa*N)P_N^p certificate, p<0, has

    delta/(2m) <= kappa+p*max(0,(log w)/2),          (L16)

which is precisely its uniform initial exponent. It supplies no
positive net rate.

**Inverse completions.** Completing the conductor sum and THEN
taking its reciprocal does not evade the failed tests. This statement
is proved for a single fixed geometric completion and any negative
power; arbitrary combinations of different inverse completions have
not been classified. The fixed m path in (L15) is one actual path,
including its probability, rather than a concatenation of independently
chosen large cores.


## Controls and the integer-orbit boundary

Negation preserves the lift sum and both phase functions. The direct
modular-return construction works also with powers of five or seven
in place of powers of three. The long high-probability corridor, however,
uses 9<16 and 1-log_2(3)/2>0; that argument does not extend to base five.
No conclusion about convergence of either control map is drawn.
The ordinary integers used here represent finite frequencies; they do
not select an infinite orbit of one positive integer. In particular the
result neither proves nor refutes the global positive-kernel estimate
or the joint Fourier hypothesis.
