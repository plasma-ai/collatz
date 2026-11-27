"""Original-class complement-block descents and their complete source guard."""

from __future__ import annotations

from fractions import Fraction
from math import gcd, log2

from util.binary_carry_controls import literal


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def complement(w):
    return ''.join(str(1 - int(s)) for s in w)


def weight(w, p, q):
    v = 0
    qi = 1
    for s in w:
        v = p * v + int(s) * qi
        qi *= q
    return v


def v2(n):
    need(n != 0, 'nonzero valuation')
    return (abs(n) & -abs(n)).bit_length() - 1


def rule(p, q, u, v, target):
    d = p - q
    k = len(u)
    need(len(v) == k, 'same block length')
    H = (p**k - q**k) // d
    ru, rv = weight(u, p, q), weight(v, p, q)
    a0, b0 = H - 2 * rv, H - 2 * ru
    need(0 < a0 < b0, 'positive contraction')
    g = gcd(a0, b0)
    a, b, h = a0 // g, b0 // g, (rv - ru) // g
    need(
        b - a == 2 * h and gcd(a, b) == gcd(h, b) == 1, 'complete reduced coefficients'
    )
    need(h % d == 0 and gcd(b, d) == 1, 'class-preserving conductor')
    need(gcd(b, p * q) == 1, 'odd guard is invariant at block times')
    cycles = []
    for src, dst in ((u, v), (complement(u), complement(v))):
        c = -h
        states = [c]
        for s, t in zip(src, dst):
            val = p * c - d * (a * int(s) - b * int(t))
            need(val % q == 0, 'integral edge')
            cp = val // q
            need(-b <= cp <= a and cp % d == (a - b) * target % d, 'complete state')
            states.append(cp)
            c = cp
        need(c == -h, 'exact block return')
        cycles.append(states)
    return dict(
        P=p,
        Q=q,
        D=d,
        target=target,
        block_length=k,
        input_zero=u,
        output_zero=v,
        a=a,
        b=b,
        h=h,
        ratio=float(Fraction(a, b)),
        denominator_bits=b.bit_length(),
        cycles=cycles,
    )


def literal_pair(r, choices):
    p, q, d = r['P'], r['Q'], r['D']
    a, b, h = r['a'], r['b'], r['h']
    u, v = r['input_zero'], r['output_zero']
    src = ''.join(u if s == '0' else complement(u) for s in choices)
    dst = ''.join(v if s == '0' else complement(v) for s in choices)
    n = len(src)
    mod = q**n
    low = d * weight(src, p, q) * pow(p, -n, mod) % mod
    base = low + mod * ((r['target'] - low) * pow(mod, -1, d) % d)
    if base <= 1:
        base += d * mod
    lift = ((b + 1) // 2 - base) * pow(d * mod, -1, b) % b
    y = base + d * mod * lift
    yp, rem = divmod(a * y + h, b)
    need(
        rem == 0 and 1 < yp < y and yp % d == y % d == r['target'],
        'literal smaller source',
    )
    mul = 3 if p == 243 else 5
    native, nativep = literal(y, src, mul), literal(yp, dst, mul)
    bad = base
    if (2 * bad - 1) % b == 0:
        bad += d * mod
    need((a * bad + h) % b != 0, 'guard failure')
    literal(bad, src, mul)
    for initial in (y, bad):
        yy = initial
        previous = 2 * yy - 1
        for j, s in enumerate(src):
            need(yy % q == int(s), 'source guard replay')
            yy = p * (yy // q) + int(s)
            if (j + 1) % r['block_length'] == 0:
                now = 2 * yy - 1
                need(
                    (q ** r['block_length'] * now - p ** r['block_length'] * previous)
                    % b
                    == 0,
                    'block guard transport',
                )
                need(
                    gcd(now, b) == gcd(previous, b),
                    'guard gcd cannot improve by waiting',
                )
                previous = now
    out = dict(
        choices=choices,
        source=y,
        companion=yp,
        bad_source=bad,
        input_word=src,
        output_word=dst,
        macro_length=n,
        native_steps=7 * n,
        guard_remainder_good=(2 * y - 1) % b,
        guard_remainder_bad=(2 * bad - 1) % b,
    )
    if mul == 3:
        z, zp = native['x_source'] + 1, nativep['x_source'] + 1
        const = -308 * (h // d)
        need(a * z + const == b * zp, 'full original z pullback')
        N = 7 * n
        residue = zp % (1 << N)
        aa, bb = a, const - b * residue
        content = gcd(aa, abs(bb))
        ap, bp = aa // content, bb // content
        value = ap * z + bp
        need(
            value != 0 and v2(value) >= N - v2(content),
            'nonzero full primitive precision',
        )
        out['prefix_pullback'] = dict(
            a=a,
            constant=const,
            denominator=b,
            affine_content=gcd(a, abs(const)),
            prefix_content=content,
            guaranteed_precision=N - v2(content),
            actual_precision=v2(value),
            primitive_height=abs(ap) + abs(bp),
            primitive_height_bits=log2(abs(ap) + abs(bp)),
            surplus=N - v2(content) - log2(abs(ap) + abs(bp)),
            source_bits=log2(z),
            zero_evaluation=False,
        )
    return out


def run(panel):
    # Exact greedy representation of 1/2, with Q/P>1/2. This is a real
    # construction; no ordinary integral source is inferred from it.
    p, q, d = 243, 128, 115
    rho = Fraction(q, p)
    e = Fraction(1, 2)
    prefix = ''
    thresholds = [8, 16, 32, 64, 128]
    family = []
    for k in range(1, 201):
        s = 0 if e <= rho else 1
        prefix += str(s)
        e = (p * e - d * s) / q
        need(0 <= e <= 1, 'real expansion remains in interval')
        H = (p**k - q**k) // d
        ra = weight(prefix, p, q)
        A = prefix if 2 * ra < H else complement(prefix)
        w = A.count('1')
        U = '0' * (k - w) + '1' * w
        if gcd(k - 2 * w, d) != 1 or weight(U, p, q) >= weight(A, p, q):
            continue
        rr = rule(p, q, U, A, 107)
        while thresholds and rr['a'] * (1 << thresholds[0]) < rr['b']:
            bits = thresholds.pop(0)
            family.append({'threshold_bits': bits, 'rule': rr})
    need(not thresholds, 'all requested first tests reached')
    short = rule(243, 128, '001', '010', 107)
    need(
        (short['a'], short['b'], short['h']) == (44329, 73769, 14720),
        'three-letter coefficients',
    )
    short['literal_pair'] = literal_pair(short, '010110')
    strong = family[0]['rule'].copy()
    need(
        2 * p * strong['a'] < strong['b'],
        'contraction fits the entire P-scale source interval',
    )
    strong['literal_pair'] = literal_pair(strong, '010')
    quinary = rule(3125, 128, '001', '010', 881)
    quinary['literal_pair'] = literal_pair(quinary, '010')

    # Check the complete guards and full known words in the inherited source fixtures.
    # This consumes the retained exact data without enlarging the minima census.
    fixture_checks = []
    for rr in (short, strong):
        grammar = guard = both = 0
        max_prefix = 0
        example = None
        for row in panel:
            y, w = row['source'], row['word']
            k = rr['block_length']
            u = rr['input_zero']
            v = complement(u)
            prefix_len = 0
            for start in range(0, len(w), k):
                piece = w[start : start + k]
                options = [ww[: len(piece)] for ww in (u, v)]
                if piece not in options:
                    break
                prefix_len += len(piece)
            ok_word = prefix_len == len(w)
            ok_guard = (2 * y - 1) % rr['b'] == 0
            grammar += ok_word
            guard += ok_guard
            both += ok_word and ok_guard
            max_prefix = max(max_prefix, prefix_len)
            if example is None:
                example = dict(
                    source=y,
                    word=w,
                    guard_remainder=(2 * y - 1) % rr['b'],
                    compatible_prefix=prefix_len,
                )
        fixture_checks.append(
            dict(
                block_length=rr['block_length'],
                a=rr['a'],
                b=rr['b'],
                cells=len(panel),
                grammar=grammar,
                guard=guard,
                both=both,
                max_compatible_prefix=max_prefix,
                first_cell=example,
            )
        )

    out = dict(
        short=short,
        strong=strong,
        family=family,
        quinary=quinary,
        fixture_checks=fixture_checks,
    )
    return out
