---
name: theory/models_computation/tao_power_rate/L1167_joint_fourier_rate_ceiling/_proof
title: A necessary ceiling for joint fourier decay
desc: A uniform composition bridge and local holomorphy give a nonnumerical necessary Fourier-rate ceiling.
tags: []
sources: []
created: '2026-10-24T19:38:39Z'
updated: '2026-10-24T19:38:39Z'
---

# A necessary ceiling for joint fourier decay

***

Let sigma = log_2 3 and

    I(s) = log(2/s) + (s-1) log(2(s-1)/s),  1<s<2.

If constants C,gamma>0 satisfy

    sup_(3 does not divide xi, tau real) |Phi_n(xi,tau)| <= C exp(-gamma n)

for every n, then

    gamma <= I(sigma) = 0.05497947281081719... .          (1)

No positive gamma is established here. This is a necessary ceiling for
the joint hypothesis, not a subexponential lower bound for untwisted oscillation.

## 1. Exact coefficient at a dyadic frequency

Write a_j for the original geometric variables, A_j for their sums, and

    X_n = sum_(j=1)^n 3^(j-1) 2^(-A_j) mod 3^n,
    c_n(xi,k) = E[e(-xi X_n/3^n) 1_(A_n=k)].

Fourier inversion in the size variable gives

    |c_n(xi,k)| <= sup_tau |Phi_n(xi,tau)|.              (2)

Fix s in (1,sigma), let k=floor(sn), and take xi=2^k modulo 3^n.
For sufficiently large n, n<=k. On A_n=k every exponent k-A_j is
nonnegative. If B_i=a_n+...+a_(n-i+1), B_0=0, then exactly modulo one

    xi X_n/3^n = R_n := sum_(i=0)^(n-1) 2^(B_i)/3^(i+1).  (3)

Conditional on A_n=k, the word is uniform among all positive compositions
of k into n parts. Reversal preserves this law.

## 2. Limit of the conditioned real sum

Put p=1/s and let independent a_j have tilted law

    P_p(a_j=a)=p(1-p)^(a-1),  a>=1.

Its mean is s. With B_i the corresponding sums,

    R_infinity = sum_(i>=0) 2^(B_i)/3^(i+1)

converges almost surely: B_i/i tends to s<sigma. Set

    psi(p)=E_p e(-R_infinity).

We claim that, for k=floor(sn),

    E[e(-R_n) | A_n=k] -> psi(1/s).                    (4)

For each fixed M, any fixed first M parts of a uniform composition have
probability

    binom(k-b-1,n-M-1) / binom(k-1,n-1),

where b is their sum. This tends to p^M(1-p)^(b-M). These pointwise
limits are a probability distribution, so convergence is in total
variation on the countable set of M-tuples.

The tails in (3) require a bound uniform in n, not merely a local central
limit estimate with a factor sqrt(n). Choose s<t<sigma. For a uniform
composition, B_i is the i-th separator in a uniform (n-1)-subset of
{1,...,k-1}. If B_i>ti, then the number H of separators in the first
floor(ti) positions is at most i-1. If floor(ti)>=k, this event is empty.
Otherwise, for lambda>0,

    P(B_i>ti) <= exp(lambda(i-1)) E exp(-lambda H)
      <= exp(lambda(i-1))
         (1-p_n+p_n exp(-lambda))^floor(ti),
    p_n=(n-1)/(k-1).

The second inequality is the elementary symmetric-mean bound: sampling
without replacement from a population of n-1 entries exp(-lambda) and
k-n entries 1 has product expectation at most the corresponding power
of their arithmetic mean. This follows from Maclaurin's inequality for
nonnegative numbers. Directly, holding the sum of two population entries
fixed, their contribution to the elementary symmetric sum has a
nonnegative coefficient on their product; averaging the pair increases
that product. Iterated averaging gives the constant-population maximum.
For large n, p_n is bounded below by a number strictly bigger than 1/t.
The derivative at lambda=0 of the exponent per i is therefore negative.
One fixed small lambda gives constants C,c>0 with

    P(B_i>ti | A_n=k) <= C exp(-ci)                    (5)

for every 1<=i<n and all sufficiently large n. The constants depend on
s,t, not n or i.

Except on probability C' exp(-cM), all i>=M satisfy B_i<=ti. On this
event the tail of R_n starting at M is at most

    (1/3) sum_(i>=M) (2^t/3)^i,

which tends to zero exponentially in M. The same argument, or the usual
Chernoff bound, applies to the independent tilted limit. Boundedness and
continuity of e(-x), the finite-prefix limit, and then M->infinity prove
(4). No limit with s depending on n is used.

## 3. Nonvanishing arbitrarily near the critical tilt

An interval computation at one tilt is unnecessary. The function psi(p)
is real analytic on (1/sigma,1] and is nonzero at p=1.

Here is a complex-neighborhood proof that also justifies this assertion
for the heavy-tailed random real sum. Let

    R_M = sum_(i=0)^(M-1) 2^(B_i)/3^(i+1),
    f_M(p) = E_p e(-R_M).

For each fixed M this is holomorphic on |1-p|<1, by the absolutely and
locally uniformly convergent geometric-word sum. At any real
p_0 in (1/sigma,1], choose delta in (0,1) so small that

    lambda_delta(p_0) := E_(p_0) (2^a/3)^delta < 1.

Such a choice exists because the logarithmic derivative at delta=0 is
(log 2)/p_0-log 3<0. At p_0=1 it is immediate. For complex p in a
sufficiently small neighborhood of p_0 the absolute-weight expression

    Lambda_delta(p) = |p| 2^delta /
                     (3^delta (1-|1-p|2^delta))

is also strictly less than one, uniformly on a smaller closed
neighborhood. Since the complex geometric weights sum to one,
f_(M+1)-f_M may be evaluated on words of length M. The elementary bound
|e(-x)-1|<=C_delta |x|^delta for x>=0 gives

    |f_(M+1)(p)-f_M(p)| <= C_delta 3^(-delta)
                                Lambda_delta(p)^M.    (6)

Indeed R_(M+1)-R_M=2^(B_M)/3^(M+1); the absolute sum of its delta-th
power factors into M identical geometric sums. Thus f_M converges
locally uniformly to a holomorphic function in a neighborhood of each
p_0. These limits agree on overlaps because they are limits of the same
functions. The connected union of neighborhoods containing
(1/sigma,1] carries one holomorphic function whose real restriction is
psi.

At p=1 all letters equal one and R_infinity=1, so psi(1)=1. The identity
theorem shows that psi cannot vanish on any open real subinterval of
(1/sigma,1). In particular, there are s_j increasing to sigma for which
psi(1/s_j) is nonzero. This argument does not assert a uniform lower
bound on |psi| as s increases to sigma, and needs none.

## 4. Extracting the rate and the core-height constraint

For every fixed s with psi(1/s) nonzero, (4) gives eventually

    |c_n(2^floor(sn),floor(sn))|
      >= (|psi(1/s)|/2) P(A_n=floor(sn)).

The original geometric law has exactly

    P(A_n=k)=binom(k-1,n-1) 2^(-k).

Stirling's bounds, with s fixed and floor error bounded, give positive
constants c_s,C_s such that this is between
c_s n^(-1/2) exp(-I(s)n) and C_s n^(-1/2) exp(-I(s)n).
Together with (2), an upper bound with exponent gamma forces
gamma<=I(s). Use the nonzero sequence s_j from Section 3 and continuity
of I to obtain (1).

For comparison, I(3/2) is approximately 0.08494952.

There is also a necessary condition on any ordinary odd-core estimate

    |Phi_n(u,tau)| <= C u^kappa rho^n

with 0<rho<1 and kappa>=0, uniform in every positive odd u prime to
three, every n and every tau:

    kappa >= max(0,(-log rho-I(sigma))/log 3).          (7)

To prove it, lift the same dyadic residue to the positive odd integer
u_n=3^n+2^floor(sn). It is prime to three and
log(u_n)/n->log 3. Its Fourier coefficient is the one in (2). Applying
the assumed core bound to u_n and then taking s_j->sigma proves (7).
The periodic odd lift is essential; the bridge exponent alone, being a
minimum of two terms, would not prove this necessity.

For the fixed rho=sigma-1 in L1162, the necessary lower bound is
0.4380326592822024..., while the sufficient bridge hypothesis requires
kappa<0.4880771320938718.... This leaves a nonempty interval. It does
not prove any estimate in that interval or that the ceiling is attained.


## The base-five comparison and scope

Replacing three by five gives no positive uniform joint exponential rate.
For the corresponding real sum, the contracting range includes 1<s<2,
since 2<log_2 5. At p=1 the sum is 1/3 and its character is e(-1/3),
which is nonzero. The same local holomorphic argument permits nonzero
tilts with s tending to 2 from below, where I(s) tends to zero.

Negating frequency preserves the absolute conclusions, as required by the
3x-1 control. The proof concerns integer residues and independent positive
words; it constrains no individual positive-integer orbit. All deductions
are author-recorded. Stirling bounds, the elementary symmetric-mean
inequality proved by pairwise averaging, and the holomorphic identity
theorem are the analytic tools; no unrefereed source or computed
nonvanishing certificate is a premise.
