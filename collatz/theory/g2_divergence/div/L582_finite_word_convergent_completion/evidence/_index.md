---
name: theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence
desc: |
  Machine evidence for L582: exhaustive materialisation over all
  502 nonzero words of length 1..8 -- carry, discrete log over the
  3-smooth order, realizer n_E, true T-orbit run with parity-word
  match, power-of-two endpoint, and convergence to 1 -- plus the
  primitive-root certificate at O = 3039. verify/ holds the adopted
  independent verify legs and their in-repo rerun recipes. Exact
  integer arithmetic; exit 0 = green.
tags: []
sources: []
created: 2026-07-29T21:15:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/_index|..]]

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/main.py|main.py]]: ...

[[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/_index|verify/]]: The corpus-local adoption bundle for L582's verification record:
the pooled steward's independent keeper leg (verify_l582.py,
residue-first cylinders + BSGS discrete logs + closed-form D3
tail; verdict refutation-failed over all 2,036 nonzero words
through length 10) with its exact witness table
(completion_table.jsonl) and a self-contained in-repo rerun
recipe, plus the 4.11 record-audit leg (audit_record.py). Exact
integer arithmetic; standard library only; exit 0 = green.

***

Run from the repo root:

```sh
python3 collatz/theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/main.py
```

Standard library/_index.md only; exact integer arithmetic throughout; exit 0 with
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
  `verify/verify_l582.py`, the adopted keeper leg of the pooled verify
  steward `main.collatz.g2p.verify_g2p_pool2`, with its exact witness
  table `verify/completion_table.jsonl` and a self-contained in-repo
  rerun recipe on
  [[theory/g2_divergence/div/L582_finite_word_convergent_completion/evidence/verify/_index|verify/]]
  — verdict refutation-failed on the whole
  statement over a structurally disjoint harness (residue-first
  parity-cylinder enumeration, BSGS discrete logs, closed-form D3-tail
  maximum; 2,036 nonzero words through length 10, including the D3/pd
  clause (iv) surface `main.py` leaves unexercised). The record's
  4.11 repair is on the claim card's verification record; the
  steward's frozen record-audit leg is `verify/audit_record.py`.

**Corroboration during authoring** (independent implementations, not
committed here): 1,013 completions materialised through length 9
(largest start 6556 bits) by a structurally separate driver, and the
m = 3 fence-prefix completion materialised at 1281 bits with its pd
anchors verified under the corpus D3 classifier.
