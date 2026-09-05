---
name: theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence
desc: |
  Exact-integer checks for L619: derived corner-constant facts
  (residues of Delta via modular exponentiation -- 3^K is never
  formed), the budget and rho identities on all odd starts < 2^13 to
  depth 20, the (f,b) maintenance and the adjacent-swap tail minimum
  on all 32,764 binary words through length 14 (458,748 prefixes;
  130,913 tail equality cases; odds-first attainment witnessed), the
  trivial-cycle closure, and the mod-4 minimality residue below 2^20.
tags: []
sources: []
created: 2026-07-30T05:41:06Z
updated: 2026-09-05T00:54:50Z
---

# theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/_index|..]]

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/main.py|main.py]]: ...

[[theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/verify/_index|verify/]]: Non-author verification record for L619 -- the corner_rescope harness (five verifier-owned legs plus planted controls under run_all.py) and the pooled re-verification report carrying the claim's verdict.

***

`main.py` — deterministic, stdlib only, exact integer/rational
arithmetic throughout, ~10 s; prints one PASS line per check and exits
0 iff all 16 pass. Run:

```sh
python3 collatz/theory/g0_cycles/L619_corner_prefix_budget_exclusion/evidence/main.py
```
