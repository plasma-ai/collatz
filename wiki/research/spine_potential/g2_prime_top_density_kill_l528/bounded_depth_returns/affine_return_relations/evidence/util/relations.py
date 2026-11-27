"""Signed triple checks on exact integer and modular histories, with deep returns."""

from __future__ import annotations

import itertools
import json
import sys
from math import gcd, log2
from pathlib import Path

from .guards import require

sys.set_int_max_str_digits(1000000)
HERE = Path(__file__).resolve().parent.parent / 'output'
ASSETS = Path(__file__).resolve().parent.parent / 'assets'
from .arithmetic import orbit_blocks, realizer, v2, word

LET = ((2, 2, 3), (2, 3, 2), (3, 2, 2))


def prefix_data(ds, q=3, c=1):
    out = [(0, 0, 0)]
    O = T = E = 0
    for d in ds:
        E = q**d * E + 2 ** (T + d) * c
        O += d
        T += d + 1
        out.append((O, T, E))
    return out


def certificate(
    ds, starts, gamma, m, letters, q=3, c=1, z0=None, residue=None, bits=None
):
    data = prefix_data(ds, q, c)
    O, L, _ = word(letters[0], q, c)
    require(
        all((word(w, q, c)[:2] == (O, L) for w in letters)),
        'Exact obligation: all((word(w, q, c)[:2] == (O, L) for w in letters))',
    )
    blocklen = len(letters[0])
    require(
        all((len(w) == blocklen for w in letters)),
        'Exact obligation: all((len(w) == blocklen for w in letters))',
    )
    for j in range(m):
        weighted = 0
        for start, g in zip(starts, gamma):
            w = tuple(ds[start + j * blocklen : start + (j + 1) * blocklen])
            require(w in letters, 'Exact obligation: w in letters')
            weighted += g * word(w, q, c)[2]
        require(weighted == 0, 'Exact obligation: weighted == 0')
    tmax = max((data[s][1] for s in starts))
    A = sum(
        (g * q ** data[s][0] * 2 ** (tmax - data[s][1]) for s, g in zip(starts, gamma))
    )
    B = sum((g * data[s][2] * 2 ** (tmax - data[s][1]) for s, g in zip(starts, gamma)))
    content = gcd(A, B)
    if content == 0:
        require(A == B == 0, 'Exact obligation: A == B == 0')
        return dict(
            starts=list(starts),
            gamma=list(gamma),
            original_start=0,
            preceding_times=[data[s][1] for s in starts],
            A=0,
            B=0,
            nonzero=False,
            scope='identically_zero_form',
            evaluation=0,
            guaranteed_precision=None,
            exact_precision=None,
            height=0,
            surplus=None,
        )
    even = v2(content)
    M = tmax + m * L - even
    ap, bp = (A // content, B // content)
    h = abs(ap) + abs(bp)
    result = dict(
        starts=list(starts),
        gamma=list(gamma),
        original_start=0,
        preceding_times=[data[s][1] for s in starts],
        full_gcd=content,
        even_content=even,
        A=ap,
        B=bp,
        guaranteed_precision=M,
        height=h,
        surplus=M - log2(h),
    )
    if z0 is not None:
        zs = orbit_blocks(z0, ds, q, c)
        N = sum((g * zs[s] for s, g in zip(starts, gamma)))
        raw = A * z0 + B
        require(raw == 2**tmax * N, 'Exact obligation: raw == 2 ** tmax * N')
        require(N % 2 ** (m * L) == 0, 'Exact obligation: N % 2 ** (m * L) == 0')
        V = ap * z0 + bp
        result.update(
            evaluation=V,
            nonzero=V != 0,
            exact_precision=None if V == 0 else v2(V),
            seed_bits=z0.bit_length(),
            scope='full_integer',
        )
        if V:
            require(
                2**M <= abs(V) <= z0 * h, 'Exact obligation: 2 ** M <= abs(V) <= z0 * h'
            )
    if residue is not None:
        modulus = 2**bits
        Vmod = (ap * residue + bp) % modulus
        require(Vmod != 0, 'Exact obligation: Vmod != 0')
        require(v2(Vmod) >= M, 'Exact obligation: v2(Vmod) >= M')
        result.update(
            evaluation=None,
            evaluation_residue=Vmod,
            evaluation_bits=bits,
            exact_precision=v2(Vmod),
            nonzero=True,
            scope='modular_prefix_only',
        )
    return result


def triples(ds):
    starts = [[s for s in range(len(ds) - 2) if tuple(ds[s : s + 3]) == w] for w in LET]
    return list(itertools.product(*starts))


def history_tests():
    out = []
    for f in json.loads((ASSETS / 'fixtures.json').read_text()):
        q, c = (f['q'], f['c'])
        ds = list(map(int, f['word']))
        for s in triples(ds):
            r = certificate(ds, s, (q * q, -q * q - 8, 8), 1, LET, q, c, z0=f['z0'])
            r.update(q=q, c=c, z0=f['z0'], fixture=f['fixture'])
            require(
                (f['z0'] - c) % (q - 2) == 0,
                "Exact obligation: (f['z0'] - c) % (q - 2) == 0",
            )
            out.append(r)
    for f in json.loads((ASSETS / 'lifts.json').read_text())['rows']:
        if f['scope'] != 'modular_prefix_only':
            continue
        ds = list(map(int, f['word']))
        bits = f['evaluation_bits']
        numerator = 7 * (pow(3, 3 * f['a'] + 2, 2 ** (bits + 1)) - 1)
        require(numerator % 2 == 0, 'Exact obligation: numerator % 2 == 0')
        residue = numerator // 2 * pow(11, -1, 2**bits) % 2**bits
        require(
            residue == f['seed_residue'],
            "Exact obligation: residue == f['seed_residue']",
        )
        state = residue
        state_bits = bits
        for d in ds:
            require(v2(state) == d, 'Exact obligation: v2(state) == d')
            state = (3**d * state + 2**d) // 2 ** (d + 1)
            state_bits -= d + 1
            state %= 2**state_bits
        for s in triples(ds):
            r = certificate(ds, s, (9, -17, 8), 1, LET, residue=residue, bits=bits)
            r.update(a=f['a'], word=f['word'], seed_bit_lower_bound=3 * f['a'] + 1)
            out.append(r)
    f = json.loads((ASSETS / 'lift_a_8876.json').read_text())
    a = f['a']
    root = (28 * 16**a - 8) // 11
    ds = [3] * a + [2] + list(map(int, f['word']))
    require(
        orbit_blocks(root, ds)[a + 1] == f['z0'],
        "Exact obligation: orbit_blocks(root, ds)[a + 1] == f['z0']",
    )
    r = certificate(ds, (a, a + 1, a - 1), (9, -17, 8), 1, LET, z0=root)
    r.update(a=a, scope='full_integer_at_R_a', original_seed_formula='(28*16^a-8)/11')
    out.append(r)
    (HERE / 'relation_results.json').write_text(json.dumps(out, indent=2) + '\n')
    for r in out:
        if not r['nonzero']:
            print('history ZERO', r.get('a', (r.get('q'), r.get('c'))), r['starts'])
            continue
        print(
            'history',
            r['scope'],
            r.get('a', (r.get('q'), r.get('c'))),
            r['starts'],
            'M',
            r['guaranteed_precision'],
            'v2',
            r['exact_precision'],
            'hbits',
            r['height'].bit_length(),
            'surplus',
            round(r['surplus'], 4),
            'seedbits',
            r.get('seed_bits', r.get('seed_bit_lower_bound')),
        )
    return out


def deep_counterexample():
    out = []
    D = 60
    letters = ((2, 2, D), (2, D, 2), (D, 2, 2))
    O, L, _ = word(letters[0])
    P, Q = (3**O, 2**L)
    for m in (1, 2, 4, 8, 12, 16, 32):
        ds = [3, 2]
        starts = []
        for w in letters:
            starts.append(len(ds))
            ds.extend(w * m)
        ds.append(2)
        z0, mod = realizer(ds)
        if z0 < 2:
            z0 += mod
        r = certificate(ds, starts, (9, -17, 8), m, letters, z0=z0)
        R = (P**m - Q**m) // (P - Q)
        require(r['full_gcd'] % R == 0, "Exact obligation: r['full_gcd'] % R == 0")
        r.update(
            D=D,
            m=m,
            O=O,
            L=L,
            raw_rate=3 * L - 2 * O * log2(3),
            explicit_common_factor=R,
        )
        out.append(r)
        print(
            'deep',
            m,
            'raw_rate',
            r['raw_rate'],
            'gcd_bits',
            r['full_gcd'].bit_length(),
            'M',
            r['guaranteed_precision'],
            'surplus',
            round(r['surplus'], 4),
        )
    (HERE / 'deep_content_results.json').write_text(json.dumps(out, indent=2) + '\n')


def pd_deep_counterexample():
    u = []
    time = 0
    for _ in range(8):
        d = (2 * time + 6) // 3
        u.append(d)
        time += d + 1
    D = (2 * time + 6) // 3
    letters = (tuple(u + [2, 2, D]), tuple(u + [2, D, 2]), tuple(u + [D, 2, 2]))
    for w in letters:
        t = 0
        for d in w:
            require(3 * d - 2 * t <= 6, 'Exact obligation: 3 * d - 2 * t <= 6')
            t += d + 1
    O, L, _ = word(letters[0])
    P, Q = (3**O, 2**L)
    out = []
    for m in (1, 2, 4, 8):
        ds = []
        starts = []
        for w in letters:
            starts.append(len(ds))
            ds.extend(w * m)
        ds.append(2)
        z0, mod = realizer(ds)
        if z0 < 2:
            z0 += mod
        r = certificate(ds, starts, (9, -17, 8), m, letters, z0=z0)
        R = (P**m - Q**m) // (P - Q)
        require(r['full_gcd'] % R == 0, "Exact obligation: r['full_gcd'] % R == 0")
        r.update(D=D, u=u, m=m, O=O, L=L, raw_rate=3 * L - 2 * O * log2(3))
        out.append(r)
        print(
            'pd_deep',
            u,
            D,
            (O, L),
            m,
            'raw_rate',
            round(r['raw_rate'], 4),
            'M',
            r['guaranteed_precision'],
            'surplus',
            round(r['surplus'], 4),
        )
    (HERE / 'pd_deep_results.json').write_text(json.dumps(out, indent=2) + '\n')
