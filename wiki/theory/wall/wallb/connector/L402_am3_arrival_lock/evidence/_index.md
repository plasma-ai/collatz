---
name: theory/wall/wallb/connector/L402_am3_arrival_lock/evidence
desc: |
  Machine evidence for L402 (i)-(ii): word-determination congruence (2^(s+v_s)
  m_s mod 3^o(s) constant on every realized parity-word class) checked
  exhaustively over odd starts 3 <= x_0 < 400000 at s = 12, 16 (--quick: <
  60000, s = 12); canonicalization (y_s bound, mantissa < 3^o(s) under proof
  condition, none >= 3^o(s) past threshold) checked at every index <= 64 of
  all odd starts < 100000 (--quick: < 10000).
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-12-09T05:59:14Z
---

# theory/wall/wallb/connector/L402_am3_arrival_lock/evidence

[[theory/wall/wallb/connector/L402_am3_arrival_lock/_index|..]]

[[theory/wall/wallb/connector/L402_am3_arrival_lock/evidence/main.py|main.py]]: ...

***

`main.py` (deterministic, exact integers, exit 0 = green;
under a minute by default, seconds with --quick) walks every odd
start, groups stretches by parity word, and verifies one constant
per class (32768 classes at s = 16; 2048 at s = 12) -- the
existence of the word constant C_W(s) of clause (i).

For clause (ii) it then walks 64 steps from every odd start below
100000 and checks three things at every index, in integers: the
bound (8) of the proof page, 2^o 3^(s-o) y_s <= 3^o 2^(s-o) y_0;
that the mantissa is below 3^o whenever the condition (9) holds;
and that every index whose mantissa is at or above 3^o has
3^s <= 2^s y_0, that is, lies at or below log2(y_0)/(log2 3 - 1).
It prints the number of orbit points, the number of indices with a
mantissa at or above 3^o, and the largest ratio s/log2(y_0) among
them, beside the bound 1.7095.
