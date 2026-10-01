---
name: theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit/README
title: L618 size-law addendum audit harness
desc: Rerun instructions and leg inventory for the independent audit harness retained for the repaired L618 size-law addendum at frozen revision 5204a79c -- author probe rerun under CPU and alarm bounds, manifest and receipt audits, page and dependency audits against the preceding review's repair requirements, disjoint 135-pair reconstruction, six planted controls.
tags: []
sources: []
created: 2026-09-17T17:09:26Z
updated: 2026-09-17T17:09:26Z
---

# L618 size-law addendum audit harness

***

Run from the repository root:

```sh
bash collatz/theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit/run.sh
```

Unless `PYTHON` names an interpreter with `gmpy2` 2.3.1 (the backend version
the committed receipt records), the runner creates one at
`tmp/size_law_addendum_audit_venv` under the repository root (ignored scratch)
and installs `gmpy2==2.3.1` into it. It extracts frozen commit
`5204a79cc259b282121763f233f2bc7486dde708` with `git archive` into a temporary
directory removed on exit, runs the repaired author probe under explicit
CPU/alarm bounds, verifies its manifest, compares its fresh receipts with the
committed payload, and reconstructs all 135 pairs by a separate route. The
independent route discovers the continued-fraction prefix with Decimal,
certifies it by exact power signs and unimodularity, constructs each \(A_n\)
as the literal positive monomial sum rather than the author's conductor
quotient, and evaluates path-continuant matrices. It imports no target module
and uses no float for a verdict.

The numerical repairs the preceding review required survive: both repaired base
witnesses, the odd/perfect matching distinction, all 135 factor-two and
\(c=4\) sandwiches, all splitting and valuation checks, the exact manifest
payload set, the exception exit gate, the backend receipt, and the wall
fixtures reproduce.

The whole dossier remains **refuted-as-stated** for two independent reasons.
The preceding review's report expressly found the displayed F-cap unquantified
(`assets/repair_requirements.md`); the repaired page still says "for every
configuration" and \(F=m2+\alpha m3\), while defining neither the
configuration inventory nor \((m2,m3)\). Separately, the page explicitly
derives its positive matching law from L618(ii), whose row in the frozen ledger
and in the verdict-time ledger
(`39937d817239b675d1ca8ba9167f4c4d9bf1d80b:math/lemmas.md`) is proved at
tier 0, so report-contract part (e) fails. The standing claim that the default
reproduces the committed artifact is also literally false byte-for-byte: the
generated `result.json` differs in its measured `elapsed_seconds`, although
every mathematical field and `pairs.tsv` reproduce exactly.

Six controls visibly return nonzero: a planted exception (which must exit 1),
a wrong manifest hash, a mutated base-witness constant, a reversed sandwich
bound, a tampered result receipt, and a mutated matching term. A green run ends
with `AUDIT_RESULT PASS (verdict witness reproduced: refuted-as-stated)` and
exit 0.
