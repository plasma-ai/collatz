---
name: theory/g2_divergence/div/L651_ks_ledger_power_saving/evidence
desc: |
  Machine evidence for L651: the proof's arithmetic legs verified
  in exact integer/Fraction arithmetic -- the exponent certificate
  278^140 <= 2*277^140 (so 2^{-1/140} <= 277/278), the head 405/2,
  the tail 8 sum_{j>=29} j(j+1)(277/278)^j via the exact closed form
  with a boundary-identity cross-check, the total below 343000000,
  and a digit pin of the total. Stdlib only; exit 0 = green.
tags: []
sources: []
created: 2026-08-01T01:59:00Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/div/L651_ks_ledger_power_saving/evidence

[[theory/g2_divergence/div/L651_ks_ledger_power_saving/_index|..]]

[[theory/g2_divergence/div/L651_ks_ledger_power_saving/evidence/main.py|main.py]]: ...

***

Run from the repo root (standard library only, well under a second):

```sh
python3 collatz/theory/g2_divergence/div/L651_ks_ledger_power_saving/evidence/main.py
```

Exit 0 with five `[PASS]` lines, the total line, and the final count
line = green; the first failing check exits nonzero naming itself.
Exact integer/Fraction arithmetic throughout; the script writes no
files.

**Checks.**

- **C1 (exponent certificate):** `278^140 <= 2*277^140` by exact
  integer comparison -- equivalently `(278/277)^140 <= 2`, so
  `2^{-1/140} <= 277/278 =: r`, the rational majorant the tail rides.
- **C2 (head):** `sum_{j=2}^{28} j/2 = 405/2` exactly.
- **C3 (tail):** `8 sum_{j>=29} j(j+1) r^j` computed exactly as
  `8 (2r/(1-r)^3 - sum_{j=0}^{28} j(j+1) r^j)`, Fractions throughout,
  with `2r/(1-r)^3 = 2*277*278^2 = 42815336` at `r`; cross-checked
  against the exact boundary-term identity at `N = 28` (equal
  Fractions).
- **C4 (total):** head + tail `< 343000000`.
- **C5 (digit pin):** `floor(total * 10^10) = 3424627068922322983`,
  i.e. `total = 342462706.8922322983...` -- a reproducibility pin,
  not a proof step.

Recorded run (verify by re-running; a committed record carries zero
evidentiary weight):

```text
[PASS] C1 exponent certificate: 278^140 <= 2*277^140, so 2^(-1/140) <= 277/278
[PASS] C2 head: sum_{j=2}^{28} j/2 = 405/2
[PASS] C3 tail: 8*sum_{j>=29} j(j+1)(277/278)^j exact; boundary-identity cross-check agrees
[PASS] C4 total: head + tail < 343000000
[PASS] C5 digit pin: total = 342462706.8922322983... (floor at 10 decimal places)
total = 342462706.8922322983...
PASS: 5/5 L651 checks green
```

What the gate cannot do: it verifies the proof's arithmetic legs only.
The census input `N_j <= 8(j+1)2^{(139/140)j}` (`j >= 29`, the
conservative source-scope exponent of record) is consumed from the
ledger_census_power_saving lead and is not re-derived here,
and nothing in this gate observes an orbit; it exists to stop a wrong
certificate, head, or tail closed form from being built on.
