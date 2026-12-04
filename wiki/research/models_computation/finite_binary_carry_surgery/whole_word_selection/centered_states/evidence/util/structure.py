"""Exact minimax, swap, and finite-library checks."""
from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd

from .checks import require
from .words import (
    L9595,
    canon,
    centered_library,
    compile_word,
    necklaces,
    num,
    peak_num,
    phases,
)


def chris(p, k):
    return ''.join(str((i + 1) * k // p - i * k // p) for i in range(p))


def atomic(pairs):
    out = {}
    for u, v in sorted(pairs.items(), key=lambda x: (len(x[0]), x[0])):
        if compile_word(u, out) is None:
            out[u] = v
    return out


def delta(u, v):
    return num(v + u) - num(u + v)


def check_minimax(maxp):
    n = 0
    for p in range(2, maxp + 1):
        for w in necklaces(p):
            k = w.count('1')
            d = (1 << p) - 3**k
            if not k or d <= 0:
                continue
            heights = [0]
            for b in w:
                heights.append(heights[-1] + p * int(b) - k)
            r = max(range(p), key=heights.__getitem__)
            v = w[r:] + w[:r]
            c = chris(p, k)
            for j in range(p + 1):
                require(
                    v[:j].count('1') <= j * k // p, "v[:j].count('1') <= j * k // p"
                )
            require(num(v) >= num(c), 'num(v) >= num(c)')
            require(peak_num(c) == num(c), 'peak_num(c) == num(c)')
            require(peak_num(w) >= num(c), 'peak_num(w) >= num(c)')
            require(
                (peak_num(w) == num(c)) == (canon(w) == canon(c)),
                '(peak_num(w) == num(c)) == (canon(w) == canon(c))',
            )
            n += 1
    print('minimax rotation proof checked', n, 'primitive necklaces p<=', maxp)


def check_swap_pullback():
    rows = []
    for name, a, b, den, lib in L9595:
        blocks = list(lib)
        for i, u in enumerate(blocks):
            for z in blocks[i + 1 :]:
                v, t = (lib[u], lib[z])
                ds, dt = (delta(u, z), delta(v, t))
                require(den * dt == a * ds, 'den * dt == a * ds')
                cases = src = target = new = 0
                for length in range(3, 11):
                    for ones in range(1, length):
                        if gcd(length, ones) != 1:
                            continue
                        c = chris(length, ones)
                        w = ''.join(u if bit == '0' else z for bit in c)
                        vword = ''.join(v if bit == '0' else t for bit in c)
                        d = (1 << len(w)) - 3 ** w.count('1')
                        require(
                            d == (1 << len(vword)) - 3 ** vword.count('1'),
                            "d == (1 << len(vword)) - 3 ** vword.count('1')",
                        )
                        require(
                            den * num(vword) == a * num(w) + b * d,
                            'den * num(vword) == a * num(w) + b * d',
                        )
                        sw, tw = (ds % d != 0, dt % d != 0)
                        require(not tw or sw, 'not tw or sw')
                        cases += 1
                        src += sw
                        target += tw
                        new += tw and (not sw)
                rows.append(
                    dict(
                        map=name,
                        blocks=[u, z],
                        source_delta=ds,
                        target_delta=dt,
                        cases=cases,
                        source_excluded=src,
                        target_excluded=target,
                        newly_excluded=new,
                    )
                )
    require(
        len(rows) == 5 and sum(row['cases'] for row in rows) == 150,
        'complete aligned swap domain',
    )
    require(
        all(
            row['source_excluded'] == row['target_excluded'] == row['cases']
            and row['newly_excluded'] == 0
            for row in rows
        ),
        'all aligned test exclusions already hold at the source',
    )
    print('aligned Christoffel swap pullback', json.dumps(rows))


def old_all_j():
    a, ap = ('1011001', '1110100')
    b, bp = ('10111000', '11001010')
    require(max(phases(ap, F(1))) == F(23, 4), 'max(phases(ap, F(1))) == F(23, 4)')
    require(max(phases(bp, F(5, 4))) < F(23, 4), 'max(phases(bp, F(5, 4))) < F(23, 4)')
    require(max(phases(b, F(1))) == F(23, 4), 'max(phases(b, F(1))) == F(23, 4)')
    for j in range(51):
        w = a + '10' * j + b
        v = ap + '10' * j + bp
        d = (1 << len(w)) - 3 ** w.count('1')
        t = F(3, 4) ** j
        x = F(23552 + 1863 * t, 32768 - 6561 * t)
        require(
            F(num(w), d) == x and F(23, 32) < x < 1,
            'F(num(w), d) == x and F(23, 32) < x < 1',
        )
        require(4 * num(v) == num(w) + 3 * d, '4 * num(v) == num(w) + 3 * d')
        source = phases(w, x)
        target = phases(v, F(num(v), d))
        require(
            max(source) > F(23, 4) > max(target), 'max(source) > F(23, 4) > max(target)'
        )
    print('old A(10)^jB all-j comparisons checked; x<1 proves no unit source')


def control_finite_graph():
    found = set()
    for x0 in range(1, 109):
        at = {}
        path = []
        x = x0
        while 1 <= x <= 108 and x not in at:
            at[x] = len(path)
            path.append(x)
            x = (5 * x + 1) // 2 if x % 2 else x // 2
        if x in at:
            c = tuple(path[at[x] :])
            found.add(min(c[i:] + c[:i] for i in range(len(c))))
    require(
        found == {(1, 3, 8, 4, 2), (17, 43, 108, 54, 27, 68, 34)},
        'found == {(1, 3, 8, 4, 2), (17, 43, 108, 54, 27, 68, 34)}',
    )
    print('5x+1 cycles with complete shortcut maximum<=108', sorted(found))


def library_check():
    expected = {
        1: {
            '10': '10',
            '11000': '01010',
            '1101000': '0110010',
            '11001000': '01001010',
            '11011000': '01111000',
            '11100000': '00110010',
        },
        2: {
            '10': '10',
            '100': '001',
            '10001': '01001',
            '1000101': '0101001',
            '1011001': '1110100',
            '1011010': '1111000',
            '10011000': '00011010',
            '10110001': '11100001',
            '10111000': '11001010',
        },
        3: {'10': '10', '1011000': '0011010'},
    }
    for m in (1, 2, 3):
        library = centered_library(8, m)
        atoms = atomic(library)
        require(atoms == expected[m], ('complete atomic list', m, atoms))
        for u, v in library.items():
            require(compile_word(u, atoms) == v, ('atomic decomposition', m, u))
        fs, ft = [], []
        for u, v in atoms.items():
            d = 2 ** len(u) - 3 ** u.count('1')
            require(d > 0, ('contracting atom', m, u))
            require(4 * len(u) >= 7 * u.count('1'), ('slope quota', m, u))
            fs.append(F(num(u), d))
            ft.append(F(num(v), d))
        expected_bounds = (F(151, 47), F(73, 47)) if m == 2 else (F(1), F(1))
        require((max(fs), max(ft)) == expected_bounds, ('fixed-point bounds', m))
        require(max(fs) < 1 + 2**m and max(ft) < 2, ('unit cutoff', m))
        print(
            'atomic library',
            m,
            'pairs',
            len(library),
            'atoms',
            len(atoms),
            'bounds',
            expected_bounds,
        )


def minimax_check():
    check_minimax(15)
    count = sum(
        1
        for p in range(2, 16)
        for w in necklaces(p)
        if w.count('1') and 2**p > 3 ** w.count('1')
    )
    require(count == 3899, 'complete primitive positive-type domain through length 15')
