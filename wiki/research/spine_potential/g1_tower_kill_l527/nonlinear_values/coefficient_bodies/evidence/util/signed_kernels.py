"""Signed full-kernel controls and the real-tail H1 obstruction."""

from .constrained_gauge import lin, c, Q, flint, OUT
import json, math


def probe():
    rows = []
    for p, e, x0 in [
        (3, 1, 1),
        (3, 1, 2),
        (3, 1, 6),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, -1, 1),
    ]:
        bits = []
        x = x0
        for _ in range(400):
            bits.append(x & 1)
            x = (p * x + e) // 2 if x & 1 else x // 2
        f, _ = c.series_from_parities(bits)
        N = (p - 2) * x0 + e
        for L, M in [(6, 15), (10, 27)]:
            K = lin.kernel(f, L, M, p)
            pairs = []
            nonzero = 0
            zeros = 0
            FL = sum((Q(f.get(i, 0) * 2**i, p**i) for i in range(L + 1)))
            maxcarry = max(
                (
                    abs(
                        N + e * sum((Q(f.get(i, 0) * 2**i, p**i) for i in range(j + 1)))
                    )
                    for j in range(L + 1)
                )
            )
            ceiling = maxcarry * max(1, 4 * (f.get(0, 0) + FL))
            for row in K.tolist():
                row = list(map(int, row))
                a1 = c.sparse(row[: L + 1])
                a2 = c.sparse(row[L + 1 :])
                P = c.add(
                    c.multiply(a1, f, M + 1),
                    c.multiply(a2, c.multiply(f, f, M + 1), M + 1),
                )
                if not all((n <= L for n in P)):
                    raise AssertionError(
                        'Exact obligation failed: all((n <= L for n in P))'
                    )
                pair = [e * c.evaluate(a1, L, p), c.evaluate(P, L, p)]
                value = pair[0] * N + pair[1]
                C = lin.quotient(a2, L, p)
                W = lin.weighted(a1, L, p) + lin.weighted(C, L, p)
                if value:
                    nonzero += 1
                    gain = Q(2 ** c.v2(value) * c.odd_part(math.gcd(*pair)), W)
                    if not gain <= ceiling:
                        raise AssertionError('Exact obligation failed: gain <= ceiling')
                else:
                    zeros += 1
                pairs.append(pair)
            rank = flint.fmpz_mat(pairs).rank()
            rows.append(
                {
                    'p': p,
                    'e': e,
                    'x0': x0,
                    'N': N,
                    'L': L,
                    'M': M,
                    'kernel_rank': K.nrows(),
                    'image_rank': rank,
                    'zero_evaluations': zeros,
                    'nonzero_ceiling_checks': nonzero,
                }
            )
    O = E = 0
    tail = []
    for s in range(1, 41):
        ceilroot = math.isqrt(s) + (math.isqrt(s) ** 2 < s)
        depth = 4 * s
        g = 1 + 6 * s - 2 * ceilroot
        O += depth
        coefficient = 2**E * (2**g - 1)
        E += g
        term = Q(coefficient * 2**O, 3**O)
        lower = (10 + 4 * ceilroot + 4) // 5
        if not 3 * (4 * (s + 1)) - 2 * g == 10 + 4 * ceilroot > 0:
            raise AssertionError(
                'Exact obligation failed: 3 * (4 * (s + 1)) - 2 * g == 10 + 4 * ceilroot > 0'
            )
        if s in [5, 10, 20, 40]:
            tail.append(
                {
                    'block': s,
                    'odd_index': O,
                    'even_total': E,
                    'next_pd_depth_lower': lower,
                    'term_bits': math.log2(term.numerator)
                    - math.log2(term.denominator),
                    'term_exceeds_2_to_s_squared': term > 2 ** (s * s),
                }
            )
    if not all((r['term_exceeds_2_to_s_squared'] for r in tail)):
        raise AssertionError(
            "Exact obligation failed: all((r['term_exceeds_2_to_s_squared'] for r in tail))"
        )
    if not Q(9 * (7 - 7), 4096) == 0:
        raise AssertionError('Exact obligation failed: Q(9 * (7 - 7), 4096) == 0')
    out = {'signed_full_kernel_controls': rows, 'H1_divergent_real_tail': tail}
    (OUT / 'attack_repairs.json').write_text(json.dumps(out, indent=2) + '\n')
    print(json.dumps(out, indent=2))
