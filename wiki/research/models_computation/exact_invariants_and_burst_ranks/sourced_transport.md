---
name: research/models_computation/exact_invariants_and_burst_ranks/sourced_transport
desc: "A positive sourced-flow formulation of convergence, its quantitative square-norm strengthening, and the exact arithmetic obstruction to continuous local corrections."
tags: []
sources: []
created: 2026-10-26T08:45:00Z
updated: 2026-10-26T10:00:14Z
---

# research/models_computation/exact_invariants_and_burst_ranks/sourced_transport

***

The target is convergence of every positive integer. The
[[research/models_computation/exact_invariants_and_burst_ranks/_index|exact burst quotient]]
retains that target while identifying finite fibers with equal actual
successors. The proposed operation here transports a strictly positive
source on every quotient state. It has a complete conditional consumer,
but no uniform arithmetic occupation estimate. All arguments are
author-recorded; no full-conjecture proof is claimed.

Write pi(n)=(j,v) when n+1=2^k3^s v, gcd(v,6)=1 and j=k+s. Let
Q(j,v)=pi(oddpart(3^j v-1)), and remove the absorbing state o=(1,1).
Call the remaining countable state space X. For nonnegative functions put

\[
 (Lf)(x)=\sum_{y\in X:Qy=x}f(y),\quad
 a(j,v)=2^{-j}v^{-2},\quad
 w_N=\sum_{t=0}^{N-1}L^ta,\quad W=\sup_N w_N.              \tag{1}
\]

The source is positive at every integer state and summable. L is a
positive contraction on ell1; no boundedness on all ell2 is assumed.
Each finite w_N is summable, and Tonelli gives W=a+LW in extended values.

## Complete consumer and the missing link

If W is finite and belongs to c0(X), meaning every positive superlevel
set is finite, then Qy=x in X implies W(x)>W(y)>0. Therefore

    R(y)=#{z in X:W(z)>=W(y)},   R(o)=0

is a finite integer rank with R(y)>=1+R(Qy). It proves termination of
Q and then convergence of the original integer.

Conversely, if every state terminates, each source visits a target at
most once. The occupation of finitely many sources has finite support;
the remaining occupation is bounded uniformly by the remaining source
mass. Thus W is a uniform limit of finite support functions and lies in
c0. The exact whole argument is:

1. Use the faithful integer quotient [proved].
2. Keep positive source mass at every state [explicit in (1)].
3. Prove W belongs to c0 [GAP 1].
4. Rank its finite superlevel sets and transfer termination [proved].

GAP 1 is equivalent to the target, not a strictly weaker keystone. The
proposed tool is exact incoming-branch summation with arithmetic support
retained across successive transports. Mere pointwise finiteness is
insufficient: it is equivalent to absence of cycles, since a cycle
repeats one positive source infinitely often, while without a cycle
W(x)<=sum a for every x. An infinite ray has bounded Green flow but an
infinite positive superlevel set.

## A stronger square-norm proposal and a qualitative repair

A uniform bound ||w_N||_2^2<=K would give W in ell2 and solve GAP 1.
It would also imply

    tau(j,v)<=K*4^j*v^4,                                  (2)

where tau is the number of quotient states before absorption. Indeed,
each of those states receives at least a(j,v) from the initial atom.
For every representative n, 2^j v<=n+1, so this implies a polynomial
bound K(n+1)^4 on the number of bursts. No such quantitative bound is
supplied or asserted necessary from qualitative convergence.

On general graphs, termination need not imply finite fixed-source
energy: disjoint terminating chains of lengths 4^i with entry masses
2^(-i) each contribute at least one to that energy. This is a scope
countermodel, not a Collatz counterexample.

A qualitative version avoids this extra moment condition. For any
strictly positive source a in ell1(X),

\[
 \text{every state terminates}\quad\Longleftrightarrow\quad
 \frac{\|w_N\|_2^2}{N}\longrightarrow0.                    \tag{3}
\]

If all states terminate, each individual path vector has at most N
unit coordinates and fixed finite support for large N. Its norm divided
by sqrt(N) tends to zero and is at most one. Split the source into a
finite set and an arbitrarily small ell1 tail, and apply Minkowski.
This proves the forward implication without a hitting-time moment.
Conversely an infinite simple orbit contributes at least N*a(y)^2 to
the energy; an orbit reaching a cycle contributes quadratically in N.
Either contradicts (3).

Let p_N(y,x) count visits before absorption through time N-1, including
repetitions. The exact positive identity is

\[
 \|w_N\|_2^2=\sum_{y,z}a(y)a(z)\sum_xp_N(y,x)p_N(z,x).       \tag{4}
\]

Unequal times and mergers are retained. In particular the synchronous
self-pair terms force

\[
 \|w_N\|_2^2\ge\sum_y a(y)^2\min(N,\tau(y)),                \tag{5}
\]

where tau is infinity for a nonterminating source. Dividing by N and
taking a limit leaves the squared positive masses of all nonterminating
sources. Replacing these atoms by Haar or density data would erase the
precise obligation. Neither (3) nor (4) is an available arithmetic bound.

## Incoming arithmetic and loss of support

For target x=(h,u), its actual odd fiber is m_i=2^i3^(h-i)u-1,
1<=i<=h. Its incoming sources are exactly

    j=v3(2^ell m_i+1)>=1,   v=(2^ell m_i+1)/3^j,
    ell>=1.                                               (6)

Unique odd part and 2-adic valuation prevent double counting. If m_i is
prime to 3, the condition j>=r selects one ell class modulo
2*3^(r-1); exact valuation removes its one lift modulo 2*3^r. This
follows from v3(4^(3^s)-1)=s+1 and the order of 2 modulo powers of 3.
If m_i is divisible by 3 there is no incoming branch.

Let alpha=log(2)/log(3). One incoming source satisfies

    a(j,v)=(2^ell m_i+1)^(-alpha)*v^(alpha-2).

Dropping the final factor and summing geometric bounds gives
La(h,u)<=C*(2^h u)^(-alpha), with finite absolute C. For a full power
envelope b_p(j,v)=(2^j v)^(-p), the same operation instead gives an
exponent alpha*p. This loss is sharp for the pointwise envelope because

    Q(r,1)=(1,(3^r+1)/4)  for every odd r>=3.               (7)

The targets in (7) are exponentially sparse. Filling them in with a
smooth bound before the next application loses alpha again. The
resulting nonsummable dense upper bound is not a proof that any actual
finite iterate diverges; each actual L^t a is already in ell1.

The
[[theory/models_computation/L5113_no_continuous_binary_burst_flow/_index|continuous binary-profile obstruction]]
rules out a broad local repair. A forward-monotone flow cannot have a
nonzero continuous binary leading factor multiplying v^(-p), p>0, on
any fixed j. Actual expanding integer paths approach dense negative
rational centers in the binary topology. Finite residue coefficients
and continuous fixed-center valuation dampers therefore cannot close
the proposed estimate. This obstruction does not cover a global
source-dependent occupation construction with no such asymptotic form.

## Remaining construction and first test

One operation outside that local hypothesis is symbolic transport of
the actual sparse exponential families, keeping their integer
coefficients and joint valuation restrictions. The second complete
burst of the family (7) has actual endpoint

    (3^(r+1)-1)/2^(2+v2(r+1)),  r odd,                     (8)

by the elementary valuation of 3^(r+1)-1. This retains an exponential
family instead of replacing it by the full dense envelope. It is a
first identity test, not an all-depth estimate. Subsequent expressions
have path-dependent additive terms, and their joint valuation structure
has no proved uniform bound here.

The outstanding task is to control (4) sublinearly in N, or establish
uniform c0 tightness, with every parameter v and every source atom
retained. A bound for one sparse family or a density of parameters does
not suffice. This is the exact failure point of the current whole
argument. More finite orbit data, an unproved random-phase assumption,
or a continuous local correction cannot supply it.

The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_resets/_index|source-dependent reset construction]]
eliminates all lowest-layer stays and repeated constant-layer expansions
with a bound on their full-source occupation. It retains every omitted
edge as an exact reset. Positive corrections using any finite polynomial
valuation record, or the entire specified family of two-burst centers,
fail on actual integer return paths. The remaining reset-survival bound
is still equivalent to the target and is not supplied by the local bound.

The four control burst cycles, through 5 and 17 for 3x-1 and through
13 and 17 for 5x+1, force quadratic occupation energy for positive
sources. An acyclic infinite ray forces linear energy. These controls
correctly violate (3). The inverse algebra alone does not distinguish
the plus map; that distinction must enter the still-missing estimate.
