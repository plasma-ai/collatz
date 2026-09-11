---
name: library/stewart_2013_divisors_lucas_lehmer/evidence/verify/theorem_1/assets
desc: |
  Exact original return, separate whole-file supplements and portable custody metadata.
tags: []
sources: []
created: 2026-09-11T00:00:00Z
updated: 2026-09-11T00:00:00Z
---

# library/stewart_2013_divisors_lucas_lehmer/evidence/verify/theorem_1/assets

***

The [original return archive](original_return.tar.gz) preserves 32 original
regular files and their modes. The [supplemental archive](supplemental_inputs.tar.gz)
contains only the two whole Git inputs absent from that return. They remain
separate custody groups.

[RETENTION.json](RETENTION.json) records every member, directory mode, whole
Git identity, allowed slice and original operating-control route. The
[original report](REPORT.md.gz) and [source map](SOURCE_MAP.md.gz) are lossless
convenience copies whose uncompressed bytes match their original archive
members. [The portable custody routine](repack_archives.py) checks these
identities or recovers the groups into a new directory. It does not execute
archived helpers, render primary pages or verify mathematical assertions.
