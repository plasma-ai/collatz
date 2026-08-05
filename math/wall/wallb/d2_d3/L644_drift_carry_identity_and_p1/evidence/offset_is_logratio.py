#!/usr/bin/env python3
"""L644 addendum (L): the offset IS the log-ratio, and the probe it hands over.

Claim (L):  at every margin event,

    2^(d_j) h  =  3^(j+1) * (1 + delta),      delta = (zeta_j + m_j)/(3*2^t),

so  d_j = log2(3^(j+1)/h) + log2(1+delta)  with |delta| < 2*zeta_j/(3*2^t).
The offset is therefore not a carry statistic at all: it is the binary
logarithm of the ratio 3^(j+1)/h, pinned to an integer.  Both known families
read off immediately:

    plus  (3^(t+3)+5)/16  at j = t+2   ->  h = (3^(j+1)+5)/16,  d = 4
    twin  (9^(k+2)-1)/8   at j = 2k+3  ->  h = (3^(j+1)-1)/8,   d = 3

and the door's in-window condition d <= 2 reads: h >= 3^(j+1)/4 -- i.e. a head
of the shape (3^(j+1)+r)/2^d with d <= 2 and r small.  PROBE: sweep exactly
that shape.

Part 1 asserts the identity at every event of the exhaustive 2^14 domain.
Part 2 is the probe: every h = (3^(j+1)+r)/2^dd with dd in {0,1,2}, |r| <= R,
tested for a first mismatch with offset <= 2.  Reports; asserts nothing about
absence.
"""

from __future__ import annotations

import argparse
import json
from fractions import Fraction

from independent_l1 import first_event, margin, up


def check_identity(bits: int) -> dict:
    """Assert 2^d h - 3^(j+1) = 3^j (zeta_j + m_j) / 2^t at every event."""
    n = 0
    worst = Fraction(0)
    for h in range(2, 1 << bits):
        if h % 3 == 0:
            continue
        for ell in (1, 2):
            r = first_event(h, ell, 1)
            if r is None or r.get("degenerate"):
                continue
            j, t, d = r["epoch"], r["t"], r["offset"]
            zeta = Fraction(r["zeta"])
            m = r["margin"]
            lhs = Fraction((1 << d) * h - 3 ** (j + 1))
            rhs = Fraction(3 ** j) * (zeta + m) / Fraction(1 << t)
            assert lhs == rhs, (h, ell, j, lhs, rhs)
            assert abs(lhs) >= 1
            rel = abs(Fraction((1 << d) * h, 3 ** (j + 1)) - 1)
            worst = max(worst, rel)
            n += 1
    return {"events_checked": n, "worst_relative_offset_error": str(worst),
            "worst_float": float(worst)}


def probe(jmax: int, R: int) -> dict:
    """Heads of the shape (3^(j+1)+r)/2^dd, dd <= 2: the in-window shape."""
    hits, tested = [], 0
    for j in range(2, jmax + 1):
        P = 3 ** (j + 1)
        for dd in (0, 1, 2):
            den = 1 << dd
            for rr in range(-R, R + 1):
                num = P + rr
                if num <= 0 or num % den:
                    continue
                h = num // den
                if h < 2 or h % 3 == 0 or h % 2 == 0:
                    continue
                tested += 1
                # walk with the d>=3 early exit: d = j'+D-b+2 is non-decreasing
                b = h.bit_length()
                x, y = h, h << 2
                jj, S, D = 0, 0, 0
                while True:
                    if x < 2 or y < 2:
                        break
                    mx, my = margin(x), margin(y)
                    if (mx <= 0) != (my <= 0):
                        off = jj + D - b + 2
                        if off <= 2:
                            hits.append({"j_target": j, "dd": dd, "r": rr,
                                         "head": h, "epoch": jj, "offset": off,
                                         "margin": mx, "bits": b})
                        break
                    D += int(mx <= 0)
                    if jj + D - b + 2 >= 3:
                        break
                    a, x = up(x, 1)
                    _, y = up(y, 1)
                    S += a
                    jj += 1
    return {"tested": tested, "jmax": jmax, "R": R, "hits": hits}


def main() -> int:
    p = argparse.ArgumentParser()
    p.add_argument("--bits", type=int, default=14)
    p.add_argument("--jmax", type=int, default=60)
    p.add_argument("--R", type=int, default=600)
    p.add_argument("--output", default="output/offset_is_logratio.json")
    args = p.parse_args()

    ident = check_identity(args.bits)
    print(f"(L) IDENTITY: 2^d h - 3^(j+1) = 3^j (zeta_j + m_j)/2^t")
    print(f"  asserted at all {ident['events_checked']} events, heads < 2^"
          f"{args.bits}, l in 1,2: PASS")
    print(f"  worst |2^d h / 3^(j+1) - 1| over those events: "
          f"{ident['worst_float']:.3e}  (so d = round(log2(3^(j+1)/h)) always)")

    pr = probe(args.jmax, args.R)
    print(f"PROBE of the in-window shape h = (3^(j+1)+r)/2^dd, dd in 0,1,2, "
          f"|r| <= {args.R}, j <= {args.jmax}")
    print(f"  {pr['tested']} legal-shape heads tested "
          f"(largest ~3^{args.jmax+1} ~ 2^{int((args.jmax+1)*1.585)})")
    print(f"  heads with a first mismatch at offset <= 2: {len(pr['hits'])}")
    for hh in pr["hits"][:10]:
        print("   ", hh)
    with open(args.output, "w") as fh:
        json.dump({"identity": ident, "probe": pr}, fh, indent=1)
    print("  output=", args.output, sep="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
