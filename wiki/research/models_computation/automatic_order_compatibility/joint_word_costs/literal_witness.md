---
name: research/models_computation/automatic_order_compatibility/joint_word_costs/literal_witness
title: "One integer carries the joint block test"
desc: "A frozen positive integer realizes three increasing-cost blocks with common high and low prefixes and fixed valuation budgets."
tags: []
sources: []
created: "2026-10-27T00:00:00Z"
updated: 2026-10-27T21:49:15Z
---

# One integer carries the joint block test

***

The joint-block replay uses one positive unit integer
with 158497 binary digits, retained as an exact hexadecimal witness in
evidence/assets/literal_chain.json. The three measured macroblocks have

```text
o=3,
j_i=(1536,6144,24576),
h_i=(37,19,25).
```

The appended guard is 1^3 0 1^16. Every one of the resulting 32369 native
steps is checked for its actual parity, positivity, and unit condition.
There are 32349 steps before the final guard. All four measured endpoints
have high ternary prefix 10, low (LSB-first) prefix 11, and exactly

```text
(v2(n),v2(n+1),v2(n+10))=(0,3,0).
```

The phase choice uses exact integer inequalities

```text
90*2^(K_i) <= 100*3^(r_i) <= 110*2^(K_i),
```

with (K_i,r_i)=(1577,995),(7744,4886),(32349,20410).
Floating logarithms propose r_i only; the displayed inequalities certify
it. The initial mantissa lies between 9/8 and 19/16, so this relative
error still places every measured endpoint strictly in prefix 10.
The congruence h_i==1 mod 6 gives the common residue 4 modulo 9.

Every coordinate of the three retained models increases on every measured
macroblock. Their exact changes are:

| Model | First block | Second block | Third block |
| --- | --- | --- | --- |
| bounded | (780,1035) | (4737,3494) | (18397,15898) |
| dense | (15981,11778) | (54445,33287) | (246921,144956) |
| policy | (13040,4580) | (43398,9348) | (199148,44499) |

These are finite witnesses for the mechanism, not estimates of a global
mean or a proof that every sufficiently large member works. The existence argument selects one successful integer;
it does not say that every sufficiently large realizer succeeds.

The non-synchronizing test is the eight-state automaton

```text
q'=(3q+d) mod 8,       w(q,d)=q+2d.
```

Every digit acts as a permutation, so no reset word exists. Its stationary
mean is 11/2. The script solves the Poisson equation over exact fractions
and verifies every conditional martingale increment mean is zero. It also
checks a genuinely period-two chain with weights 0,2 and mean one.
On the same integer witness, the eight-state word cost increases by
(2807,11530,50157) in MSB-first reading and by
(2259,13906,46708) in LSB-first reading. In the latter test its endpoint
states are 7,7,7,5: equality of every terminal state is neither assumed nor
needed by the argument.


The [[research/models_computation/automatic_order_compatibility/joint_word_costs/evidence/_index|executable evidence]] recomputes every native step and each stated cost.
