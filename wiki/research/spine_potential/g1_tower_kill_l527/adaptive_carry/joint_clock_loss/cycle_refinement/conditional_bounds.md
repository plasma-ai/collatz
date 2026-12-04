---
name: research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/conditional_bounds
desc: Fixed-period and small-bank bounds with explicit imported premises, and the unproved uniform chain estimate.
tags: []
sources: []
created: 2026-10-27T23:44:25Z
updated: 2026-10-28T02:19:11Z
---

# research/spine_potential/g1_tower_kill_l527/adaptive_carry/joint_clock_loss/cycle_refinement/conditional_bounds

***

This page records conditional derivations. Neither imported source theorem
is re-proved here, and no period-uniform conclusion follows from its
dimension-dependent constant.

Let $a=\log_2 3$, $N=\sum K_i$, $D=\sum D_i$,
$\tau=\sum\log_2 C_i$ and $W=.99N-\tau$.

## The two inputs

(E) For every fixed $n$ and $\eta>0$, a primitive integer relation
$x_0+\cdots+x_n=0$ with no nonempty proper zero subsum satisfies
$$
H\le c(\eta,n)\left(\prod_{i=0}^n\operatorname{non}_{\{2,3\}}(x_i)\right)^{1+\eta},
\qquad H=\max_i|x_i|.
$$
The indicated height consequence follows from
[[../library/evertse_1984_sums_of_s_units/corollary_1|Evertse's printed finiteness statement]]
by taking its exponent $1/(1+\eta)$ and absorbing the finite
exceptional set. That source's status is claims checked, proof not
verified. No effective value or dimension-uniform estimate for $c$ is
assumed.

(B) For integers $p$ and $q\ge1$,
$$
|\log_2 3-p/q|>\frac1{360q^{14.3}}.
$$
This is the interface of
[[theory/g1_tower/L328_rhin87_effective_measure/_index|L328's measure derived from the published Rhin input]].
Its provenance qualifications remain part of the conditional use here.

## Fixed period

For $t\ge2$, write $x_i=C_i/(3^{D_i}m_i)$. The cycle identity and (B) give
$$
\delta=N-aD=\sum_i\log_2(1+x_i)>
 \frac1{360D^{13.3}}\ge\frac1{360N^{13.3}},
$$
because $D<N$ in the positive native domain.
Some $j$ has $x_j\ge(\ln2)/(360tN^{13.3})$. Put
$$
L=\log_2(720/\ln2)+\log_2t+13.3\log_2N.
$$
The $j$th edge yields
$$
K_j+\log_2m_{j+1}\le\log_2C_j+L,\qquad
\log_2m_j,\log_2m_{j+1}\le\log_2C_j+L. \tag{1}
$$

Compose the other $t-1$ edges:
$$
2^\beta m_j=3^\alpha m_{j+1}
 +\sum_{i\ne j}2^{b_i}3^{a_i}C_i.
$$
There is one term of one sign against positive terms, so no nonempty
proper subsum vanishes. The full gcd $g$ is prime to $6$: the source
term is odd and the last toll term is prime to $3$. After division by
$g$, the product of the parts prime to $6$ is
$$
\frac{m_jm_{j+1}\prod_{i\ne j}C_i}{g^{t+1}}.
$$
Apply (E), use the left term as a lower bound on $H$, and discard
only a nonpositive coefficient of $\log_2g$. With the multiplicative
constant absorbed into an additive $c(\eta,t)$, this gives
$$
\beta-\sum_{i\ne j}\log_2C_i
 \le(1+\eta)\log_2m_{j+1}+\eta\log_2m_j
    +\eta\sum_{i\ne j}\log_2C_i+c(\eta,t). \tag{2}
$$
Adding (1) cancels the coefficient-one price of $m_{j+1}$:
$$
N-\tau\le(1+2\eta)L+2\eta\tau+c(\eta,t).
$$
If $W>0$, then $\tau<.99N$, and hence
$$
W\le-(.01-1.98\eta)N+(1+2\eta)L+c(\eta,t). \tag{3}
$$
Taking $\eta=1/400$ proves a bound for every fixed $t$. For $t=1$,
use $1-2^{-\delta}\ge\min(\delta,1)/2$ to obtain
$$
W\le-.01K+13.3\log_2K+\log_2 720.
$$

Equation (3) does not control $c(\eta,t)$ as $t$ grows.
It gives neither a quantitative uniform upper bound nor a
construction attaining a large mean.

## Small banks and bounded windows

Apply the three-term case of (E) to each edge and sum, treating
$\tau>N$ separately as harmless. The result is
$$
W\le-(.01-\eta)N+(1+2\eta)\sum_i\log_2m_i+t\,c_2(\eta).
$$
Thus a uniformly bounded average bank logarithm bounds the mean.
A partition into windows of bounded length with bounded endpoint
banks similarly uses only finitely many dimensions in (E).
Neither statement covers a long excursion through large banks.

As another limited consequence, a cycle of
$x\mapsto(3^d x+1)/2^v$ with fixed $d\ge h$ and every $v\ge h$
has $\mu>.99d\log_2 3$. A supplier bound $A$ would exclude such
cycles when $.99d\log_2 3\ge A$. The valuation floor is essential.
From (B) one obtains only the length constraint
$$
\frac1{360(dt)^{13.3}}<N-dt\log_2 3\le\frac{t}{3^d\ln2};
$$
it does not exclude all longer cycles.

## Open chain estimate

A sufficient replacement for the dimension-dependent input is the
following estimate for every positive $w$-edge path. For some
$0<\eta<1/100$ and constants $A_0,B_0\ge0$ independent of all path data,
ask whether
$$
\sum_i(K_i-\log_2C_i)
 \le(1+\eta)\log_2m_{\rm start}
   +\eta(\log_2m_{\rm end}+N_P)
   +w[A_0+B_0\log_2(1+N_P/w)].                       \tag{P5}
$$
Apply this to $R$ copies of a fixed cycle, divide by $R$, and let $R$
increase. The endpoint terms disappear, while $N_P/w=N/t$ stays fixed.
Thus, putting $a=N/t$,
$$
\mu\le-(.01-\eta)a+A_0+B_0\log_2(1+a).
$$
The right side has finite supremum. This implication is elementary and
does not use (B); P5 itself remains unproved.
[[theory/g1_tower/L8485_uniform_path_cycle_equivalence/_index|The path-cycle comparison]]
gives the full argument in all three natural domains.

The related estimate U at slack $\sigma$, with path weight
$F_\sigma=(1-\sigma)N_P-\sum\log_2C_i$, asks for
$$
F_\sigma\le Aw+(1+\sigma)\log_2m_{\rm start}
                     +\sigma\log_2m_{\rm end}+B.
$$
It is equivalent to a uniform cycle bound at that same slack. For
$\sigma<.01$ it suffices for L3789, but the converse from L3789's slack
$.01$ to a smaller slack is not established. Calling U a strictly weaker
discharged lemma would misstate its strength.

The missing step is a uniform path cost such as P5, or another bound
that prices all edges with the $1/100$ slack. No dimension-uniform
control of (E)'s constant is proved.

## Why the terminal price cannot be dropped

For every $K\ge3$ there is an odd $d>0$ such that
$v_2(3^d+5)=K$. Powers of $3$ exhaust the units congruent to $1$ or
$3$ modulo $8$ in modulus $2^K$; shifting $d$ by $2^{K-2}$
toggles the next bit. Hence
$$
2^Kn=3^d+5
$$
gives a one-edge path from $1$ to an odd positive bank prime to $3$.
Its gain $K-\log_2 5$ cannot be bounded by
$\eta K+A+B\log_2(1+K)$ for $\eta<1$. Any fixed exponent floor is
eventually met. The retained terminal price $\eta\log_2n$ pays
for this family, so it does not refute P5.

For $3x-1$, take $C=1$ and $d=2^{K-2}$; for natural $5x+1$,
take $C=3$ and use the subgroup generated by $5$ modulo powers of
$2$. These give the same missing-price test with the correct units.


## Conditional analytic inputs for the controls

The statement of
[[../library/matveev_2000_linear_forms/_index|Matveev's published Corollary 2.3]],
printed page 1219, supplies the needed shape of a two-logarithm bound.
Its proof is not re-derived here, so the following use stays conditional.
Over the rationals, set $\alpha_1=2$, $\alpha_2=q$,
$A_1=\ln2$, $A_2=\ln q$ and $\Lambda=N\ln2-D\ln q\ne0$. The corollary,
using its permitted $B^*=\max(N,D)$, gives
$$
|\Lambda|>(e\max(N,D))^{-c_q},\qquad
c_q=\min(e30^5 2^{3.5},2^{32})\ln2\ln q.
$$
For positive cycles, $D<N$. In the negative domain put
$\delta=D\log_2q-N>0$. If $\delta\ge1$, the inverse drift factor is
already bounded; otherwise $D<(N+1)/\log_2q\le N+1$. In either case
the relevant logarithmic error is $O_q(\log(N+1))$.

For the negative cut write $x_i=C_i/(q^{D_i}m_i)\in(0,1)$.
Since $\prod(1-x_i)=2^{-\delta}$, some $x_j$ is at least
$1-\exp(-(\ln2)\delta/t)$. The identity
$2^{K_j}m_{j+1}=q^{D_j}m_j(1-x_j)$ then prices both endpoint banks
and $K_j$ by that toll, with error $O_q(\log t+\log(N+1))$.
Apply (E) with primes $\{2,q\}$ to the remaining path, moving the negative
toll sum to the other side. One side has a single term and the other a
sum of positive terms, so no nonempty proper zero subsum occurs.
This supplies the fixed-period
conditional argument for both controls, with large constants.
It does not bound the dimension dependence.

## Quantitative threshold is not a uniform constant

[[../library/evertse_ferretti_2013_quantitative_subspace/_index|Evertse--Ferretti's Theorem 1.1]],
printed pages 516--517, starts its finite-subspace conclusion at
$Q\ge n^{1/\delta}$. Under the substitutions
$\delta=\epsilon/(n+\epsilon)$ and $Q=H^{1+\epsilon/n}$, this is
$$
\log H\ge(n/\epsilon)\log n.
$$
This threshold alone neither bounds the heights of exceptional points
nor shows that every resulting subspace is forbidden by the cycle
relations. It is not a linear cost in the dimension. The proof of the
source theorem is not re-derived here, and no supplier conclusion is
imported from it.
