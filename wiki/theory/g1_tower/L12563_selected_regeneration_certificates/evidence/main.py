"""Exact finite selected-quadratic certificates, with all coefficients and costs.

Run from the repository root:
uv run --no-sync python wiki/theory/g1_tower/L12563_selected_regeneration_certificates/evidence/main.py
All inputs are local JSON; all obligations use integer or rational arithmetic.
No optimizer, lattice reduction, floating tolerance or success log is trusted.
The documented finite domain does not prove a cofinal selected-price theorem.
"""

import itertools
import json
import math
import sys
from fractions import Fraction as Q
from functools import reduce
from pathlib import Path

from flint import ctx, fmpz_mat
from tools import evidence_parser

from util import arithmetic as ar
from util import cones as pc
from util import fields as pd
from util import identities

HERE = Path(__file__).resolve().parent / 'assets'


def read(name):
    return json.loads((HERE / name).read_text())


def check_source(name, c, C):
    """Reconstruct the declared full source; a dyadic congruence alone is insufficient."""
    if name == 'half_clock':
        expected = ar.half_clock(len(c))
    elif name == 'unit327':
        expected = ar.literal(read('sources.json')['unit'], len(c))
    elif name == 'x27':
        expected = ar.integer_source(27, len(c))
    elif name == 'x63728127':
        expected = ar.integer_source(63728127, len(c))
    elif name == 'unit_reset':
        expected = ar.half_clock(len(c), unit=True)
    elif name in ('three_deposit', 'initial_even_three_deposit'):
        v = [0] * len(c)
        v[6], v[18], v[29] = 7, 1016, 64512
        if name.startswith('initial_even_'):
            v = [2 * x for x in v]
            v[0] += 1
        expected = (v, None)
    elif name == 'nonliteral3':
        expected = ar.digits(len(c))
    elif name == 'native_cycle':
        expected = ([2**i for i in range(len(c))], 3)
    elif name == 'four_even_blocks':
        v = [0] * len(c)
        j = 0
        while j * (j + 3) // 2 < len(c):
            v[j * (j + 3) // 2] = 15 * 16**j
            j += 1
        expected = (v, None)
    else:
        raise ValueError('undeclared source: ' + name)
    ar.need((c, C) == expected, name + ': complete source reconstruction')


def check_domains():
    rows = read('positive_weights.json')
    ar.need(
        {
            (r['summary']['source'], r['summary']['m'], r['summary']['degree'])
            for r in rows
        }
        == {('half_clock', 33, 8), ('half_clock', 43, 8), ('x27', 33, 8)},
        'three paid positive-identity witnesses',
    )
    rows = read('cone_systems.json')
    ar.need(
        {(r['source'], r['m'], r['degree']) for r in rows}
        == {(name, 33, d) for name in ('half_clock', 'x27') for d in (0, 1, 2, 4)}
        | {('native_cycle', 8, 8)},
        'complete declared cone domain',
    )
    rows = read('discriminants.json')
    ar.need(
        {(r['source'], r['m']) for r in rows}
        == {
            (name, m)
            for name in (
                'half_clock',
                'unit327',
                'x27',
                'nonliteral3',
                'four_even_blocks',
            )
            for m in (33, 43)
        },
        'complete discriminant source/order domain',
    )
    rows = read('transport.json')
    ar.need(
        {(r['summary']['source'], r['summary']['m'], r['summary']['s']) for r in rows}
        == {
            (name, 33, s)
            for name in ('half_clock', 'x27', 'nonliteral3')
            for s in (4, 10)
        }
        | {(name, 43, 13) for name in ('half_clock', 'x27')},
        'complete transport domain',
    )
    ar.need(
        {(r['source'], r['order'], r['surplus']) for r in read('regeneration.json')}
        == {
            ('half_clock', 33, 10),
            ('half_clock', 43, 13),
            ('x27', 33, 10),
            ('x27', 43, 13),
            ('nonliteral3', 33, 10),
        },
        'complete affine regeneration domain',
    )
    for file in (
        'positive_weights.json',
        'cone_systems.json',
        'discriminants.json',
        'transport.json',
        'regeneration.json',
    ):
        for row in read(file):
            info = row.get('summary', row)
            check_source(info['source'], row['c'], row['C'])


def replay_geometry():
    """Whole-lattice duals, including their exclusion from the entire point-image span."""
    for file in (
        'geometry_two.json',
        'geometry_three.json',
        'geometry_even_two.json',
        'geometry_even_three.json',
    ):
        row = read(file)
        data, cert = row['input'], row['certificate']
        m, c = cert['m'], data['c']
        expected = [0] * len(c)
        if m == 33:
            expected[6], expected[18], expected[29] = 7, 1016, 64512
        else:
            expected[23], expected[38] = 8191, 4186112
        if 'even_' in file:
            expected = [2 * x for x in expected]
            expected[0] += 1
        ar.need(c == expected and data['C'] is None, 'complete sparse literal prefix')
        total = 1
        for x in c:
            total += x
            ar.need(
                total > 0 and total & (total - 1) == 0,
                'every full even deposit is literal',
            )
        precision = len(c) + ar.exponent(c)
        source = ar.residue(c, precision)
        original, fs = ar.lattice(c, m)
        forms = data['reduced']
        B = fmpz_mat([ar.embed(P, m) for P in forms])
        B0 = fmpz_mat([ar.embed(P, m) for P in original])
        ar.need(
            B.hnf() == B0.hnf() and B.rank() == len(forms),
            'entire independent integral basis',
        )
        vals = [ar.evaluate(P, source, m) % 2**precision for P in forms]
        k = min(ar.v2(x) for x in vals if x)
        ar.need(
            k == cert['k'] < precision, 'entire first nonzero source-image valuation'
        )
        d1 = list(map(Q, cert['unit_dual']))
        d2 = list(map(Q, cert['first_dual']))
        r, width, scale = len(forms), B.ncols(), 3 ** (m - 1)
        ar.need(
            len(d1) == len(d2) == width and len(cert['psi']) == r,
            'full rational dual dimensions',
        )
        unit = cert['unit_coordinate']
        for i in range(r):
            ar.need(
                sum(Q(int(B[i, j]), scale) * d1[j] for j in range(width))
                == int(i == unit),
                'integral dual pairs as a unit coordinate',
            )
            ar.need(
                sum(Q(int(B[i, j]), scale) * d2[j] for j in range(width))
                == Q(cert['psi'][i], 2),
                'specified half-character exact pairing',
            )
            ar.need(
                (cert['psi'][i] - vals[i] // 2**k) % 2 == 0,
                'correct first-character coset',
            )
        ell = Q(cert['lambda_r_squared_lower'])
        first = Q(cert['first_squared_lower'])
        ar.need(sum(x * x for x in d1) * ell == 1, 'last-minimum squared lower bound')
        ar.need(
            4 * sum(x * x for x in d2) * first == 1, 'first-class squared lower bound'
        )
        images = [list(ar.image(P, m)) for P in forms]
        E = fmpz_mat(images)
        aug = fmpz_mat([v + [int(i == unit)] for i, v in enumerate(images)])
        ar.need(
            aug.rank() > E.rank(),
            'dual lies outside every linear combination of point evaluations',
        )
        for key in ('escape_form', 'first_form'):
            P = cert[key]
            ar.contact(P, fs, m)
            ar.need(ar.content(P) == 1, 'complete primitive sparse witness')
            value = ar.evaluate(P, source, m) % 2**precision
            ar.need(value != 0, 'finite precision certifies formal-source escape')
            expected_k = k if key == 'first_form' else cert['escape_valuation']
            ar.need(ar.v2(value) == expected_k, 'exact sparse witness layer')
        if m == 33:
            ar.need(
                first > Q(4, 3) ** (2 * m),
                'whole first class exceeds bare gamma threshold',
            )
            ar.need(
                ar.norm(cert['escape_form']) < 1,
                'later escape has full price below one',
            )
            ar.need(cert['escape_valuation'] == k + 10, 'ten-layer separation')
        else:
            ar.need(
                ell > 2**74 and ar.norm(cert['first_form']) < Q(1, 2**20),
                'long whole-lattice direction coexists with a cheap first class',
            )


def replay_single_identities():
    """Recompute the complete declared three-cut grids, including all failed caps."""
    for filename, translated in (
        ('single_identity.json', False),
        ('translated_identity.json', True),
    ):
        rows = read(filename)
        expected = (
            {'three_deposit', 'half_clock', 'unit_reset', 'x27', 'x63728127'}
            if not translated
            else {'initial_even_three_deposit', 'half_clock', 'unit_reset'}
        )
        ar.need(
            {r['summary']['source'] for r in rows} == expected,
            'single-identity source domain',
        )
        for item in rows:
            c, C = item['c'], item['C']
            info = item['summary']
            check_source(info['source'], c, C)
            targets = sorted(map(int, info['counts']))
            first = next(i for i, x in enumerate(c) if x)
            endpoint = (2 if translated else 1) * max(targets) + first
            support = [i for i, x in enumerate(c) if x and i <= endpoint]
            cuts = list(itertools.combinations(support, 3))
            ar.need(
                len(cuts) == info['enumerated'] == len(item['rows']),
                'entire declared three-cut domain',
            )
            counts = dict.fromkeys(targets, 0)
            best = dict.fromkeys(targets)
            for cut, recorded in zip(cuts, item['rows']):
                A, meta = identities.construct(c, cut, translated)
                ar.need(
                    meta == recorded,
                    'full gcd, contact, native caps and guard at every cut',
                )
                for m in targets:
                    if not (
                        meta['sign_guard']
                        and meta['min_order'] <= m <= meta['max_order']
                    ):
                        continue
                    shift = m - meta['min_order']
                    P = [[0] * shift + [int(x) for x in part] for part in A]
                    P = [part + [0] * (m - len(part)) for part in P]
                    norm = ar.norm(P)
                    checked_form(P, c, C, m, norm)
                    counts[m] += 1
                    if best[m] is None or norm < best[m][0]:
                        best[m] = (norm, P)
            ar.need(
                {str(k): v for k, v in counts.items()} == info['counts'],
                'exact single-identity admissibility counts',
            )
            for m, got in best.items():
                stored = item['best'][str(m)]
                if got is None:
                    ar.need(
                        stored is None,
                        'no feasible shifted form in the declared cut grid',
                    )
                else:
                    ar.need(
                        got == (Q(stored['norm']), stored['form']),
                        'cheapest constructed shift in the declared finite grid',
                    )


def checked_form(P, c, C, m, norm):
    ar.need(
        len(P) == 3 and all((len(p) == m for p in P)),
        'len(P) == 3 and all((len(p) == m for p in P))',
    )
    ar.need(P[1][-1] == P[2][-1] == 0, 'P[1][-1] == P[2][-1] == 0')
    ar.need(
        all((type(x) is int for p in P for x in p)),
        'all((type(x) is int for p in P for x in p))',
    )
    ar.need(
        reduce(math.gcd, (x for p in P for x in p), 0) == 1,
        'reduce(math.gcd, (x for p in P for x in p), 0) == 1',
    )
    fs = {1: c, 2: ar.conv(c, c, 2 * m - 2)}
    ar.need(
        not any(ar.series(P, fs, 2 * m - 2)), 'not any(ar.series(P, fs, 2 * m - 2))'
    )
    ar.need(ar.norm(P) == Q(norm), 'ar.norm(P) == Q(norm)')
    if C is not None:
        ar.need(ar.source_check(c, C, len(c)), 'ar.source_check(c, C, len(c))')
        I = ar.evaluate(P, -C, m)
        ar.need(
            I != 0 and I % 2 ** (2 * m - 2) == 0, 'I != 0 and I % 2 ** (2 * m - 2) == 0'
        )


def replay_weights(row):
    w = row['witness']
    if w is None:
        return
    s = row['summary']
    m = s['m']
    degree = s['degree']
    c = row['c']
    C = row['C']
    P = w['form']
    checked_form(P, c, C, m, w['norm'])
    gens = []
    for rec in row['generators']:
        A, meta = pc.primitive_identity(c, rec['cuts'])
        ar.need(meta['gcd'] == rec['gcd'], "meta['gcd'] == rec['gcd']")
        ar.need(meta['ratio'] == rec['ratio'], "meta['ratio'] == rec['ratio']")
        gens.append(A)
    width = max((max((len(p) for p in A)) for A in gens)) + degree
    const = [pc.as_rows(A, width) for A in gens]
    free = []
    for A in const:
        for a in range(degree):
            B = [[0] * width for j in range(3)]
            for j, p in enumerate(A):
                for k, x in enumerate(p):
                    if x:
                        B[j][k + a] -= 2 * x
                        B[j][k + a + 1] += 3 * x
            free.append(B)
    coeff = list(map(Q, w['certificate']['weights']))
    t = coeff[len(free) :]
    ar.need(
        all((x >= 0 for x in t)) and any((x > 0 for x in t)),
        'all((x >= 0 for x in t)) and any((x > 0 for x in t))',
    )
    ar.need(
        [str(x) for x in t] == w['certificate']['positive_constants'],
        "[str(x) for x in t] == w['certificate']['positive_constants']",
    )
    allcols = free + const
    ar.need(len(coeff) == len(allcols), 'len(coeff) == len(allcols)')
    out = [
        [sum((x * A[j][a] for x, A in zip(coeff, allcols))) for a in range(width)]
        for j in range(3)
    ]
    target = [p + [0] * (width - m) for p in P]
    ar.need(out == target, 'out == target')
    den = reduce(math.lcm, (x.denominator for x in coeff), 1)
    ar.need(
        str(den) == w['certificate']['denominator'],
        "str(den) == w['certificate']['denominator']",
    )
    ints = [[int(den * x) for x in p] for p in out]
    ar.need(
        reduce(math.gcd, (x for p in ints for x in p), 0) == den,
        'reduce(math.gcd, (x for p in ints for x in p), 0) == den',
    )
    ar.need(
        str(den) == w['certificate']['complete_cleared_content'],
        "str(den) == w['certificate']['complete_cleared_content']",
    )
    a, b, d = ar.image(P, m)
    ar.need(a > 0 and b < 0 and (d > 0), 'a > 0 and b < 0 and (d > 0)')
    if 'formal_valuation' in w:
        v = (
            ar.evaluate(P, ar.residue(c, w['source_precision']), m)
            % 2 ** w['source_precision']
        )
        ar.need(
            (None if not v else ar.v2(v)) == w['formal_valuation'],
            "(None if not v else ar.v2(v)) == w['formal_valuation']",
        )


def replay_cones():
    for row in read('positive_weights.json'):
        replay_weights(row)
    rows = read('cone_systems.json')
    for row in rows:
        name = row['source']
        c = row['c']
        m = row['m']
        C = row['C']
        data = pc.build(c, m, row['degree'], row['count'])
        ar.need(
            json.loads(json.dumps(data['records'])) == row['generators'],
            'complete ordered cone generators',
        )
        ar.need(
            [[str(x) for x in r] for r in data['quotient']] == row['quotient'],
            "[[str(x) for x in r] for r in data['quotient']] == row['quotient']",
        )
        if row['status'] == 'separated':
            y = list(map(Q, row['dual']))
            dots = [
                sum((a * r[j] for a, r in zip(y, data['quotient'])))
                for j in range(len(data['gens']))
            ]
            ar.need(all((x > 0 for x in dots)), 'all((x > 0 for x in dots))')
            ar.need(
                [str(x) for x in dots] == row['dual_dots'],
                "[str(x) for x in dots] == row['dual_dots']",
            )
        elif row['status'] == 'feasible':
            t = list(map(Q, row['t']))
            ar.need(
                sum(t) == 1 and all((x >= 0 for x in t)),
                'sum(t) == 1 and all((x >= 0 for x in t))',
            )
            ar.need(
                all(
                    (sum((x * y for x, y in zip(r, t))) == 0 for r in data['quotient'])
                ),
                "all((sum((x * y for x, y in zip(r, t))) == 0 for r in data['quotient']))",
            )
            w = pc.recover(data, t, m, c)
            ar.need(
                {k: v for k, v in w.items() if k != 'norm_log2'}
                == {
                    k: v
                    for k, v in row['witness'].items()
                    if k not in ('source_integer', 'norm_log2')
                },
                'complete rational recovery',
            )
            checked_form(w['form'], c, C, m, w['norm'])
        else:
            raise AssertionError('unresolved result is not a certificate')


def replay_discriminants():
    rows = read('discriminants.json')
    for row in rows:
        c = row['c']
        C = row['C']
        m = row['m']
        forms = row['forms']
        original, fs = ar.lattice(c, m)
        mat = lambda arr: fmpz_mat([[x for p in P for x in p] for P in arr])
        ar.need(
            mat(original).hnf() == mat(forms).hnf(),
            'mat(original).hnf() == mat(forms).hnf()',
        )
        ar.need(
            all((not any(ar.series(P, fs, 2 * m - 2)) for P in forms)),
            'all((not any(ar.series(P, fs, 2 * m - 2)) for P in forms))',
        )
        images = [list(ar.image(P, m)) for P in forms]
        g = reduce(math.gcd, (x for v in images for x in v), 0)
        ar.need(str(g) == row['image_content'], "str(g) == row['image_content']")
        vv = [[x // g for x in v] for v in images]
        short = [i for i, P in enumerate(forms) if ar.norm(P) ** 2 < Q(3, 2) ** m]
        ar.need(short == row['short_indices'], "short == row['short_indices']")
        ar.need(
            [pd.field_type([vv[i] for i in short], p) for p in (5, 7, 11)]
            == row['short_images'],
            "[pd.field_type([vv[i] for i in short], p) for p in (5, 7, 11)] == row['short_images']",
        )
        if row['source'] in ('half_clock', 'unit327'):
            ar.need(
                all(x['rank'] == 3 for x in row['short_images']),
                'short images span all three coordinates at each tested prime',
            )
        if row['source'] == 'four_even_blocks':
            literal = [0] * len(c)
            j = 0
            while j * (j + 3) // 2 < len(c):
                literal[j * (j + 3) // 2] = 15 * 16**j
                j += 1
            ar.need(c == literal, 'c == literal')
            ar.need(
                all((all((x % 15 == 0 for x in P[0])) for P in forms)),
                'all((all((x % 15 == 0 for x in P[0])) for P in forms))',
            )
            ar.need(
                all((ar.image(P, m)[0] % 5 == 0 for P in forms)),
                'all((ar.image(P, m)[0] % 5 == 0 for P in forms))',
            )
            ar.need(row['selected']['prime'] == 7, "row['selected']['prime'] == 7")
            ar.need(
                (Q(row['selected']['norm']) < Q(4, 3) ** m) == (m == 43),
                'adaptive-prime control lies on the declared side of the finite price',
            )
        for key in ('selected', 'rootfree'):
            w = row[key]
            if w is None:
                continue
            P = w['form']
            checked_form(P, c, C, m, w['norm'])
            e = ar.image(P, m)
            g = math.gcd(*e)
            v = [x // g for x in e]
            ar.need(v == w['primitive_image'], "v == w['primitive_image']")
            ar.need(
                pd.rational_positive_roots(v) == [],
                'pd.rational_positive_roots(v) == []',
            )
            ar.need(
                str(pd.discr(v)) == w['discriminant'],
                "str(pd.discr(v)) == w['discriminant']",
            )
            if key == 'selected':
                p = w['prime']
                ar.need(
                    pow(pd.discr(v) % p, (p - 1) // 2, p) == p - 1,
                    'pow(pd.discr(v) % p, (p - 1) // 2, p) == p - 1',
                )
            j = ar.evaluate(P, ar.residue(c, w['precision']), m) % 2 ** w['precision']
            ar.need(
                (None if j == 0 else ar.v2(j)) == w['formal_valuation'],
                "(None if j == 0 else ar.v2(j)) == w['formal_valuation']",
            )
        if C is not None:
            Is = [ar.evaluate(P, -C, m) for P in forms]
            k = min((ar.v2(x) for x in Is if x), default=None)
            ar.need(k == row['source_k'], "k == row['source_k']")
            if row['source'] in ('x27', 'nonliteral3'):
                floor = Q(2**k, 3 ** (m - 1) * C * C)
                ar.need(Q(3, 2) ** m < floor * floor, 'Q(3, 2) ** m < floor * floor')
                ar.need(
                    all((Is[i] == 0 for i in short)), 'all((Is[i] == 0 for i in short))'
                )
                ar.need(
                    Q(row['selected']['norm']) >= floor,
                    "Q(row['selected']['norm']) >= floor",
                )
                ar.need(
                    all(
                        (
                            set(t['common_roots']) == {-C % t['prime']}
                            for t in row['short_images']
                        )
                    ),
                    "all((set(t['common_roots']) == {-C % t['prime']} for t in row['short_images']))",
                )


def test_plane_lemma():
    for p in (3, 5, 7, 11):
        seen = set()
        for raw in itertools.product(range(p), repeat=3):
            if not any(raw):
                continue
            k = next((i for i, x in enumerate(raw) if x))
            inv = pow(raw[k], -1, p)
            n = tuple((x * inv % p for x in raw))
            if n in seen:
                continue
            seen.add(n)
            basis = []
            for j in range(3):
                if j == k:
                    continue
                v = [0, 0, 0]
                v[j] = 1
                v[k] = -n[j] % p
                basis.append(v)
            record = pd.field_type(basis, p)
            s, t, u = n
            tangent = (t * t - s * u) % p == 0
            ar.need(record['rank'] == 2, "record['rank'] == 2")
            ar.need(
                (record['nonsplit_coordinates'] is None) == tangent,
                "(record['nonsplit_coordinates'] is None) == tangent",
            )
            ar.need(
                bool(record['common_roots']) == tangent,
                "bool(record['common_roots']) == tangent",
            )
        ar.need(len(seen) == p * p + p + 1, 'len(seen) == p * p + p + 1')


def rational_controls():
    L = 40
    m = 8
    controls = [
        ('native', [2**i for i in range(L)], Q(2, 3), 3),
        ('signed', [2 ** (i // 2) if i % 2 == 0 else 0 for i in range(L)], Q(2, 3), -9),
        (
            'quinary',
            [7 * 8 ** ((i - 2) // 2) if i >= 2 and i % 2 == 0 else 0 for i in range(L)],
            Q(2, 5),
            4,
        ),
    ]
    for name, c, rho, C in controls:
        forms, fs = ar.lattice(c, m)
        for P in forms:
            v = [sum((Q(x) * rho**i for i, x in enumerate(p))) for p in P]
            ar.need(
                v[0] - C * v[1] + C * C * v[2] == 0,
                'v[0] - C * v[1] + C * C * v[2] == 0',
            )
            ar.need(
                v[1] * v[1] - 4 * v[0] * v[2] == (v[1] - 2 * C * v[2]) ** 2,
                'v[1] * v[1] - 4 * v[0] * v[2] == (v[1] - 2 * C * v[2]) ** 2',
            )
    ar.need(5**3 > 2**5, '5 ** 3 > 2 ** 5')
    ar.need(27 < 32 < 125 and 5 > 4, 'native and quinary closing margins')
    ar.need(
        all(Q(9, 4096) * M - Q(63, 4096) == Q(9 * (M - 7), 4096) for M in (0, 7, 11)),
        'unchanged Delta polynomial',
    )


def replay_transport():
    rows = read('transport.json')
    bykey = {}
    for row in rows:
        info = row['summary']
        m = info['m']
        s = info['s']
        c = row['c']
        C = row['C']
        bykey[info['source'], m, s] = row
        fs = {1: c, 2: ar.conv(c, c, len(c))}
        n = 2 * m - 2 + s
        cols = [(j, a) for j in (1, 2) for a in range(m - 1)]
        constraints = [[fs[j][ell - a] for j, a in cols] for ell in range(m, n)]
        basis = ar.kernel(constraints, len(cols))
        original = [ar.complete(v, cols, fs, m) for v in basis]
        mat = lambda arr: fmpz_mat([[x for p in P for x in p] for P in arr])
        ar.need(
            mat(original).hnf() == mat(row['forms']).hnf(),
            "mat(original).hnf() == mat(row['forms']).hnf()",
        )
        P = row['witness']['form']
        norm = Q(row['witness']['norm'])
        checked_form(P, c, C, m, norm)
        res = ar.series(P, fs, len(c))
        contact = next((i for i, x in enumerate(res) if x))
        ar.need(contact == info['contact'] == n, "contact == info['contact'] == n")
        for t in range(s + 1):
            A = [[0] * t + p for p in P]
            ar.need(
                not any(ar.series(A, fs, 2 * (m + t) - 2)),
                'not any(ar.series(A, fs, 2 * (m + t) - 2))',
            )
            ar.need(ar.norm(A) == ar.RHO**t * norm, 'ar.norm(A) == ar.RHO ** t * norm')
            ar.need(
                ar.image(A, m + t) == tuple((2**t * x for x in ar.image(P, m))),
                'ar.image(A, m + t) == tuple((2 ** t * x for x in ar.image(P, m)))',
            )
        ar.need(
            any(ar.series([[0] * (s + 1) + p for p in P], fs, 2 * (m + s + 1) - 2)),
            'any(ar.series([[0] * (s + 1) + p for p in P], fs, 2 * (m + s + 1) - 2))',
        )
    for w in read('regeneration.json'):
        m = w['order']
        s = w['surplus']
        c = w['c']
        C = w['C']
        P = w['form']
        row = bykey[w['source'], m, s]
        forms = sorted(row['forms'], key=ar.norm)
        cert = w['certificate']
        if 'retained_seed' in cert:
            ar.need(P == row['witness']['form'], "P == row['witness']['form']")
        else:
            inds = cert['basis_indices']
            coef = cert['coefficients']
            ar.need(
                P
                == [
                    [
                        sum((a * forms[i][j][b] for a, i in zip(coef, inds)))
                        for b in range(m)
                    ]
                    for j in range(3)
                ],
                'P == [[sum((a * forms[i][j][b] for a, i in zip(coef, inds))) for b in range(m)] for j in range(3)]',
            )
        ar.need(
            w['complete_content'] == math.gcd(*(x for p in P for x in p)),
            "w['complete_content'] == math.gcd(*(x for p in P for x in p))",
        )
        ar.need(w['complete_content'] % 5 != 0, "w['complete_content'] % 5 != 0")
        ar.need(w['complete_content'] == 1, 'full affine output is primitive')
        ar.need(ar.norm(P) == Q(w['norm']), "ar.norm(P) == Q(w['norm'])")
        fs = {1: c, 2: ar.conv(c, c, len(c))}
        ar.need(
            not any(ar.series(P, fs, 2 * m - 2 + s)),
            'not any(ar.series(P, fs, 2 * m - 2 + s))',
        )
        ar.need(
            [x % 5 for x in ar.image(P, m)] == w['target'],
            "[x % 5 for x in ar.image(P, m)] == w['target']",
        )
        ar.need(
            w['state'] == [4, 2, 2] and pd.discr(w['state']) % 5 == 2,
            "w['state'] == [4, 2, 2] and pd.discr(w['state']) % 5 == 2",
        )
        ar.need(
            Q(w['endpoint_norm']) == Q(w['norm']) * ar.RHO**s,
            "Q(w['endpoint_norm']) == Q(w['norm']) * ar.RHO ** s",
        )
        for t in range(s + 1):
            A = [[0] * t + p for p in P]
            ar.need(
                not any(ar.series(A, fs, 2 * (m + t) - 2)),
                'not any(ar.series(A, fs, 2 * (m + t) - 2))',
            )
            ar.need(
                [pow(2, -m - t, 5) * x % 5 for x in ar.image(A, m + t)] == w['state'],
                "[pow(2, -m - t, 5) * x % 5 for x in ar.image(A, m + t)] == w['state']",
            )
        if C is not None:
            ar.need(
                ar.evaluate(P, -C, m) == int(w['source_value']) != 0,
                "ar.evaluate(P, -C, m) == int(w['source_value']) != 0",
            )
            ar.need(
                int(w['source_value']) % 2 ** (2 * m - 2 + s) == 0,
                "int(w['source_value']) % 2 ** (2 * m - 2 + s) == 0",
            )
        if w['source'] == 'half_clock':
            ar.need(Q(w['norm']) < Q(4, 3) ** m, "w['below_bare_gamma']")


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    sys.set_int_max_str_digits(0)
    ctx.threads = 1
    check_domains()
    replay_geometry()
    replay_single_identities()
    replay_cones()
    replay_discriminants()
    test_plane_lemma()
    rational_controls()
    replay_transport()
    return ar.CHECK.finish()


if __name__ == '__main__':
    raise SystemExit(main())
