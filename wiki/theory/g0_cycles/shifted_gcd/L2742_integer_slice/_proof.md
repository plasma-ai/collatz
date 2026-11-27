---
name: theory/g0_cycles/shifted_gcd/L2742_integer_slice/_proof
title: "The ordinary integer slice of the shifted-gcd bound"
desc: "Author-recorded argument for L2742."
tags: []
sources: []
created: "2026-10-27T14:30:00Z"
updated: 2026-10-27T14:38:35Z
---

# The ordinary integer slice of the shifted-gcd bound

***

For an ordinary integer cycle q=1, each exact odd row gives

    2^e_i n_(i+1)=3n_i+1.

If every e_i is odd, reduction modulo three gives n_(i+1)=2 modulo
three. All n_i are odd, so every n_i+1 is divisible by six. Hence
G>=6>2=2q. A nontrivial positive integer cycle has minimum greater than
one: if it contained one, determinism would make it the unit cycle.

Now assume exact H=2. L2731 gives M=3, d a positive integer prime to
six, and q=d/gcd(d,3)=d. Thus d<3 is equivalent to d=1 and to q=1.
Conversely an ordinary cycle with exact H=2 has d=q=1 and violates the
bound. Its exponents are all odd, so the preceding argument applies.
All-odd words may have exact H=4,6,...; none of those cases has been
silently reduced to H=2. The argument does not assert existence of such
an integer cycle. It preserves the unit-cycle exclusion and uses actual
ordinary integrality, rather than a rational word with another denominator.
