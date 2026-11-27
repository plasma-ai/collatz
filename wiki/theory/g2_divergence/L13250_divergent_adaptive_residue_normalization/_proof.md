---
name: theory/g2_divergence/L13250_divergent_adaptive_residue_normalization/_proof
title: "Proof: Adaptive residue normalization under divergence"
desc: "Archimedean ternary residue levels give bounded integer quotients, full source weights below four and an exact aligned transport on one integer seed; under divergence they give sublinear spread, aperiodic quotient parity and cofinal same-seed odd-next selectors."
tags: []
sources: []
created: 2026-10-31T20:26:15Z
updated: 2026-10-31T20:26:15Z
---

# Proof: Adaptive residue normalization under divergence

***

## Available integer normalization and the complete weight

The positive tape weight satisfies w_0=1 and
`2w_(t+1)=3^epsilon_t w_t+1-epsilon_t`, hence w_t>=1. Also

```text
w_t/P_t=2^(-t)+sum_(j<t,epsilon_j=0)2^(j-t)3^(-O(j))<=1.
```

Thus `0<=a_t<=O(t)`, and a_0=0. Both coefficients in

```text
2^t u_t=(P_t/M_t)z_0+(E_t-2^t r_t)/M_t
```

are integers and the actual integer seed gives `r_t=z_t mod M_t`.
Since `R_t=z_t/w_t=(z_0+c_t)/(1+c_t)` lies in [1,z_0] and
`1<=w_t/M_t<3`, the quotient u_t=floor(z_t/M_t) lies in [1,3z_0).
The full coefficient weight satisfies
`omega_t<=w_t/M_t+r_t/M_t<4`.

On an odd branch a_(t+1)-a_t is zero or one; on an even branch it is
zero or minus one. Thus e_t=epsilon_t+a_t-a_(t+1) belongs to {0,1}.
Substitution gives

```text
d_t=(3^epsilon_t r_t+1-epsilon_t-2r_(t+1))/M_(t+1),
2u_(t+1)=3^e_t u_t+d_t.
```

The numerator is divisible by M_(t+1), using its canonical residue
and `a_(t+1)<=a_t+epsilon_t`. Its positive part divided by M_(t+1)
is at most 3^e_t, whereas `2r_(t+1)/M_(t+1)<2`. Integrality gives
`-1<=d_t<=3`. Reduction modulo two gives d_t mod 2=u_t mod 2. The
digits are residue-dependent; they need not equal 1-e_t.

## Clock, phase and alignment

Taking logarithms of `w_t=3^O(t)(1+c_t)/2^t` gives
`log_3 w_t=O(t)+Q_t-rho*t` and `O'_t=ceil(rho*t-Q_t)`. Since a_0=0,
also `O'_t=sum_(j<t)e_j`. An odd step leaves c_t unchanged and an even
step adds `2^t/P_t`, so

```text
b_t=Q_(t+1)-Q_t=log_3(1+(1-epsilon_t)/w_t)>=0,
theta_(t+1)=theta_t-rho+b_t mod 1.
```

The same monotonicity of c_t makes `R_t=1+(z_0-1)/(1+c_t)`
nonincreasing, with a limit R in [1,z_0].

For starts a<=b in [0,T], the difference of their length-s counts is

```text
-(Q_(b+s)-Q_(a+s))+(Q_b-Q_a) + rounding error.
```

The two Q differences belong to [0,D(T)], because Q is nondecreasing
and b-a<=T, and the four ceiling errors have combined absolute value
less than two. The count spread is at most D(T)+2, uniformly in s.
Since Q is nondecreasing, each individual length-s count is less than
rho*s+1, as is Omega_s.

## Aligned transport and the fixed-seed pair

Fix starts t_0<...<t_n in [0,T]. Each O'_i(s) rises by
e_(t_i+s) in {0,1}, so Omega_s rises by zero or one and K_s is 1 or 3.
The weights lambda_(i,s) are integers, and

```text
3^(e_(t_i+s)) lambda_(i,s+1)=K_s lambda_(i,s).
```

Multiply `2u_(t_i+s+1)=3^(e_(t_i+s))u_(t_i+s)+d_(t_i+s)` by
gamma_i lambda_(i,s+1) and sum over i. Writing `2mu=K_s mu+mu(2-K_s)`
gives `2N_(s+1)=K_s N_s+delta_s`, and every N_s is an integer.

If delta_s=0 for s<m, then `2^m N_m=(product_(s<m)K_s)N_0` with an
odd product, so 2^m divides N_0. If also delta_m is odd,
`2N_(m+1)=K_m N_m+delta_m` makes N_m odd. Hence `v_2(N_0)=m`; in
particular N_0 is nonzero.

Since Omega_0=0, every lambda_(i,0)=1 and
`N_0=sum_i gamma_i u_(t_i)+mu`. Multiplying by 2^T and substituting
the displayed form of `2^t u_t` gives

```text
A=sum_i gamma_i 2^(T-t_i) P_(t_i)/M_(t_i),
B=sum_i gamma_i 2^(T-t_i)(E_(t_i)-2^(t_i) r_(t_i))/M_(t_i)+2^T mu,
2^T N_0=A z_0+B.
```

Both are integers, and the definition of omega_t gives
`|A|+|B|<=2^T W`. Every initial prefix deposit remains in this
estimate.

## Divergence: phase, spread and aperiodicity

An unbounded deterministic positive integer orbit tends to infinity:
infinitely many visits to a finite set repeat a state and force a
bounded periodic tail. Under divergence `z_t<=z_0 w_t` therefore
implies that w_t tends to infinity, so b_t tends to zero. For any
eta>0, separate the finite prefix before all increments are at most
eta. Every length-T interval has Q increment at most C+eta*T. This
proves D(T)=o(T). At consecutive starts T=ceil(alpha*m), alpha fixed,
the aligned row entries then have magnitude at most
`3^(D(T)+3)=exp(o(m))` (the constant column has magnitude one). This
is a row bound, not a selected-vector bound. It concerns transformed
profiles and does not contradict
[[theory/g2_divergence/L4353_formal_h2_linear_alignment_lag/_index|L4353's raw-profile obstruction]].

Since `z_t/M_t=R_t 3^theta_t`, the quotient is
`u_t=floor(R_t*3^theta_t)`. Every arithmetic progression of theta_t
visits each nonempty open arc infinitely often. For progression step
L, its successive increments are `-L*rho+o(1)` modulo one. This is an
irrational rotation with vanishing error. For a chosen arc, finitely
many successive iterates of the unperturbed irrational rotation form
a sufficiently fine net on the circle, uniformly over the initial
phase. Such finite nets follow from density of irrational rotations,
or directly by pigeonhole approximation to a nonzero arbitrarily small
rotation step. On every sufficiently late block of that fixed finite
length, the accumulated perturbation is smaller than the arc margin.
That block must hit the arc, proving the assertion.

The open interval (R,3R) has length at least two. There are two
nonempty open arcs of theta on which floor(R*3^theta) has opposite
parities, chosen away from integer boundaries. Convergence of R_t
keeps those parities unchanged on smaller closed subarcs at all late
times. Both are visited infinitely often on every progression.
Consequently u_t mod 2 is not eventually periodic.

## Normal orders select an odd next defect

The leading-Hankel argument below is the classical one behind
Kronecker's criterion: a power series over a field is rational,
equivalently its coefficients eventually satisfy one
constant-coefficient linear recurrence, exactly when its leading
Hankel determinants vanish from some order on. The block determinant
identity is standard Hankel-determinant theory, and no novelty is
claimed for either. The same normal-order and odd-minor mechanism
appears in
[[theory/g2_divergence/L4350_arbitrary_profile_integral_alignment/_index|L4350's proof for the parity tape of x_t]];
it is carried out here for u_t.

Let a_j be a sequence over a field and write
D_h=det(a_(i+j))_(0<=i,j<h). A first nonzero a_J gives a nonzero
D_(J+1), by its anti-diagonal. At a normal order h, where D_h is
nonzero, solve uniquely for c_0,...,c_(h-1) so that

```text
e_j=a_(j+h)-sum_(k<h)c_k a_(j+k)=0, 0<=j<h.
```

If J>=h is the first later nonzero residual, subtract the recurrence
combination from columns j>=h in descending order. In the order-(J+1)
matrix the upper-right block is zero and the lower-right block is
anti-triangular with anti-diagonal e_J. Therefore

```text
D_(J+1)=(-1)^((J-h)(J-h+1)/2) D_h e_J^(J-h+1) != 0.
```

If there is a last normal order, no such residual occurs, and one
fixed recurrence determines the entire tail. Over F_2 its finitely
many states imply eventual periodicity. Consequently a binary tape
that is not eventually periodic has cofinally many normal orders
over F_2.

Under divergence apply this to `a_j=u_(t_0+j) mod 2`, which is not
eventually periodic for any t_0. At an order h=m+1 with odd D_(m+1),
take consecutive starts t_i=t_0+i with n>=m+1. The factors
lambda_(i,s+1) and 2-K_s are odd and d_t is congruent to u_t, so
delta_s reduces modulo two to the row
`(u_(t_0+s),...,u_(t_0+n+s),1)` applied to (gamma,mu). The first m+1
coordinates of rows 0,...,m form the matrix of D_(m+1), so these rows
are independent over F_2. The first m integer rows C therefore have an
m-by-m minor of odd determinant, and rank m over F_2 and over Q.

Let K=ker_Z C. Its reduction modulo two is all of ker_(F_2) C: given
a class, lift its coordinates outside an odd minor to integers, solve
for the remaining m coordinates with an odd common denominator, and
multiply by that denominator, which keeps the residue. Row m lies
outside the F_2 span of rows 0,...,m-1, so it is nonzero on some class
in ker_(F_2) C. The integral lift of that class has delta_s=0 for s<m
and delta_m odd: it is an odd-next selector of order m. This proves
existence, not a bound for its size.

## Primitive surplus

Remove the entire gcd `g=gcd(A,B)=2^e h`, h odd. The primitive
evaluation `(A/g)z_0+B/g=2^T N_0/g` has valuation m+T-e and height at
most `2^T W/(2^e h)`, so precision minus log_2 height is at least
`m-log_2 W+log_2 h`. Existence of selectors gives no bound for W.

## Scope

The ordinary integer seed is used in residue agreement, the floor
formula, and the fixed-seed pair. Divergence is used only where the
statement names it: in w_t tending to infinity, vanishing phase
increments, sublinear spread, aperiodicity and cofinal selectors.
Without it these can fail: on the orbit of 1 the quotients alternate
2,3, as
[[theory/g2_divergence/L4358_adaptive_residue_normalization/_refutation|the refutation of L4358]]
records. H2 has not been used; an L528 application must still exploit
its original pd geometry. Formal tapes and refreshed finite lifts do
not supply the same-seed hypotheses. The
[[theory/g2_divergence/L4359_flat_weight_selected_height_obstruction/_index|constant-multiplier control L4359]]
satisfies even stronger normalized geometry and has exponentially
expensive selected coefficients.
