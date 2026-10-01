---
name: theory/g0_cycles/L3_cycle_product_identity/evidence/verify/lean_fidelity/promotion/CLEAN_GATE_SUMMARY
title: Non-author clean Lean gate for the retained L3 bundle
desc: |
  Receipt of the validator's clean committed-revision Lean gate at
  dcf6bc8f: exit 0, successful build and audit over 11,333 constants,
  557 modules and 32 claims, fresh refusal self-test stamp, with the
  gated commit, trees, toolchain and package revisions.
tags: []
sources: []
created: 2026-09-14T10:13:44Z
updated: 2026-09-14T10:31:27Z
---

# Non-author clean Lean gate for the retained L3 bundle

***

On 2026-09-14 a validator with no L3 proof or Lean-source authorship ran, from
the repository root:

```sh
./lean/scripts/gate.sh --clean dcf6bc8f01071fde76845f9088e3c036245c3a62
```

The command exited 0. It archived the committed Lean subtree, obtained the
pinned dependency binary cache, built the corpus successfully (9,212 jobs), and
passed the audit over 11,333 constants in 557 modules and 32 claims. The audit
checked axiom hygiene, claim-surface shape and committed manifest freshness.
The existing refusal self-test stamp was fresh; the full refusal suite was not
rerun. L3's 12 Lean modules compiled. No Mathlib proof-module source rebuild
was observed; cache-tool bootstrap compilation was part of binary-cache
retrieval.

Subject and tool pins:

- Commit: `dcf6bc8f01071fde76845f9088e3c036245c3a62`.
- Repository tree: `626c2f03e251a1e01eb23d6e57b884d2eb178800`.
- Lean subtree: `bb0d00e7fe46af6c7bd2094b6eaa77679bb6d4e7`.
- Gate script: `lean/scripts/gate.sh` at that commit, unchanged in the
  validator's working tree.
- Toolchain: `leanprover/lean4:v4.32.0-rc1`; Lean commit
  `b4812ae53eea93439ad5dce5a5c26591c31cb697`; Lake `5.0.0-src+b4812ae`.
- Mathlib revision: `79aee35d9696d759b73eed71d7dde666750bc35e`.
- Dependency manifest: `lean/lake-manifest.json` at that commit.
- Lean audit manifest: `lean/Manifest.json` at that commit.
- Refusal self-test stamp: `lean/scripts/selftest.stamp` at that commit, fresh
  against the recomputed surface.

This is the non-author clean committed-revision gate required by
`lean/README.md`. It is not a new statement-fidelity examination and does not
itself authorize tier promotion or alter retained mathematical standing. The
structured [gate record](CLEAN_GATE_RECORD.json) carries the same facts with
the package revisions and check counts.
