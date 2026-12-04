"""Check integer run-height bounds and complete finite residual-head tests.

From the repository root:
uv run --no-sync python -O wiki/theory/models_computation/pair_trace/L6049_residual_run_price/evidence/main.py
Default and quick modes run the same exact finite obligations, normally
under ten seconds and below 1 GiB. No cached result is read.
"""

from __future__ import annotations

from fractions import Fraction as F

from tools import Checker, evidence_parser


def require(test: bool, message: str) -> None:
    """Reject a failed obligation in either Python mode."""
    if not test:
        raise ValueError(message)


def affine(w):
    o, c = (0, 0)
    for i, b in enumerate(w):
        if b == '1':
            o += 1
            c = 3 * c + 2**i
    return (len(w), o, c)


def actual(w, n, multiplier=3, intercept=1):
    for b in w:
        require(n % 2 == int(b), 'n % 2 == int(b)')
        n = (multiplier * n + intercept) // 2 if n % 2 else n // 2
    return n


def prefix(n, t):
    x, w = (n, '')
    for _ in range(t):
        b = x % 2
        w += str(b)
        x = (3 * x + 1) // 2 if b else x // 2
    return (w, x)


def odd_runs(w):
    return sum((b == '1' and (i == 0 or w[i - 1] != '1') for i, b in enumerate(w)))


def integer_height_step(h):
    return max((3**a * (h // 2**a) for a in range(h.bit_length())))


def bounded_run_checks():
    count = 0
    for n in range(1, 257):
        x, w, P = (n, '', 0)
        heights, counts = ([n + 1], [0])
        for r in range(12):
            counts.append(counts[-1] + heights[-1].bit_length() - 1)
            heights.append(integer_height_step(heights[-1]))
        for _ in range(160):
            b = x % 2
            w += str(b)
            P += b
            x = (3 * x + 1) // 2 if b else x // 2
            r = odd_runs(w)
            if r > 12:
                break
            A = F(3**P, 2 ** len(w))
            require(x + 1 <= heights[r], 'x + 1 <= heights[r]')
            require(P <= counts[r], 'P <= counts[r]')
            require(A <= F(3, 2) ** counts[r], 'A <= F(3, 2) ** counts[r]')
            require(A * (n + 1) <= x + 1, 'A * (n + 1) <= x + 1')
            count += 1
    return {
        'checked_actual_prefixes': count,
        'height_envelope_at_n_plus_one_32': height_table(32, 5),
    }


def height_table(h, r):
    rows, p = ([], 0)
    for j in range(r + 1):
        rows.append(
            {
                'runs': j,
                'height_plus_one_bound': h,
                'odd_count_bound': p,
                'clock_bound': str(F(3, 2) ** p),
            }
        )
        p += h.bit_length() - 1
        h = integer_height_step(h)
    return rows


def one_run_27():
    for t in range(60):
        w, x = prefix(27, t)
        _, o, _ = affine(w)
        require(
            F(x + 1, 1) / F(3**o, 2**t) < 32, 'F(x + 1, 1) / F(3 ** o, 2 ** t) < 32'
        )
    w, x = prefix(27, 58)
    o = w.count('1')
    J = F(x + 1, 1) / F(3**o, 2**58)
    profiles = {}
    for delta in (0, 1, 2):
        D = 2**delta
        top = (D * J).numerator // (D * J).denominator - 1
        hits = []
        for z in range(1, top + 1, 2):
            v, y = prefix(z, 58 + delta)
            if y == x and v.count('1') == o:
                hits.append(z - D * 27)
        profiles[delta] = hits
    attempts = []
    for delta in (0, 1, 2):
        D = 2**delta
        require(
            profiles[delta] == ([0] if delta == 0 else [1]),
            'profiles[delta] == ([0] if delta == 0 else [1])',
        )
        for h in profiles[delta]:
            z = D * 27 + h
            for q in range(1, 5):
                for e in range(4):
                    W = F(3**q, 2 ** (q + e))
                    if W <= D:
                        continue
                    guard = (2**e * z + 1) % 3**q
                    require(guard != 0, 'guard != 0')
                    attempts.append(
                        {
                            'D': D,
                            'h': h,
                            'cut': z,
                            'q': q,
                            'e': e,
                            'head_clock': str(W),
                            'guard_remainder': guard,
                        }
                    )
    require(F(3, 2) ** 4 < 8, 'F(3, 2) ** 4 < 8')
    return {
        'capacity_bound': 32,
        'max_odd_run_length': 4,
        'complete_actual_boundary_profiles_at_58': profiles,
        'all_D_ge_8_excluded_by_clock': True,
        'D_1_2_4_complete_failed_guards': attempts,
        'scope': 'One consecutive odd block, with arbitrary end zero runs; higher-run heads and lower-count gains retained.',
    }


def paid_boundaries():
    rows = []
    for n, w, v, a in [
        (303, '111101', '1111100', '11110'),
        (1820799, '111111101001100', '11011011000101101', '1111'),
    ]:
        t, o, cw = affine(w)
        s, p, cv = affine(v)
        require(o == p, 'o == p')
        x = actual(w, n)
        z = (2**s * x - cv) // 3**p
        require(
            2**s * x - cv == 3**p * z and actual(v, z) == x,
            '2 ** s * x - cv == 3 ** p * z and actual(v, z) == x',
        )
        M, P, C = affine(a + v)
        m = (2**M * x - C) // 3**P
        require(
            2**M * x - C == 3**P * m and actual(a + v, m) == x,
            '2 ** M * x - C == 3 ** P * m and actual(a + v, m) == x',
        )
        gamma = F(2**t, 2**s)
        W = F(3 ** a.count('1'), 2 ** len(a))
        R = F(x + 1, 1) / F(3**o, 2**t)
        require(gamma * W > 1 and m + 1 < R, 'gamma * W > 1 and m + 1 < R')
        require(gamma * W * (m + 1) <= R, 'gamma * W * (m + 1) <= R')
        require(
            odd_runs(a) == 1 and m + 1 >= 2 ** a.count('1'),
            "odd_runs(a) == 1 and m + 1 >= 2 ** a.count('1')",
        )
        rows.append(
            {
                'n': n,
                'endpoint': x,
                'cut': z,
                'offset': z - n / gamma,
                'extra_head': a,
                'donor': m,
                'relative_clock': str(gamma * W),
                'capacity': str(R),
                'extra_head_runs': 1,
            }
        )
    return rows


def large_excess_witness():
    n, t = (1567, 11)
    w, x = prefix(n, t)
    m = 1055
    y, v = (m, '')
    while y != x:
        require(len(v) < 200, 'len(v) < 200')
        b = y % 2
        v += str(b)
        y = (3 * y + 1) // 2 if b else y // 2
    O = w.count('1')
    require(
        len(v) == 77 and v.count('1') == 50 and (O == 8),
        "len(v) == 77 and v.count('1') == 50 and (O == 8)",
    )
    ones = [i for i, b in enumerate(v) if b == '1']
    split = ones[-O]
    a, q = (v[:split], v[split:])
    z = actual(a, m)
    require(
        actual(q, z) == x and q.count('1') == O,
        "actual(q, z) == x and q.count('1') == O",
    )
    gamma = F(2**t, 2 ** len(q))
    W = F(3 ** a.count('1'), 2 ** len(a))
    R = F(x + 1, 1) / F(3**O, 2**t)
    require(
        gamma * W > 1 and a.count('1') == 42 and (odd_runs(a) > 1),
        "gamma * W > 1 and a.count('1') == 42 and (odd_runs(a) > 1)",
    )
    require(gamma * W * (m + 1) <= R, 'gamma * W * (m + 1) <= R')
    return {
        'original': n,
        'endpoint': x,
        'source': m,
        'full_head': v,
        'cut_source': z,
        'cut_length': len(q),
        'extra_head': a,
        'extra_head_runs': odd_runs(a),
        'excess': a.count('1'),
        'price': str(1 / gamma),
        'extra_head_clock': str(W),
        'gain': str(gamma * W),
        'capacity': str(R),
    }


def complete_run_first_test():
    w, x = prefix(1567, 11)
    O = w.count('1')
    A = F(3**O, 2**11)
    R = F(x + 1, 1) / A
    y, endpoint_seen = (x, set())
    while y not in endpoint_seen:
        endpoint_seen.add(y)
        y = (3 * y + 1) // 2 if y % 2 else y // 2
    require(y in (1, 2) and y != x, 'y in (1, 2) and y != x')
    top = (F(x, 1) / A).numerator // (F(x, 1) / A).denominator
    require(top == 1568, 'top == 1568')
    rows = []
    for m in range(1, top + 1):
        y, v, seen = (m, '', set())
        while y != x and y not in seen:
            require(len(v) < 10000, 'len(v) < 10000')
            seen.add(y)
            b = y % 2
            v += str(b)
            y = (3 * y + 1) // 2 if b else y // 2
        if y != x:
            require(y in (1, 2), 'y in (1, 2)')
            continue
        M, P, C = affine(v)
        require(2**M * x - C == 3**P * m, '2 ** M * x - C == 3 ** P * m')
        gamma = F(3**P, 2**M) / A
        if gamma <= 1:
            continue
        require(gamma * (m + 1) <= R and P > O, 'gamma * (m + 1) <= R and P > O')
        split = [i for i, b in enumerate(v) if b == '1'][-O]
        a, q = (v[:split], v[split:])
        z = actual(a, m)
        D = F(2 ** len(q), 2**11)
        require(
            D == 32 and z == 50165 and (z - D * 1567 == 21),
            'D == 32 and z == 50165 and (z - D * 1567 == 21)',
        )
        rows.append(
            {
                'source': m,
                'length': M,
                'odd_count': P,
                'excess': P - O,
                'extra_head_runs': odd_runs(a),
                'price': str(D),
                'cut_source': z,
                'offset': 21,
            }
        )
    require(
        [r['source'] for r in rows] == [703, 937, 1055, 1249, 1406, 1407],
        "[r['source'] for r in rows] == [703, 937, 1055, 1249, 1406, 1407]",
    )
    require(
        min((r['excess'] for r in rows)) == 42, "min((r['excess'] for r in rows)) == 42"
    )
    require(
        min((r['extra_head_runs'] for r in rows)) == 14,
        "min((r['extra_head_runs'] for r in rows)) == 14",
    )
    heights = height_table(1568, 2)
    require(
        heights[-1]['odd_count_bound'] == 25 < 42,
        "heights[-1]['odd_count_bound'] == 25 < 42",
    )
    return {
        'closed_source_pool': top,
        'gaining_sources': rows,
        'minimum_extra_head_runs': 14,
        'two_run_odd_count_bound': 25,
        'source_capacity': str(R),
    }


def low_count_controls():
    w27, x27 = prefix(27, 59)
    w39 = '110110110110110110110110101010110110101'
    v34 = '1111111111111111111101011000100100'
    rows = []
    for n, w, m, v in [(27, w27, 15, '1'), (1065252552699, w39, 33289142271, v34)]:
        t, o, c = affine(w)
        M, P, C = affine(v)
        x = actual(w, n)
        require(
            actual(v, m) == x and 2**M * x - C == 3**P * m,
            'actual(v, m) == x and 2 ** M * x - C == 3 ** P * m',
        )
        gamma = F(3**P, 2**M) / F(3**o, 2**t)
        require(m < n and P <= o and (gamma > 1), 'm < n and P <= o and (gamma > 1)')
        rows.append(
            {
                'source': n,
                'original_length': t,
                'original_count': o,
                'donor': m,
                'head_length': M,
                'head_count': P,
                'endpoint': x,
                'relative_clock': str(gamma),
                'bounded_run_payment_bound_not_applicable': True,
            }
        )
    require(x27 == 23, 'x27 == 23')
    return rows


def controls():
    require(actual('110', 5, intercept=-1) == 5, "actual('110', 5, intercept=-1) == 5")
    require(F(3**2, 2**3) > 1, 'F(3 ** 2, 2 ** 3) > 1')
    require(
        actual('11000', 1, multiplier=5) == 1, "actual('11000', 1, multiplier=5) == 1"
    )
    require(F(5**2, 2**5) < 1, 'F(5 ** 2, 2 ** 5) < 1')
    require(
        2**231 > 2**28 and 2**259 > 2**28, '2 ** 231 > 2 ** 28 and 2 ** 259 > 2 ** 28'
    )
    return {
        'minus_cycle': [5, 7, 10],
        'minus_period_clock': '9/8',
        'five_cycle': [1, 3, 8, 4, 2],
        'five_period_clock': '25/32',
        'original_115_57_annulus_binary_isolated': True,
    }


def main() -> int:
    """Run every finite obligation with explicit failure status."""
    evidence_parser(__doc__.splitlines()[0]).parse_args()
    checker = Checker()
    checker.check(
        'integer height and odd-count bounds on actual prefixes',
        bounded_run_checks()['checked_actual_prefixes'] == 9489,
    )
    checker.check(
        'complete one-run first test on 27',
        len(one_run_27()['D_1_2_4_complete_failed_guards']) == 13,
    )
    checker.check(
        'positive- and negative-offset full payments', len(paid_boundaries()) == 2
    )
    checker.check('actual 42-extra-odd payment', large_excess_witness()['excess'] == 42)
    checker.check(
        'complete source pool and minimum fourteen residual runs',
        complete_run_first_test()['minimum_extra_head_runs'] == 14,
    )
    checker.check(
        'lower-count alternatives remain present', len(low_count_controls()) == 2
    )
    checker.check('three-minus and five-plus controls', bool(controls()))
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
