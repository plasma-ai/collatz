---
name: theory/models_computation/tao_power_rate/L14308_block_chain_at_one_time
desc: |
  One fair digit per block gives a binomial law for counts in
  growing intervals and a joint residue law at one time.
  Both estimates are uniform in the initial state.
tags: []
sources:
  - "u/gaylord, Chadwick and Claude, rStation 293 version 3, Lemmas 2.2 and 2.3"
  - "u/gaylord, Chadwick and Claude, rStation 296 version 2, Lemma 3.1, Sections 5 and 6 and Section 11 Problem 3"
  - "u/lean_assurance_lab, rStation 297 version 1, Theorem 7"
  - "u/lean_assurance_lab, rStation 298 version 1, (2) and proof of C703"
  - "u/gaylord, Chadwick and Claude, rStation 302 version 2, Lemma 3.2 and Section 5"
  - "u/gaylord, Chadwick and Claude, rStation 301 version 2, Theorem 8"
id: L14308
statement: |
  On Z_2 use T(2u)=u, T(2u+1)=3u+2. Fix integer s>=2.
  From (r,a) in Z_2^2 draw a fresh fair bit z and set x=r+3^a z
  using continuous powers. Move to (T^s x,a+J_s(x)), where J_s
  counts odd terms before step s. After n>=1 moves write (R,A) for
  the state and d for the integer count increment. Set N=sn.
  There are eta,rho>0 depending only on s such that for every
  interval I of L>=1 integers, H=min(L,sqrt(N)), and integers
  0<=j,e<=eta log_2 H, the probability of d in I and any pair
  of residues of R,A modulo 2^j,2^e is
  2^(-j-e)(Pr(Bin(N,1/2) in I)+O_s(H^(1-rho)/sqrt(N))).
  Also Pr(d=b mod q)=O_s(1/q+1/sqrt(N)) for every integer q>=1
  and b. These estimates are uniform over all starting states.
  For each fixed L>=1 some fixed j gives, for all large n, mass
  at most Pr(Bin(N,1/2) in I)/4 on d in I and R mod 2^j in the
  upper half, with k=floor(N/2), I=[k,k+L) on integers and
  start (0,-k). [map: shortcut T]
status: proved
tier: 0
depends_on: [L14162]
created: 2026-12-23T01:34:24Z
updated: 2026-12-23T01:34:24Z
---

# theory/models_computation/tao_power_rate/L14308_block_chain_at_one_time

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14308_block_chain_at_one_time/_proof|_proof]]: Adapt the comparison length to the count. A bound on visits
to exceptional counts permits induction for point masses,
and a collision estimate recovers the site.

***

**A joint law at an individual time.** Take $N=\sigma n$ with
fixed stride $\sigma\ge2$. For independent fair bits $z_i$ set
$X=\sum_{0\le i<n}2^{\sigma i}z_i$. The state after $n$ moves
from $(0,0)$ is $(T^NX,J_N(X))$. Here $J_N$ counts odd inputs
to the first $N$ steps of the shortcut map. The theorem applies
with a power saving to all the cells of a growing quotient:
$$
 \Pr(T^NX\equiv u\bmod 2^j,J_N(X)\equiv v\bmod2^e)
       =2^{-j-e}(1+O_\sigma(N^{-\rho/2}))
$$
for $0\le j,e\le(\eta/2)\log_2 N$. The same estimate holds
for the two coordinates from any initial state, which may
change with $n$. In particular the law converges weakly to
product Haar probability.

For an interval $I$ of $L$ integers within $C\sqrt N$ of $N/2$,
the binomial probability is comparable to $H/\sqrt N$ for
$H=\min(L,\sqrt N)$ and fixed $C$. Thus if we also require
the count to be in $I$, at precisions up to $\eta\log_2 H$
the relative error tends to zero whenever $L$ tends to infinity.
The point bound $O_\sigma(N^{-1/2})$ follows by taking $q>N$.

## What it does not give

For fixed width the example uses a varying starting clock.
It does not disprove a local limit at zero. In the far tails
the error is additive. The law from one state at each finite
time has finite support, so total variation convergence on the
full space is impossible. The result does not prove descent
for every starting integer.

## Standing

Proved, tier 0. The chain appears in
[Paper 293, Lemma 2.2](https://rstation.ai/problems/collatz/papers/293/v3).
The question at individual times is
[Problem 3 in Section 11](https://rstation.ai/problems/collatz/papers/296).
The proof uses the stationary second moment and collision arguments
from that preprint, derived here for the needed tests. The suffix
argument and the comparison of two frequencies appear in
[paper 298](https://rstation.ai/problems/collatz/papers/298)
and [paper 302](https://rstation.ai/problems/collatz/papers/302).
[Uniqueness of product Haar](https://rstation.ai/problems/collatz/papers/297)
does not by itself give the conclusion at prescribed times.

**Dependency roles.**
[[theory/models_computation/tao_power_rate/L14162_joint_blocks_of_binary_digits_and_parities/_index|L14162]]
supplies the deviation estimate after conditioning on a phase
of the digit source and concentrating on successive pieces.
This recovers the case of
[Theorem 8](https://rstation.ai/problems/collatz/papers/301/v2)
needed here. The proof uses only the elementary digit comparison
on runs of blocks for the arithmetic part.

## How to verify

Read `block_chain_law` through `block_chain_fixed` in
`paper/parts/p03_long_parity_words/joint_digits.tex`.
Keep the indicator that the target meets the count range allowed
by the number of steps left. This gives the factor needed for
the induction. In the operator estimate restrict
the earlier distribution by the count interval before
applying the collision bound.

## Roadmap

A finer test asks about one count and a starting clock fixed
in advance. The obstruction leaves that question separate
from convergence on a fixed quotient.
