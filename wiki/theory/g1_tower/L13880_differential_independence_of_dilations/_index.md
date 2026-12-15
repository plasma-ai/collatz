---
name: theory/g1_tower/L13880_differential_independence_of_dilations
desc: |
  If even inputs on a positive shortcut orbit have lower
  frequency zero, the formal derivatives of all positive
  integer dilations are jointly algebraically independent.
tags: []
sources: []
id: L13880
statement: |
  Let F(X)=C+sum_(i>=0) 3^i X^(t_i) for C integral and strictly
  increasing nonnegative integers t_i. Suppose t_i/i tends to
  infinity and log(1+t_i)=O(sqrt(i)). Suppose some c2>c1>0
  and eta>0 have the following property for infinitely many
  positive integers L. With S=3^L, at least eta L of the dates
  in [c1 S,c2 S] are pairwise separated by at least sqrt(S).
  Then (d/dX)^r F(X^k) over all positive integers k and all
  integers r>=0 are jointly algebraically independent over C(X)
  with complex scalars. The same conclusion holds if t_i/i
  is merely unbounded, keeping the other hypotheses. In
  particular this holds if T(2v)=v, T(2v+1)=3v+2, the t_i
  enumerate even input dates from any positive integer x_0,
  C=x_0+1 and liminf_N #{i:t_i<N}/N=0. This includes radius one.
  For every such orbit, regardless of radius, [S,101S) contains
  at least (log_2 S)/40 even input dates separated by at least
  sqrt(S) for every sufficiently large integer S.
  [map: shortcut]
status: proved
tier: 0
depends_on: []
created: 2026-12-15T06:02:01Z
updated: 2026-12-15T06:22:39Z
---

# theory/g1_tower/L13880_differential_independence_of_dilations

[[theory/g1_tower/_index|..]]

[[theory/g1_tower/L13880_differential_independence_of_dilations/_proof|_proof]]: A relation would bound the number of dates in a band.
Isolate groups of coefficients and deduce a recurrence
in a field of sequences. A second limit contradicts the
recurrence. Two integer grids supply the orbit separation.

***

**Zero lower frequency of even inputs gives joint algebraic independence of the formal derivatives at all positive integer dilations.**

## Statement

Let $0\le t_0<t_1<\cdots$ be integers and let
$$
             F(X)=C+\sum_{i\ge0}3^iX^{t_i},\qquad C\in\mathbb Z.
$$
Suppose
$$
         t_i/i\longrightarrow\infty,\qquad
         \log(1+t_i)=O(\sqrt i).                               \tag{1}
$$
Suppose also that there are constants $0<c_1<c_2$ and $\eta>0$
such that for infinitely many positive integers $L$, with $S=3^L$,
the interval $[c_1 S,c_2 S]$ contains at least $\eta L$ dates $t_i$
at pairwise distances at least $\sqrt S$.

Then for every finite set of distinct positive integers $k$, the series
$$
           \left(\frac{d}{dX}\right)^r F(X^k),\qquad r\ge0,
$$
taken together over those $k$, are algebraically independent over
$\mathbb C(X)$. The first condition in (1) is equivalent to radius one
by the coefficient root test. If the separation hypothesis holds for
all sufficiently large $L$, it implies the second condition in (1).

**Corollary.** The same conclusion holds with $t_i/i$ unbounded
in place of $t_i/i\to\infty$. Retain the upper growth bound in
(1) and the separation hypothesis.

In particular take the positive integer orbit $x_i=T^i x_0$ for
$T(2v)=v$, $T(2v+1)=3v+2$. Set $C=x_0+1$ and enumerate the even
input dates $i$ with $x_i$ even as $t_0,t_1,\ldots$. Put
$E(N)=\#\{i:t_i<N\}$. It suffices that
$$
               \liminf_{N\to\infty} E(N)/N=0.
$$
This includes radius one, when $E(N)/N$ tends to zero. The
last section proves the required separation directly for every
such positive integer orbit.

## What it says

A polynomial identity using any finite collection of the stated formal series and derivatives has every coefficient zero.

## What it does not give

This result concerns formal series. It gives no assertion about their
values at a fixed nonzero argument. It does not rule out an orbit
with zero lower even frequency.

## What was on file and what is new

The [[theory/g1_tower/L13726_all_orbit_differential_transcendence_dilate_independence_and_ode_exclusion/_index|differential transcendence statement in L13726(a1)]]
addresses the derivatives of one series. The
[[theory/g1_tower/L13877_formal_dilations_at_radius_one/_index|independence of dilations in L13877]]
allows several dilations without derivatives. Here the relation
may mix derivatives of different orders at different dilations.
The proof gives the needed date estimates directly.

## Standing

Tier 0, author-recorded. The proof derives the band estimate and the separation of the even dates. The comparisons above are not premises. No assertion here uses numerical verification of an initial interval of starts.

## How to verify

In the [[theory/g1_tower/L13880_differential_independence_of_dilations/_proof|proof]] check the mass estimate in Section 2, the choices of subsequence in Sections 3 to 5 and the common finite projection in Section 6. Sections 7 to 9 take the second limit only after obtaining the exact recurrence. The orbit argument uses two rounded grids and a nonzero rational sum.

## Roadmap

The record argument covers zero lower even frequency even when the
upper frequency is positive. Joint independence remains open here
for orbits with positive lower even frequency that are not eventually
periodic. An eventually periodic orbit gives a rational series.
