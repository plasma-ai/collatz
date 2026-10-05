---
name: theory/g2_divergence/L568_coset_minimum_reduction/evidence/verify/harness
desc: 'The rerunnable identity-attack harness for L568: verify_l568.py, structurally disjoint from the author evidence -- it derives the periodic word by binary long division of (D-b)/D, enumerates cosets by forward doubling, exhausts every unit at every odd D up to a declared cap plus selected S-unit ladder cosets, and checks the zero-run/valuation, z_max bracket, run-closer bijection, and sign-split properties -- plus the README rerun and negative-control recipe.'
tags: []
sources: []
created: 2026-08-05T01:37:13Z
updated: 2026-09-05T00:54:50Z
---

# theory/g2_divergence/L568_coset_minimum_reduction/evidence/verify/harness

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/verify/_index|..]]

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/verify/harness/README|README]]: Rerun and negative-control recipe for the earlier batch's subject-4 identity-attack leg verify_l568.py kept in this directory.

[[theory/g2_divergence/L568_coset_minimum_reduction/evidence/verify/harness/verify_l568.py|verify_l568.py]]: ...

***

One independent leg and its recipe, never invoking the author's
inverse-halving recurrence: verify_l568.py obtains the periodic word
by ordinary left-to-right binary long division, enumerates the coset
by forward doubling, and exhausts every unit at every odd modulus up
to its command-line cap alongside selected S-unit ladder cosets —
all load-bearing arithmetic in Python integers, with the
negative-control mode proving the checks have teeth. The README
states the rerun invocation.
