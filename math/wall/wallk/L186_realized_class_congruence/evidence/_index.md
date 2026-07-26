---
name: wall/wallk/L186_realized_class_congruence/evidence
desc: |
  Machine evidence for L186: the congruence rho == c 2^E mod 3^r,
  the margin identity, and the two-way rho computation on every
  chain of a both-sign INTO-1 census; residue-class disjointness;
  the forced-apart per-class minima (43 shared classes, 43/43
  differ, 27 one-sign-only at full caps); the headline minima; the
  shift-compatibility fact 2^(3^(r-1)) == -1 mod 3^r; and the
  door's 60/60 shift-table exhibit with its explicit r = 4 fence.
tags: []
sources: []
created: 2026-07-23T21:00:00Z
updated: 2026-07-23T21:00:00Z
---

# wall/wallk/L186_realized_class_congruence/evidence

[[wall/wallk/L186_realized_class_congruence/_index|..]]

[[wall/wallk/L186_realized_class_congruence/evidence/main.py|main.py]]:
Exact-integer verifier (deterministic, exit 0 = green, ~0.1 s either
mode): the congruence rho == c 2^E mod 3^r, the margin identity, and
two-way rho agreement on every chain of a both-sign INTO-1 census
(full caps r <= 4, E <= 20), disjointness of 2^E and -2^E mod 3^r,
the per-class minima census (43 shared classes, 43/43 differ), the
headline minima, the shift fact 2^(3^(r-1)) == -1 mod 3^r for
r = 1..6, and the door's 60/60 shift-table exhibit with its explicit
r = 4 fence.

***

`main.py` (shared tools harness, exact integer arithmetic,
deterministic, exit 0 = green; `--quick` ~0.1 s over caps r <= 3,
E <= 14, 7 checks; full ~0.1 s over the claim's caps r <= 4,
E <= 20, 8 checks) checks, in order: on every INTO-1 odd chain of
the census at both signs, the congruence rho == c 2^E (mod 3^r), the
margin identity 2^E - 3^r v_0 = c rho, and agreement of the
identity-form rho with the word-formula rho; disjointness of 2^E and
-2^E mod 3^r over the whole census range; the per-class minima
census -- every class realized by both signs has differing minima
(full caps: exactly 43 shared classes, 43/43 differing, 27
one-sign-only); the headline minima mu_+(2, 4) = 7 vs
mu_-(2, 4) = 11, mu_+(3, 10) = 79 vs mu_-(3, 10) = 29,
mu_+(2, 10) = 7 vs mu_-(2, 10) = 11; the shift-compatibility fact
2^(3^(r-1)) == -1 (mod 3^r) for r = 1..6; and, labeled as evidence
for the door's question rather than the claim, the shift-table
exhibit mu_c(r, E) = mu_{-c}(r, E + 3^(r-1)) on every in-range pair
(full caps: 60/60) together with the explicit fence that no r = 4
pair is in range (the shift 27 exits E <= 20).
