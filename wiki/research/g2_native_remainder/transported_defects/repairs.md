---
name: research/g2_native_remainder/transported_defects/repairs
title: Delayed return and recoding repairs at their exact limits
desc: Exact inverse costs, growing run ceilings, common-state recoding constraints and a coupled formal-word rejection leave concrete replacement suppliers open.
tags: []
sources: []
created: 2026-10-28T20:43:00Z
updated: 2026-10-28T20:43:00Z
---

# Delayed return and recoding repairs at their exact limits

## A delayed merger has to pay the full source price

The complete smaller banks for $r=28$ and $r=448$ give:

| Source | Smaller-bank states | Bank maximum | First source merger | First descent |
| --- | --- | --- | --- | --- |
| 28 | 34 | 81 | $t=59,\ z_t=24$, reached from 16 in one step | $t=59$ |
| 448 | 653 | 6561 | $t=39,\ z_t=693$, reached from 308 in two steps | $t=40,\ z_t=347$ |

For the direct half-output coupling, the important exact states are:

| $r,t$ | $(z_t,Y(t-1),K_t,B_t)$ | Terminal joint height | $D_z(t)$ |
| --- | --- | --- | --- |
| $28,5$ | $(72,9,2,9)$ | 45 | 9 |
| $28,6$ | $(108,5,3,27)$ | 135 | 6 |
| $448,22$ | $(1535,4617,-1,4)$ | 57 | 22 |
| $448,39$ | $(693,81,2,36)$ | 179 | 0 |

Here the terminal rational is $3^{-K_t}(B_t-1/5)$, with reduced joint
height the maximum of the absolute numerator and positive denominator.
At $r=28,t=45$, the state is
$(4617,3,12,1589706)$ and the joint height is 7948529.
The original, its least source representative, and the clocks stay fixed;
a source floor and a local shallow pd event do not pay the terminal height.

The endpoint 1535 at time 22 is outside the entire smaller bank below 448.
Delaying to time 39 repairs this particular failure through the ancestor 308.
The inverse attempt at the earlier endpoint follows
$1535\to1364\to808$, where the first two ancestors are still too large
and the last has residue one modulo three.

[[theory/g2_divergence/native_remainder/L9160_bounded_run_ancestor_price/_index|L9160]]
keeps the exact bridge price
$$
\frac ur=\frac xr\,2^\ell(2/3)^k
\left(1-\frac{1-2^{-\ell}}x\right)
$$
and the original-only ceilings
$H_0=r-1$, $H_{m+1}=3^{\lfloor\log_2 H_m\rfloor}$.
The bridges supplied by binary source residues retrace source prefixes.
A useful alternative must pay its first departure from those prefixes.
The even control $r=30$, with smaller start 28 reaching 4617 despite
$H_1=81$, refutes a one-run payment for the whole bank.

**Open input.** The full least-H2 future must force an endpoint and
legal inverse word with $2\le u<r$. No bound pays the number of
alternations, the ternary zero-bridge costs, and the factor $x/r$
together. A finite bank's unknown maximum is not such a bound.
Minimality also permits smaller divergent non-H2 orbits; it does not
say the entire smaller bank is bounded.

A finite-bank consumer remains valid: if a finite set of smaller
originals supplies infinitely many events with values tending to infinity
and uniformly bounded $D$, one member supplies a smaller H2 orbit.
Pigeonhole gives that member; integer determinism gives divergence and
the envelope recurrence gives cofinal pd. This observation constructs
none of the events.

## State-dependent recoding and the unresolved common intercepts

The leading coefficients of symbol-preserving affine recodings between
fixed classes telescope around a closed class walk; delays contribute
only nonnegative powers of $\lambda$. That rules out making every
edge strictly contracting within that specified graph. It does not
rule out state-dependent intercepts or changed symbol codes.

[[theory/g2_divergence/native_remainder/L9158_anticipating_native_recoding/_index|L9158]]
constructs one such omitted case,
$W_i=(17z_i-60+20s_i)/32$. Its four output words reach the previously
guarded recoded tail. It is a smaller H2 output, but does not preserve the
binary input class.

For a future state $w$ of length $d$, put $M=128^d$ and seek
$$
W_i=(Az_i+B(w_i))/M,\qquad 0<A/M<1.
$$
The full finite constraints are
$$
B(w)\equiv-A r_w\pmod M,\qquad
-7M<B(w)<M,
$$
$$
A c_{w_0}+128 B(w')-243B(w)=M E_{ww'},
$$
where $w'=w_1\cdots w_{d-1}s$ and $E_{ww'}$ is one of all
21 seven-letter five-one deposits. The intercept interval follows from
the bounded real coding in L9158. The evidence allows its closed
endpoints, a harmless enlargement for exclusion.

The proposed family $A=76\cdot128^d\bmod115$, $1\le A\le114$,
gives the known $17/32$ scale at $d=1$. For $d=2,\ldots,8$ it fails
already at the alternating period:
$$
M(243E_0+128E_1)\equiv A\cdot59204\pmod{42665}.
$$
No pair of the 21 deposits satisfies that equation.
The complete two-symbol period-one/two filter leaves the numerators
$1879,3991,4141,4683,5329,6167,6948,7309,7447,8476$;
all fail exact full-state arc consistency.
Adding all necessary period-one/two/three constraints and exhaustively
testing every scale below $17/32$ through $d=5$ leaves
$0,0,0,10,1577$ candidates, all infeasible. No exhausted search cap
is treated as an exclusion.

The finite-period repair itself has an exact limitation:
[[theory/g2_divergence/native_remainder/L9159_finite_period_scale_barrier/_index|L9159]]
constructs arbitrarily small dyadic slopes passing any fixed finite set
of periodic controls. Hence a proposed uniform lower bound must use
shared state consistency or information from the actual source; another
fixed finite period census cannot prove it.

**Open input.** A family of universal recodings with slopes tending
to zero would pay $\alpha<1/r$ and exclude GE_bin. No such family,
and no uniform obstruction to every such family, is proved here.

## Why forcing bounds alone do not pay full depth

Consider the formal infinite tape of groups
$$
1^{5q_m}0^{2q_m},\qquad q_m=1+\lfloor\log_2 m\rfloor.
$$
At every time the cumulative one count is at least $5t/7$, so
$M(t)\ge\lambda^{t/7}$. On its positive real branch realization,
$$
0\le G(t)-R
=\sum_{\text{zero steps }j<t}\frac{1}{2M(j+1)}
\le\frac{7\cdot243}{2\cdot115}.
$$
The bound follows by including every step and grouping seven consecutive
terms of the geometric majorant. Thus even a finite normalized forcing
reserve and strong product growth are insufficient on formal branch data.

At position $h$ within a one-run of length $5q$, the present run and
the start of the next group give
$$
D\ge\max(15q-3h,\ q+2h)\ge33q/5.
$$
Throughout the following zero-run, the next group gives $D\ge11q$.
Since $q_m\to\infty$, formal $D(t)\to\infty$.

The first 32 groups have one positive ordinary native lift of length
945. Its literal branches, forcing bound, and the depth lower bound
through group 31 are checked. This is one finite witness; an infinite
ordinary realization is not asserted.

The actual remainder coupling rejects this particular bad tape. Recover
an integral source from $r=(128R+c_0)/13$, keeping the whole output
prefix. For $c_0=172$ its first blocks are 1101110,1110001;
for $c_0=136$ they are 1110110,1111011. Both leave the binary
language in block 2. Equivalently, the four two-symbol remainder residues
have depth at most four, while the formal tape starts with five ones.

This control identifies what a repair has to use: the actual coupled
source arithmetic. It is not a counterexample to that stronger supplier,
and no sequence of finite lifts replaces the fixed original.
