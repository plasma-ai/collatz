---
name: g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence
desc: |
  Integer-exact order checks k ≤ 64, congruence forcing on 18,435
  gap-≥-3 anchor hops, 14,323/14,323 tame deep-gap events as
  small-representative events, the million-depth zero-run scans at 64
  and 256 bits, and the exact coefficient-2 falsification witness.
tags: []
sources: []
created: 2026-07-29T22:15:27Z
updated: 2026-07-30T05:32:11Z
---

# g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/_index|..]]

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/FORMULATION|FORMULATION]]: The P5 formulation frozen before execution; fit-diagnostic warning stated.

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/deep_output.json|deep_output.json]]: Six coefficient-2 failures, first exact at d = 5 (run 7 in bits
74–80 of 3^(−5); witness m = 9950006745799417075771 with
3^5·m ≡ 1 mod 2^81).

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/deep_probe.py|deep_probe.py]]: The adversarial deepening: the same scan through 256 bits,
counting only internal zero runs bracketed by one bits.

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/output.json|output.json]]: The 64-bit-horizon results (maximum run 26 at d = 308414; dyadic
bin maxima).

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/padic_two_log_fit.py|padic_two_log_fit.py]]:
Certified Bugeaud--Laurent Theorem-3 specialization at the exact zero-run
linear form.  It reruns and reconciles the million-depth census and the
deep witness, uses rational log intervals only, separates
multiplicatively-dependent prefixes by LTE, and writes to a caller-selected
directory.

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/padic_two_log_fit_report|padic_two_log_fit_report]]: The fit driver run report: certified Bugeaud-Laurent caps at the
64-bit million-depth maximum and the deep witness, from exact
rational log enclosures only.

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/padic_two_log_fit_results.json|padic_two_log_fit_results.json]]: The certified caps — 152935 total valuation at the 64-bit maximum
and 1157122 at the deep witness; the theorem is per-prefix but does
not yield an offset-uniform polylogarithmic run cap.

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/probe.py|probe.py]]: Integer-only census: orders k ≤ 64 with half-order controls,
congruence clauses on 68,881 anchor hops from seeds 1..5000,
small-representative check on all 14,323 tame deep-gap events, and
the 64-bit zero-run scan for d ≤ 10^6 with the coefficient-1
mutation control (fails 111 times, first at d = 2).

[[g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/requirements.lock|requirements.lock]]: The pinned environment for the fit driver (standard library only;
the lock records the interpreter and empty dependency set).

***

Rerun the fit leg from the repository root:

```sh
python3 \
  math/g2_divergence/L568_coset_minimum_reduction/leads/gap_cost_dlog_law/evidence/padic_two_log_fit.py \
  --root "$PWD" --output-dir /tmp/l568-padic-two-log-fit
```
