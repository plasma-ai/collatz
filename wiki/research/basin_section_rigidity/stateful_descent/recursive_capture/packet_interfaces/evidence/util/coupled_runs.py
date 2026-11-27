"""Complete reduced -3 companion heads for two-run finite tests.
The binary-denominator bound is proved in L5853; literal uses are replayed.
"""

from pathlib import Path
from fractions import Fraction as F
import json, time

HERE = Path(__file__).resolve().parents[1] / 'output'
HERE.mkdir(exist_ok=True)


def counts(word):
    return (sum((c != 'p' for c in word)), sum((1 if c == 'o' else 2 for c in word)))


def affine(word):
    a = b = C = 0
    for ch in word:
        if ch == 'o':
            C *= 3
            a += 1
            b += 1
        elif ch == 'u':
            C = 3 * C + 2**b
            a += 1
            b += 2
        else:
            C += 2**b
            b += 2
    return (a, b, C)


def decode(a, b, D):
    out = []
    while b:
        if a < 0 or a > b or D < 0:
            return None
        if not D:
            return ''.join(out) + 'o' * b if a == b else None
        if D % 2 == 0:
            if not a:
                return None
            out.append('o')
            a -= 1
            b -= 1
            D //= 2
            continue
        if b < 2:
            return None
        power = 3**a
        if (D - power) % 4 == 0:
            out.append('p')
            D = (D - power) // 4
            b -= 2
        elif a and (D - power // 3) % 4 == 0:
            out.append('u')
            D = (D - power // 3) // 4
            a -= 1
            b -= 2
        else:
            return None
    return ''.join(out) if a == 0 and D == 0 else None


def head_query(f):
    af, bf, cf = affine(f)
    z = F(cf - 2 * 3**af, 2**bf)
    d = z.denominator.bit_length() - 1
    rows = []
    for b in range(d, d + 4):
        val = z.numerator * 2 ** (b - d)
        for a in range(b + 1):
            da, db = (a - af, b - bf)
            if da < 1 or db < 0 or 2 * db - 3 * da >= 0:
                continue
            h = decode(a, b, val + 2 * 3**a)
            if h is None or h.startswith('ou'):
                continue
            ell = (da + 1) // 2
            price = F(2) ** (db - 3 * ell) * F(3) ** (2 * ell - da)
            if price >= 1:
                raise ValueError('price criterion')
            ah, bh, ch = affine(h)
            if F(ch - 2 * 3**ah, 2**bh) != z:
                raise ValueError('offset mismatch')
            rows.append(dict(h=h, da=da, db=db, rmin=ell, price=str(price)))
    return rows


def runs(word):
    prefix = []
    j = 0
    for c in word:
        if c == 'o':
            j += 1
        else:
            prefix.append((c, j))
            j = 0
    return (prefix, j)


def step(x):
    if x % 2:
        return ((3 * x + 1) // 2, 'o')
    if x % 4 == 0:
        return (3 * x // 4, 'u')
    return ((x - 2) // 4, 'p')


def replay(k, l, B, row):
    f = 'p' + 'o' * k + 'u' + 'o' * l + B
    af, bf, C = affine(f)
    mod = 2**bf
    xres = (-C * pow(3**af, -1, mod) - 1) % mod
    r = max(2, row['rmin'])
    q = (xres + 3) * pow(pow(9, r, mod), -1, mod) % mod or mod
    n = q * 8**r - 3
    x = q * 9**r - 3
    for c in f:
        x, cc = step(x)
        if c != cc:
            raise ValueError('forward guard')
    y = x
    H = ''.join(({'o': 'V', 'u': 'U', 'p': 'P'}[c] for c in row['h'][::-1])) + 'UV' * (
        r - row['rmin']
    )
    for c in H:
        if c == 'P':
            xx = 4 * x + 2
        elif c == 'U':
            if x % 3:
                raise ValueError('U guard')
            xx = 4 * x // 3
        else:
            if x % 3 != 2:
                raise ValueError('V guard')
            xx = (2 * x - 1) // 3
        if step(xx)[0] != x:
            raise ValueError('back edge')
        x = xx
    if x + 3 != F(row['price']) * (n + 3) or not 0 <= x < n:
        raise ValueError('original price')
    z = x
    for _ in H:
        z = step(z)[0]
    if z != y:
        raise ValueError('meeting')
    return dict(k=k, l=l, B=B, r=r, q=q, n=n, m=x, y=y, head=row)


def main():
    start = time.monotonic()
    summary = []
    samples = []
    tables = {}
    for B in ('p', 'u', 'up', 'uu', 'uop', 'upu', 'uoppu'):
        paid = []
        none = []
        patterns = {}
        for k in range(1, 49):
            for l in range(1, 49):
                f = 'p' + 'o' * k + 'u' + 'o' * l + B
                rows = head_query(f)
                if rows:
                    paid.append((k, l))
                    for row in rows:
                        pattern = ''.join((c for c in row['h'] if c != 'o'))
                        patterns[pattern] = patterns.get(pattern, 0) + 1
                    if len(samples) < 100 or (k, l) in (
                        (1, 1),
                        (5, 5),
                        (16, 16),
                        (48, 48),
                        (5, 31),
                        (31, 5),
                    ):
                        samples.append(replay(k, l, B, rows[0]))
                else:
                    none.append((k, l))
        tables[B] = dict(paid=paid, unpaid=none)
        summary.append(
            dict(
                B=B,
                paid=len(paid),
                total=48**2,
                unpaid_sample=none[:20],
                patterns=patterns,
            )
        )
    out = dict(
        summary=summary,
        samples=samples,
        tables=tables,
        seconds=time.monotonic() - start,
    )
    (HERE / 'coupled_runs.json').write_text(json.dumps(out, indent=2))
    print(
        json.dumps(dict(summary=summary, samples=samples[-8:], seconds=out['seconds']))
    )


if __name__ == '__main__':
    main()
