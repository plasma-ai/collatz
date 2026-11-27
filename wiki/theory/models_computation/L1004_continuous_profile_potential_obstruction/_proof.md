---
name: theory/models_computation/L1004_continuous_profile_potential_obstruction/_proof
title: "Proof of L1004"
desc: "Two fixed-probability transitions and a coherent family of original-law mass tending to one force the contraction ceiling."
tags: []
sources: []
created: 2026-10-24T22:55:26Z
updated: 2026-10-24T22:55:26Z
---

# Proof of L1004

***

This is the author-recorded proof of
[[theory/models_computation/L1004_continuous_profile_potential_obstruction/_index|L1004]].
All transitions use the original independent paired-height law. The
first positive factor below is the exponential phase supplier; the
second is the quadratic supplier. Neither is asserted to be necessary
for the joint Fourier hypothesis.

## The operator and certificate


For a nonzero primitive centered integer r modulo 3^N, put

    d(r)=v2(r), R(r)=r/2^d(r),
    r_b=center_(3^(N-2))(r 2^(-b)),
    p(b)=(b-1)2^(-b), b>=2,
    (K_N f)(r)=sum_b p(b) phi_(N-2)(r_b) f(r_b).    (S1)

Either of the two actual positive factors may be used:

    phi_N(r)=exp[-sin^2(pi r/3^N)/4], or
    phi_N(r)=1-sin^2(pi r/3^N)/4.

Both factors are explicit positive suppliers; their Fourier application is context, not a premise of this proof.
Both lie in [3/4,1], and both satisfy

    phi_N(r)>=max{3/4, 1-3(r/3^N)^2}.              (S2)

The harmless shift of the first conductor in (S1) means that r is the
state after an already observed column. Iterating it retains the same
frequency because the successor is its exact modular reduction and
division. It is not the renewal relaxation that discards pre-exit loss.

Write K_N^[l]=K_N K_(N-2)...K_(N-2l+2). A fixed-block potential
certificate would give a positive W_N(r), an integer m>=1, and delta such
that, for every state and all N>=2m+1,

    K_N^[m] W_(N-2m)(r) <= exp(-delta) W_N(r).       (S3)

Positive terminal weights on the finitely many levels 1,...,2m allow the
usual iteration. If W_N(r)<=exp[(kappa+o(1))N] uniformly, the resulting
uniform decay rate is delta/(2m)-kappa. It must be positive to prove uniform decay of the positive
supplier by this certificate. Allowing arbitrary states is an explicit hypothesis;
an inequality restricted to a proved reached-state class is different.

## A continuous-profile obstruction, including the conductor reservoir

Let alpha=log_2(3) and

    D={(x,y): x>=0, y>=0, x log 2+y<=log 3}.

Suppose f is continuous on D and

    log W_N(r)=N f(d(r)/N, log|R(r)|/N)+o(N),        (S4)

uniformly over all primitive centered states. Then (S3) forces

    delta/(2m) <= f(0,0) <= kappa.                  (S5)

Consequently no such certificate yields a positive uniform decay rate.
The conductor factor is included in f(0,0); it cannot be counted as
contraction and then omitted from the initial reservoir.

Here is the complete proof. Every forced block below is the actual word
of m pair increments all equal to two, of probability 4^(-m). Its phase
weight is at least (3/4)^m. Thus fixed blocks compare the exponential
sizes of their input and output potentials without an exponential loss
in N.

First, set h to tend to infinity through
h=1 modulo 2^(2m-1), put q=3^h and N=h+2m, and start from r=1.
Let k=(2^(2m)-1)/3. Since q=3 modulo 2^(2m+1), the centered output is

    r'=(1+kq)/2^(2m),

which is odd and has |r'| comparable to q. Its normalized profile tends
to (0,log 3), while the input's profile is (0,0). Applying (S3), taking
logarithms, dividing by N and using (S4) gives

    f(0,log 3) <= f(0,0).                           (S6)

Second, for any large h set q=3^h, N=h+2m,

    D_h=floor(log_2 q)-2m-4,
    r=2^(2m+D_h)-q.

This is a centered odd primitive input with |r| comparable to q. The
same fixed block ends at r'=2^D_h, which is centered modulo q. Therefore

    f(alpha,0) <= f(0,log 3) <= f(0,0).             (S7)

These are two separate genuine transitions. Their large odd cores are
not equal. Only the proposed profile (S4) identifies their leading
potential sizes. They are not concatenated into a purported slow path.

The last step uses a whole high-probability coherent family, not one
specified valuation word. Let

    M=ceil(N^(2/3)),
    D_N=floor(log_2(3^N))-4M,
    L=m floor((D_N-2M)/(4m)),
    r_0=2^D_N, N'=N-2L.

For sufficiently large N these are positive and N'/N tends to
theta=1-alpha/2>0. Retain the event

    B_j>=4j-M for every j<=L,
    D_N-3M <= B_L <= D_N-M.                         (S8)

It has original-law probability tending to one. Indeed E b=4 and
Var(b)=4, so Kolmogorov's maximal inequality gives

    P(max_(j<=L)|B_j-4j| < M-4m)
        >=1-4L/(M-4m)^2 -> 1.

For this inequality, stop the centered independent-increment martingale
at its first absolute displacement at least M-4m. Orthogonality of its
remaining increments gives 4L>=E[X_tau^2; tau<=L], which is at least
(M-4m)^2 P(tau<=L). Thus no separate source premise is needed.

This event is contained in (S8), accounting for the rounding of L.
Every retained prefix has B_j<D_N because the height is increasing.
Its residue is therefore literally 2^(D_N-B_j), with no modular wrap.
At every retained column,

    2^(D_N-B_j)/3^(N-2j)
      <=2^(-4M) 9^j 2^(-B_j) <=2^(-3M),           (S9)

where 9<16 is used. Thus (S2) bounds the whole phase product below by
1-3L 2^(-6M), which also tends to one. All original path masses in (S8)
are included; its free-energy cost is o(1).

At the initial state, (S4) gives log W_N=N f(alpha,0)+o(N).
Every endpoint has odd core one and depth in [M,3M], while N' is a
positive fraction of N. Uniformity and continuity in (S4) give
log W_(N')=N' f(0,0)+o(N) throughout the retained family.
Iterating (S3) L/m times and keeping (S8) yields

    delta L/m <= N f(alpha,0)-N' f(0,0)+o(N).

Since L/N tends to alpha/4, (S7) implies

    delta alpha/(4m)
      <= f(alpha,0)-(1-alpha/2)f(0,0)
      <= (alpha/2)f(0,0).

This proves the first inequality of (S5). The second follows by testing
the assumed uniform bound for W_N at r=1. This completes the obstruction.

## Which potential tests this decides

The single weight

    W_N(r)=3^(aN) 2^(b d(r)) |R(r)|^c

has f(x,y)=a log 3+b x log 2+c y. The two forced transitions already
require b<=c<=0; (S5) then rules out any additional uniform rate beyond
its conductor factor. More generally, every finite positive sum of
fixed powers of these three quantities has continuous profile

    f(x,y)=max_i{a_i log 3+b_i x log 2+c_i y}.

It is also excluded. Uniform subexponential multiplicative corrections
leave (S4) unchanged and do not repair this class. Increasing any fixed
grouping length m does not repair it either: (S6)-(S9) were proved for
every fixed m. These variants are therefore covered by the theorem.

A successful all-state potential must distinguish some cores at the
leading exponential scale despite their identical limiting depth and
magnitude profiles, or otherwise lie outside (S4). This is a necessary
condition for this certificate strategy, not for H itself. An estimate
on a justified reached-state family, a growing-block argument, or the
complex Fourier coefficient may also avoid (S3). None is supplied here.

This weighted result is related to
[[theory/models_computation/tao_power_rate/L1156_finite_profile_potential_obstruction/_index|the deterministic finite-profile obstruction]], but it tests a different proposed repair: actual phase losses
and original probabilities are retained. Its long segment has probability
1-o(1), and the initial and terminal conductor charges appear explicitly.
It does not replace L1156 or upgrade either result's standing.


## Controls and scope

Negation preserves the phase factors and negates every successor residue.
The proof uses ordinary integer residues and original finite-word
probabilities, not an infinite positive integer orbit. Its long coherent
family uses 9<16 and 1-log_2(3)/2>0. The corresponding multiplier-five
family cannot use these inequalities. This is a method obstruction,
not a convergence claim. The two forced words have different cores and
are compared solely by the stated profile; they are not concatenated
into a counterexample to a global Fourier rate.
