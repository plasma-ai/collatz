---
name: theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit
desc: |
  Independent harness retained for the audit of the repaired L618
  size-law addendum at frozen revision 5204a79c: author probe rerun
  under CPU and alarm bounds, manifest and receipt audits, page and
  dependency audits against the preceding review's repair
  requirements, disjoint 135-pair reconstruction, six planted
  controls; reruns green from a fresh clone (exit 0). The verdict
  rides the addendum, never the L618 identity package.
tags: []
sources: []
created: 2026-09-17T17:09:26Z
updated: 2026-09-17T17:09:26Z
---

# theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/_index|..]]

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit/README|README]]: Rerun instructions and leg inventory for the independent audit harness retained for the repaired L618 size-law addendum at frozen revision 5204a79c -- author probe rerun under CPU and alarm bounds, manifest and receipt audits, page and dependency audits against the preceding review's repair requirements, disjoint 135-pair reconstruction, six planted controls.

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit/author_reproduction.py|author_reproduction.py]]: ...

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit/dependency_audit.py|dependency_audit.py]]: ...

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit/disjoint_recompute.py|disjoint_recompute.py]]: ...

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit/manifest_audit.py|manifest_audit.py]]: ...

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit/page_audit.py|page_audit.py]]: ...

[[theory/g0_cycles/L618_depth_m_collapse_identity/evidence/verify/size_law_addendum_audit/run.sh|run.sh]]: ...

***

The independent harness whose verdict the claim's
[[theory/g0_cycles/L618_depth_m_collapse_identity/verification_record|verification record]]
carries: the audit of the repaired
[[theory/g0_cycles/L618_depth_m_collapse_identity/size_law_addendum|size_law_addendum]]
dossier at frozen revision `5204a79cc259b282121763f233f2bc7486dde708`,
judged against the repair requirements of the preceding independent
review. `run.sh` extracts the frozen claim tree and ledger with
`git archive`, reruns the author probe under explicit CPU and alarm
bounds and compares its fresh receipts with the committed payload
(`author_reproduction.py`), checks the receipt manifest
(`manifest_audit.py`), audits the addendum page's arithmetic and repair
surfaces (`page_audit.py`), classifies the page's explicit L618(ii)
premise in the frozen and verdict-time ledgers (`dependency_audit.py`),
reconstructs all 135 pairs by a route importing no target module
(`disjoint_recompute.py`), and demonstrates six planted controls that
must fail. Exit 0 with terminal line
`AUDIT_RESULT PASS (verdict witness reproduced: refuted-as-stated)`
means the verdict witness was reproduced; README carries the rerun
contract. The verdict rides the addendum, never the L618 identity
package.

**Provenance and repairs.** The seven files were recovered from commit
`69a4ef381c8c1d79ea82f221a644ba4ffbde77bc`, where they were the
reviewer's tracked `harness/lot5_l618_size_law/` directory (`README.md`,
`run.sh`, `author_reproduction.py`, `dependency_audit.py`,
`disjoint_recompute.py`, `manifest_audit.py`, `page_audit.py`); the
commit after it removed the reviewer's runtime tree from the repository.
The mathematical checks, their expected values and the frozen subject
are unchanged; `author_reproduction.py`, `dependency_audit.py`,
`disjoint_recompute.py` and `manifest_audit.py` are byte-identical. The
differences, visible in version control against that commit:

- `run.sh`: the bootstrapped interpreter `tmp/venv` under the reviewer's
  runtime tree is `tmp/size_law_addendum_audit_venv` under the repository
  root (ignored scratch; `PYTHON` still overrides it), installing the one
  requirement this leg needs, `gmpy2==2.3.1`, in place of the reviewer's
  shared requirements file; the scratch directory under that tree is
  `mktemp -d`; the repair-requirements input, extracted from the frozen
  revision at the earlier reviewer's runtime path, is the retained
  excerpt `assets/repair_requirements.md` (the `git archive` of the
  frozen revision now extracts the claim tree and `math/lemmas.md`
  alone); the verdict-time ledger, read from the reviewer's moving
  branch, is read from the commit that filed the verdict,
  `39937d817239b675d1ca8ba9167f4c4d9bf1d80b:math/lemmas.md` (its L618 row
  is `proved` at tier 0, as the record states); the runtime-tree
  variable is dropped.
- Vocabulary: the runner's terminal label, the comment on the required
  exception gate, and four comments and messages in `page_audit.py` that
  named the earlier review by its runtime name are written in the
  corpus's terms (subject, preceding review, audit result) under
  convention 9; no check, constant or expected value changed.
- README is rewritten as a corpus page (frontmatter, the run path at the
  retained location, the same vocabulary substitutions, the interpreter
  bootstrap as repaired); its leg inventory and expected verdict are the
  original's.
- `assets/repair_requirements.md` retains, verbatim and on one line, the
  finding of the preceding review's report that `page_audit.py` tests by
  substring; it is cited by the commit it was taken from on its own
  first lines.

Rerun on 2026-09-17 from this repository (Python 3.13.12, gmpy2 2.3.1):
exit 0, terminal line
`AUDIT_RESULT PASS (verdict witness reproduced: refuted-as-stated)`,
all six controls observed (`planted_exception_exit_1`,
`manifest_wrong_hash`, `page_displayed_constant`,
`sandwich_bound_direction`, `tampered_result_json`,
`matching_term_numerator`). The author probe's fresh `result.json`
differed from the committed one only in `elapsed_seconds`, the
byte-reproducibility surface the record names.

`run.sh` reproduces the audit of the dossier as it stood on 2026-07-31, with
the verdict-time ledger of that date; it is declared historical and is not
rerun.
