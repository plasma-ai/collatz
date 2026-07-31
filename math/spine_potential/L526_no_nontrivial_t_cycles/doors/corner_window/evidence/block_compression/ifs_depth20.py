"""Lemma D hardened: the comb family with a depth-20 all-odd first block.

The door's shallow class is defined at all-odd prefix depth 20, so a family the
certificate must cover should extend that prefix.  Fixing block 1 at
(k_1, e_1) = (20, e) makes the residual set the affine image
(1/3)(c_20 + r_{(20,e)} V) of the same attractor V = I, still a full interval.
"""
import sys

from decimal import Decimal, localcontext

K, A, XSTAR = 205632218873398596256, 325919355854421968365, 17233559145553948757361
ALPHABET = ((5, 1), (5, 2), (6, 1), (6, 2))

with localcontext() as ctx:
    ctx.prec = 60
    LN2 = Decimal(2).ln()
    LOG2_3 = Decimal(3).ln() / LN2
    LAM = LOG2_3 - 1
    DELTA = ((Decimal(A) - Decimal(K) * LOG2_3) * LN2).exp() - 1
    GAP, BAND_TOP = 4 * DELTA, Decimal(XSTAR + 1) * DELTA
    tp = lambda x: (x * LN2).exp()
    maps = [(3 * (1 - (Decimal(2) / 3) ** k), tp(-(LAM * k - e))) for k, e in ALPHABET]
    lo = min(c / (1 - r) for c, r in maps)
    hi = max(c / (1 - r) for c, r in maps)
    for _ in range(200):
        lo, hi = min(c + r * lo for c, r in maps), max(c + r * hi for c, r in maps)
    print(f"attractor hull I = [{lo:.12f}, {hi:.12f}]  (V = I, proved by covering)")
    print(f"band top H0 = {BAND_TOP:.12f}, 4*delta = {GAP:.6E}")
    # quoted page rows (the depth-20 hardening figures, at the page's own
    # precision); a run that cannot reproduce them exits nonzero -- the rows
    # are exit-determining
    QUOTED = {20: ("68.0938", 4), 21: ("68.51", 2), 22: ("68.92", 2)}
    failures = []
    for k1 in (20, 21, 22):
        c1 = 3 * (1 - (Decimal(2) / 3) ** k1)
        best = None
        for e1 in range(1, int(LAM * k1) + 1):
            r1 = tp(-(LAM * k1 - e1))
            left, right = (c1 + r1 * lo) / 3, (c1 + r1 * hi) / 3
            if left <= 1 or right > BAND_TOP:
                continue
            cells = int((min(right, BAND_TOP) - left) / GAP)
            log2 = Decimal(cells).ln() / LN2
            if best is None or cells > best[0]:
                best = (cells, e1, left, right, log2)
        if best:
            cells, e1, left, right, log2 = best
            print(f"  k_1={k1}, best e_1={e1}: residual interval "
                  f"[{left:.12f}, {right:.12f}] -> N_occ >= {cells} = 2^{log2:.4f}"
                  f"  => leaves >= 2^{(Decimal(cells // 2).ln() / LN2):.4f}"
                  f"  (door ceiling 2^64.44)")
            want, dp = QUOTED[k1]
            if f"{log2:.{dp}f}" != want:
                failures.append(f"k_1={k1}: 2^{log2:.{dp}f} != quoted 2^{want}")
        else:
            failures.append(f"k_1={k1}: no e_1 keeps the interval inside the band")
            print(f"  k_1={k1}: no e_1 keeps the whole interval inside the band")
    print(f"IFS DEPTH20 {'PASS' if not failures else 'FAIL'}: {len(failures)} failures")
    for f in failures:
        print(f"  {f}")
    sys.exit(1 if failures else 0)
