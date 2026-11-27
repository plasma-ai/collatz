---
name: research/models_computation/automatic_order_compatibility/joint_word_costs/failed_premises
title: "Averaging and support failures at exact scope"
desc: "Width-sensitive windows, length phases, literal budget transport and a failed finite support flag prevent invalid shortcuts."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# Averaging and support failures at exact scope

***

## Exact failures of averaging premises

A short-window statement must measure the tested position against the
interval width. On [2^100,2^100+2^7), bit 50 is identically zero, although
it is far below the leading bits of the integers. Its distance from a
uniform bit is 1/2. The valid window bounds in
[[theory/models_computation/L7716_joint_radix_windows/_index|L7716]] use
logarithm of the width. Summing small per-window errors also does not give
a uniform O(1) word-cost error when the modulus grows; the concentration
proof states and controls its actual scale.

Ordinary-integer Cesaro limits of a DFA's terminal state need not exist.
The ternary automaton recording canonical length modulo two has even-state
proportion exactly 3/4 below 3^(2k), and a proportion tending to 1/4 below
3^(2k+1). Fixing a binary congruence changes these limits by o(1), not
their discrepancy. Averaging over lengths is a different statement. A
proposed independent valuation-creation argument based on an unspecified
limiting state law therefore remains unproved; it is not a premise of
L7717 or L7719.

## Exact budget transport and what it does not imply

For a source n, apply n's actual affine branch to a rational centre p.
The difference T(n)-T_n(p) equals (n-p)/2 or 3(n-p)/2, hence its binary
valuation is v2(n-p)-1. If P is a finite set of distinct 2-adic integral
rational centres, choose K at least every v2(p-p') for distinct centres.
At most one centre can have depth exceeding K; the finite residue modulo
2^(K+1) locates it and fixes all other depths. Centres outside Z_2 have
constant valuation on integers and may be absorbed into finite readouts.

Every 2-adic p has two preimages, 2p and (2p-1)/3, one even and one odd.
Preimages of distinct p are disjoint, so no finite nonempty centre set is
preimage closed. This is a cardinality obstruction to that particular
closed-centre representation. It does not exclude a finite rule carrying
an unbounded residual budget, or justify a probability law on canonical
integer words.

## Complete paths and scalar conservation

A first scalar coordinate can pay a complete path while a later coordinate
loses on its internal loops. Complete differences (1,-k), with loop
(0,-1), are compatible with strict lexicographic payment. The actual
halving rank (bitlen(n),(n mod 2)bitlen(n)) supplies this phenomenon.
Consequently scalar conservation cannot simply be iterated coordinate by
coordinate. L7717 and L7718 instead exhaust a finite set of zero-rate
endpoint subtuples on a single finite literal trajectory.

## Phase-sensitive min-plus tests

The retained four min-plus models are evaluated on all ternary periods
of 1/2^h for h=3,...,18, and binary periods of -1/3^j for j=3,...,10.
Only cycles reachable from the canonical seed and coaccessible to a
finite final price count. The least common multiple of possible simple
cycle lengths checks every period-count phase. All 192 reported rates
are identical across those phases. The binary reinterpretation of the
matrices is a mechanism control, not evaluation of their ternary outputs
on binary words.

The sparse model's disjoint cost-five fallback is retained. Under uniform
trits its raw joint support has two closed classes, live {(6,7),(7,7)}
and dead {(6,0),(7,0)}, with exact absorption probabilities 20/21 and
1/21 from either canonical seed. A single random trajectory that reaches
the dead class has slope five; that is not the unconditioned mean. The
periodic low cost is real, but neither its ratio to five nor a chosen
sample provides the needed same-source/quotient rank inequality.

Pairing raw support(n) with support(floor(n/2)) through the actual
ternary division transducer gives 398 reachable states and 32 unit
support vertices. The projected unit-edge graph has one component of
size 31 and the lower singleton {(3,3)}. Every weak support-only flag
is constant on the large strongly connected component. The natural
height flag 2,1,0, followed by the completed sparse pair, still fails:

```text
41 -> 62,
support (7,7) -> (2,7),
rank (2,5,3) -> (2,5,4).
```

It fails 68 of the 191 exact packet edges. Each graph edge has a positive
integer witness; different witnesses are not concatenated into a claimed
orbit. The failure only constrains functions of the support state.
Prefixes 896 and 12074 give live/dead and dead/live source/quotient
classes respectively, and the closed classes persist on all continuations.
Thus ordering phases alone cannot retain the missing amplitude information.
The repair needs different costs/support or whole-source amplitude cones.

The [[research/models_computation/automatic_order_compatibility/joint_word_costs/evidence/_index|exact evidence]]
recomputes these finite objects. Infinite raw projective orbits still do
not establish nonsequential output: L7710's future-cost quotients remain
the relevant scope control.
