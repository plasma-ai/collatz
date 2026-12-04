---
name: theory/models_computation/L9929_level_exit_reserve/_proof
title: "A total level-exit reserve and its exact payment criterion: proof"
desc: "Finite level searches give a total natural reserve; global payment is exactly height capture plus absence of nonterminal cycles."
tags: []
sources: []
created: "2026-10-29T00:00:00Z"
updated: "2026-10-29T00:00:00Z"
---

# A total level-exit reserve and its exact payment criterion: proof

***

Use the positive shortcut map T(x)=x/2 for even x and (3x+1)/2
for odd x, stopped at the first 1. Put h(x)=bitlen(x). For x>=2,

```text
Lambda(x)=max(h(T^j x): 0<=j<=N(x), through the first halt),
G(x)=min{t in [1,2^Lambda(x)]: T^t x=1 or Lambda(T^t x)!=Lambda(x)},
```

with G(x)=2^Lambda(x) if that set is empty. Set S(x)=2^Lambda(x)+G(x)
and S(1)=0. Every search is finite. Computing G can evaluate windows
N(T^t x) different from N(x); totality does not assume they have the
same cost. Since a native step increases height by at most one,

```text
h(x)<=Lambda(x)<=h(x)+N(x),
2^h(x)<S(x)<=2^(Lambda(x)+1).
```

In particular its unconditional lower growth is exponential in input
length. A fixed rational additive finite-state readout with finitely
many fixed-centre valuations has O(h) growth: each state contributes
only a bounded per-symbol amount, and each nonzero n+a has valuation
at most O(h) for fixed a. Thus S is not a member of that excluded
finite additive class. The input-dependent orbit searches also differ
from any fixed finite list of local successor records. Neither
distinction establishes payment.

## Local payment

Let x>1 and y=T(x). If y=1, payment holds. For y>1 there are four cases.

1. If Lambda(y)<Lambda(x), then G(x)=1 and
   S(y)<=2^(Lambda(y)+1)<=2^Lambda(x)<S(x).
2. If Lambda(y)>Lambda(x), then G(x)=1 and
   S(y)>=2^(Lambda(x)+1)+1>S(x), so payment fails.
3. If the levels agree and G(x) is a successful search, then
   G(y)=G(x)-1, so the difference of ranks is exactly one.
4. If the levels agree and G(x) is a fallback, all the first
   2^Lambda(x)+1 values lie in [2,2^Lambda(x)-1] with the same
   level. Repetition makes the future periodic with this level.
   The search at y also fails, so S(x)=S(y).

Before a successful exit the integers are distinct: repetition would
trap the future without an exit. There are only 2^Lambda(x)-2
nonterminal positive integers available. Therefore a successful
G(x) is at most 2^Lambda(x)-2. This finite counting step uses
ordinary positive integrality, not a symbolic or 2-adic realization.

## Global equivalence and quantitative scope

Let HRC_N mean sup_j h(T^j x)=Lambda(x) for every x>=2, and NC mean
that there is no positive cycle avoiding 1. If S pays globally, local
case 2 is impossible. Hence h(T^j x)<=Lambda(T^j x)<=Lambda(x),
which gives HRC_N. Natural descent rules out nonterminal cycles.
Conversely HRC_N makes Lambda nonincreasing, and NC rules out case 4;
the remaining local cases pay. This proves the equivalence.

Under global payment, all nonterminal iterates are distinct and lie
in [2,2^Lambda(x)-1], giving

```text
sigma(x)<=2^Lambda(x)-2<=2^(h(x)+N(x))-2.
```

The construction therefore still imposes a computable stopping bound.
Its totality alone is not an all-input descent proof.

For an integer-valued g, suppose every orbit from x stays below
2^g(h(x)). In any bounded deterministic orbit the maximum is first
visited before the first repeated state. There are at most
2^g(h(x))-1 states available, so N(x)>=2^g(h(x)) implies HRC_N.
This argument allows eventual cycles. In particular,

```text
BH_(2h^2) => HRC_(4^(h^2)) => BH_(h+4^(h^2)),
```

where BH_g denotes the stated bound for every original positive x.
Both height bounds and HRC remain open at these choices.

The [construction comparison and block consequences](../../../research/models_computation/nonlinear_divisibility_reserves/compatible_continuations/level_capture.md)
keep the distinct quantitative conditions visible. The four signed
3x-1 and 5x+1 control cycles have constant Lambda and fallback G;
their S values are respectively 32,512,512,256. Every edge then
has payment deficit one. Finite native successes establish none of
HRC_N, NC or full Collatz termination.
