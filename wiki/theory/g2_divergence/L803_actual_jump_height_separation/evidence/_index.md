---
name: theory/g2_divergence/L803_actual_jump_height_separation/evidence
desc: |
  Reconstruct the literal r=8191 primitive quotient, certify its
  all-witness lower bound, and check the later r=12287 integral escape,
  including both actual jumps and complete signed-agreement scans.
tags: []
sources: []
created: 2026-10-20T23:49:06Z
updated: 2026-10-20T23:49:06Z
---

# theory/g2_divergence/L803_actual_jump_height_separation/evidence

[[theory/g2_divergence/L803_actual_jump_height_separation/_index|..]]

[[theory/g2_divergence/L803_actual_jump_height_separation/evidence/main.py|main.py]]: ...

***

Run from the repository root:

```sh
uv run --no-sync python wiki/theory/g2_divergence/L803_actual_jump_height_separation/evidence/main.py
```

The program uses exact Python integers and the repository's pinned
`python-flint`, with one thread. It reads only public files, writes
none, and requires no network, external theorem, discovery output,
private input packet or stored success. Expected full runtime is about
two minutes below2GiB. The same checks remain active under `python -O`.

The literal input is [assets/window.json](assets/window.json). It
contains all36862 signs, the sixteen literal channels, the prescribed
first-defect index, the later selector's coefficients, both scan
certificates, and one complete monic-remainder row. The exact large
coefficient R_40 is stored as a decimal string so ordinary JSON readers
can read the record without an extended integer-parser limit. The
checker converts it to an integer and compares it with a fresh full
reconstruction. The discovery used a seeded random stream to choose the
fifteen length509 channels; the seed and a search outcome are not inputs.
No file digest is an acceptance condition.

The declared public code dependency is
`wiki/theory/g2_divergence/L799_minor_content_height_separation/evidence/util/arithmetic.py`.
Its polynomial module-basis rank certificates, complete signed scan
and bounded convolution are used unchanged. The proof of the first
window's qualification is the helper's owning claim; the monic quotient
and first-failure bridges are stated on
[[theory/g2_divergence/L803_actual_jump_height_separation/_proof|L803's
proof]] and [[theory/g2_divergence/L804_first_failure_modular_selector/_proof|L804's
proof]]. Reuse does not confer independent verification.

The full entry point checks the following obligations:

1. Small direct integer division tests every remainder row and sparse
   shifted reduction. Dense recurrence consistency and window-rank
   tests cover both level parities, nonmonic recurrences, nonunit
   integer diagonals and weight16. The weighted first-failure version
   is tested at weights18 and32, including diagonal16. Singular rank
   certificates, a missing factor two, absent failures, nonminimal
   input orders and early or late weighted-budget violations are
   separately detected. A direct interval enumeration controls the
   complete signed scan, and a direct product controls block boundaries.
2. The literal word is checked against its channels and single defect.
   Three independent polynomial module bases certify the first actual
   jump and the two same-prime ranks. The complete signed scan is run
   over all starts, positive lags, lengths and both signs.
3. Exact convolution verifies the entire old minimal recurrence and its
   first nonzero discrepancy. L804's uniqueness argument proves the
   later actual jump from those inputs. The full triangular solution,
   every original integer kernel equation, modular escape, fixed-rate
   bound and complete later signed scan are checked afresh.
4. Rational polynomial xgcd computes an inverse of H modulo G. The
   numerator is shifted and reduced by sparse monic integer division;
   dividing by its coefficient gcd yields R. Bounded blocks check every
   integer kernel equation. Primitivity and the nonzero sum modulo23
   establish the rank-one integral quotient used by the proof.
5. The whole selected remainder row is reconstructed. Its norm258,
   exact maximal coefficient R_40, primitive height, and the strict
   inequality |R_40|>258*2^(5r) certify the all-witness lower bounds.
   The shifts of G and R give the constructive upper bound. A changed
   constant coefficient, a corrupted remainder row and a nonprimitive
   generator fail their mathematical obligations.

`--quick` retains the controls, both literal qualifications and the
whole later first-failure construction. It omits the large quotient
reconstruction and expressly makes no all-witness height claim.
The large primitive vector is not held as a forty-megabyte discovery
cache: full mode reconstructs it from the literal signs each time.
The finite evidence gives no reduction from finitely many inputs to
an unbounded source statement.

**Author verification record.** On 2026-10-20 UTC the complete
`wiki/theory/g2_divergence/L803_actual_jump_height_separation/evidence/main.py`
entry point and its retained literal `evidence/assets/window.json` were
run under `python -O`, with one thread and a2GiB process-tree ceiling.
All10 check groups passed. The reconstruction and32 exact convolution
blocks took about93 seconds after the controls and qualification stage.
The output reproduced r=8191, selected coordinate40, height41023bits,
row norm258, quotient sum17 modulo23 and the strict rate-five crossing.
It also reproduced r'=12287, selector height385, sum-2, the actual
jump lower bound16382, both rank certificates and both complete signed
scans. The weighted controls included weights18/32 and diagonal16.
This is author evidence for L803 and the finite construction controls
of L804, not independent verification or a universal source theorem.
