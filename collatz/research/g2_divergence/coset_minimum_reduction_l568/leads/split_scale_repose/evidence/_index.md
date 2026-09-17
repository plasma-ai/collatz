---
name: research/g2_divergence/coset_minimum_reduction_l568/leads/split_scale_repose/evidence
desc: |
  One driver plus a separate verifier for the split-scale re-pose at
  the 46075 row: the exact unit identity, the dlog-profile law
  (s mod 2^15 = 11 = Delta + r, decomposition reconstructed), Lemma W's
  bijection premise, the factorization identity at twenty
  direct-summation frequencies over all 2^22 A_2 words, and the
  measured figures -- twisted fair-share ratio 1.044 vs untwisted
  102.9, bottom mean 9.0556 vs lambda 9.0563, top mean 9.9593,
  rho 0.949 -- at prefix H = 372,867.
tags: []
sources: []
created: 2026-08-01T01:00:00Z
updated: 2026-09-05T00:54:50Z
---

# research/g2_divergence/coset_minimum_reduction_l568/leads/split_scale_repose/evidence

[[research/g2_divergence/coset_minimum_reduction_l568/leads/split_scale_repose/_index|..]]

[[research/g2_divergence/coset_minimum_reduction_l568/leads/split_scale_repose/evidence/main.py|main.py]]: ...

***

The split-scale battery at the 46075 row: one driver and one
independent verifier, run together by main.py into a temporary
directory and exiting 0 only when the exact unit and dlog
identities, Lemma W's bijection premise, the factorization identity,
and every measured figure reproduce within stated tolerance. No
outputs are committed; the figures regenerate on demand.

`util/driver.py` and `util/verify.py` import `numpy`, which is not
in the repository's dependency groups; `main.py` runs both under its
own interpreter, so supply it on the command line. From the
repository root:

```sh
uv run --no-sync --with numpy python collatz/research/g2_divergence/coset_minimum_reduction_l568/leads/split_scale_repose/evidence/main.py
```

The battery takes about half a minute.
