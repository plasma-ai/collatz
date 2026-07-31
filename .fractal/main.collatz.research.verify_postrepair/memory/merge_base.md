---
name: merge_base
title: Merge-base record (isolation check)
desc: |
  Frozen-parent merge-base record used to detect an isolation breach before
  candidate verdict filing.
tags: []
sources: []
created: 2026-07-30T22:40:31Z
updated: 2026-07-30T22:40:31Z
---

# Merge-base record (isolation check)

First recorded at iteration 63.1 (PREPARE), read from command output.

- Command: `git merge-base HEAD main.collatz.research`
- Hash: `cfc37e3c8924eb6e78bffca9d633a8fa09be3c10`
- HEAD at recording: `cfc37e3c8924eb6e78bffca9d633a8fa09be3c10` (branch sits on the pin)
- Note: equals the frozen artifact pin `cfc37e3c8924eb6e78bffca9d633a8fa09be3c10`.

Every later iteration re-runs the command and compares the literal hash
against this record. A moved base is upstream integrated — drift — except
under the standing pre-adjudication term (parent's outward merge of this
node's own commits, all blind checks green: record and proceed).
