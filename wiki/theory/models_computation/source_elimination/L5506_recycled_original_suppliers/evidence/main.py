"""Exact author checks; finite panels supplement the owning proof."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from fractions import Fraction
from pathlib import Path
import json

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)

def require(ok, label):
    if not CHECKER.check(label, bool(ok)):
        raise RuntimeError(label)

def rho(x):
    require(x > 0, 'x > 0')
    x //= x & -x
    y, d = (x + 1, 1)
    while y % 3 == 0:
        y //= 3
        d *= 2
    return y * d

def step(x):
    return (3 * x + 1) // 2 if x % 2 else x // 2

def native(x, w):
    out = [x]
    for a in w:
        require((x % 2 == 1) == (a == 'O'), "(x % 2 == 1) == (a == 'O')")
        x = step(x)
        require(x > 0, 'x > 0')
        out.append(x)
    return out

def exact_growth_families():
    rows = []
    K0, X0, DX = (805175, 2845774708859980, 3 ** 33)
    prefix = 'OOE' * 12 + 'EOEO' + 'O' * 6 + 'EOEOEOEEO' + 'EOEO' + 'OOO' + 'EO'
    for r in (14, 24, 64, 80, 100, 160, 256):
        H, A = (3 * r, 2 * r + 2)
        vc = 155 * pow(3, -A, 256) % 256
        modulus = 2 ** (H + 17)
        j0 = (2 ** (H + 9) * vc - 3 ** 8 * X0 + 885) * pow(3 ** 41, -1, modulus) % modulus
        for lift in (0, 1, 3):
            j = j0 + lift * modulus
            K, X = (K0 + 3 * 2 ** 19 * j, X0 + DX * j)
            v = (3 ** 8 * X - 885) // 2 ** (H + 9)
            n, Y = (2 ** 36 * K - 5, 3 ** A * v)
            m = 2 * 3 ** (A - 1) * v - 1
            ns = native(n, prefix + 'OEO' * r + 'EEOEEEO')
            ms = native(m, 'OEOEEOEE')
            R = rho(n)
            require(R == n + 1, 'R == n + 1')
            require(min(map(rho, ns)) == R, 'min(map(rho, ns)) == R')
            require(rho(m) < R and ns[-1] == ms[-1] == (9 * Y + 13) // 128, 'rho(m) < R and ns[-1] == ms[-1] == (9 * Y + 13) // 128')
            require(F(ns[-1], R) > F(3 ** (2 * r + 44), 2 ** (3 * r + 71)), 'F(ns[-1], R) > F(3 ** (2 * r + 44), 2 ** (3 * r + 71))')
            rows.append(dict(r=r, lift=lift, n=n, R=R, m=m, companion_rank=rho(m), meeting=ns[-1], source_clock=len(ns) - 1, companion_clock=8, growth_floor=ns[-1] // R))
    return rows

def rational_word(x, limit=3000):
    """Native forward word until -1, positive, zero, repeated rational or cap."""
    seen = set()
    w = []
    for _ in range(limit):
        if x == -1:
            return ('minus_one', ''.join(w), x)
        if x >= 0:
            return ('nonnegative', ''.join(w), x)
        if x in seen:
            return ('cycle', ''.join(w), x)
        seen.add(x)
        odd = x.numerator % 2
        w.append('O' if odd else 'E')
        x = (3 * x + 1) / 2 if odd else x / 2
    return ('cap', ''.join(w), x)

def controls():
    for a, b, cycle in [(3, -1, [5, 7, 10]), (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]), (5, 1, [13, 33, 83, 208, 104, 52, 26]), (5, 1, [17, 43, 108, 54, 27, 68, 34])]:
        native_images = [(a * x + b) // 2 if x % 2 else x // 2 for x in cycle]
        require(native_images == cycle[1:] + cycle[:1], 'native_images == cycle[1:] + cycle[:1]')
        mass = sum((F(1, (x + 1) ** 2) for x in cycle))
        require(mass > 0, 'mass > 0')
        require((a * 3 + b) // 2 % 2 == 0, '(a * 3 + b) // 2 % 2 == 0')

TAIL='EOOEOOOOOEOOOOEOEEEOOEOOOOEOOEEEE'
PERIOD='OOEOEOOOE'
PREFIX='OOE'*12+'EOEO'+'O'*6+'EOEOEOEEO'+'EOEO'+'OOO'+'EO'

def head_compile(C, k, b, q):
    """Same defect q=2h+6-o; return a certified short head if bounds hold."""
    require(C in (5, 7, 10) and b in (0, 1, 2), 'C in (5, 7, 10) and b in (0, 1, 2)')
    if q % 2 == 0:
        h = (q - 4) // 2
        a = 3 * h - k - b
        if a < 7:
            return None
        s = next((s for s in range(1, 7) if (C * 2 ** a + 3 + 2 ** s) % 9 == 0))
        positions = [0, s]
    else:
        h = (q - 5) // 2
        a = 3 * h - k - b
        if a >= 1 and (C * 2 ** a + 1) % 3 == 0:
            positions = [0]
        else:
            h += 1
            a = 3 * h - k - b
            if a < 20:
                return None
            t = next((t for t in range(2, 20) if (C * 2 ** a + 9 + 3 * 2 + 2 ** t) % 27 == 0))
            positions = [0, 1, t]
    w = ''.join(('O' if i in positions else 'E' for i in range(a)))
    o = len(positions)
    cw = sum((3 ** (o - i - 1) * 2 ** s for i, s in enumerate(positions)))
    B = (2 ** a * C + cw) // 3 ** o
    require(3 ** o * B == 2 ** a * C + cw, '3 ** o * B == 2 ** a * C + cw')
    require(B > 0 and B % 2, 'B > 0 and B % 2')
    require(len(w) == a and w.count('O') == o and (2 * h + 6 - o == q), "len(w) == a and w.count('O') == o and (2 * h + 6 - o == q)")
    require(3 * h - k - a == b, '3 * h - k - a == b')
    z = B
    for letter in w:
        require((z % 2 == 1) == (letter == 'O'), "(z % 2 == 1) == (letter == 'O')")
        z = (3 * z - 1) // 2 if letter == 'O' else z // 2
        require(z > 0, 'z > 0')
    require(z == C, 'z == C')
    return dict(C=C, k=k, b=b, q=q, h=h, a=a, o=o, B=B, word=w)

def compiler_checks():
    count = 0
    for C in (5, 7, 10):
        for k in range(0, 41):
            for b in (0, 1, 2):
                for q in range(1, 101):
                    row = head_compile(C, k, b, q)
                    count += row is not None
    ex1 = head_compile(7, 8, 0, 19)
    ex2 = head_compile(7, 5, 0, 13)
    require(ex1['B'] == 19115 and ex1['word'] == 'O' + 'E' * 12, "ex1['B'] == 19115 and ex1['word'] == 'O' + 'E' * 12")
    require(ex2['B'] == 299 and ex2['word'] == 'O' + 'E' * 6, "ex2['B'] == 299 and ex2['word'] == 'O' + 'E' * 6")
    require(count == 28413, 'complete applicable integer-head grid')
    print('Certified head compiler checks:', count)
    print('Compressed original heads:', ex1, ex2)

def originals():
    K0, X0 = (805175, 2845774708859980)
    RC = 2 ** 64 + 51079351815574102148
    D, A, k, B = (217, 13103, 8, 19115)
    kap = F(-1229, D)
    require(D * (16 * kap + 151) == A, 'D * (16 * kap + 151) == A')
    status, nu, z = rational_word(F(A, 3 ** 19) - 7)
    require(status == 'minus_one' and nu == TAIL and (len(nu) == 33), "status == 'minus_one' and nu == TAIL and (len(nu) == 33)")
    require(nu.count('O') == 20 and nu.count('E') == 13, "nu.count('O') == 20 and nu.count('E') == 13")
    z = kap
    centers = []
    for letter in PERIOD:
        centers.append(z)
        require((z.numerator % 2 == 1) == (letter == 'O'), "(z.numerator % 2 == 1) == (letter == 'O')")
        z = (3 * z + 1) / 2 if letter == 'O' else z / 2
    require(z == kap, 'z == kap')
    rows = []
    for r in (24, 25, 48, 80, 160):
        H, q = (3 * r, 2 * r + 6)
        den = D * 3 ** q
        beta = F(A, den)
        aH = (3 ** 7 * X0 - 295) * pow(2, -H - 9, 3 ** 40) % 3 ** 40
        cw = 'O' + 'E' * 12 + 'OEO' * (r - 7) + TAIL
        require(len(cw) == H + 25 and cw.count('E') == r + 18, "len(cw) == H + 25 and cw.count('E') == r + 18")
        require(cw.count('O') == 2 * r + 7, "cw.count('O') == 2 * r + 7")
        for L in (75, 76, 96, 160):
            mod2 = 2 ** (L + 1)
            vclass = (A * pow(den, -1, mod2) + 2 ** L) % mod2
            vp0 = vclass + mod2 * ((aH - vclass) * pow(mod2, -1, 3 ** 40) % 3 ** 40)
            for lift in (0, 1):
                vp = vp0 + lift * mod2 * 3 ** 40
                numerator = 2 ** (H + 9) * vp + 295 - 3 ** 7 * X0
                require(numerator % 3 ** 40 == 0, 'numerator % 3 ** 40 == 0')
                j = numerator // 3 ** 40
                require(j >= 0, 'j >= 0')
                n = 2 ** 36 * (K0 + 3 * 2 ** 19 * j) - 5
                R = rho(n)
                require(R == n + 1 == (3 * 2 ** (H + 64) * vp - RC) // 3 ** 40, 'R == n + 1 == (3 * 2 ** (H + 64) * vp - RC) // 3 ** 40')
                require(R > 3 * 2 ** H * vp, 'R > 3 * 2 ** H * vp')
                delta = F(vp) - beta
                require(delta > 0 and delta.numerator & -delta.numerator == 2 ** L, 'delta > 0 and delta.numerator & -delta.numerator == 2 ** L')
                m = D * 2 ** (H - k) * vp - B
                require(0 < rho(m) <= m + 1 < R, '0 < rho(m) <= m + 1 < R')
                M = H + L - k
                depth_numerator = D * 3 ** q * vp - A
                require(depth_numerator > 0 and depth_numerator % 2 ** L == 0, 'depth_numerator > 0 and depth_numerator % 2 ** L == 0')
                require(2 ** L <= depth_numerator < D * 3 ** q * vp <= 2 ** k * 3 ** q * vp, '2 ** L <= depth_numerator < D * 3 ** q * vp <= 2 ** k * 3 ** q * vp')
                require(M <= H + (3 ** q * vp).bit_length() - 1, 'M <= H + (3 ** q * vp).bit_length() - 1')
                sw = PREFIX + 'OEO' * r + 'EOOO'
                sw += (PERIOD * ((M - H - 4 + 8) // 9))[:M - H - 4]
                ns = native(n, sw)
                ms = native(m, cw + 'O' * (M - len(cw)))
                require(len(ns) - 1 == 64 + M and len(ms) - 1 == M, 'len(ns) - 1 == 64 + M and len(ms) - 1 == M')
                require(min(map(rho, ns)) == R, 'min(map(rho, ns)) == R')
                require(ns[64] == 27 * 2 ** H * vp - 7, 'ns[64] == 27 * 2 ** H * vp - 7')
                require(all((ns[64 + t] <= ms[t] for t in range(H + 67, M + 1))), 'all((ns[64 + t] <= ms[t] for t in range(H + 67, M + 1)))')
                for t in (H + 25, H + 67, M):
                    require(ms[t] == D * 3 ** (t - r - 18) * F(2 ** (H - k), 2 ** t) * delta - 1, 'ms[t] == D * 3 ** (t - r - 18) * F(2 ** (H - k), 2 ** t) * delta - 1')
                occ = Counter(ns[:64 + M])
                occ.subtract(ms[:M])
                bd = Counter(occ)
                for x, a in occ.items():
                    bd[step(x)] -= a
                expected = Counter({n: 1})
                expected[m] -= 1
                expected[ns[-1]] -= 1
                expected[ms[-1]] += 1
                require(+bd == +expected and -bd == -expected, '+bd == +expected and -bd == -expected')
                rows.append(dict(r=r, L=L, lift=lift, n=n, R=R, vp=vp, m=m, companion_rank=rho(m), comparison_start=H + 67, horizon=M, source_terminal=ns[-1], companion_terminal=ms[-1]))
    controls()
    require(len(rows) == 40, 'complete denominator217 original grid')
    print('Full original checks:', len(rows), 'all four control cycles retained')
    print('Center period:', [str(x) for x in centers])
    print('Prelude: O E^12 (OEO)^(r-7), then', TAIL)

def recycled_originals():
    """Full original labels, native paths, ranks and signed boundaries."""
    K0, X0 = (805175, 2845774708859980)
    C = 2 ** 64 + 51079351815574102148
    original_prefix = 'OOE' * 12 + 'EOEO' + 'O' * 6 + 'EOEOEOEEO' + 'EOEO' + 'OOO' + 'EO'
    head = 'OEOEOOOEOOEOEOOEEEOEEOOEE'
    tail = 'EOOEEOOOOOOOOOEEOEEOOEE'
    out = []
    for r in (24, 25, 48, 80, 160):
        H, q = (3 * r, 2 * r + 6)
        den = 17 * 3 ** q
        beta = F(919, den)
        aH = (3 ** 7 * X0 - 295) * pow(2, -H - 9, 3 ** 40) % 3 ** 40
        cw = head + 'OEO' * (r - 10) + tail
        require(len(cw) == H + 18 and cw.count('O') == 2 * r + 7, "len(cw) == H + 18 and cw.count('O') == 2 * r + 7")
        for L in (51, 52, 64, 96):
            mod2 = 2 ** (L + 1)
            vclass = (919 * pow(den, -1, mod2) + 2 ** L) % mod2
            vp0 = vclass + mod2 * ((aH - vclass) * pow(mod2, -1, 3 ** 40) % 3 ** 40)
            for lift in (0, 1):
                vp = vp0 + lift * mod2 * 3 ** 40
                numerator = 2 ** (H + 9) * vp + 295 - 3 ** 7 * X0
                require(numerator % 3 ** 40 == 0, 'numerator % 3 ** 40 == 0')
                j = numerator // 3 ** 40
                require(j >= 0, 'j >= 0')
                n = 2 ** 36 * (K0 + 3 * 2 ** 19 * j) - 5
                R = rho(n)
                require(R == n + 1 == (3 * 2 ** (H + 64) * vp - C) // 3 ** 40, 'R == n + 1 == (3 * 2 ** (H + 64) * vp - C) // 3 ** 40')
                delta = F(vp) - beta
                require(delta > 0 and delta.numerator & -delta.numerator == 2 ** L, 'delta > 0 and delta.numerator & -delta.numerator == 2 ** L')
                m = 17 * 2 ** (H - 5) * vp - 159
                require(rho(m) == m + 1 < R, 'rho(m) == m + 1 < R')
                M = H + L - 5
                sw = original_prefix + 'OEO' * r + 'EOOO'
                sw += ('OEOOOE' * ((M - H + 8) // 6))[:M - H - 4 + 5]
                ns = native(n, sw)
                ms = native(m, cw + 'O' * (M - len(cw)))
                require(min(map(rho, ns)) == R, 'min(map(rho, ns)) == R')
                require(ns[64] == 27 * 2 ** H * vp - 7, 'ns[64] == 27 * 2 ** H * vp - 7')
                require(all((ns[64 + t] <= ms[t] for t in range(H + 46, M + 1))), 'all((ns[64 + t] <= ms[t] for t in range(H + 46, M + 1)))')
                require(len(ms) - 1 == M, 'len(ms) - 1 == M')
                t = M
                occupation = Counter(ns[:64 + t])
                occupation.subtract(ms[:t])
                boundary = Counter(occupation)
                for x, a in occupation.items():
                    boundary[step(x)] -= a
                expected = Counter({n: 1})
                expected[m] -= 1
                expected[ns[64 + t]] -= 1
                expected[ms[t]] += 1
                require(+boundary == +expected and -boundary == -expected, '+boundary == +expected and -boundary == -expected')
                out.append(dict(r=r, L=L, lift=lift, vp=vp, n=n, m=m, R=R, horizon=M, start=H + 46, source_terminal=ns[64 + M], companion_terminal=ms[M], prefix_end_rank=rho(ms[len(cw)]), original_companion_rank=rho(m)))
    return out

def compressed_originals():
    """Full original labels, native paths, ranks and signed boundaries."""
    K0, X0 = (805175, 2845774708859980)
    C = 2 ** 64 + 51079351815574102148
    original_prefix = 'OOE' * 12 + 'EOEO' + 'O' * 6 + 'EOEOEOEEO' + 'EOEO' + 'OOO' + 'EO'
    head = 'O' + 'E' * 6
    tail = 'EOOEEOOOOOOOOOEEOEEOOEE'
    out = []
    for r in (24, 25, 48, 80, 160):
        H, q = (3 * r, 2 * r + 6)
        den = 17 * 3 ** q
        beta = F(919, den)
        aH = (3 ** 7 * X0 - 295) * pow(2, -H - 9, 3 ** 40) % 3 ** 40
        cw = head + 'OEO' * (r - 4) + tail
        require(len(cw) == H + 18 and cw.count('O') == 2 * r + 7, "len(cw) == H + 18 and cw.count('O') == 2 * r + 7")
        for L in (51, 52, 64, 96):
            mod2 = 2 ** (L + 1)
            vclass = (919 * pow(den, -1, mod2) + 2 ** L) % mod2
            vp0 = vclass + mod2 * ((aH - vclass) * pow(mod2, -1, 3 ** 40) % 3 ** 40)
            for lift in (0, 1):
                vp = vp0 + lift * mod2 * 3 ** 40
                numerator = 2 ** (H + 9) * vp + 295 - 3 ** 7 * X0
                require(numerator % 3 ** 40 == 0, 'numerator % 3 ** 40 == 0')
                j = numerator // 3 ** 40
                require(j >= 0, 'j >= 0')
                n = 2 ** 36 * (K0 + 3 * 2 ** 19 * j) - 5
                R = rho(n)
                require(R == n + 1 == (3 * 2 ** (H + 64) * vp - C) // 3 ** 40, 'R == n + 1 == (3 * 2 ** (H + 64) * vp - C) // 3 ** 40')
                delta = F(vp) - beta
                require(delta > 0 and delta.numerator & -delta.numerator == 2 ** L, 'delta > 0 and delta.numerator & -delta.numerator == 2 ** L')
                m = 17 * 2 ** (H - 5) * vp - 299
                require(0 < rho(m) <= m + 1 < R, '0 < rho(m) <= m + 1 < R')
                M = H + L - 5
                sw = original_prefix + 'OEO' * r + 'EOOO'
                sw += ('OEOOOE' * ((M - H + 8) // 6))[:M - H - 4 + 5]
                ns = native(n, sw)
                ms = native(m, cw + 'O' * (M - len(cw)))
                require(min(map(rho, ns)) == R, 'min(map(rho, ns)) == R')
                require(ns[64] == 27 * 2 ** H * vp - 7, 'ns[64] == 27 * 2 ** H * vp - 7')
                require(all((ns[64 + t] <= ms[t] for t in range(H + 46, M + 1))), 'all((ns[64 + t] <= ms[t] for t in range(H + 46, M + 1)))')
                require(len(ms) - 1 == M, 'len(ms) - 1 == M')
                t = M
                occupation = Counter(ns[:64 + t])
                occupation.subtract(ms[:t])
                boundary = Counter(occupation)
                for x, a in occupation.items():
                    boundary[step(x)] -= a
                expected = Counter({n: 1})
                expected[m] -= 1
                expected[ns[64 + t]] -= 1
                expected[ms[t]] += 1
                require(+boundary == +expected and -boundary == -expected, '+boundary == +expected and -boundary == -expected')
                out.append(dict(r=r, L=L, lift=lift, vp=vp, n=n, m=m, R=R, horizon=M, start=H + 46, source_terminal=ns[64 + M], companion_terminal=ms[M], prefix_end_rank=rho(ms[len(cw)]), original_companion_rank=rho(m)))
    return out


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    compiler_checks()
    originals()
    require(len(recycled_originals())==40, "long-head denominator-17 original panel")
    require(len(compressed_originals())==40, "compressed denominator-17 original panel")
    require(len(exact_growth_families())==21, "unbounded-growth family panel")
    n=100003559
    R=rho(n)
    xs=[n]
    for _ in range(28):
        xs.append(step(xs[-1]))
    m=10391797313
    require(R==66669040 and min(map(rho,xs))==R, "high-growth source unpaid")
    require(native(m,'OEO')[-1]==xs[-1]==11690771978 and rho(m)==53395456<R, "literal high-growth merger")
    require(xs[-1]>175*R and xs[-1]<128*n, "growth must use original rank")
    controls()
    print("Original supplier cases: 120; high-growth family cases: 21; all control cycles retained")
    return CHECKER.finish()

if __name__ == "__main__":
    raise SystemExit(main())
