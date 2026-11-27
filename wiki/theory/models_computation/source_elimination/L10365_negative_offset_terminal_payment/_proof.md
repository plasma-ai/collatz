---
name: theory/models_computation/source_elimination/L10365_negative_offset_terminal_payment/_proof
title: "The negative-offset pure-even terminal has one original and a payment: proof"
desc: "The power-constrained chart x=27z-10 has a pure-even companion terminal only at k=5; its original rank 28 has an explicit rank-16 merger."
tags: []
sources: []
created: 2026-10-28T08:40:00Z
updated: 2026-10-28T08:40:00Z
---

# The negative-offset pure-even terminal has one original and a payment: proof

***

Use E(n)=n/2 on even positive n and O(n)=(3n+1)/2 on odd positive n.
A word is native only when every indicated parity holds.

## Original entrance and clipping

By [[theory/models_computation/source_elimination/L10284_one_odd_terminal_companion_gaps/_index|L10284's
full-reserve decoder]], this exponent class has i=2, original rank R,
and an admissible waiting companion Q=2^(k-2)<R/2. The original head
reaches P_k=3^k-1 after k+3 steps and the companion head reaches
P_(k-2) after k-2 steps. The native prefixes EOEOO and EOEEO give

    x=(27*3^k+31)/32=27z-10,
    z=(3^k+13)/32.

The congruences k=5 or 29 modulo 72 give the required parities and
v2(k-1)=2. Thus the head clocks are k+8 and k+3 as stated.
The companion prefix is preterminal; z>=8.

For odd A and 8 dividing z, the pair (Az-10,z) has native words
EOO and EEE, respectively, and these give (9A(z/8)-10,z/8).
Indeed the first upper value is even, its half is odd, and the next
value is odd. Iterating gives

    (3^(3+2s)d-10,d),    2^(5+3s)d-13=3^k.

With r=v2(d) in {0,1,2}, the companion's next even run reaches h.
It has a pure-even first-hit tail if and only if h=1. In that case

    2^n-3^k=13,    n=5+3s+r.

## Complete terminal classification

[[../library/bennett_2001_pillai_exponential_equations/_index|Bennett,
Theorem 1.1, printed page 898]] says that fixed a,b>=2 and nonzero c
admit at most two positive exponent pairs in a^x-b^y=c. Here

    2^4-3^1=13,    2^8-3^5=13.

They are two distinct positive pairs, so they exhaust the equation.
Since k>=5, k=5 and n=8. Consequently z=8, e=3, s=1, d=1,
r=0 and the upper terminal value is 3^5-10=233. Conversely these
values occur on the native original R=28 and companion Q=8.

The exact native word from 233 to 23 is

    OEOOOOEOEEOOOEOOEOOOOOOEEOOOOEEEOEOEOEEEOEE.

It has length 43. The initial upper prefix has length 16, and O(15)=23.
The claim's executable evidence replays every letter, checks both head
clocks and the strict canonical price 16<28. This supplies an actual
merger and completes the proof.

The source theorem is consumed at its published statement; its proof is
not reconstructed by this argument. No assertion about the nonterminal
h>1 exits follows from counting this fixed equation's solutions.
