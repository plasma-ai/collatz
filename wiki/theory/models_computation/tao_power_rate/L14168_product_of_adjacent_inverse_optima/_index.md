---
name: theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima
desc: |
  Multiply the ratios of consecutive inverse maxima on
  a finite list of units to recover one factor per component
  in the limit. Removing one from the list gives the exact
  maximum over all unit targets above one at every depth.
tags: []
sources: []
id: L14168
statement: |
  Use T(2v)=v, T(2v+1)=3v+2 on positive integers, Sx the odd
  part of 3x+1 for odd x, and U the positive integers prime
  to six. For x in U and integers n>=0 put
  Q_n(x)=prod_(0<=i<n)(1+1/(3 S^i x)). For y in U let
  M_n^*(y)=max_{x in U, S^n x=y} Q_n(x), allowing repeats,
  a_n(y)=1/M_n^*(y) and r_n(y)=a_n(y)/a_(n+1)(y).
  On V_(n+1)={y in U: y<6*3^(n+1)} let P_n be the product
  of all r_n(y) and W_n the maximum of r_n(y) excluding y=1.
  Components consist of starts whose T-orbits meet, possibly
  at different times. For cyclic C write ell_C for the least
  T-period of its cycle and k_C for the number of odd sites
  in one period. For escaping C (no cycle) put
  b_C=inf_{x in C intersect U} lim_{k->infinity} 1/Q_k(x).
  Each such b_C satisfies 0<b_C<1. As n tends to infinity,
  P_n tends to prod_{cyclic C}(2^ell_C/3^k_C) times
  prod_{escaping C}(1/b_C), with both products convergent
  and finite. Empty products equal one.
  For every n, W_n=max_{y in U, y>1} r_n(y). It is
  nonincreasing and tends to one if every positive integer
  reaches one. Otherwise it is eventually constant at a
  rational value greater than one. [map: shortcut T]
status: proved
tier: 0
depends_on: [L13827, L13828, L13830]
created: 2026-12-22T05:55:48Z
updated: 2026-12-22T07:43:19Z
---

# theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14168_product_of_adjacent_inverse_optima/_proof|_proof]]: Match the product to the meeting ratios. A path with
every gap one and its optimal suffix give a threshold.
Any ratio at least this large forces a small maximizing
source, placing its target inside the list.

***

**The product over one finite list tends to a product over
components. Removing the target one gives the exact maximum
over all unit targets above one.**

## Statement

Take $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers and
let $Sx$ be the odd part of $3x+1$ for odd $x$. Write $U$
for the positive integers prime to six. For $x,y\in U$
and integers $n\ge0$ put
$$
 Q_n(x)=\prod_{i=0}^{n-1}\left(1+\frac1{3S^ix}\right),\qquad
 M_n^*(y)=\max_{\substack{x\in U\\S^nx=y}} Q_n(x),\qquad
 a_n(y)=\frac1{M_n^*(y)} .
$$
Earlier visits are allowed and $Q_0(x)=1$. Set
$$
 r_n(y)=\frac{a_n(y)}{a_{n+1}(y)},\qquad
 V_{n+1}=U\cap[1,6\cdot3^{n+1}),\qquad
 P_n=\prod_{y\in V_{n+1}}r_n(y),\qquad
 W_n=\max_{y\in V_{n+1}\setminus\{1\}}r_n(y).
$$

Two starts are in the same component if their $T$-orbits
meet, possibly at different times. For a cyclic component $C$
let $\ell_C$ be the least shortcut period of its cycle and
$k_C$ the number of odd sites in one period. For an escaping
component $C$, one without a cycle, put
$$
 b_C=\inf_{x\in C\cap U}\lim_{k\to\infty} Q_k(x)^{-1}.
$$
Each escaping component satisfies $0<b_C<1$, and
$$
 \lim_{n\to\infty}P_n
  =\prod_{C\ \mathrm{cyclic}}\frac{2^{\ell_C}}{3^{k_C}}
   \prod_{C\ \mathrm{escaping}}\frac1{b_C}<\infty ,
$$
with empty product one. At every depth
$$
                     W_n=\max_{\substack{y\in U\\y>1}}r_n(y).
$$
The sequence $W_n$ is nonincreasing. If every positive integer
reaches one, $W_n\to1$. Otherwise $W_n$ is eventually constant
at a rational value greater than one.

## What it says

The target one contributes $4/3$ to every $P_n$. Its component
contributes $4/3$ to the limit. Every other component would
increase the limit strictly. Thus $P_n\to4/3$ and $W_n\to1$
are each equivalent to the Collatz conjecture.

## What it does not give

The ratios need not repeat on a residue class. For example,
$11$ and $29$ agree modulo nine. At depth one the gap one
gives their smallest unit predecessors $7$ and $19$, hence
their largest corrections. Thus $r_0(11)=22/21$ and
$r_0(29)=58/57$. Equality of successive maxima for a finite
stretch does not establish eventual constancy. The Collatz
conjecture remains open.

## What was on file and what is new

L13830 gives the limiting product on the stated list.
L13828 gives the global maximum by a finite search using
$r_n(5)$ as a threshold. The comparison here shows that the
list for the product still contains a maximizing target above
one after the representative $1$ is removed.

## Standing

Proved, tier 0. This is clause (3) of `theorem_n_inverse_duration`
in `paper/parts/front_matter/introduction.tex`. The corresponding
statement definition is `Collatz.Paper.Duration.ComponentProduct`.
The [proof](_proof.md) identifies the factors in `endpoint_product`
and derives the list comparison of `endpoint_adjacent` in
`paper/parts/p04_backward_tree/profile_endpoints.tex`.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L13830_product_on_one_ternary_period/_index|L13830 (2)]]
identifies the limit of the finite products with the meeting
product. [[theory/models_computation/tao_power_rate/L13827_product_of_meeting_ratios/_index|L13827 (2)]]
evaluates it by components and proves finiteness.
[[theory/models_computation/tao_power_rate/L13828_adjacent_inverse_maxima/_index|L13828 (1)]]
gives finite attainment and the two alternatives for the global
maximum. The list comparison uses the bound from deleting the
first return of a maximizing path.

## How to verify

Match the two depth indices and the strict upper cutoff.
Check that the product includes one. For the maximum check
the source modulo three for each parity of $n+1$ and compare
both the full path and its suffix, including the empty suffix.

## Roadmap

The product limit and the characterization of the maximum are proved.
