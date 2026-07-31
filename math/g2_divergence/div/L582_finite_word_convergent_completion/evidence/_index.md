---
name: g2_divergence/div/L582_finite_word_convergent_completion/evidence
desc: |
  Machine evidence for L582: exhaustive materialisation over all
  502 nonzero words of length 1..8 -- carry, discrete log over the
  3-smooth order, realizer n_E, true T-orbit run with parity-word
  match, power-of-two endpoint, and convergence to 1 -- plus the
  primitive-root certificate at O = 3039. Exact integer
  arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-29T21:15:00Z
updated: 2026-07-29T21:24:28Z
---

# g2_divergence/div/L582_finite_word_convergent_completion/evidence

[[g2_divergence/div/L582_finite_word_convergent_completion/_index|..]]

[[g2_divergence/div/L582_finite_word_convergent_completion/evidence/main.py|main.py]]: ...

***

Run from the repo root:

```sh
python3 math/g2_divergence/div/L582_finite_word_convergent_completion/evidence/main.py
```

Standard library only; exact integer arithmetic throughout; exit 0 with
two `[PASS]` lines and `all L582 checks passed` = green.

**Legs.**

- **Exhaustive materialisation (statement (iii)/(iv)):** for every
  nonzero word u of length 1..8 (502 words), compute c_u, verify
  gcd(c_u, 3) = 1, find E by brute-force discrete log over the full
  3-smooth order 2·3^{O-1}, lift E until E >= N+2 and 2^E > c_u,
  materialise n_E, run the TRUE T-orbit checking the parity word
  letter by letter, assert the endpoint is 2^{E-N}, and run to 1.
  This implementation is structurally independent of the 4.3 attack's
  driver (brute-force dlog vs Pohlig–Hellman; written from the
  statement).
- **Primitive-root certificate (statement (ii)) at O = 3039** (the 4.3
  fence construction's own prefix scale): 2^{2·3^{O-1}} ≡ 1 and both
  maximal proper-divisor powers (3^{O-1} and 2·3^{O-2}) miss 1,
  mod 3^O.
- **Independent verify leg (non-author, preserved runnable):**
  `.fractal/main.collatz.g2p.verify_g2p_pool2/harness/l582/verify_l582.py`
  (rerun recipe in the adjacent `README.md`; exact witness table
  `completion_table.jsonl`) — verdict refutation-failed on the whole
  statement over a structurally disjoint harness (residue-first
  parity-cylinder enumeration, BSGS discrete logs, closed-form D3-tail
  maximum; 2,036 nonzero words through length 10, including the D3/pd
  clause (iv) surface `main.py` leaves unexercised); steward report:
  `.fractal/main.collatz.g2p.verify_g2p_pool2/REPORT.md` (Lot 5).

**Corroboration during authoring** (independent implementations, not
committed here): 1,013 completions materialised through length 9
(largest start 6556 bits) by a structurally separate driver, and the
m = 3 fence-prefix completion materialised at 1281 bits with its pd
anchors verified under the corpus D3 classifier.
