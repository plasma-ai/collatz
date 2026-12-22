---
name: theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline
desc: |
  The logarithm of either finite survival count has the ballot
  exponent through (87/59) log_2 X steps. This gives an upper
  bound on the number of starts with infinite stopping time.
tags: []
sources:
- Evertse and Ferretti, A further improvement of the Quantitative Subspace Theorem (2013), equation (1.1).
id: L14143
statement: |
  Assume the finite-place rational Subspace Theorem at infinity, 2 and 3.
  On positive integers use T(2h)=h, T(2h+1)=3h+2. Write tau(x) for
  the least integer j>=1 with T^j x<x, or infinity if none exists.
  Put lambda=log_3 2, eta=1+lambda log_2(lambda)
  +(1-lambda) log_2(1-lambda) and v=log_2 X. As real X>=2 tends to
  infinity, uniformly over integers 0<=n<=87v/59, the binary
  logarithm of the count of positive integers x<=X with tau(x)>n
  is v-eta n+o(v). The same holds for the count requiring T^j x>x
  for every integer 1<=j<=n. The number of positive integers x<=X
  with tau(x)=infinity is at most X^(1-87 eta/59+o(1)).
  [map: shortcut T]
status: proved
tier: 0
depends_on: []
created: 2026-12-20T04:42:23Z
updated: 2026-12-20T04:42:23Z
---

# theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline

[[theory/models_computation/tao_power_rate/_index|..]]

[[theory/models_computation/tao_power_rate/L14143_stopping_exponent_through_the_extended_deadline/_proof|_proof]]: Use the barrier estimate at the critical slope on dyadic
intervals. Shorten the deadline for upper bounds and retain
the full deadline on one complete interval for the lower bound.

***

**The exponent for staying above the start through a finite
deadline also bounds the number of starts that never descend.**

## Statement

Assume the finite-place rational Subspace Theorem at $\infty,2,3$.
On positive integers take $T(2h)=h$, $T(2h+1)=3h+2$ and set
$\tau(x)=\inf\{j\ge1:T^jx<x\}$ with $\inf\varnothing=\infty$.
Write
$$
 \lambda=\log_3 2,\qquad
 H_2(p)=-p\log_2 p-(1-p)\log_2(1-p),\qquad
 \eta=1-H_2(\lambda).
$$
Let real $X\ge2$ tend to infinity and put $v=\log_2 X$.
Uniformly over integers $0\le n\le87v/59$,
$$
 \begin{aligned}
 \log_2\#\{1\le x\le X:\tau(x)>n\}&=v-\eta n+o(v),\\
 \log_2\#\{1\le x\le X:T^jx>x\ (1\le j\le n)\}
     &=v-\eta n+o(v).
 \end{aligned}
$$
In particular
$$
 \#\{1\le x\le X:\tau(x)=\infty\}
      \le X^{1-87\eta/59+o(1)},\qquad
 1-87\eta/59=0.92620560788...
$$
All starts and times are integral.

## What it says

The two finite counts have matching upper and lower exponents
even at the last allowed step. Group starts together when
their orbits meet. The least member of each group has infinite
stopping time since all its iterates belong to the group.

## What it does not give

The upper bound for infinite stopping gives no matching lower
bound and does not count all starts missing one. If $x$ misses
one then $2x$ misses one and drops immediately. The proof gives
neither relative asymptotics over the full range nor an effective
error threshold.

## What was on file and what is new

Among the ledger's survival estimates, L13842 gives an exponential
saving at each fixed fractional extension of the input length.
L14043 treats relative descent with a deadline depending on
the allowed loss. Here both finite counts have a specified
exponent at every deadline in the stated range.

## Standing

Proved at tier 0 on the stated input. This is
`theorem_e_long_parity_words` (2) in
`paper/parts/front_matter/introduction.tex`. The [proof](_proof.md)
derives the counts from the paper's barrier estimate on progressions.

**Dependency roles.** The
[[../library/evertse_ferretti_2013_quantitative_subspace/equation_1_1|Subspace Theorem in Evertse and Ferretti (1.1)]]
is checked at statement level. In `lem_rate_separation` it
separates sums over a fixed number of blocks by using rational
forms at the three specified places. The ternary digit estimate
uses the finite inequalities in `lem_hypercontractive_digits`.

## How to verify

Run `python3 paper/checks/check_rates.py`. Check the conversion
of the digit bound to the range $87/59$ and the two binary
matching margins. In the lower bound use a full dyadic interval
with three extra steps allowed. The arithmetic checks cover the
constants only.

## Roadmap

The finite estimates and the stated one-sided consequence are proved.
