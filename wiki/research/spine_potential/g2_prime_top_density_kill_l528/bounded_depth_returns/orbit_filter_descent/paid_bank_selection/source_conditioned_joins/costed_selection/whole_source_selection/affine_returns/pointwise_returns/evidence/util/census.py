"""Complete finite same-clock half-return test until either orbit reaches 1/2.

Every tested pair uses its actual unchanged positive originals. The domain
allows source descent; min_x records which hits were before any descent.
No conclusion about infinite ordinary sources is inferred.
"""
from fractions import Fraction
import numpy as np


def step(x):
    return (3*x+1)//2 if x % 2 else x//2


def word(n, length):
    bits = []
    for _ in range(length):
        bits.append(str(n % 2))
        n = step(n)
    return "".join(bits), n


def run(limit=200000, radius=7):
    rows = []
    best = None
    count = high = clean_high = starts = maximum = 0
    longest = 0
    for low in range(3, limit + 1, 40000):
        ns = np.arange(low, min(low+40000, limit+1), 2, dtype=np.int64)
        for c in range(-radius, radius+1):
            if c % 2 == 0:
                continue
            ms = (ns-c)//2
            ok = (ms > 2) & (ms < ns)
            n, m = ns[ok], ms[ok]
            x, y = n.copy(), m.copy()
            height, min_x = m.copy(), n.copy()
            delta = np.zeros(len(n), dtype=np.int64)
            starts += len(n)
            ell = 0
            while len(x):
                upper = max(int(x.max()), int(y.max()))
                maximum = max(maximum, upper)
                if 3*upper+1 >= 2**63:
                    raise ArithmeticError("possible int64 overflow")
                bx, by = x % 2, y % 2
                delta += by-bx
                x = np.where(bx != 0, (3*x+1)//2, x//2)
                y = np.where(by != 0, (3*y+1)//2, y//2)
                ell += 1
                if ell > 2000:
                    raise ArithmeticError("unfinished finite domain, not a nonpayment result")
                min_x = np.minimum(min_x, x)
                height = np.minimum(height, np.minimum(x,y))
                cp = x-2*y
                take = (cp != 0) & (np.abs(cp) <= radius) & (delta != 0)
                for index in np.flatnonzero(take):
                    count += 1
                    h, end_c = int(height[index]), int(cp[index])
                    rr = max(abs(c), abs(end_c))
                    ratio = Fraction(h,rr)
                    if h > 2*rr:
                        high += 1
                        clean_high += int(min_x[index] >= n[index])
                    if best is None or ratio > Fraction(best["relative_height"]):
                        original, output = int(n[index]), int(m[index])
                        u, xx = word(original, ell)
                        v, yy = word(output, ell)
                        if (xx, yy) != (int(x[index]), int(y[index])):
                            raise ArithmeticError("literal replay mismatch")
                        best = dict(n=original, m=output, c=c, cp=end_c, L=ell,
                                    x=xx, y=yy, H=h, R=rr,
                                    relative_height=str(ratio),
                                    min_source=int(min_x[index]),
                                    before_descent=bool(min_x[index] >= original),
                                    A_input=u.count('1'), A_output=v.count('1'), u=u,v=v)
                        rows.append(best)
                ok = (x > 2) & (y > 2)
                n,m,x,y,height,min_x,delta = [a[ok] for a in
                                            (n,m,x,y,height,min_x,delta)]
            longest = max(longest, ell)
    report = dict(limit=limit,radius=radius, starts=starts, exceptional_hits=count,
                  high_hits=high, clean_high_hits=clean_high, best=best,
                  height_records=rows, longest=longest, maximum=maximum)
    return report
