---
name: theory/models_computation/tao_power_rate/L14144_continuation_of_a_ballot_prefix
desc: |
  After a ballot prefix ending at its least allowed odd count,
  each prescribed continuation of length up to a fixed fraction
  of the prefix length has the fair probability to relative
  error smaller than any fixed inverse power of that length.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1).
id: L14144
statement: |
  Assume the finite-place rational Subspace Theorem at infinity, 2 and 3.
  On positive integers take T(2v)=v, T(2v+1)=3v+2. Let w_j(x) list
  the parities of T^i x for 0<=i<j in order, with one for odd, and
  let J_j(x) be their sum. Put lambda=log_3 2. There exists an
  absolute b'>0 such that for every fixed C>=0 and A>0 the following
  holds as the positive integer m tends to infinity. For integers
  x_0>=1 and 0<=K<=Cm draw u uniformly from the integers 0<=u<2^m
  and put x=x_0+3^K u. Given J_j(x)>=alpha j for 1<=j<=m and
  J_m(x)=ceil(alpha m), the probability of w_ell(T^m x)=w is
  2^(-ell)(1+O_{C,A}(m^(-A))) uniformly in x_0, K, real
  1/2<=alpha<=lambda, integers 0<=ell<=b'm and binary words w of
  length ell. For K=0 this is the uniform interval [x_0,x_0+2^m)
  with error O_A(m^(-A)) in the relative factor.
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14144_continuation_of_a_ballot_prefix

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14144_continuation_of_a_ballot_prefix/_proof|_proof]]: Bias the prefix at the ballot slope. Rotation keeps a polynomial
fraction of the mass at the required count. Sum the profile
estimate before conditioning and cancel the bias.

***

**A lower bound on every prefix count and the least possible
final count still leave each short continuation nearly fair.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
Use $T(2v)=v$, $T(2v+1)=3v+2$ on positive integers. Let $w_j(x)$
list the parities of $x,Tx,\ldots,T^{j-1}x$ in order, with one for
odd, and write $J_j(x)$ for their sum. Take $w_0$ empty.
Put $\lambda=\log_3 2$.

There is an absolute $b'>0$ with the following property for every
fixed $C\ge0$ and $A>0$. For integers $m,x_0\ge1$, $0\le K\le Cm$,
take $x=x_0+3^Ku$ with $u$ uniform on the integers $0\le u<2^m$.
For real $1/2\le\alpha\le\lambda$ let
$$
 B_\alpha=\{J_j(x)\ge\alpha j\ (1\le j\le m),\quad
              J_m(x)=\lceil\alpha m\rceil\}.
$$
As $m\to\infty$,
$$
 \Pr(w_\ell(T^mx)=w\mid B_\alpha)
   =2^{-\ell}\bigl(1+O_{C,A}(m^{-A})\bigr)
$$
uniformly in $x_0,K,\alpha$, integers $0\le\ell\le b'm$ and
$w\in\{0,1\}^\ell$. For the uniform interval $[x_0,x_0+2^m)$
take $K=C=0$. The same $b'$ works with relative error $O_A(m^{-A})$.

## What it says

The estimate applies separately to each word, even when its fair
probability is exponentially small. The slope can vary with $m$.

## What it does not give

Fixing the actual first $m$ letters would determine the start
and every later letter. The conditioning here leaves the order
of the letters free subject to the stated counts. The proof gives
no effective threshold for the error estimate.

## What was on file and what is new

The ledger entries on future parity entropy, L13841 and L13844,
estimate joint entropy on intervals. The quantity here is the
probability of each word after imposing all the ballot inequalities.

## Standing

Proved at tier 0 on the stated input. This is
`theorem_e_long_parity_words` (3)(a) in
`paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives the conditional estimate from the paper's profile bound.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
is checked at statement level. Over $\mathbb Q$ with the three
specified places and fixed dimension it separates frequencies
in `lem_cont_separation`. The paper proves the parity bijection.

## How to verify

Check the factor $2^\ell$ before summing the profile errors.
The conditioning event has mass at least $m^{-2}$ under the
chosen bias for all sufficiently large $m$. Check that the
change of bias cancels on this event.

## Roadmap

The paper proof covers both the interval and the progression.
