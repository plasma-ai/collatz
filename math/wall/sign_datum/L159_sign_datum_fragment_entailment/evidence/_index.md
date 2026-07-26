---
name: wall/sign_datum/L159_sign_datum_fragment_entailment/evidence
desc: |
  Machine evidence for L159 (exact arithmetic, exit 0 = green;
  --quick ~0.1 s, full ~0.15 s): the mod-8 dichotomy sweep; both
  LTE legs by the mod-8 route and direct bigint valuation with
  the product-split identity and the growth leg; the S_att swap
  flip with explicit growth witnesses N = 2^B; per-instance A0
  decidability spot checks; Lemma 4's fenced two-cut iff on both
  strata with the exact off-fence failure-set characterization;
  and the sigma-parity forcing law.
tags: []
sources: []
created: 2026-07-23T20:37:47Z
updated: 2026-07-24T02:32:11Z
---

# wall/sign_datum/L159_sign_datum_fragment_entailment/evidence

[[wall/sign_datum/L159_sign_datum_fragment_entailment/_index|..]]

[[wall/sign_datum/L159_sign_datum_fragment_entailment/evidence/main.py|main.py]]:
Exact-integer sweeps of R1 (3^N mod 8 is 3 or 1, never 7), both R2 valuation
legs with the product-split identity and the growth leg, the S_att flip at N =
2^B, per-instance Theorem 2 decidability on a spot grid, Lemma 4 on and off the
fence (the off-fence failure set exactly {odd x == c (mod 6), x >= 3 + c}, both
signs), and sigma-parity forcing. `--quick` ~0.1 s, full ~0.15 s.

[[wall/sign_datum/L159_sign_datum_fragment_entailment/evidence/verify/_index|verify/]]:
Independent second verification route for L159: the campaign's shortcut-free LTE
recompute (full-bigint valuations, no pow-mod on the verdict path, product-split
identity, growth along N = 2^k), the Lemma 4 fence sweep on both strata and both
signs with cut mutants and the per-sign least off-fence instances, and the
sign-swap twin defeating the minus side at every B in the box. Shares no code
with main.py; same law (deterministic, exact arithmetic, exit 0).

***

`main.py` (exact integer arithmetic, deterministic, exit 0 = green;
`--quick` ~0.1 s, full ~0.15 s) checks: the mod-8 dichotomy
3^N mod 8 in {3, 1} by parity for N <= 2^12/2^14 (quick/full); the
LTE cap leg by the mod-32 route over the same sweep and by direct
bigint valuation for N <= 200/400; the minus leg formula
v2(3^N - 1) = 1 or 2 + v2(N) with the product-split identity that
drives its induction, and the growth leg v2(3^(2^k) - 1) = 2 + k for
k <= 10/12; the S_att flip -- B = 2 bounds the plus side over the
whole sweep while every B <= 10/12 is beaten on the minus side by
the explicit exponent N = 2^B; Theorem 2's A0 floor (modular
exponentiation vs bigint on a 24-instance grid); Lemma 4's fenced
two-cut iff (odd v <= 499/2001, sigma in [1, 10/12], both signs),
the even-parent sigma = 0 stratum, the exact off-fence failure-set
characterization {odd x == c (mod 6), x >= 3 + c} for
x <= 2000/4000, and the least instance at c = +1, (7, 0, +1); and
the sigma-parity forcing law at every odd parent with 3 not | v.
The least-instance check verifies the filed triple IS an off-fence
instance (cuts hold, child even), not that it is least; the
minimality scans -- below (7, 0, +1) at c = +1 and below the
global minimum (5, 0, -1) at c = -1 -- live in
[verify/main.py](verify/main.py), the verification
campaign's adopted independent route (shortcut-free LTE, the
full fence sweep with cut mutants, and the sign-swap twin).
