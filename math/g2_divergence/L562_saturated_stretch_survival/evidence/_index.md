---
name: g2_divergence/L562_saturated_stretch_survival/evidence
desc: |
  Deterministic exact-integer corroboration of L562 on every odd
  00-free input below 2^18 in quick mode and below 2^22 in full
  mode, including the exceptional a=1 sign-site, re-entry,
  consecutive-run, total-count fence, and boundary witnesses.
tags: []
sources: []
created: 2026-07-27T00:00:00Z
updated: 2026-07-27T17:44:59Z
---

# g2_divergence/L562_saturated_stretch_survival/evidence

[[g2_divergence/L562_saturated_stretch_survival/_index|..]]

[[g2_divergence/L562_saturated_stretch_survival/evidence/main.py|main.py]]:
Deterministic exact-integer legs for the seam, both sides of the dichotomy,
the two valuation branches, re-entry, the consecutive-run, boundary, and
total-count fences, and the pinned grid counts, in quick and full modes.

[[g2_divergence/L562_saturated_stretch_survival/evidence/verify/_index|verify/]]: Independent generative attack on the whole L562 survival row: words built
from block lengths and cross-tallied against a transfer-matrix recurrence,
the seam as an XNOR mask identity, both branch families out to ~2^120, and
the short and long displayed fences recomputed arrow by arrow.

***

`main.py` uses exact Python integers and no third-party packages, randomness,
floating point, stored outputs, or network access.  Exit status zero means that
every named leg passed; a discrepancy names its leg and witness and exits
nonzero.

## Modes and declared domains

- `python3 evidence/main.py --quick` exhausts every odd \(00\)-free
  \(x\) with \(3\le x<2^{18}\).  The pinned counts are 6,763 inputs and
  89 surviving shapes.  Expected runtime is under one second.
- `python3 evidence/main.py --full` exhausts every odd \(00\)-free
  \(x\) with \(3\le x<2^{22}\).  The pinned counts are 46,366 inputs and
  131 surviving shapes.  Expected runtime is under five seconds.
- `python3 evidence/main.py` is identical to `--full`.

Both modes also execute the named examples even when an example lies outside
the grid currently being enumerated.

## Legs

1. **`seam`.** For every grid input, the checker constructs every predicted
   digit of \(3x+1\) from adjacent input digits and compares the resulting
   integer with \(3x+1\).  It separately requires the formula to fail at the
   nonsaturated word \(9=1001_2\): the positional formula predicts \(36\),
   whereas \(3\cdot9+1=28\).
2. **`dichotomy`.** On every grid input it parses all one-blocks and checks
   both directions of
   \[
     S(x)\text{ is \(00\)-free}
       \quad\Longleftrightarrow\quad
     a_1=\cdots=a_m=1.
   \]
   A nonsurviving word with a \(00\)-free image, or a surviving word whose
   image contains \(00\), makes this leg fail.
3. **`branch_a_ge_2`.** Every surviving grid input with \(a\ge2\) is checked
   against the factorization, valuation, normalized image, and exact output
   word `10` followed by \(a-1\) ones.  A separate constructed family checks
   directly that the normalized image is independent of \(m\) (while the
   valuation changes as \(2m+1\)).
4. **`branch_a_eq_1`.** Every surviving \(a=1\) grid input is checked against
   \(x=(2^{2m+2}-1)/3\), \(3x+1=2^{2m+2}\),
   \(v_2(3x+1)=2m+2\), and \(S(x)=1\).  The code explicitly requires
   \(v_2(3x+1)\ne2m+1\).  It also pins \(5,21,85,341\) and valuations
   \(4,6,8,10\), so the false unrestricted formula is tested rather than
   merely bypassed.
5. **`reentry`.** For each surviving grid point \(x>1\), the checker requires
   that \(S(x)\) have the saturated shape **and exceed \(1\)** exactly when
   \(a=2\), and then requires \(S(x)=5\).  The bold qualification distinguishes
   non-boundary re-entry from the natural saturated word \(1=1^1(01)^0\).
6. **`stretch` and `stretch_00_free`.** Whenever a saturated grid point has a
   non-boundary saturated image, the next image is required to be \(1\).
   The tight pairs \(13\mathbin{\to}5\) and \(53\mathbin{\to}5\) are pinned.
   The checker also rules out three consecutive \(00\)-free points exceeding
   \(1\) starting at every grid point, which tests the proof's robustness rider.
   Finally it checks \(5\to1\to1\to1\), that \(1\) has the saturated word
   shape, and that requiring only the initial point to exceed \(1\) is false.
7. **`fence_total_count`.** The exact stretch
   \(7\to11\to17\to13\to5\) is required to contain precisely the three
   saturated points \(7,13,5\), with maximum consecutive run two.  The
   stretch from \(1819\) through \(5\) is required to contain precisely
   \(2047,127,29,13,5\) as its five saturated points, again with maximum
   consecutive run two.  Thus this leg asserts a consecutive bound and
   simultaneously refutes a total-count reading.
8. **`counts`.** Mode-specific totals, branch totals, re-entry totals, and
   the observed maximum \(00\)-free run are pinned, so silently skipping part
   of a grid changes the expected record.

Named bite points make the legs concrete: \(13\mapsto5\) is a surviving
dichotomy and \(a\ge2\) image instance; \(11\mapsto17=10001_2\) is a
nonsurviving instance; \(3\mapsto5\) and \(7\mapsto11\) distinguish re-entry
at \(a=2\) from failure at \(a=3\); \(5\) kills the false unrestricted
valuation; \(13\mapsto5\mapsto1\) kills a three-point non-boundary run; \(9\)
kills the seam without \(00\)-freeness; and the two displayed fence stretches
kill a total-count interpretation.  Altering the corresponding conclusion at
any one of these inputs makes its named leg fail.

## Scope

These runs are exhaustive only on their displayed finite domains.  They cannot
prove the universal dichotomy, the formulas at arbitrary bit length, or a
global orbit assertion.  The elementary argument in `_proof.md`, not the
finite run, carries those quantifiers.  Neither mode tests or asserts orbit
termination, descent, or divergence.
