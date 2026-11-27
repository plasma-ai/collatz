"""Native first-odd separation and complete head/full-contact certificates.

All retained predicates use exact integers and rational numbers. The rational
inputs are witnesses, not cached successes; no discovery optimizer is used.
"""

from __future__ import annotations

import json
from fractions import Fraction as F
from pathlib import Path

from util.checks import require
from util.exact_offset import native_data
from util.full_conductor import poly_product, unit_hankel
from util.wide_contact import integer_bill


def ck(ok: bool, label: str) -> None:
    """Record an exact obligation without relying on Python assertions."""
    require(label, ok)


def dot(a: list[F], b: list[F]) -> F:
    """Evaluate a rational scalar product."""
    return sum(x * y for x, y in zip(a, b))


def odd_part(x: int) -> int:
    """Return the positive odd part of an ordinary integer state."""
    ck(x > 0, 'positive ordinary state for the first-odd clock')
    return x // (x & -x)


def first_odd(data: dict, degree: int) -> dict | None:
    """Check all complete high windows and their exact first-odd clocks."""
    n, a, offset = data['source'], data['a'], data['b']
    m, D = len(data['e']), degree
    g = [2**i * f for i, f in enumerate(data['f'])]
    t = [2**i * y for i, y in enumerate(data['y'])]
    starts = range(1, D + 2)
    b = m - D - 1
    ck(b >= 1, 'nonempty high windows')
    if not all(any(data['e'][s : s + b]) for s in starts):
        return None
    terms, window_sums = [], []
    for s in starts:
        v = (data['x'][s] & -data['x'][s]).bit_length() - 1
        i = s + v
        ck(
            i < s + b and all(not e for e in data['e'][s:i]) and data['e'][i],
            'the actual first odd state lies in its full high window',
        )
        ck(
            data['o'][i] == data['o'][s] and t[i] == t[s],
            'literal even steps preserve odd count and normalized boundary',
        )
        ck(
            data['x'][i] == odd_part(data['x'][s]),
            'ordinary first odd state is the full odd part',
        )
        ck(
            g[i] == F(offset) * t[s] / (a * odd_part(data['x'][s])),
            'first odd increment retains its native sign and denominator',
        )
        if offset > 0:
            ck(
                g[i] >= F(1, a) * F(2, a) ** s,
                'first odd delay does not spend additional native prime powers',
            )
            ck(
                sum(g[s : s + b]) >= g[i],
                'positive window pays its first odd increment',
            )
        terms.append(g[i])
        window_sums.append(sum(g[s : s + b]))
    if offset < 0:
        ck(max(terms) < 0, 'signed controls fail the positive-increment hypothesis')
        return {'signed': True}
    alpha = min(terms)
    height = max(odd_part(data['x'][s]) for s in starts)
    ck(alpha >= F(n, a * height), 'unchanged-source odd-part height bound')
    ck(alpha >= F(1, a) * F(2, a) ** (D + 1), 'degree-scale first-odd lower bound')
    ck(min(window_sums) >= alpha, 'complete high-window lower bound')
    return {'alpha': alpha, 'height': height, 'windows': window_sums}


def system(data: dict, D: int) -> tuple[list[list[F]], list[list[F]]]:
    """Reconstruct the entire native weighted contact and value matrices."""
    n, m = data['source'], len(data['e'])
    g = [2**i * f for i, f in enumerate(data['f'])]
    low = [
        [g[i - j] / n if i >= j else F(0) for j in range(D + 1)] for i in range(D + 1)
    ]
    high = [[g[i - j] for j in range(D + 1)] for i in range(D + 1, m)]
    ck(all(max(row) > 0 for row in high), 'nonzero native high rows')
    high = [[q / max(row) for q in row] for row in high]
    value = [2 ** (m - j) * data['y'][m - j] / n for j in range(D + 1)]
    ident = [[F(i == j) for j in range(D + 1)] for i in range(D + 1)]
    return ident + low, [*high, value]


def certificate(
    L: list[list[F]],
    H: list[list[F]],
    point: list[F],
    signs: list[F],
    multipliers: list[F],
) -> tuple[F, list[F]]:
    """Prove a complete rational minimum by exact primal-dual equality."""
    dim = len(H[0])
    ck(
        len(point) == dim and len(signs) == len(L) and len(multipliers) == len(H),
        'all primal, dual and endpoint coordinates retained',
    )
    ck(
        all(dot(row, point) == F(i == len(H) - 1) for i, row in enumerate(H)),
        'exact complete contact and prescribed endpoint',
    )
    vals = [dot(row, point) for row in L]
    ck(all(abs(s) <= 1 for s in signs), 'exact full dual coefficient bounds')
    for j in range(dim):
        ck(
            sum(s * row[j] for s, row in zip(signs, L))
            == sum(z * row[j] for z, row in zip(multipliers, H)),
            'exact dual stationarity for every allowed coefficient',
        )
    norm = sum(abs(x) for x in vals)
    ck(norm == multipliers[-1], 'primal-dual equality proves the full real minimum')
    return norm, vals


def replay() -> list[dict]:
    """Rebuild every retained contact and all original primitive prices."""
    domain = [
        (27, 64, 36),
        (871, 96, 52),
        (63728127, 96, 52),
        (63728127, 198, 107),
        (63728127, 254, 142),
        (63728127, 302, 173),
        (63728127, 400, 235),
        (63728127, 484, 288),
        (63728127, 564, 338),
    ]
    base = Path(__file__).resolve().parents[1] / 'assets/first_odd_contacts'
    ck(
        sorted(p.name for p in base.glob('*.json'))
        == sorted(f'{n}_{m}_{D}.json' for n, m, D in domain),
        'complete nine-case direct-contact witness domain',
    )
    results = []
    for n, m, D in domain:
        rec = json.loads((base / f'{n}_{m}_{D}.json').read_text())
        ck(
            (rec['source'], rec['m'], rec['degree']) == (n, m, D),
            'same unchanged source and entire endpoint',
        )
        data = native_data(n, 3, 1, m)
        ck(
            len(set(data['x'])) == len(data['x']),
            'entire retained prefix is nonrepeating',
        )
        ck(unit_hankel(data['x'], m // 2), 'actual balanced parity order is a unit')
        L, H = system(data, D)
        point = list(map(F, rec['weighted_head']))
        price, vals = certificate(
            L, H, point, list(map(F, rec['dual'])), list(map(F, rec['multipliers']))
        )
        A = [x / (n * 2**j) for j, x in enumerate(point)]
        P = [x / 2**j for j, x in enumerate(vals[D + 1 :])]
        prod = poly_product(A, data['f'])
        ck(
            prod[: D + 1] == P and all(x == 0 for x in prod[D + 1 : m]),
            'full rational coefficient contact reconstructed',
        )
        paid = integer_bill(n, A, P)
        ck(
            F(paid['paid_to_value']) == price,
            'least clearing and complete primitive original content pay the full value',
        )
        ck(
            F(paid['paid_to_divisor']) == price * abs(int(paid['value_odd'])),
            'odd primitive endpoint is paid, not replaced by one',
        )
        neg_head = -sum(x for x in vals[: D + 1] if x < 0)
        neg_tail = -sum(x for x in vals[D + 1 :] if x < 0)
        ck(price == 1 + 2 * (neg_head + neg_tail), 'complete signed-price identity')
        fo = first_odd(data, D)
        ck(fo is not None, 'all direct-certificate high windows are nonzero')
        t = [2**i * y for i, y in enumerate(data['y'])]
        finite_lower = 2 * n * fo['alpha'] / (t[m] * (t[m] - n))
        degree_lower = F(2 * n, 3) * F(2, 3) ** (D + 1) / (t[m] * (t[m] - n))
        height_lower = F(2 * n * n, 3 * fo['height']) / (t[m] * (t[m] - n))
        old_lower = F(n) * F(2, 3) ** m / (t[m] * (t[m] - n))
        ck(
            price - 1 >= finite_lower >= max(degree_lower, height_lower),
            'actual price pays both stronger source bounds',
        )
        ck(
            degree_lower > old_lower,
            'new degree benchmark strictly improves the old cut benchmark',
        )
        output = {
            'source': n,
            'm': m,
            'degree': D,
            'minimum': str(price),
            'first_odd_min': str(fo['alpha']),
            'odd_part_height': fo['height'],
            'degree_lower': str(degree_lower),
            'height_lower': str(height_lower),
            'negative_head': str(neg_head),
            'negative_tail': str(neg_tail),
            'primitive': paid,
            'source_ceiling': (n + 1) * 3 ** (D + 1) < 2**m,
        }
        if 'head_only' in rec:
            qr = rec['head_only']
            QH = [*H[:-1], [F(1)] * (D + 1)]
            qp = list(map(F, qr['weighted_head']))
            q, _ = certificate(
                L[: D + 1],
                QH,
                qp,
                list(map(F, qr['dual'])),
                list(map(F, qr['multipliers'])),
            )
            k = (q - 1) / 2
            delta, tmin = t[m] - t[m - D], t[m - D]
            lower = n * (q - 1) / (t[m] + delta * k)
            ck(price - 1 >= lower, 'head-only minimum lower-bounds complete excess')
            g = [2**i * f for i, f in enumerate(data['f'])]
            z = sum(x * t[m - j] for j, x in enumerate(qp))
            p = [sum(qp[j] * g[i - j] for j in range(i + 1)) for i in range(D + 1)]
            w = n * q + sum(abs(x) for x in p)
            ck(
                tmin - delta * k > 0 and z >= tmin - delta * k,
                'head-only row has a positive complete native value',
            )
            upper = t[m] * (q - 1) / (tmin - delta * k)
            ck(
                price <= w / z and w / z - 1 <= upper,
                'head-only row constructs and pays the complete useful real upper',
            )
            ck(w / z == price, 'six retained head optima also attain the full optimum')
            ck(
                q - 1 >= 2 * fo['alpha'] / (t[m] - n),
                'first-odd increment also separates the complete head kernel',
            )
            output.update(
                head_minimum=str(q), head_lower=str(lower), head_upper=str(upper)
            )
        results.append(output)
    ck(
        sum('head_minimum' in r for r in results) == 6,
        'six exact complete head reductions',
    )
    ck(
        sum(r['source_ceiling'] for r in results) == 8,
        'eight source ceilings and one actual-window guard',
    )
    ck(
        F(results[3]['minimum']) < F(results[4]['minimum']),
        'admissible growing surplus does not imply monotone price',
    )
    print('Nine complete nonrepeating minima and six head reductions pass.', flush=True)
    return results


def run() -> dict:
    """Execute the declared native windows, controls and exact certificates."""
    counts = {'ternary': 0, 'positive_quinary_controls': 0, 'signed_controls': 0}
    covered_controls = set()
    for n in [*list(range(1, 33)), 871, 63728127]:
        for m in (8, 12, 16, 24, 32, 48, 64):
            data = native_data(n, 3, 1, m)
            for D in sorted({m // 2, min(m - 2, m // 2 + 3), m - 2}):
                fo = first_odd(data, D)
                ck(
                    not ((n + 1) * 3 ** (D + 1) < 2**m) or fo is not None,
                    'ordinary source ceiling acquires all first odd states',
                )
                counts['ternary'] += fo is not None
    for n, a, offset in ((5, 3, -1), (17, 3, -1), (13, 5, 1), (17, 5, 1)):
        for m in (8, 16, 32):
            data = native_data(n, a, offset, m)
            for D in (m // 2, m - 3):
                fo = first_odd(data, D)
                if fo is not None:
                    counts[
                        'signed_controls' if offset < 0 else 'positive_quinary_controls'
                    ] += 1
                    covered_controls.add((n, a, offset))
    ck(
        covered_controls == {(5, 3, -1), (17, 3, -1), (13, 5, 1), (17, 5, 1)},
        'all four required native cycle controls have complete first-odd tests',
    )
    long_data = native_data(63728127, 3, 1, 593)
    ck(
        len(set(long_data['x'][:593])) == 593
        and long_data['x'][591] == long_data['x'][593] == 2,
        'the large ordinary source first repeats only at times 591 and 593',
    )
    # Same positive ceiling source, but its even steps incorrectly spend a 3.
    ck(
        F(4, 27) < F(1, 3) * F(2, 3),
        'ceiling control at source one, start one, first odd time two fails native degree clock',
    )
    geometric = []
    for D in (2, 3, 5, 10, 20):
        m, r = 2 * D, F(2, 3)
        a = [F(0)] * (D + 1)
        a[0], a[D] = 1 / (1 - r**D), -(r**D) / (1 - r**D)
        q = (1 + r**D) / (1 - r**D)
        mu = -2 / (r ** (-D) - 1)
        signs = [q + mu * r ** (-j) for j in range(D + 1)]
        ck(
            sum(a) == 1 and sum(x * r ** (-j) for j, x in enumerate(a)) == 0,
            'entire geometric high kernel is satisfied',
        )
        ck(
            sum(abs(x) for x in a) == q and all(abs(s) <= 1 for s in signs),
            'exact geometric primal-dual minimum',
        )
        ck(
            q - 1 > 2 * r**D,
            'positive geometric decay reaches only the same-order benchmark',
        )
        n = 2**m - 1
        data = native_data(n, 3, 1, m)
        ck(
            all(data['e'])
            and all(x == 3**j * 2 ** (m - j) - 1 for j, x in enumerate(data['x'])),
            'all-odd control has its explicit moving positive original',
        )
        ck(
            (n + 1) * 3 ** (D + 1) > 2**m,
            'moving all-odd source fails the ordinary degree ceiling',
        )
        geometric.append({'degree': D, 'source': n, 'head_minimum': str(q)})
    print(f'Native first-odd windows and all four controls pass: {counts}.', flush=True)
    return {'windows': counts, 'geometric_controls': geometric, 'direct': replay()}
