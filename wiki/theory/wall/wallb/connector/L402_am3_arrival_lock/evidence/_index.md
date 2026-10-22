---
name: theory/wall/wallb/connector/L402_am3_arrival_lock/evidence
desc: |
  Machine evidence for L402 (i): the word-determination
  congruence -- 2^(s+v_s) m_s mod 3^o(s) constant on every realized
  parity-word class -- checked exhaustively over all odd starts
  3 <= x_0 < 400000 at s = 12 and 16 (--quick: 3 <= x_0 < 60000,
  s = 12).
tags: []
sources: []
created: 2026-07-24T12:16:04Z
updated: 2026-10-22T05:54:35Z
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
