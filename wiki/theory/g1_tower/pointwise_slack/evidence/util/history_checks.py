"""Finite joint-history and pivot tests; no infinite-path assertion."""

from __future__ import annotations

import json
import math

import gmpy2 as gp
from gmpy2 import mpz

from .history_common import ASSETS, build, crt_ones, lg, v2
from .history_pairs import pair_info, prefix_data, run_path
from .history_pivots import compress, polynomial_controls
from .history_repairs import equal_clock_test, toll_prices
from .history_spans import analyse, coarse_cycles
from .history_support import check, set_checker


def fixture(name):
    raw = json.loads((ASSETS / f'{name}.json').read_text())
    source = mpz(raw['source'])
    edges = [(x['D'], x['K'], mpz(x['C'])) for x in raw['sequence']]
    banks, binary, _ = build(source, edges)
    check(
        all(c**1000 <= mpz(1) << (951 * k) for _, k, c in edges),
        f'{name}: every original floor',
    )
    cenv = raw['envelope_constant']
    check(
        all((m << b) <= (source * mpz(3) ** b << cenv) for m, b in zip(banks, binary)),
        f'{name}: original envelope',
    )
    return source, edges


def branch_test():
    def edges(bank):
        for d in range(2, 25):
            numerator = mpz(3) ** d * bank
            for k in range(2, 25):
                nxt = (numerator >> k) + 1
                c = (nxt << k) - numerator
                if gp.gcd(nxt, 6) == gp.gcd(c, 6) == 1 and c**1000 <= mpz(1) << (
                    951 * k
                ):
                    yield d, k, c, nxt

    counts = dict(up=0, down=0, tie=0, zero=0)
    positives = 0
    for d, k, c, m1 in edges(mpz(1)):
        for e, ell, t, _ in edges(m1):
            m, B, E, p = prefix_data(mpz(1), [(d, k, c), (e, ell, t)])
            row = pair_info(mpz(1), m, B, E, p, 1, 2)
            if row['zero']:
                counts['zero'] += 1
                continue
            a, b = B[1] + v2(p[1]['n']), B[2] + v2(p[2]['n'])
            counts['up' if a < b else 'down' if a > b else 'tie'] += 1
            positives += row['dyadic_positive'] or row['all_place_positive']
    check(
        counts == dict(up=9348, down=77, tie=86, zero=2791),
        'bounded valuation-branch census',
    )
    check(positives == 0, 'bounded two-edge test has no positive score')
    return dict(count=sum(counts.values()), orders=counts, positive_count=positives)


def cycle_guards():
    _, M, edges = next(coarse_cycles())
    m, B, E = build(M, edges)
    check(
        m[-1] == M and mpz(3) ** E[-1] < mpz(1) << B[-1], 'positive cycle contraction'
    )
    check(
        all((x << b) <= (M * mpz(3) ** b << 10) for x, b in zip(m, B)),
        'cycle envelope c=10',
    )
    r0, r1 = [mpz(3) ** d - (mpz(1) << k) for d, k, _ in edges[:2]]
    c0, c1 = edges[0][2], edges[1][2]
    det = r0 * c1 - r1 * c0
    bank = m[1]
    f0M, f1M, f0b, f1b = r0 * M + c0, r1 * M + c1, r0 * bank + c0, r1 * bank + c1
    check(
        det != 0 and bank != M and all(x != 0 for x in (f0M, f1M, f0b, f1b)),
        'fixed-cycle nonzero hypotheses',
    )
    fixed = det * (bank - M)
    s = v2(f0M) + v2(f1M)
    bound = (abs(fixed) >> v2(fixed)) << s
    v3 = lambda x: int(gp.remove(abs(x), 3)[1])
    rows = []
    for copies in (1, 2, 4, 8, 16):
        n, e = copies * B[-1] + B[1], copies * E[-1] + E[1]
        A, Z = mpz(3) ** e * f1M - (f1b << n), (f0b << n) - mpz(3) ** e * f0M
        u, v, w = A * f0M, Z * f1M, -(fixed << n)
        check(u + v + w == 0, 'fixed-cycle source relation')
        check(
            n + v2(f1b) > v2(f1M) and n + v2(f0b) > v2(f0M),
            'dyadic stabilization guard',
        )
        check(
            e + v3(f1M) > v3(f1b) and e + v3(f0M) > v3(f0b),
            'ternary stabilization guard',
        )
        check(v2(u) == v2(v) == s, 'fixed-cycle dyadic valuations')
        check(
            v3(u) == v3(f1b) + v3(f0M) and v3(v) == v3(f0b) + v3(f1M),
            'fixed-cycle ternary valuations',
        )
        G = gp.gcd(u, v)
        check(bound % G == 0, 'bounded primitive gcd')
        check(v2(w // G) == n + v2(fixed) - s, 'complete cycle span credit')
        row = compress(f'cycle_repeat_{copies}_phase_1', M, edges * copies + edges[:1])
        check(
            not row['complete_source_score']['all_positive'],
            'retained cycle source price',
        )
        rows.append(
            dict(
                copies=copies,
                N=n,
                E=e,
                log_gcd=lg(G),
                log_gcd_bound=lg(bound),
                sigma=v2(w // G),
                score=row['complete_source_score'],
            )
        )
    return rows


def run(checker, here=None):
    set_checker(checker)
    M, edges = fixture('slow_256')
    pairs = run_path('slow_256', M, edges)
    check(
        pairs['pairs'] == 517 and pairs['generic'] == 517,
        'slow path selected pair scope',
    )
    check(
        pairs['positive_dyadic'] == pairs['positive_all_place'] == 0, 'slow pair prices'
    )
    check(
        pairs['consecutive_certified_nonprofitable'] == 255,
        'all consecutive refined lower bounds',
    )
    spans = analyse('slow_256', M, edges)
    check(
        spans['triple_count'] == 522 and spans['nonzero_coordinate_relations'] == 1566,
        'slow path triple scope',
    )
    check(spans['optimistic_positive'] == 0, 'slow triple prices')
    tolls = toll_prices(M, edges)
    check(
        tolls['dyadic_positive'] == tolls['all_place_positive'] == 0,
        'original-toll difference prices',
    )
    pivots = compress('slow_256', M, edges)
    check(
        not pivots['complete_source_score']['all_positive'],
        'slow complete two-pivot price',
    )
    banks, binary, _ = build(M, edges)
    adaptive = []
    for scale in (4, 60):
        cuts = [len(edges)]
        while cuts[-1] > 0:
            end = cuts[-1]
            cuts.append(max(j for j in range(end) if scale * binary[j] <= binary[end]))
        cuts.reverse()
        blocks = [
            compress(f'scale_{scale}_{lo}_{hi}', banks[lo], edges[lo:hi])
            for lo, hi in zip(cuts, cuts[1:])
        ]
        check(
            all(
                row['rank_one']
                or row['complete_source_score']['zero']
                or not row['complete_source_score']['all_positive']
                for row in blocks
            ),
            f'scale {scale}: complete adaptive source prices',
        )
        boundary = sum(binary[j] + lg(banks[j]) for j in cuts[:-1])
        adaptive.append(
            dict(
                scale=scale, cuts=cuts, blocks=blocks, historical_boundary_cost=boundary
            )
        )
    controls = []
    for name, source, seq in list(polynomial_controls()) + [
        (name, *fixture(name)) for name in ('source_one', 'source_113')
    ]:
        row = run_path(name, source, seq)
        check(
            row['positive_dyadic'] == row['positive_all_place'] == 0,
            f'{name}: selected pair prices',
        )
        if name.startswith('inverse'):
            check(row['floor_failures'] == [0], f'{name}: paid entry fails floor')
        if name.startswith('forward'):
            expected = (
                []
                if name in ('forward_s1_b0', 'forward_s1_b1', 'forward_s2_b0')
                else [len(seq) - 1]
            )
            check(row['floor_failures'] == expected, f'{name}: actual closing floor')
        span_row = analyse(name, source, seq)
        toll_row = toll_prices(source, seq)
        pivot_row = compress(name, source, seq)
        check(span_row['optimistic_positive'] == 0, f'{name}: three-prefix prices')
        check(
            toll_row['dyadic_positive'] == toll_row['all_place_positive'] == 0,
            f'{name}: original-toll difference prices',
        )
        if not pivot_row['rank_one'] and not pivot_row['complete_source_score']['zero']:
            check(
                not pivot_row['complete_source_score']['all_positive']
                and not pivot_row['complete_source_score']['dyadic_positive'],
                f'{name}: complete pivot prices',
            )
        controls.append(
            dict(
                name=name,
                pairs=row,
                spans=span_row,
                tolls=toll_row,
                pivots=pivot_row,
            )
        )
    crt = []
    for ks in ([12, 13], [40] * 4, [40, 41, 42, 43]):
        source, seq = crt_ones(ks)
        row = dict(
            K=ks,
            source=str(source),
            pairs=run_path(str(ks), source, seq),
            refinements=equal_clock_test(source, seq),
            pivots=compress(str(ks), source, seq),
        )
        check(not row['pairs']['floor_failures'], 'CRT original floors')
        check(
            row['pairs']['positive_dyadic'] == row['pairs']['positive_all_place'] == 0,
            'CRT complete pair prices',
        )
        crt.append(row)
    check(
        crt[1]['pairs']['zero'] == 6 and crt[1]['pivots']['rank_one'],
        'equal CRT word is commuting',
    )
    commuting = []
    for ks in ([40] * 4, [2] * 3, [4] * 3):
        source, seq = crt_ones(ks)
        m, B, E = build(source, seq)
        q = mpz(3) ** ks[0] - (mpz(1) << ks[0])
        U = q * source + 1
        for bank, binary_clock, ternary_clock in zip(m, B, E):
            check(
                mpz(3) ** ternary_clock * U == (q * bank + 1) << binary_clock,
                'commuting source identity',
            )
            check(binary_clock <= v2(U) - 1, 'commuting nonzero source valuation')
        commuting.append(dict(K=ks, source=str(source), valuation=v2(U), N=B[-1]))
    cycle_spans = []
    for name, source, seq in coarse_cycles():
        row = analyse(name, source, seq * 2)
        check(row['optimistic_positive'] == 0, f'{name}: cycle triple scores')
        cycle_spans.append(row)
    omitted = []
    for name, seq in (
        ('tie', [(9, 2, 1), (5, 2, 1)]),
        ('reverse', [(17, 2, 1), (3, 2, 1)]),
        ('floor_free_profit', [(2, 2, 11), (2, 2, 167)]),
        ('zero_source_form', [(65, 2, 1), (3, 5, 5)]),
    ):
        row = run_path(name, mpz(1), seq)
        if name == 'floor_free_profit':
            check(
                row['floor_failures'] == [0, 1] and row['positive_dyadic'] == 1,
                'floor-free profit is outside floor model',
            )
        else:
            check(not row['floor_failures'], f'{name}: actual floor control')
        if name == 'zero_source_form':
            p = compress(name, mpz(1), seq)
            check(
                p['degenerate_forms'] == [False, True]
                and not p['source_projection_zero'],
                'nonreturn zero-form branch',
            )
        omitted.append(row)
    windows = []
    for r in range(1, 7):
        starts = []
        for j in range(len(edges) - r + 1):
            beta = binary[j + r] - binary[j]
            prod = math.prod(c for _, _, c in edges[j : j + r])
            if (mpz(1) << (100 * beta)) > (banks[j] * prod) ** 100 * (
                banks[j + r] << beta
            ):
                starts.append(j)
        check(
            len(starts) == (2, 4, 6, 7, 7, 8)[r - 1] and max(starts) <= 7,
            'bank-anchored finite window prices',
        )
        windows.append(dict(length=r, positive_starts=starts))
    native = []
    for base, d, k, c in ((3, 2, 3, -1), (5, 3, 7, 3)):
        for length in (1, 2, 4):
            T = mpz(0)
            for j in range(length):
                T = mpz(base) ** d * T + (mpz(c) << (j * k))
            q = mpz(base) ** (d * length) - (mpz(1) << (k * length))
            check(q + T == 0, 'native signed fixed-bank zero branch')
        native.append(dict(base=base, D=d, K=k, C=c))
    # A finite replay of the explicit scalar burst formula, not an integer path.
    B = 2
    bursts = []
    for j in range(1, 1025):
        burst = j >= 2 and j & (j - 1) == 0
        K = B if burst else j + 2
        if burst:
            check(K == B, 'scalar burst ratio equals one')
            bursts.append(dict(j=j, B=B, K=K))
        B += K
    return dict(
        pairs=pairs,
        spans=spans,
        tolls=tolls,
        pivots=pivots,
        adaptive=adaptive,
        controls=controls,
        crt=crt,
        omitted_branches=omitted,
        branches=branch_test(),
        cycles=cycle_guards(),
        commuting=commuting,
        cycle_spans=cycle_spans,
        windows=windows,
        native=native,
        scalar_bursts=bursts,
    )
