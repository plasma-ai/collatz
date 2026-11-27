---
name: theory/models_computation/source_elimination/L5250_finite_source_stages/_proof
desc: "Exact rank-contracting mergers, summable logarithmic costs, and the original-source residual limit."
tags: []
sources: []
created: 2026-10-26T17:30:00Z
updated: 2026-10-26T17:48:53Z
---

# theory/models_computation/source_elimination/L5250_finite_source_stages/_proof

***

Author-recorded proof of [[theory/models_computation/source_elimination/L5250_finite_source_stages/_index|L5250 at tier 0]]. No independent verification or conjecture-level conclusion is asserted.

For the shortcut map T(n)=n/2 on even n and T(n)=(3n+1)/2 on odd n,
write n+1=2^k 3^s v for each positive odd integer n, with gcd(v,6)=1,
and set pi(n)=(k+s,v). Put o=(1,1),
X={(j,v):j>=1,v>=1,gcd(v,6)=1} minus o, and

    Q(j,v)=pi(oddpart(3^j v-1)),   rho(j,v)=2^j v.

The fiber of (j,v) is {2^i 3^(j-i)v-1:1<=i<=j}; rho is its smallest
member plus one. Let L be Q pushforward killed at o, with delta_o=0,
and fix a(j,v)=2^(-j)v^(-2). Write A={j=1},
B={j>=2,3^j v=1 mod4}, D={j>=2,3^j v=3 mod4}.
For the displayed fiber member, i successive odd steps give 3^j v-1;
removing its powers of two gives the same burst endpoint for every i.
These are positive integer fibers, not arbitrary symbolic words.

The literal fiber and A/B identities are supplied by
[[theory/models_computation/sparse_transport/L5150_positive_core_reduction/_index|L5150]].
The induced return and its termination equivalence are supplied by
[[theory/models_computation/sparse_transport/L5151_core_return_clock/_index|L5151]].

## Local mergers and rank

For actual positive states x,p with Q^u x=Q^v p, put

    h_(x,p)=sum_(i<u)L^i delta_x-sum_(i<v)L^i delta_p.

Then delta_x-delta_p=(I-L)h_(x,p), and ||h_(x,p)||_1<=u+v.
Unequal clocks and every prefix difference are retained. Local cochains
telescope when reassignments are concatenated. Absorption is an actual
endpoint, not a smaller-source relabeling.

Define rho(j,v)=2^j v, the smallest integer in the fiber plus one.
It is a proper positive integer rank, independent of beta(j,v)=2^j v^2.
The source weight and induction order need not be reciprocals.

Use L5150's partition

    A={j=1},
    B={j>=2, 3^j v=1 mod4},
    D={j>=2, 3^j v=3 mod4}.

A and B rules. In A, p=Qx and h=delta_x. A nonterminal A state has v>=5, so

    rho(p) <= (3v+1)/2,
    rho(p)/rho(x) <= (3v+1)/(4v) <=4/5.

In B, p=(j-1,v), so rho(p)=rho(x)/2. Put z=3^(j-1)v. L5150 gives
h=delta_x-delta_p for z=7 mod8, and h=delta_x-delta_p-L delta_p for
z=3 mod8. The absorbing case (2,1) uses h=delta_x. Thus ||h||_1<=3.
These are the elementary literal mergers of L5150. Its 19/20 profile
estimate is NOT being asserted for the new normalization.

Every incoming D edge. At x=(j,v), set N=2^(j+1)v-1 and J=v3(N).
If J>=2, p=(J,N/3^J) is the unique D predecessor, Qp=x. Reassign x to p
using h=-delta_p. For EVERY j,

    rho(p)/rho(x)
      =2^(J-j)(2^(j+1)v-1)/(3^J v)
      <2(2/3)^J <=8/9.                                 (2)

Beta would reject some valid contractions: (5,1) has beta=rho=32, while its
predecessor (2,7) has beta=196 and rho=28. This is the literal 27-to-31
merger. It repairs the rank choice, not the source profile.

Complete forward calibration. For z>=0, z!=1 mod3, set n=7+256z and
x=(3,1+32z). Its first two complete bursts end at 13+432z and 5+162z.
The first endpoint has address (1,7+216z). At the second endpoint,

    (5+162z)+1=6(1+27z).

If d=v2(1+27z), then p=pi(5+162z)=(2+d,(1+27z)/2^d), and

    rho(p)=4(1+27z) <=rho(x)/2,
    beta(p)=4*2^(-d)(1+27z)^2 <beta(x).

Use h=delta_x+L delta_x. At z=0 this reaches (2,1), then the absorber.
Both proposed calibration families pass their first tests. Neither gives
global coverage.

## Finite summable stages

Let eta=8/9 and lambda=log_2(3). R_* is the operation of L5151: from D take
one Q step, then apply A/B reassignments until reaching D or the absorber.
Its cochain is delta_x plus those A/B cochains. L5151 proves equivalence
of Q and R_* termination. No clock theorem for our new inverse folds is
silently inherited.

For fixed K use a deterministic catalogue consisting of the A/B rules,
(2), the two-burst calibration, and composite R_* paths of at most K returns
whose endpoint is absorbed or has rho(p)<=eta*rho(start). Treat a whole
composite as one certificate. An unconditional forward move followed by its
inverse is not progress.

Use A/B first, then an available incoming D fold, then the two-burst
calibration, then the least qualifying return depth from 1 through K.
Apply rules until none applies. Every nonabsorbing reassignment contracts
rho by at least eta. This normalization stops for each source. The cost
bound includes ALL sources and valuation tails:

    rho(Qx) <=3^j v <=rho(x)^lambda.                    (3)

An A/B normalization after Q has at most C(1+log rho(x)) moves, since each
contracts rho by at least 4/5; each cochain has norm at most 3. A path of
at most K induced returns therefore has norm at most C_K(1+log rho(x)).
Indeed the successive logarithms grow by at most lambda^i under (3).
No uniformity in K is claimed or needed.

A complete contracting forest has at most C'(1+log rho(x)) moves, and its
intermediate source ranks never exceed rho(x). Its total cochain satisfies

    ||h_x||_1 <=D_K(1+log rho(x))^2.                    (4)

The original source has the required moment, with an explicit elementary
bound:

    M_2(a)=sum_x a(x)(1+log rho(x))^2 <=66.             (5)

Use 1+j log2+log v <=(1+j)(1+log v),
sum_(j>=1)2^(-j)(1+j)^2=11, and
sum_(v>=1)(1+log v)^2/v^2 <=1+integral_1^infinity(1+log t)^2/t^2 dt=6.
Dropping the restrictions on v enlarges the bound. For positive integer
cutoffs J and V, complete tail bounds are

    sum_(j>=J)2^(-j)(1+j)^2=2^(1-J)(J^2+4J+6),
    sum_(v>V)(1+log v)^2/v^2
      <=((log V)^2+4 log V+5)/V.                        (6)

For any positive input b with finite M_2, sum b(x)h_x absolutely. The
output N_K b is positive, has no more mass, and

    b-N_K b=(I-L)h,   ||h||_1<=D_K M_2(b).

The output's log-square moment cannot increase, because each ORIGINAL
label moves to a smaller rho or is killed. This proves an infinite batch;
it is not inferred from the finite panel.

Start b_0=a and b_K=N_K b_(K-1). Original labels retain their exact mass
when they merge. Formula (5) controls each stage, so
H_J=sum_(1<=K<=J)h_K belongs to ell1 for every finite J and
a-b_J=(I-L)H_J. There is no claim about the infinite sum of correction
norms. Thus every finite stage is constructed.

Here b_0 is the original source, distinct from L5150's reduced core source. Its
a_D<=b_old<=27a_D is not asserted for these new b_K. Starting from b_old
would also give a finite moment, but is unnecessary.

## Limit identification

Each fixed original y can undergo at most C(1+log rho(y)) genuine
reassignments across ALL stages. Its label eventually stabilizes at a
positive state or is absorbed. The stage of its last move is not bounded.

Summability of a and dominated convergence over original labels show that
b_J converges in ell1 to b_infinity>=0. If a stabilized unabsorbed state z
were Q-terminating, R_* would reach the absorber after some finite number
k of returns. A sufficiently large catalogue would contain that absorbing
certificate, contradicting stabilization. Conversely a nonterminating
original source cannot be absorbed by literal coalescences. Therefore

    ||b_infinity||_1
      =sum_(y whose Q orbit does not reach o) a(y).      (7)

This identifies the obstruction, without proving the sum zero. In
particular a bad source cannot be hidden by moving it to spatial infinity:
its rank only decreases.

For any union B of nonabsorbing full components, L*chi_B=chi_B and

    <chi_B,b_J>=<chi_B,a>.

A nonempty B contains a positive original atom. The open extinction problem is exclusion of
the mass in (7), not finite-stage existence, tightness, or an exchange
of limits. These analytic conclusions alone supply no extinction estimate.

## Consumer and logical strength

Put w_N(g)=sum_(0<=t<N)L^t g. For every fixed finite J,

    w_N(a)=w_N(b_J)+H_J-L^N H_J,
    ||w_N(a)||_1/N <= ||b_J||_1+2||H_J||_1/N.

If ||b_J||_1 tends to zero, first taking N to infinity and then J to
infinity gives vanishing mean occupation. Each nonterminating original
source y contributes N a(y) to ||w_N(a)||_1, so no such y exists.
Conversely, convergence of all positive integers permits finite-source
exhaustion and finite occupation corrections. In the explicit construction
above the limit formula already gives the converse. Extinction is therefore
equivalent to Collatz, and is not a strictly weaker keystone.

No bound uniform in J on ||H_J||_1 is needed. Absolute summability gives

    ||a||_1-||b_J||_1=sum_(Qx=o) H_J(x).

This is signed net terminal flux. A smaller-source reassignment alone
removes no mass. For every nonabsorbing full component C, the indicator
satisfies L*chi_C=chi_C, so its positive original mass survives every
summable correction. The generic moment estimate thus remains compatible
with the 3x-1 cycles through 5 and 17 and the 5x+1 cycles through 13 and 17.
The literal plus-three merger P(63)=P^2(31)=91 is specific: the native
values are 47 versus 17 for 3x-1 and 79 versus 49 for 5x+1.
