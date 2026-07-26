#!/usr/bin/env python3
"""V8 original attack on L88 (shunt-ray realization).

Independent of the filed evidence's methods:

A. CLOSED-FORM COUNT vs census: n(x) at any x computed by explicit
   summation formulas (spine term + per-ray log terms), cross-checked
   against an independently generated, deduplicated event census --
   to 2^45 (beyond the evidence's 2^40), both signs. Verifies the
   full-mode event pins 399/418 at 2^40 independently (closing the
   quick-mode census-integrity gap found by my mutation m4).
B. COUNT-BOUND STRESS at every event to 2^45: exact rational forms
   n <= (log2 x + 1)^2 (via (floor+1)^2 sufficient form) for x >= 8
   and 8 n >= (floor(log2 x) + 1)^2 for x >= 2^10; plus the
   real-x bridge: consecutive event ratio <= 2 for x >= 8 (so the
   statement's all-real-x bounds follow from event checks).
C. (viii)-VIOLATION SWEEP: enumerate ALL class-0 events to 2^30 and
   verify (i) the minimum positive gap between distinct class-0
   sizes is exactly 1 (the forced collision), (ii) a distance-1 pair
   exists at EVERY consecutive same-parity shunt-index pair in
   range, (iii) no OTHER sub-3 gap shape exists that the proof
   doesn't predict (all gaps < 3 are exactly the predicted
   D_(i,2)/D_(i+2,0) collisions).
D. CAP TIGHTNESS: exact max n(x)/x over all events to 2^45 equals
   6/31 (+1) / 9/34 (-1) -- recomputed with a different traversal.

Exit 0 iff the attack fails to kill.
"""

import sys
from fractions import Fraction


def shunt_d0(i, eps):
    return Fraction(2 ** (i + 4) - eps, 3)


def gen_events(eps, bound):
    """(size, class) census, independent traversal: i-major order,
    explicit dedupe via set of exact Fractions."""
    sizes = set()
    out = []
    i = 0
    while Fraction(2 ** (i + 3)) <= bound:
        s = Fraction(2 ** (i + 3))
        assert s not in sizes
        sizes.add(s)
        out.append((s, pow(2, i, 3)))
        i += 1
    imax = i + 6
    start = 1 if eps == +1 else 0
    for si in range(start, imax, 2):
        d0 = shunt_d0(si, eps)
        j = 0
        while d0 * (1 << j) <= bound:
            s = d0 * (1 << j)
            assert s not in sizes, f"collision in census at {s}"
            sizes.add(s)
            out.append((s, 0))
            j += 1
    out.sort()
    return out


def closed_form_n(x, eps):
    """n(x) by formulas: spine floor(log2 x) - 2 for x >= 8 (indices
    i with 2^(i+3) <= x), plus per-ray floor(log2(x/d0)) + 1."""
    n = 0
    i = 0
    while Fraction(2 ** (i + 3)) <= x:
        n += 1
        i += 1
    si = 1 if eps == +1 else 0
    while shunt_d0(si, eps) <= x:
        q = x / shunt_d0(si, eps)
        m = 0
        while Fraction(2 ** (m + 1)) <= q:
            m += 1
        n += m + 1
        si += 2
    return n


def floor_log2(x):
    m = 0
    while 2 ** (m + 1) <= x:
        m += 1
    return m


def main():
    ok = True
    B45, B40, B30 = Fraction(2 ** 45), Fraction(2 ** 40), Fraction(2 ** 30)
    for eps in (+1, -1):
        ev = gen_events(eps, B45)
        # pins at 2^40 (independent of filed evidence)
        pin = sum(1 for s, _ in ev if s <= B40)
        want = 399 if eps == +1 else 418
        print(f"[A] eps={eps:+d}: census to 2^45 = {len(ev)} events; "
              f"pin at 2^40 = {pin} (want {want})")
        ok &= pin == want
        # closed form vs census at every event + count-bound stress
        best, best_x = Fraction(0), None
        prev = None
        bridge_ok = True
        for idx, (x, _c) in enumerate(ev):
            n = idx + 1
            cf = closed_form_n(x, eps)
            if cf != n:
                print(f"[A] CLOSED FORM MISMATCH at x={x}: {cf} != {n}")
                ok = False
                break
            m = floor_log2(x)
            if x >= 8 and n > (m + 1) ** 2:
                print(f"[B] UPPER FAILS at x={x}")
                ok = False
            if x >= 2 ** 10 and 8 * n < (m + 1) ** 2:
                print(f"[B] LOWER FAILS at x={x}, n={n}")
                ok = False
            if prev is not None and prev >= 8 and x / prev > 2:
                bridge_ok = False
                print(f"[B] BRIDGE GAP > 2 between {prev} and {x}")
            prev = x
            r = Fraction(n) / x
            if r > best:
                best, best_x = r, x
        want_r = Fraction(6, 31) if eps == +1 else Fraction(9, 34)
        want_x = Fraction(31, 3) if eps == +1 else Fraction(34, 3)
        print(f"[B] eps={eps:+d}: bounds hold at all events; "
              f"bridge<=2: {bridge_ok}")
        print(f"[D] eps={eps:+d}: max n/x = {best} at x={best_x} "
              f"(want {want_r} at {want_x})")
        ok &= bridge_ok and best == want_r and best_x == want_x
        # C: class-0 gap sweep to 2^30
        zeros = sorted(s for s, c in ev if c == 0 and s <= B30)
        gaps = [(zeros[k + 1] - zeros[k], zeros[k], zeros[k + 1])
                for k in range(len(zeros) - 1)]
        sub3 = [(g, a, b) for g, a, b in gaps if g < 3]
        min_gap = min(g for g, _, _ in gaps)
        # predicted collisions: |D_(i,2) - D_(i+2,0)| = 1
        predicted = set()
        si = 1 if eps == +1 else 0
        while shunt_d0(si + 2, eps) * 1 <= B30:
            a, b = shunt_d0(si, eps) * 4, shunt_d0(si + 2, eps)
            lo, hi = min(a, b), max(a, b)
            # a forced collision at gap 1 stays sub-3 at dyadic
            # multiples x1 and x2 only (the gap scales with the
            # multiple), so those are the predicted sub-3 pairs
            for mult in (1, 2):
                if hi * mult <= B30:
                    predicted.add((lo * mult, hi * mult))
            si += 2
        actual = {(min(a, b), max(a, b)) for _g, a, b in sub3}
        every_pair = all(
            (min(a, b), max(a, b)) in actual for a, b in predicted)
        only_predicted = actual == predicted
        print(f"[C] eps={eps:+d}: {len(zeros)} class-0 events to 2^30; "
              f"min gap = {min_gap}; sub-3 gaps = {len(sub3)}; "
              f"all predicted collisions present: {every_pair}; "
              f"no unpredicted sub-3 gaps: {only_predicted}")
        ok &= min_gap == 1 and every_pair and only_predicted
    print("ATTACK SURVIVED (claim holds)" if ok
          else "ATTACK KILLED SOMETHING")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
