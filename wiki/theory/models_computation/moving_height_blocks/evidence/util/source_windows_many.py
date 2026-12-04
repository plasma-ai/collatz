"""Fixed-count native source covers with exact integer height guards."""
from fractions import Fraction
from .blocks import B, require
from .source_windows import eta, ceildiv, least_count

def windows_many(z, U, h, J, d=3, c=1):
    require(J >= 1, 'Failed: J >= 1')
    lo, hi = (max(3, (1 << h) + 1), min(z, U, (1 << h + 1) - 1))
    if hi < lo:
        return []
    K = h + 1
    L, Lz = (least_count(lo, d), least_count(z, d))
    caps = [K]
    for _ in range(J - 1):
        caps.append((d ** caps[-1] - 2).bit_length())
    base = [L] * (J - 1) + [Lz]
    if any((a > b for a, b in zip(base, caps))):
        return []
    tables = []
    before = 0
    for i in range(J):
        table = []
        for s in range(base[i], caps[i] + 1):
            total = before
            count = s
            for _ in range(J - i):
                total += count
                count = (d ** count - 2).bit_length()
            table.append((s, total))
        tables.append(table)
        before += caps[i]
    rows = []
    for T in range(sum(base), sum(caps) + 1):
        mins = []
        for table in tables:
            s = next((s for s, m in table if m >= T), None)
            if s is None:
                break
            mins.append(s)
        if len(mins) < J:
            continue
        bound = Fraction(1)
        for t in mins:
            bound *= 1 + c * eta(h, t, d)
        D = d ** T
        Amin = K + sum((max(K, t) for t in mins[1:]))
        upper = Fraction(D * hi, z) * (bound if c == 1 else 1)
        Amax = (upper.numerator // upper.denominator).bit_length() - 1
        for A in range(Amin, Amax + 1):
            N = z << A
            if c == 1:
                low = ceildiv(N * bound.denominator, D * bound.numerator)
                high = (N - 1) // D
            else:
                low = N // D + 1
                high = N * bound.denominator // (D * bound.numerator)
            low, high = (max(lo, low), min(hi, high))
            low += 1 - low % 2
            high -= 1 - high % 2
            if low <= high:
                rows.append(dict(h=h, T=T, A=A, lo=low, hi=high, candidates=(high - low) // 2 + 1))
    return rows

def verify_small(bits, J):
    out = []
    for d, c in ((3, 1), (3, -1), (5, 1)):
        cases = {}
        for x in range(3, 1 << bits, 2):
            n = x
            for _ in range(J):
                n = B(n, d, c)
                if n < x:
                    break
            else:
                cases.setdefault((n, x.bit_length() - 1), []).append(x)
        recovered = 0
        for (z, h), xs in cases.items():
            ws = windows_many(z, (1 << bits) - 1, h, J, d, c)
            cand = {x for r in ws for x in range(r['lo'], r['hi'] + 1, 2)}
            require(all((x in cand for x in xs)), (d, c, z, h, xs))
            got = []
            for x in sorted(cand):
                n = x
                for _ in range(J):
                    n = B(n, d, c)
                    if n < x:
                        break
                else:
                    if n == z:
                        got.append(x)
            require(got == xs, (d, c, z, h, got, xs))
            recovered += len(got)
        out.append(dict(d=d, c=c, J=J, bound=1 << bits, recovered=recovered))
    return out
