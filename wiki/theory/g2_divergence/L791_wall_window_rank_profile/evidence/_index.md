---
name: theory/g2_divergence/L791_wall_window_rank_profile/evidence
desc: |
  Exact rank and integer-divisibility checks on the two first-pair parity
  windows, synthetic row-zero windows, and completed windows in a declared
  deterministic binary sample; clipped components are excluded.
tags: []
sources: []
created: 2026-10-20T23:44:35Z
updated: 2026-10-20T23:44:35Z
---

# theory/g2_divergence/L791_wall_window_rank_profile/evidence

[[theory/g2_divergence/L791_wall_window_rank_profile/_index|..]]

[[theory/g2_divergence/L791_wall_window_rank_profile/evidence/main.py|main.py]]: ...

***

The top-run version is also checked: a selector reading only the zero top
run, its nonzero flanks and the unit row above is compared with the
independent full-square/perimeter selector. Each retained top-run input
must force the entire perimeter and the asserted interior rank profile.

Run `main.py` from the repository root with `uv run --no-sync python`.
It uses the standard library, the repository checker and the declared
direct determinant/rank helper in L790's evidence. No files are written.
The complete mathematical proof is in this claim's proof page.

The required hypotheses are checked before the rank conclusion. The
first-pair plus stream has the specified 3 by 3 parity window at
top row 5, left column 76; the minus stream has the 5 by 5 window at
top row 4, left column 75. All 34 interior cells and their complete
nonzero frames are checked. Binary kernels are also enumerated directly
when the matrix size is at most 8.

Synthetic zero runs give row-zero windows of every side 1,...,9.
The default sample uses 32 deterministic length-80 binary streams,
rows 0,...,12 and columns [16,48). Only complete square zero components
with a verified nonzero frame are retained. Boundary-cut components
are excluded, and the theorem is not used to assert their shape.
Quick mode uses four streams, rows 0,...,8 and columns [16,32), keeping
both first-pair windows and all row-zero controls.

Integer determinants use checked exact division in fraction-free
elimination. The theorem's ring consequence is divisibility, not an
attempt to invert an even residue. In particular depth 1 can have
valuation 3 (plus S_(5,76)=8), and a parity-zero entry can be nonzero
as an integer (minus S_(8,76)=8). Higher valuations and exact zero
remain independent information. Expected full runtime is a few seconds.
