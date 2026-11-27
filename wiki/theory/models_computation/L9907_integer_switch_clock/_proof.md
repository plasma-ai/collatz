---
name: theory/models_computation/L9907_integer_switch_clock/_proof
title: "Proof of the integer switch-clock payment"
desc: "Unique decreasing predecessors define a finite history, and an exact power inequality bounds the height increment."
tags: []
sources: []
created: 2026-10-28T00:00:00Z
updated: 2026-10-28T00:00:00Z
---

# Proof of the integer switch-clock payment

***

The incoming digit, if it exists, is d=(-128t) mod 243 in {8,9}.
It is unique, and its predecessor P(t)=(128t+d)/243 is a positive
integer strictly less than t, since d<115t. Repeated predecessors
therefore terminate. They define B and the ordered history of digits,
and hence the switch count r, on every positive integer.

On an allowed forward edge t'=(243t-d)/128, its unique predecessor is
t. The ordered history at t' is the history at t with d appended.
Thus B(t')=B(t)+1 and r(t')-r(t) is zero or one, including the empty
history convention. Also 0<t<t'<(243/128)t<2t.

The exact integer inequality 243^100<2^793 gives
(t')^100<2^93 t^100. For positive integers x,y with y<2^93 x,
bitlen(y)<=bitlen(x)+93. Hence

```text
R(t)-R(t')
  =bitlen(t^100)-bitlen((t')^100)+200-105(r(t')-r(t))
  >=-93+200-105=2.
```

This establishes every claimed payment. If a common C with R(t)>=-C
were proved, adding an integer constant would produce a natural rank
on this partial map. No such C is supplied. A decreasing unbounded
signed expression alone does not exclude an infinite path.

## Verification record

Author-recorded proof; no external premise, independent examination or
Lean construction. The `switch_words` evidence checks the finite power
inequality, native source guards and the payment on its declared word
sample. Its minimum observed value 317 is only a finite test statistic.
