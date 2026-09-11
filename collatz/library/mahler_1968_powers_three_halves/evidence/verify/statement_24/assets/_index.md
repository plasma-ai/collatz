---
name: library/mahler_1968_powers_three_halves/evidence/verify/statement_24/assets
desc: |
  Exact Mahler review-return bytes and twelve separately selected custody
  inputs, with complete member maps and a portable packaging check.
tags: []
sources: []
created: 2026-09-11T09:38:03Z
updated: 2026-09-11T09:38:03Z
---

# library/mahler_1968_powers_three_halves/evidence/verify/statement_24/assets

The [review wrapper](../_index.md) defines the reported standing and exclusions.
[RETENTION.json](RETENTION.json) maps every original and supplemental identity
without requiring historical runtime paths or a historical Git object store.

The [original return](original_return.tar.gz) preserves 27 unchanged files;
the [supplement](supplemental_inputs.tar.gz) supplies twelve separately selected
custodial inputs. Their complete member maps are
[original](original_return.members.json) and
[supplemental](supplemental_inputs.members.json).

The full original [report](REPORT.md.txt.gz) and
[source map](SOURCE_MAP.md.txt.gz) also have exact decoded-byte gzip copies.
The [standard-library custody recipe](repack_archives.py) verifies identities
and deterministic packaging only. Original archived helpers remain inert and
were not executed to prepare this retention.
