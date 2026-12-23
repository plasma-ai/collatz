---
name: theory/models_computation/tao_power_rate/L14373_flat_phase_residual_at_every_root_of_unity
desc: |
  One fixed permutation of odd outputs supports a phase on a set
  of positive density. Its nonzero residual for the original rule
  vanishes to every order at every root of unity. The permutation
  preserves any prescribed congruence precision but loses order.
tags: []
sources: []
id: L14373
statement: |
  On positive integers put T(2n)=n, T(2n+1)=3n+2. Fix a root of
  unity zeta of prime order, integers D,B>=1, epsilon>0 and any
  nonnegative nondecreasing L(N) tending to infinity. There is
  one map U obtained by disjoint transpositions of T outputs at
  odd inputs above B. At most L(N) inputs through N change for
  each N>=1. Each changed output Ux exceeds x, is congruent to
  Tx modulo D and differs from Tx by less than epsilon times Tx.
  There is an f valued in zero and powers of zeta, zero through B,
  with support of positive natural density contained in the set
  of T visitors to one, satisfying f(x)=zeta^(x mod 2) f(Ux).
  Put F(w)=sum_(x>=1) f(x)w^x and
  E(w)=sum_(x>=1) (f(x)-zeta^(x mod 2) f(Tx))w^x for abs(w)<1.
  Neither E(w) nor the odd equation residual
  R(w)=w(F(w^3)-F(w^6))/zeta-sum_(rho^3=1) rho F(rho w^2)/3
  vanishes identically. For every root of unity omega, integer j>=0
  and real A>=0,C>=1, the derivatives of order j of both are
  O((1-abs(w))^A) as w tends to omega inside the disc with
  abs(w-omega)<=C(1-abs(w)).
  [map: positive shortcut T and exchanges of odd outputs]
status: proved
tier: 0
depends_on: [L13744, L13795, L13806]
created: 2026-12-23T00:50:53Z
updated: 2026-12-23T01:03:31Z
---

# theory/models_computation/tao_power_rate/L14373_flat_phase_residual_at_every_root_of_unity

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14373_flat_phase_residual_at_every_root_of_unity/_proof|_proof]]: Place translated sets of targets so no target visits another.
Route a second odd input to each target and exchange their
images. The phases make two infinite products with arbitrarily
many vanishing factors at each root of unity.

***

**A nonzero error in the odd phase equation can vanish to every
order at every root of unity, with the same rule and the same
phase for all the tests.**

## Statement

Use $T(2n)=n$, $T(2n+1)=3n+2$ on positive integers. Fix a root
of unity $\zeta$ of prime order $\ell$, positive integers $D,B$,
$\epsilon>0$ and a nonnegative nondecreasing function $L(N)$
tending to infinity.

There is a map $U$ obtained by disjoint exchanges of $T$ outputs
at odd inputs above $B$. This preserves halving and the whole
odd image set, including multiplicities. For every $N\ge1$ at
most $L(N)$ inputs through $N$ change. At each changed input
$$
 Ux>x,\qquad Ux\equiv Tx\pmod D,\qquad |Ux-Tx|<\epsilon Tx.
$$
There is a function $f$ with values in $\{0\}\cup\langle\zeta\rangle$
vanishing through $B$ and satisfying
$$
                  f(x)=\zeta^{x\bmod 2}f(Ux).
$$
Its support has positive natural density and lies in the set
of starts reaching one under $T$.

For $|w|<1$ put
$$
\begin{aligned}
 F(w)&=\sum_{x\ge1} f(x)w^x,\\
 E(w)&=\sum_{x\ge1}\big(f(x)-\zeta^{x\bmod 2}f(Tx)\big)w^x,\\
 R(w)&=\frac w\zeta\big(F(w^3)-F(w^6)\big)
                 -\frac13\sum_{\rho^3=1}\rho F(\rho w^2).
\end{aligned}
$$
Neither $E$ nor $R$ vanishes identically. At every root of
unity $\omega$, for each integer $j\ge0$ and real $A\ge0,C\ge1$,
$$
 |E^{(j)}(w)|+|R^{(j)}(w)|\ll_{\omega,j,A,C}(1-|w|)^A
 \qquad\bigl(|w-\omega|\le C(1-|w|),\ w\to\omega\bigr).
$$

## What it says

Doubling holds exactly, so $(F(w)+F(-w))/2=F(w^2)$.
The second series equation $R=0$ would enforce
$f(2n-1)=\zeta f(3n-1)$ for every $n\ge1$. Even all the
indicated boundary tests together fail to enforce it.
A nonzero polynomial could never pass them at even one root.

## What it does not give

The odd outputs lose their increasing order. This gives no
nonzero solution for the original map and no counterexample
to convergence. The estimates allow dependence on the root
and on the cone of approach.

## What was on file and what is new

The exchange in L14076 preserves the odd image set and a
prescribed ternary precision. L14086 preserves parent counts
and early meetings. Here the exchanges give cancellation of
all boundary derivatives of a signed error on one fixed map.
This differs from a test on finitely many weighted sums.

**The search behind "new".** The search on 2026-12-23 covered
the ledger, theory, research and library pages for phase equations,
odd image exchanges, radial flatness, nontangential limits and
$F(z^3)-F(z^6)$. The comparison is with the two results above.
No outside literature search was made.

## Standing

Proved, tier 0. The statement and argument come from working
notes on the boundary values of the two scaling equations.
Two Astra readers separate from the source writer and the
card's author independently checked the choice of targets and
the infinite products. The card's author derived the construction,
the density assertion and the derivative estimates from the
three tier 0 inputs below. Their proofs are taken as given.
These readings confer no verification tier.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13795_explicit_first_visit_bound/_index|L13795]]
supplies visitors to each auxiliary destination and to a parent
of the first target.
[[theory/models_computation/tao_power_rate/L13744_one_edge_component_mass_and_pair_fusion_equivalence/_index|L13744(b1)]]
allows all the fixed displacements in a finite translated set
to merge before arrival.
[[theory/models_computation/tao_power_rate/L13806_sharp_threshold_for_defects/_index|L13806]]
gives a natural density for the support indicator.

## How to verify

Read the [proof](_proof.md). Check the exclusion of late visits
between targets, the signs at the two exchanged inputs and the
coefficient bound for each product tail. The argument requires
no finite search.

## Roadmap

The construction settles the stated boundary test. To force
vanishing of the phase one would still need information from
the exact odd equation beyond these boundary values.
