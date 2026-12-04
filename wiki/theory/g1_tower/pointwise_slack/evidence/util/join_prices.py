"""Complete fixed-point/first-difference join tests, not a path census."""

import json
import gmpy2 as gp
from gmpy2 import mpq, mpz
from util.clock_thresholds import path, crt_ones, require, lg, prod


def outside(checker, x):
    x = abs(mpz(x))
    require(checker, x > 0, 'nonzero outside input')
    return gp.remove(x >> gp.bit_scan1(x), 3)[0]


def v2(checker, x):
    require(checker, x != 0, 'nonzero valuation input')
    return int(gp.bit_scan1(abs(mpz(x))))


def fixed_point_and_derivative(checker, p, original_source_toll_product=None):
    es = p['edges']
    ms = p['m']
    n = len(es)
    A = [mpz(3) ** d for d, k, c in es]
    B = [mpz(1) << k for d, k, c in es]
    q = [a - b for a, b in zip(A, B)]
    C = [mpz(c) for d, k, c in es]
    Delta = [b - a for a, b in zip(ms, ms[1:])]
    shifts = [mpq(c, z) for c, z in zip(C, q)]
    for i in range(n):
        require(
            checker, q[i] * ms[i] + C[i] == B[i] * Delta[i], 'shifted-source identity'
        )
        require(
            checker,
            gp.gcd(q[i], Delta[i]) == gp.gcd(q[i], C[i]),
            'source-to-toll gcd identity',
        )
    rows = []
    rational_num_price = 0.0
    rational_height = 0.0
    reduced_gains = []
    Q_product = mpz(1)
    H_product = mpz(1)
    G_product = mpq(1)
    valid_all = True
    zero_branches = []
    for i in range(n - 1):
        J = q[i] * C[i + 1] - q[i + 1] * C[i]
        u = q[i] * B[i + 1] * Delta[i + 1]
        v = A[i] * q[i + 1] * Delta[i]
        require(checker, u == v + J, 'full derivative join')
        diff = shifts[i + 1] - shifts[i]
        require(checker, diff == mpq(J, q[i] * q[i + 1]), 'reduced shift difference')
        if diff:
            rational_num_price += lg(outside(checker, diff.numerator))
            rational_height += lg(max(abs(diff.numerator), diff.denominator))
        if not u or not v or (not J):
            valid_all = False
            zero_branches.append(i)
            continue
        g = gp.gcd(abs(u), abs(v), abs(J))
        zs = [u // g, -v // g, -J // g]
        require(
            checker,
            sum(zs) == 0 and all((z != 0 for z in zs)),
            'primitive nondegenerate signed triple',
        )
        vals = [v2(checker, z) for z in zs]
        omit = min(
            (j for j in range(3) if vals[j] == max(vals)),
            key=lambda j: prod((outside(checker, zs[l]) for l in range(3) if l != j)),
        )
        Q = prod((outside(checker, zs[j]) for j in range(3) if j != omit))
        H = max((abs(zs[j]) for j in range(3) if j != omit))
        sigma = max(vals) - min(vals)
        tel = es[i + 1][1] + v2(checker, Delta[i + 1]) - v2(checker, Delta[i])
        require(checker, tel <= sigma, 'signed telescoping span lower bound')
        gain_ratio = mpq(mpz(1) << 100 * sigma, Q**100 * H)
        if gain_ratio > 1:
            G_product *= gain_ratio
            reduced_gains.append(i)
        Q_product *= Q
        H_product *= H
        rows.append(
            {
                'i': i,
                'g': str(g),
                'J': str(J),
                'H': str(H),
                'Q': str(Q),
                'span': sigma,
                'telescoping_span': tel,
                'span_credit': sigma - tel,
                'omitted': omit,
                'gain': sigma - lg(Q) - lg(H) / 100,
            }
        )
    N = p['B'][-1]
    P = (
        ms[0] * prod(C)
        if original_source_toll_product is None
        else original_source_toll_product
    )
    avail = N - lg(P) - lg(p['X']) / 100
    result = {
        'edges': n,
        'zero_branches': zero_branches,
        'all_joins_nondegenerate': valid_all,
        'rational_difference_numerator_price': rational_num_price,
        'rational_difference_height_sum': rational_height,
        'height_only_at_delta': rational_height / 100,
        'selected_indices': reduced_gains,
        'selected_gain': (lg(G_product.numerator) - lg(G_product.denominator)) / 100,
        'available_margin': avail,
        'rows': rows,
    }
    wanted_ratio = mpq(mpz(1) << 100 * N, P**100 * p['X'])
    result['selected_gain_covers_margin_exact'] = G_product >= wanted_ratio
    if valid_all:
        total_tel = N - es[0][1] + v2(checker, Delta[-1]) - v2(checker, Delta[0])
        require(
            checker,
            sum((r['telescoping_span'] for r in rows)) == total_tel,
            'full telescoping',
        )
        total_span = sum((r['span'] for r in rows))
        full = N - lg(P) + lg(Q_product) + lg(H_product) / 100 - total_span
        result.update(
            full_certificate_bound=full,
            full_certificate_excess_over_terminal_slack=full - lg(p['X']) / 100,
            Q_logsum=lg(Q_product),
            H_logsum=lg(H_product),
            total_tel=total_tel,
            total_span=total_span,
            total_span_credit=total_span - total_tel,
        )
    return result


def run(checker, here):
    assets = here / 'assets'
    raw = json.loads((assets / 'slow_256.json').read_text())
    es = [(x['D'], x['K'], mpz(x['C'])) for x in raw['sequence']]
    p = path(checker, raw['source'], es)
    for i, m in enumerate(p['m']):
        require(
            checker,
            m << p['B'][i]
            <= (p['m'][0] << raw['envelope_constant']) * mpz(3) ** p['B'][i],
            'retained envelope',
        )
    output = {'slow_256': fixed_point_and_derivative(checker, p)}
    original = p
    partitions = []
    for R in (2, 3, 4, 8):
        cuts = [0]
        start = 0
        while start < len(es):
            end = next(
                (
                    j
                    for j in range(start + 1, len(es) + 1)
                    if original['B'][j] + 42 >= R * (original['B'][start] + 42)
                ),
                None,
            )
            if end is None:
                break
            cuts.append(end)
            start = end
        if len(cuts) >= 3:
            partitions.append((f'shift42_R{R}', cuts))
    for count in (2, 4, 8, 16):
        partitions.append(
            (f'equal_edge_count_{count}', [j * 256 // count for j in range(count + 1)])
        )
    scaled = []
    for name, cuts in partitions:
        blocks = []
        for s, t in zip(cuts, cuts[1:]):
            d = original['E'][t] - original['E'][s]
            k = original['B'][t] - original['B'][s]
            c = (original['m'][t] << k) - mpz(3) ** d * original['m'][s]
            blocks.append((d, k, c))
        bp = path(checker, original['m'][0], blocks, floor=False)
        require(
            checker,
            bp['m'] == [original['m'][i] for i in cuts],
            'all true cut banks retained',
        )
        original_price = original['m'][0] * prod(
            (c for d, k, c in original['edges'][: cuts[-1]])
        )
        row = fixed_point_and_derivative(checker, bp, original_price)
        row.update(
            name=name,
            cuts=cuts,
            original_edges=cuts[-1],
            compressed_toll_floor_failures=[
                i for i, (d, k, c) in enumerate(blocks) if c**1000 > mpz(1) << 951 * k
            ],
        )
        scaled.append(row)
    output['multiscale_derivative'] = scaled
    output['cycles'] = []
    for entry in json.loads((assets / 'floor_cycle_controls.json').read_text()):
        m = mpz(1)
        es = []
        for d, k in entry['edges_D_K']:
            base = mpz(3) ** d * m
            nxt = base + (mpz(1) << k) - 1 >> k
            es.append((d, k, (nxt << k) - base))
            m = nxt
        p = path(checker, 1, es)
        require(checker, m == 1, 'retained cycle closure')
        row = fixed_point_and_derivative(checker, p)
        row['minimum_D'] = entry['minimum_D']
        row['minimum_K'] = entry['minimum_K']
        output['cycles'].append(row)
    local = []
    for K in (12, 40, 100, 300):
        p = crt_ones(checker, [K, K + 1])
        q0 = mpz(3) ** K - (mpz(1) << K)
        q1 = mpz(3) ** (K + 1) - (mpz(1) << K + 1)
        require(
            checker, gp.gcd(q0, q1) == 1, 'consecutive fixed-point denominators coprime'
        )
        s = mpq(1, q1) - mpq(1, q0)
        num = mpz(3) ** K - (mpz(1) << K - 1)
        require(
            checker,
            outside(checker, s.numerator) == num,
            'exact reduced outside numerator',
        )
        require(checker, s.denominator == q0 * q1, 'no omitted denominator gcd')
        H = max(abs(s.numerator), s.denominator)
        allowance_base = mpz(4) * (2 * K) * (2 * K + 2)
        for j, bank in enumerate(p['m']):
            require(
                checker,
                bank << p['B'][j] <= 2 * p['m'][0] * mpz(3) ** p['B'][j],
                'local counterfamily c=1 envelope',
            )
        require(
            checker,
            (num**100 <= H * allowance_base**200) == (K == 12),
            'exact local height-rule classification',
        )
        local.append(
            {
                'K': K,
                'source': str(p['m'][0]),
                'banks': [str(x) for x in p['m']],
                'q0': str(q0),
                'q1': str(q1),
                'outside_numerator': str(num),
                'H': str(H),
                'price': lg(num),
                'delta_height': lg(H) / 100,
                'A2_local_rule_holds_exact': num**100 <= H * allowance_base**200,
            }
        )
    output['local_height_only_family'] = local
    den_tests = []
    for ks in ([12, 13], [40] * 4, [40, 41, 42, 43]):
        p = crt_ones(checker, ks)
        N = p['B'][-1]
        A = mpz(3) ** N
        B = mpz(1) << N
        T = p['X'] - A * p['m'][0]
        q = A - B
        g = gp.gcd(q, T)
        qr, pr = (q // g, T // g)
        U = qr * p['m'][0] + pr
        require(checker, 5 * T < 4 * q, 'finite-tail fixed-point bound')
        require(checker, U % B == 0 and U > 0, 'reduced-source divisibility')
        require(
            checker,
            5 * B < qr * (5 * p['m'][0] + 4),
            'source-paid prefix denominator lower bound',
        )
        den_tests.append(
            {
                'clocks': ks,
                'M': str(p['m'][0]),
                'q_reduced': str(qr),
                'p_reduced': str(pr),
                'g': str(g),
                'U_over_B': str(U // B),
            }
        )
    output['prefix_denominator_tests'] = den_tests
    for row in [output['slow_256'], *scaled, *output['cycles']]:
        require(
            checker,
            row['all_joins_nondegenerate'] and (not row['selected_indices']),
            'every tested normalized join has exactly zero selective gain',
        )
        require(
            checker,
            not row['selected_gain_covers_margin_exact'],
            'zero selective gain does not cover original positive margin',
        )
    require(checker, len(scaled) == 8, 'eight complete multiscale constructions')
    return output
