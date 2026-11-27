"""Exact tests of minimal support, content, and multi-shift relations.

Finite actual histories only. No sampled orbit is asserted divergent.
Every retained obligation fails explicitly under optimized Python too.
"""

from math import gcd, log2

from .checks import require


def v2(n):
    require(n, 'relations: n')
    return (abs(n) & -abs(n)).bit_length() - 1


def history(z0, p=3, sigma=1, steps=3000):
    zs, bs, aa, ee = ([z0], [], [1], [0])
    seen = set()
    for t in range(steps):
        z = zs[-1]
        if z in seen:
            break
        seen.add(z)
        b = int(z % 2 == 0)
        bs.append(b)
        zs.append(p * z // 2 if b else (z + sigma) // 2)
        aa.append(p * aa[-1] if b else aa[-1])
        ee.append(p * ee[-1] if b else ee[-1] + sigma * 2**t)
        require(
            2 ** (t + 1) * zs[-1] == aa[-1] * z0 + ee[-1],
            'relations: 2 ** (t + 1) * zs[-1] == aa[-1] * z0 + ee[-1]',
        )
    return (zs, bs, aa, ee)


def first_failure(hist, ts, c, z0, p=3, sigma=1):
    zs, bs, aa, ee = hist
    require(
        sum(c) == sum((ci * zs[t] for ci, t in zip(c, ts))) == 0,
        'relations: sum(c) == sum((ci * zs[t] for ci, t in zip(c, ts))) == 0',
    )
    support = [(t, ci) for t, ci in zip(ts, c) if ci]
    kstar = None
    for k in range(len(bs) - max(ts)):
        bits = {bs[t + k] for t, ci in support}
        R = sum((ci * zs[t + k] for t, ci in support))
        Rnext = sum((ci * zs[t + k + 1] for t, ci in support))
        if len(bits) > 1 and kstar is None:
            kstar = k
            require(R == 0, 'relations: R == 0')
            prediction = (p - 1) * sum(
                (ci * zs[t + k] for t, ci in support if bs[t + k])
            )
            prediction += sigma * sum((ci for t, ci in support if not bs[t + k]))
            require(prediction == 2 * Rnext, 'relations: prediction == 2 * Rnext')
        if Rnext:
            require(kstar is not None, 'relations: kstar is not None')
            N = max(ts) + k + 1
            A = sum((ci * aa[t + k + 1] * 2 ** (N - t - k - 1) for t, ci in support))
            B = sum((ci * ee[t + k + 1] * 2 ** (N - t - k - 1) for t, ci in support))
            require(
                A * z0 + B == 2**N * Rnext, 'relations: A * z0 + B == 2 ** N * Rnext'
            )
            g = gcd(A, B)
            ap, bp = (A // g, B // g)
            ev = ap * z0 + bp
            go = g >> v2(g)
            ro = abs(Rnext) >> v2(Rnext)
            require(ro % go == 0, 'relations: ro % go == 0')
            require(
                abs(ev) >> v2(ev) == ro // go,
                'relations: abs(ev) >> v2(ev) == ro // go',
            )
            S = v2(ev) - log2(abs(ap) + abs(bp))
            require(
                2 ** v2(ev) * (ro // go) <= z0 * (abs(ap) + abs(bp)),
                'relations: 2 ** v2(ev) * (ro // go) <= z0 * (abs(ap) + abs(bp))',
            )
            return dict(
                times=ts,
                coeffs=c,
                kstar=kstar,
                failure=k + 1,
                R=Rnext,
                raw_odd=ro,
                content=g,
                odd_content=go,
                primitive=[ap, bp],
                primitive_value=ev,
                primitive_odd=ro // go,
                surplus=S,
                v2_R=v2(Rnext),
                raw_odd_bits=log2(ro),
                odd_content_bits=log2(go),
            )
    return None


def explicit_content_family():
    rows = []
    for a in (18, 36, 54, 72, 90, 108):
        z0 = (2 ** (a + 3) - 8) // 27
        require(27 * z0 + 8 == 2 ** (a + 3), 'relations: 27 * z0 + 8 == 2 ** (a + 3)')
        hist = history(z0, steps=a + 5)
        ts = (3, 4, a + 2)
        vals = [hist[0][t] for t in ts]
        require(
            vals == [2**a - 1, 2 ** (a - 1), 2 * 3 ** (a - 2)],
            'relations: vals == [2 ** a - 1, 2 ** (a - 1), 2 * 3 ** (a - 2)]',
        )
        x, y, z = vals
        c = [y - z, z - x, x - y]
        d = gcd(*c)
        c = [ci // d for ci in c]
        rec = first_failure(hist, ts, c, z0)
        require(rec['primitive'] == [27, 8], "relations: rec['primitive'] == [27, 8]")
        require(
            rec['primitive_value'] == 2 ** (a + 3),
            "relations: rec['primitive_value'] == 2 ** (a + 3)",
        )
        require(
            rec['kstar'] == 0 and rec['failure'] == 1 and (rec['v2_R'] == 0),
            "relations: rec['kstar'] == 0 and rec['failure'] == 1 and (rec['v2_R'] == 0)",
        )
        require(
            rec['R'] == (3 ** (a - 2) - 2 ** (a - 2)) * (2 ** (a + 1) - 3) // d,
            "relations: rec['R'] == (3 ** (a - 2) - 2 ** (a - 2)) * (2 ** (a + 1) - 3) // d",
        )
        require(
            rec['odd_content'] == rec['R'], "relations: rec['odd_content'] == rec['R']"
        )
        rows.append(dict(a=a, z0=z0, **rec))
    return rows
