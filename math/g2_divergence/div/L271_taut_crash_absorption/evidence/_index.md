---
name: g2_divergence/div/L271_taut_crash_absorption/evidence
desc: |
  Machine evidence for L271: crash tables across D <= 60 both signs
  (exhaustive for D <= 14), the c = -1 witness chain and maximality
  of V_- = 3, a fresh inductive-descent basin grounding, exact
  recomputation of the two certified-sweep peak fingerprints, the
  slack-floor form equivalences and Corollary C margins, Corollary B
  cycle controls, and the row-form one-liner certificates. Exact
  arithmetic only.
tags: []
sources: []
created: 2026-07-23T22:27:12Z
updated: 2026-07-24T04:41:35Z
---

# g2_divergence/div/L271_taut_crash_absorption/evidence

[[g2_divergence/div/L271_taut_crash_absorption/_index|..]]

[[g2_divergence/div/L271_taut_crash_absorption/evidence/main.py|main.py]]:
Exact verifier (exit 0 = green, ~0.1 s --quick, ~0.4 s full): the crash
tables at every D <= 60 both signs (exhaustive over two full periods for
D <= 14), the c = -1 twin falsification with V_- = 3 certified and
maximal, a fresh inductive-descent grounding of the basin to 10^6, both
sweep-peak fingerprints recomputed from scratch in big-int arithmetic,
the three slack-floor form equivalences with Corollary C's exact D = 2
margin, the Corollary B cycle controls, and the row-form one-liner
certificates. Does not re-run the 2^32/2^40 sweeps; no floats.

[[g2_divergence/div/L271_taut_crash_absorption/evidence/verify/_index|verify/]]:
Second-route check for L271 from the fresh-context adversarial round, five legs:
crash tables by brute enumeration (no inversion formula) to 2^22 both signs; a
c = -1 descent census to 2^20 with failures exactly {5, 17}; both sweep-peak
fingerprints recomputed independently; a fresh V = 2^20 descent certificate,
absorption on 178 constructed large-n cases, and the never-tested prime V = 977;
and the Corollary B cycle identity cross-checked against L172. Exit 0 = all
attacks survived.

***

Run `python3 main.py --quick` (~0.1 s) or `python3 main.py` (~0.4 s;
the 10^6 descent grounding). Exit 0 = green; exact integer/Fraction
arithmetic throughout, no floats, no re-run of the 2^32/2^40 sweeps.
