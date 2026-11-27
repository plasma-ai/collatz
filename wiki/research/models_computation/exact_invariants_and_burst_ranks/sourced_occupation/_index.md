---
name: research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation
title: "Positive sourced occupation on the burst quotient"
desc: "An open fixed-source square-norm bound, exact inverse tails, a bounded lowest-layer resolvent, and a finite-power-cone obstruction retaining the distinction between whole cones and sparse occupation."
tags: []
sources: []
created: 2026-10-26T08:49:54Z
updated: 2026-10-26T08:49:54Z
---

# Positive sourced occupation on the burst quotient

[[research/models_computation/exact_invariants_and_burst_ranks/_index|..]]

[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence/_index|evidence/]]: Finite exact replay of incoming fibers, inverse-tail enclosures, power-cone witness paths, lowest-layer congruences, carry restrictions, unequal-time mergers and the cycle and ray controls.

***

The target is convergence of every positive integer. The
[[research/models_computation/exact_invariants_and_burst_ranks/_index|exact burst quotient]]
retains the orbit of each such integer. Positive sourced transport on
that quotient would give a finite rank through finite superlevel sets.
The fixed-source estimate below remains unproved and unrefuted.
The local estimates and obstructions retained here are author-recorded.

## The source and its proposed consumer

For positive odd n factor n+1=2^k3^s v, with gcd(v,6)=1, and put
pi(n)=(k+s,v). Set

\[
Q(j,v)=\pi(\operatorname{oddpart}(3^jv-1)),\qquad o=(1,1).
\]

The fiber of (j,v) consists of 2^i3^(j-i)v-1 for 1<=i<=j.
Every member has the same actual burst successor: its i odd shortcut
steps end at 3^jv-1, after which every factor of two is removed.
The fiber of o is {1}.

Let X be all states (j,v), j>=1, v>=1 and gcd(v,6)=1, excluding o. Absorb
transitions into o, and let

\[
(Lf)(x)=\sum_{y\in X:Q(y)=x}f(y),\qquad
a(j,v)=2^{-j}v^{-2},\qquad
w_N=\sum_{t=0}^{N-1}L^t a. \tag{1}
\]

The source is positive at every state and summable. The proposed estimate is

\[
\sup_N\|w_N\|_{\ell^2(X)}<\infty. \tag{2}
\]

If (2) holds, monotone convergence gives w=a+Lw in ell^2(X).
For every surviving edge y to x, w(x)>=a(x)+w(y)>w(y)>0.
The integer

\[
R(y)=\#\{z\in X:w(z)\ge w(y)\}
\]

is finite, bounded by ||w||_2^2/w(y)^2. The superlevel set at x is
a proper subset of the one at y, since it omits y. Thus R(y)>=1+R(x),
with R(o)=0. This finite rank forces termination and then convergence of
the original integer. These implications are elementary; (2) is their
unresolved input. Necessity of (2) for this fixed source is not established.

Existence of some positive source with finite occupation would merely be
a reformulation: assuming termination, enumerate X as x_i and let tau_i
be its hitting time of o; the source 2^(-i)/(1+tau_i) has total
occupation mass at most one. That source uses the unknown stopping times
and supplies no forward construction of (2).

## Exact incoming fibers and all tails

For a target x=(h,u), its representatives are

\[
m_i=2^i3^{h-i}u-1,\qquad 1\le i\le h.
\]

For every i and ell>=1 factor

\[
2^\ell m_i+1=3^jv. \tag{3}
\]

Keep exactly the cases j>=1. They give all incoming states (j,v).
Conversely a source uniquely determines its actual odd successor m_i
and ell=v_2(3^jv-1), so it is counted once. The j representatives
of a source state are not j distinct source atoms. A representative
divisible by 3 has no incoming states through (3).

For 3 not dividing m, let d_r=2*3^(r-1). The condition
3^r dividing 2^ell m+1 is exactly one residue class of ell modulo d_r.
Indeed the elementary lifting identity v_3(4^t-1)=1+v_3(t) shows
that 2 has order d_r modulo 3^r, exhausting all invertible residues.
Exactly one of the three lifts of a class modulo d_r has valuation at
least r+1. If e_r(m) is its least positive representative, then for
0<q<1 the complete weighted sum is

\[
\sum_{\substack{\ell\ge1\\3^r\mid 2^\ell m+1}}q^\ell
=\frac{q^{e_r(m)}}{1-q^{d_r}}. \tag{4}
\]

Exact valuation r is the difference of (4) for r and r+1.
The initial representative cannot be replaced by density 1/d_r.
For every odd r>=3 take m=(3^r-1)/2. Then e_r(m)=1 and
v_3(2m+1)=r. At q=1/2 the true sum is at least 1/2, whereas
the density proxy is 1/d_r. The corresponding original atom is
a(r,1)=2^(-r); these atoms are not asserted to have divergent sum.

Put alpha=log_3 2. For M=2^ell m_i+1=3^jv,

\[
a(j,v)=M^{-\alpha}v^{\alpha-2}\le M^{-\alpha}.
\]

Since m_i>=(2^h u)(3/2)^(h-i)/2, summing the two geometric series
gives the genuine one-step bound

\[
(La)(h,u)\le
\frac{2^\alpha}{(2^\alpha-1)(1-(2/3)^\alpha)}
(2^h u)^{-\alpha}. \tag{5}
\]

This envelope is square summable, since 2alpha>1. It is a one-step
statement. In fact every fixed L^t a is already summable by the
nonincrease of total mass under killed deterministic transport. Neither
fact gives a uniform bound on the cumulative sum in (2).

The finite replay keeps a rational enclosure of the omitted tail. For
an even cutoff E, the total source mass of all ell>E through one
representative m is less than

\[
\frac{3\,2^{-E/2}}{\lfloor\sqrt m\rfloor}. \tag{6}
\]

Indeed a(j,v)<=(3^jv)^(-1/2), and the sum of 2^(-ell/2) past E
is (1+sqrt(2))2^(-E/2)<3*2^(-E/2). Sum (6) over every m_i.
An enumeration cutoff therefore does not become an absorbing boundary.

## A bounded block and its failed cone repair

Let S={(1,v): v>1, gcd(v,6)=1} and let A retain only the edges
that stay in S. The
[[theory/models_computation/L5131_low_layer_transport_resolvent/_index|exact lowest-layer bound]]
is

\[
0\le g(1,v)\le Gv^{-3/5}
\quad\Longrightarrow\quad
\sum_{t\ge0}A^t g(1,v)\le46Gv^{-3/5}. \tag{7}
\]

Its proof partitions units into 1 and 5 modulo 6, uses exact inverse
classes modulo 9, and sums all exponent tails. The estimate includes
the original source restricted to S, with G=1/2. It controls all
consecutive stays in S, but no reentry after an exit.

Put H={j>=2}. Each consecutive S visit strictly decreases its integer
representative 2v-1, so the first subsequent return F from H to H,
with absorption at o, is defined without assuming global termination.
Let B be its incoming transport.

A proposed repair is to control B by a positive weight comparable to
finitely many terms 2^(-beta*j)v^(-p), with beta,p>0. Even allowing
a different finite profile for every unit class modulo 5 fails:
[[theory/models_computation/L5130_no_finite_power_transport_cone/_index|L5130]]
proves that neither Bb<=K b nor Lb<=K b can hold for finite K.
The decisive paths are

\[
(j,1)\to(1,(3^j+1)/4)\to(2,(3^{j+1}+15)/96)
\to(2,(3^{j+2}+77)/256),\quad j=19\bmod128,
\]

and

\[
(2,(2^{h+1}-1)/9)\to(h,1),\quad h=11\bmod36.
\]

Both j=2 endpoints relevant to the comparison are 0 modulo 5.
The first path forces beta_1>=p_0 log_2 3, while the second forces
beta_1<=p_0, with p_0>0. The full proofs use integral representatives
and exact valuations, rather than a graph relaxation.

The shorter outward family j=3 modulo 16 ends at unit class 1 modulo
5, whereas the inward family h=5 or 11 modulo 18 starts in class 0
or 2. That disjointness is why merely comparing worst one-step
exponents cannot establish divergence of the original occupation.
The third edge above defeats the proposed five-class cone repair.
It still does not make the two arithmetic families one infinite orbit.

## A carry restriction that survives

For an inverse edge (3), write s=h-i. Its exact identity is

\[
3^jv=2^{\ell+i}3^s u-2^\ell+1.
\]

If j>=r and s>=r, then 3^r divides 2^ell-1. Therefore d_r divides
ell. Since p=3/5 satisfies 3^p<2, a(j,v)<=(3^jv)^(-p), and
summing these exact allowed exponents gives

\[
\sum_{\substack{Q(j,v)=(h,u)\\j\ge r,\ h-i\ge r}}a(j,v)
\le(2^h u)^{-p}
\frac{2^p(2/3)^{pr}}{1-(2/3)^p}
\frac{2^{-p d_r}}{1-2^{-p d_r}}. \tag{8}
\]

Here i is uniquely attached to the incoming edge; the sum is empty
if h<=r. This follows from the same lower bound on m_i used in (5),
first summing ell=d_r,2d_r,... and then s=r,...,h-1. It preserves
the literal carry -2^ell+1 and all inverse tails.

However, the inward witness above uses i=h and ell=1. It completely
escapes (8). Moreover (8) is a bound for the original source a,
not permission to replace a by its cumulative occupation and iterate
the same bound. A full first-return estimate must control that escaping
branch as well as the overlapping-valuation subclass.

## Unequal-time mergers and controls

For every odd j>=3,

\[
Q^2(j,1)=Q(j+1,1).
\]

The second odd successor from (j,1) is the odd part of
(3^(j+1)-1)/4, which is the same odd part as for (j+1,1).
For j=3 modulo 16 the common state is the nonterminal
(2,(3^(j+1)+15)/96). Its two original atoms, 2^(-j) and
2^(-(j+1)), arrive at times 2 and 1. Their cross term in ||w_N||_2^2
for N>=3 is 4^(-j). Keeping only equal-time mergers would discard
these positive terms. Their displayed sum is nevertheless finite.

The exact squared norm is the nonnegative sum over y,z in X and
0<=r,s<N whose alive endpoints satisfy Q^r y=Q^s z, with weight
a(y)a(z). Positivity justifies rearranging this possibly infinite sum.
The required estimate is on the entire joint incidence relation.

The complete-burst controls have cycles 5 and 17 to 41 to 17 for
3x-1, and 13 and 17 to 27 to 17 for 5x+1. A unit source at every
vertex of a cycle of length d gives squared occupation norm dN^2.
Every strictly positive source on the cycle also diverges, by its
positive minimum there. On the infinite directed ray a fixed atom of
mass c gives squared norm Nc^2. Neither finite feasibility nor a
cutoff may delete these sources or transitions.

Estimate (7) is restricted to the actual multiplier-three, plus-one
lowest layer. It asserts no global control for either comparison map.
All incoming identities and counterexample paths use finite positive
integer representatives. No Haar law, density substitution, rational
orbit or freely chosen infinite word replaces the atomic source.

## Remaining sketch and next test

The implication from (2) to a positive square-summable occupation flow,
then to a strict finite rank and convergence, is held at author standing.
The arithmetic construction of (2) is the gap. Replacing exact sparse
transport by a finite power cone is a false supplier, including after
the successful estimate (7) and the five-class refinement. The target
estimate itself remains open.

A possible repair is to retain the exact first-hit progressions and
their joint support through repeated H returns. Its local tests already
show two constraints: the shorter witness supports are disjoint modulo
five, but a third edge crosses into the inward class; and (8) saves
overlapping high valuations, but leaves the i=h branch untouched.
The finite probe also retains the unequal-time original-atom merger.
These tests require a cumulative first-return incidence bound with
growing arithmetic information. No such bound is proved here. A further
attempt must supply it, including the escaping branch and all original
source atoms; another fixed five-class envelope is already excluded.

The
[[research/models_computation/exact_invariants_and_burst_ranks/sourced_occupation/evidence/_index|exact arithmetic probe]]
replays these local tests and the controls. Its finite coverage establishes
neither the missing cumulative estimate nor its negation.
