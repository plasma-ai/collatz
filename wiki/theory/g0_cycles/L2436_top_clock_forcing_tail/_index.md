---
name: theory/g0_cycles/L2436_top_clock_forcing_tail
desc: "Truncating positive forcing below a maximum clock leaves an explicit tail, without a clock-range, coprimality or small-defect hypothesis."
tags: []
sources: []
id: L2436
statement: |
  Let a positive rational odd-unit Collatz word have exponents a_j>=1,
  length K, sum A and Delta=2^A-3^K>0. Put d=Delta/2^A and
  L_j=A_j-floor(jA/K), with periodic extension, and choose j with
  L_j=R=max L. For S_t=floor((j+t)A/K)-floor(jA/K) set
  W_t=3^(K-1-t)2^S_t/Delta. Then
  x_j=sum_(t=0)^(K-1) W_t 2^(L_(j+t)-R) and 0<W_t<2/(3d).
  For any integer r>=0 let H_r retain just the summands with
  L_(j+t)>=R-r. Then 0<=x_j-H_r<K/(3d2^r), with positive
  difference exactly when some term is omitted. If this upper
  bound is below one and the tail is nonempty, an ordinary source
  has at most the single candidate integer floor(H_r)+1 at phase j.
status: proved
tier: 0
depends_on: []
created: 2026-10-27T00:00:00Z
updated: 2026-10-27T09:30:06Z
---

# theory/g0_cycles/L2436_top_clock_forcing_tail

[[theory/g0_cycles/_index|..]]

[[theory/g0_cycles/L2436_top_clock_forcing_tail/_proof|_proof]]: Positive Green weights bound the omitted forcing and select at most one ordinary integer; deep words distinguish tail and residue tests.

***

**Standing.** Author-recorded, tier 0. The [proof](_proof.md) retains
a strictly bounded positive tail. H_r is not declared to be the
coordinate of another integer cycle, and no forcing term is deleted
from the source equations. The statement has no gcd or small-defect
hypothesis and does not bound the complete language.

**How to verify.** Read the proof and run, from the repository root,
`uv run --no-sync python wiki/research/g0_cycles/integer_return_cells/evidence/main.py`.
The exact replay includes a range-9126 word, noncoprime and larger-defect
words, and the ordinary 3x-1 and 5x+1 controls.

## Roadmap

The tail estimate is proved. Combining its unique candidate with
[[theory/g0_cycles/L2435_integer_cell_closure/_index|L2435's complete inverse cells]]
can strengthen a finite test, but a uniform cyclic nonresonance argument
remains open in the
[[research/g0_cycles/integer_return_cells/_index|return-cell sketch]].
