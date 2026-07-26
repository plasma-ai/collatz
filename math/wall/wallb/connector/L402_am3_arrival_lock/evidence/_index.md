---
name: wall/wallb/connector/L402_am3_arrival_lock/evidence
desc: |
  Machine evidence for L402 (i): the word-determination
  congruence -- 2^(s+v_s) m_s mod 3^o(s) constant on every realized
  parity-word class -- checked exhaustively over all odd starts
  x_0 < 60000 at s = 12 (--full: x_0 < 400000, s = 12 and 16).
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-07-24T12:16:04Z
---

# wall/wallb/connector/L402_am3_arrival_lock/evidence

[[wall/wallb/connector/L402_am3_arrival_lock/_index|..]]

[[wall/wallb/connector/L402_am3_arrival_lock/evidence/main.py|main.py]]:
Exhaustive exact-integer sweep establishing the clause-(i) word
constant: 2^(s+v_s) m_s mod 3^o(s) is constant on every realized
parity-word class.

***

`main.py` (deterministic, exact integers, exit 0 = green;
seconds quick, under a minute full) walks every odd start, groups
stretches by parity word, and verifies one constant per class
(2048 classes quick; 32768 at s = 16) -- the existence of the
word constant C_W(s) of clause (i).
