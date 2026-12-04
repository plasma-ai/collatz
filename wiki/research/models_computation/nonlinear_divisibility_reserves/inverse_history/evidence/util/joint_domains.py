"""Exact arithmetic evidence for joint domains."""

from pathlib import Path
from tools import Checker


def check(outdir: Path) -> None:
    """Replay exact native arithmetic; finite tests do not prove a global floor."""
    checker = Checker(quiet=True)

    def _require(ok: bool, name: str) -> None:
        if not checker.check(name, ok):
            raise ValueError(name)

    from fractions import Fraction
    from itertools import product
    from math import log2
    import json
    from pathlib import Path

    P, Q = (243, 128)
    A = Fraction(Q, P)
    OUT = outdir

    def affine(word):
        power, den, defect = (1, 1, 0)
        for d in word:
            defect = P * defect + d * den
            power *= P
            den *= Q
        return (power, den, defect)

    def least_source(word):
        p, q, d = affine(word)
        x = d * pow(p, -1, q) % q
        return x or q

    def chain(word):
        x = least_source(word)
        xs = [x]
        for d in word:
            _require((P * x - d) % Q == 0, '(P * x - d) % Q == 0')
            x = (P * x - d) // Q
            _require(x > xs[-1] > 0, 'x > xs[-1] > 0')
            xs.append(x)
        return xs

    def backword(word):
        p, q, d = affine(word)
        return -d * pow(q, -1, p) % p

    def crt(a, m, b, n):
        return a + m * ((b - a) * pow(m, -1, n) % n)

    def history(t):
        rev = []
        vals = [t]
        while (d := (-Q * t % P)) in (8, 9):
            t = (Q * t + d) // P
            rev.append(d)
            vals.append(t)
        return (t, rev[::-1], vals)

    def clock(t):
        root, w, _ = history(t)
        r = sum((a != b for a, b in zip(w, w[1:])))
        return (t**100).bit_length() - 200 * len(w) + 105 * r

    def shadow_interval(eps, j):
        suffix = eps[j + 1 :]
        low = (1 - A) * sum((e * A**k for k, e in enumerate(suffix)), Fraction()) - eps[
            j
        ]
        return (low, low + A ** len(suffix))

    def periodic_shadow(eps):
        L = len(eps)
        out = []
        for j in range(L):
            suffix = eps[j + 1 :] + eps[: j + 1]
            phi = (
                (1 - A)
                * sum((e * A**k for k, e in enumerate(suffix)), Fraction())
                / (1 - A**L)
            )
            out.append(phi - eps[j])
        return out

    def native_replay(word, xs):
        parity = {8: '1101110', 9: '1110110'}
        n = 36 * xs[0] - 5
        for j, d in enumerate(word):
            observed = ''
            for bit in parity[d]:
                observed += str(n % 2)
                _require(n > 1 and n % 2 == int(bit), 'n > 1 and n % 2 == int(bit)')
                n = (3 * n + 1) // 2 if n % 2 else n // 2
            _require(n == 36 * xs[j + 1] - 5, 'n == 36 * xs[j + 1] - 5')

    res = {
        'two_sided_checks': 0,
        'golden_mean_checks': 0,
        'zero_lift_checks': 0,
        'clock_edges': 0,
    }
    min_drop = None
    for L in range(1, 11):
        for word in product((8, 9), repeat=L):
            xs = chain(word)
            native_replay(word, xs)
            golden = all((pair != (9, 9) for pair in zip(word, word[1:])))
            for k in range(L + 1):
                inc = backword(word[:k])
                out = least_source(word[k:]) % Q ** (L - k)
                joint = crt(inc, P**k, out, Q ** (L - k))
                modulus = P**k * Q ** (L - k)
                _require(joint == xs[k], 'joint == xs[k]')
                p, q, d = affine(word[:k])
                _require((q * joint + d) // p == xs[0], '(q * joint + d) // p == xs[0]')
                _require(q * modulus // p == Q**L, 'q * modulus // p == Q ** L')
                res['two_sided_checks'] += 1
                if golden:
                    res['golden_mean_checks'] += 1
            for t, u in zip(xs, xs[1:]):
                drop = clock(t) - clock(u)
                _require(drop >= 2, 'drop >= 2')
                min_drop = drop if min_drop is None else min(min_drop, drop)
                res['clock_edges'] += 1
            t = xs[-1]
            root, w, _ = history(t)
            if t < P ** len(w):
                kap = 0
                for k in range(1, len(w) + 1):
                    v = tuple(w[-k:])
                    rho = backword(v)
                    _require(rho == t % P**k, 'rho == t % P ** k')
                    if t // P ** (k - 1) % P:
                        kap = k
                    res['zero_lift_checks'] += 1
                _require(P ** (kap - 1) <= t < P**kap, 'P ** (kap - 1) <= t < P ** kap')
    res['minimum_clock_drop'] = min_drop
    word = (9, 8, 8, 8)
    xs = chain(word)
    interval = shadow_interval(tuple((9 - d for d in word)), 0)
    _require(interval[0] > Fraction(3, 4), 'interval[0] > Fraction(3, 4)')
    res['narrow_band_native_counterexample'] = {
        'word': word,
        't': xs,
        'n': [36 * x - 5 for x in xs],
        'p_times_error_interval': [str(x) for x in interval],
    }
    res['symmetric_band_threshold'] = {
        'c2': str(1 / (1 + A * A)),
        'c2_decimal': float(1 / (1 + A * A)),
        'no_triples_c': str((1 + A) / (1 + A + A * A)),
        'no_triples_c_decimal': float((1 + A) / (1 + A + A * A)),
    }
    _require(Fraction(3, 4) < 1 / (1 + A * A), 'Fraction(3, 4) < 1 / (1 + A * A)')
    _require(
        (1 + A) / (1 + A + A * A) < Fraction(7, 8),
        '(1 + A) / (1 + A + A * A) < Fraction(7, 8)',
    )
    periodic = []
    for L in range(1, 11):
        for eps in product((0, 1), repeat=L):
            zs = periodic_shadow(eps)
            small = max(map(abs, zs)) < 1 / (1 + A * A)
            alt = all((eps[j] != eps[(j + 1) % L] for j in range(L)))
            const = len(set(eps)) == 1
            _require(not small or alt or const, 'not small or alt or const')
            notriples = all(
                (not eps[j] == eps[(j + 1) % L] == eps[(j + 2) % L] for j in range(L))
            )
            if notriples:
                _require(
                    max(map(abs, zs)) <= (1 + A) / (1 + A + A * A),
                    'max(map(abs, zs)) <= (1 + A) / (1 + A + A * A)',
                )
            if eps in [(0, 1), (0, 0, 1, 1), (0, 1, 1)]:
                periodic.append({'eps': eps, 'max_p_error': str(max(map(abs, zs)))})
    res['periodic_arc_tests'] = periodic
    counts = []
    for g in (1, 2, 3, 4):
        table = {}
        for eps in product((0, 1), repeat=14):
            dif = tuple((eps[k + g] - eps[k] for k in range(14 - g)))
            table[dif] = table.get(dif, 0) + 1
            recovered = list(eps[:g])
            for k, v in enumerate(dif):
                recovered.append(recovered[k] + v)
            _require(tuple(recovered) == eps, 'tuple(recovered) == eps')
        _require(max(table.values()) <= 2**g, 'max(table.values()) <= 2 ** g')
        counts.append(
            {'lag': g, 'images': len(table), 'max_fibre': max(table.values())}
        )
    res['difference_code'] = counts
    controls = []
    for a, c, start in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        x = start
        cyc = []
        while not cyc or x != start:
            _require(len(cyc) < 100, 'len(cyc) < 100')
            cyc.append(x)
            x = (a * x + c) // 2 if x % 2 else x // 2
        controls.append({'a': a, 'c': c, 'cycle': cyc})
    res['controls'] = controls
    (OUT / 'joint_domains.json').write_text(json.dumps(res, indent=2) + '\n')
    print(json.dumps(res, indent=2))
    if checker.finish():
        raise ValueError('failed exact checks')
