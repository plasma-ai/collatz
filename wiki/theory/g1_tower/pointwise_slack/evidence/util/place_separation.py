"""Exact source fibres, CRT lifts, fixed-source and product-formula controls.
All obligations use the shared optimization-immune checker. Logs are diagnostic.
"""

import json
import math
import gmpy2 as gp
from gmpy2 import mpz, mpq
from .model import require


def lg(x):
    x = mpz(x)
    sh = max(0, x.bit_length() - 60)
    return math.log2(int(x >> sh)) + sh


def cap(checker, k):
    q = gp.iroot(mpz(1) << 951 * k, 1000)[0]
    require(
        checker,
        'place separation: q ** 1000 <= mpz(1) << 951 * k < (q + 1) ** 1000',
        q**1000 <= mpz(1) << 951 * k < (q + 1) ** 1000,
    )
    return q


def v(checker, k):
    q = cap(checker, k)
    return (q + 5) // 6 + (q + 1) // 6


def near(checker, k):
    q = cap(checker, k)
    while gp.gcd(q, 6) != 1:
        q -= 1
    return q


def source_for(checker, seq):
    n = sum((k for d, k, c in seq))
    y = mpz(0)
    b = e = 0
    for d, k, c in seq:
        y = 3**d * y + (mpz(c) << b)
        b += k
        e += d
    mod = mpz(1) << n + 1
    residue = ((mpz(1) << n) - y) * gp.invert(pow(mpz(3), e, mod), mod) % mod
    source = residue
    if source % 3 == 0:
        source += mod
    require(
        checker,
        'place separation: source > 0 and gp.gcd(source, 6) == 1',
        source > 0 and gp.gcd(source, 6) == 1,
    )
    return (source, residue)


def check_path(checker, source, seq):
    m = mpz(source)
    b = e = 0
    toll_bits = 0.0
    for d, k, c in seq:
        require(
            checker,
            'place separation: c > 0 and gp.gcd(c, 6) == 1',
            c > 0 and gp.gcd(c, 6) == 1,
        )
        require(
            checker,
            'place separation: mpz(c) ** 1000 <= mpz(1) << 951 * k',
            mpz(c) ** 1000 <= mpz(1) << 951 * k,
        )
        m, r = divmod(mpz(3) ** d * m + c, mpz(1) << k)
        require(
            checker,
            'place separation: r == 0 and m > 0 and (gp.gcd(m, 6) == 1)',
            r == 0 and m > 0 and (gp.gcd(m, 6) == 1),
        )
        b += k
        e += d
        toll_bits += lg(c)
        if d == k and all((dd == kk for dd, kk, cc in seq)):
            require(
                checker,
                'place separation: 5 * (m << b) < (5 * source + 4) * mpz(3) ** b',
                5 * (m << b) < (5 * source + 4) * mpz(3) ** b,
            )
    return dict(
        n=len(seq),
        N=b,
        E=e,
        source=str(source),
        log_source=lg(source),
        sum_log_C=toll_bits,
        Lambda=b - lg(source) - toll_bits,
        supplier_surplus=b - lg(source) - toll_bits - 0.01 * (b + lg(m)),
    )


def fm_counts(checker, ks, coefficient):
    n = sum(ks)
    cs = {k: int(cap(checker, k)) for k in ks}
    actual = 0
    for source in range(1, 1 << n + 1, 2):
        w = source
        for k in ks:
            a = coefficient(k)
            c = -a * w % (1 << k)
            if c > cs[k] or math.gcd(c, 6) != 1:
                break
            w = a * w + c >> k
            if w % 2 == 0:
                break
        else:
            actual += 1
    expected = math.prod((int(v(checker, k)) for k in ks))
    require(checker, 'place separation: actual == expected', actual == expected)
    return dict(
        clocks=ks,
        surviving_odd_residues=actual,
        product_V=expected,
        total_odd_residues=1 << n,
    )


def run(checker, here, fixtures):
    result = {}
    require(checker, 'place separation: v(checker, 2) == 1', v(checker, 2) == 1)
    fixed_point = mpq(-1, 5)
    require(
        checker,
        'place separation: 4 * fixed_point == 9 * fixed_point + 1',
        4 * fixed_point == 9 * fixed_point + 1,
    )
    result['constant_clock_dimension_control'] = dict(
        K=2, V=1, unique_2adic_source=str(fixed_point), hausdorff_dimension=0
    )
    result['first_moment'] = [
        fm_counts(checker, ks, lambda k: 3**k)
        for ks in ([2], [3], [4], [2, 3], [3, 2, 4], [4, 4, 4], [6, 5, 4])
    ]
    q = mpq(966607, 1000000)
    require(
        checker,
        'place separation: q ** 1000 * (mpz(1) << 49) > 1',
        q**1000 * (mpz(1) << 49) > 1,
    )
    lower_q = mpq(966606, 1000000)
    require(
        checker,
        'place separation: lower_q ** 1000 * (mpz(1) << 49) < 1',
        lower_q**1000 * (mpz(1) << 49) < 1,
    )
    upper = q**68 / (3 * (1 - q)) + mpq(1, mpz(1) << 66)
    require(checker, 'place separation: upper < 1', upper < 1)
    require(
        checker,
        'rational Haar bound below displayed ceiling',
        upper < mpq(991332, 1000000),
    )
    lower = lower_q**68 / (3 * (1 - lower_q)) - mpq(1, mpz(1) << 67)
    advertised_upper = mpq(998, 100) * q**68 + mpq(1, mpz(1) << 66)
    require(
        checker, 'place separation: lower > advertised_upper', lower > advertised_upper
    )
    with gp.context(gp.get_context(), precision=160):
        t = gp.exp2(-gp.mpfr(49) / 1000)
        coef = 1 / (3 * (1 - t))
        geometric = t**68 / (3 * (1 - t)) + gp.exp2(-66)
        result['haar_tail'] = dict(
            t=str(t),
            coefficient=str(coef),
            geometric_bound=str(geometric),
            rational_certified_upper=float(upper),
            rational_certified_lower=float(lower),
            advertised_upper_bound_at_68=float(advertised_upper),
            claimed_coefficient_9_98_is_upper=bool(coef <= gp.mpfr('9.98')),
        )
    result['crt'] = []
    for n in (10, 20, 40, 60):
        ks = list(range(100, 100 + n))
        for mode in ('unit', 'ceiling', 'alternating'):
            seq = [
                (
                    k,
                    k,
                    mpz(1)
                    if mode == 'unit' or (mode == 'alternating' and j % 2 == 0)
                    else near(checker, k),
                )
                for j, k in enumerate(ks)
            ]
            source, residue = source_for(checker, seq)
            row = check_path(checker, source, seq)
            row.update(
                mode=mode,
                canonical_residue_log=lg(residue),
                adjusted_for_prime_three=bool(source != residue),
            )
            result['crt'].append(row)
            if mode == 'ceiling':
                Q = mpz(1) << sum(ks) + 1
                high_source = residue + Q
                if high_source % 3 == 0:
                    high_source += Q
                require(
                    checker,
                    'place separation: Q < high_source < 3 * Q',
                    Q < high_source < 3 * Q,
                )
                high_row = check_path(checker, high_source, seq)
                high_row.update(
                    mode='ceiling_explicit_high_lift',
                    canonical_residue_log=lg(residue),
                    source_range='2^(N+1) < M < 3*2^(N+1)',
                )
                result['crt'].append(high_row)
    for mode in ('unit', 'ceiling', 'alternating'):
        ks = [k for j in range(2, 22) for k in (j**3, j)]
        seq = [
            (
                k,
                k,
                mpz(1)
                if mode == 'unit' or (mode == 'alternating' and j % 2 == 0)
                else near(checker, k),
            )
            for j, k in enumerate(ks)
        ]
        source, residue = source_for(checker, seq)
        row = check_path(checker, source, seq)
        row.update(
            mode='sharp_drop_' + mode,
            canonical_residue_log=lg(residue),
            adjusted_for_prime_three=bool(source != residue),
        )
        result['crt'].append(row)
    fixture = here / 'assets' / 'slow_256.json'
    raw = json.loads(fixture.read_text())
    seq = [(int(r['D']), int(r['K']), mpz(r['C'])) for r in raw['sequence']]
    result['fixed_source_crt'] = []
    for n in range(1, len(seq) + 1):
        source, residue = source_for(checker, seq[:n])
        require(
            checker, 'place separation: source == residue == 1', source == residue == 1
        )
    result['fixed_source_crt_all_prefixes_checked'] = len(seq)
    for n in (4, 16, 64, 128, 256):
        source, residue = source_for(checker, seq[:n])
        require(
            checker,
            "place separation: source == residue == mpz(raw['source']) == 1",
            source == residue == mpz(raw['source']) == 1,
        )
        result['fixed_source_crt'].append(check_path(checker, source, seq[:n]))
    result['first_moment_control'] = [
        fm_counts(checker, ks, lambda k: (1 << k) - 1)
        for ks in ([2], [2, 3], [3, 2, 4], [4, 4, 4])
    ]
    for k in range(2, 100):
        require(
            checker,
            'place separation: ((1 << k) - 1) * 1 + 1 == (1 << k) * 1',
            ((1 << k) - 1) * 1 + 1 == (1 << k) * 1,
        )
        require(
            checker,
            'place separation: mpz(1) ** 1000 <= mpz(1) << 951 * k',
            mpz(1) ** 1000 <= mpz(1) << 951 * k,
        )
    result['control_source_one'] = '2^K*1=(2^K-1)*1+1 for every K>=2'
    for m in (1, 5, 7, 101):
        for k in range(100, 150):
            require(
                checker,
                'place separation: ((mpz(1) << k) - 1) * m + m == mpz(m) << k',
                ((mpz(1) << k) - 1) * m + m == mpz(m) << k,
            )
            require(
                checker,
                'place separation: mpz(m) ** 1000 <= mpz(1) << 951 * k',
                mpz(m) ** 1000 <= mpz(1) << 951 * k,
            )
    result['control_every_fixed_source'] = (
        'For any b prime to six, C=b and bank=b at all sufficiently large K; thus this odd-multiplier control contains every such ordinary source.'
    )
    result['source_addresses'] = []
    for mode in ('unit', 'ceiling'):
        ks = list(range(100, 130))
        ss = [(k, k, mpz(1) if mode == 'unit' else near(checker, k)) for k in ks]
        old = mpz(1)
        old_q = mpz(2)
        nonzero = 0
        for n in range(1, len(ss) + 1):
            src, r = source_for(checker, ss[:n])
            address, rem = divmod(r - old, old_q)
            require(
                checker,
                'place separation: rem == 0 and 0 <= address < mpz(1) << ks[n - 1]',
                rem == 0 and 0 <= address < mpz(1) << ks[n - 1],
            )
            nonzero += int(address != 0)
            old = r
            old_q <<= ks[n - 1]
        result['source_addresses'].append(
            dict(
                mode=mode,
                n=len(ks),
                nonzero_source_addresses=nonzero,
                source_residue_bits=old.bit_length(),
            )
        )
    ss = [(k, k, near(checker, k)) for k in range(60, 70)]
    src, _ = source_for(checker, ss)
    y = mpz(0)
    B = 0
    for d, k, c in ss:
        y = mpz(3) ** k * y + (mpz(c) << B)
        B += k
    num = mpz(3) ** B * src + y
    last, rem = divmod(num, mpz(1) << B)
    require(
        checker,
        'place separation: rem == 0 and gp.gcd(last, 6) == 1',
        rem == 0 and gp.gcd(last, 6) == 1,
    )
    difference = mpq(num, mpz(3) ** B)
    s_product = difference * mpq(1, mpz(1) << B) * mpz(3) ** B
    require(checker, 'place separation: s_product == last', s_product == last)
    result['product_formula_repair'] = dict(
        N=B,
        source_log=lg(src),
        bank_log=lg(last),
        s_product_log=lg(last),
        formula='|M+Y/3^N|_infinity*|M+Y/3^N|_2*|M+Y/3^N|_3=m_n',
    )
    result['small_integer_equal_clock'] = []
    for source in (1, 5, 7):
        hits = []
        p3 = mpz(1)
        for k in range(1, 301):
            p3 *= 3
            if k < 2:
                continue
            c = -p3 * source % (mpz(1) << k)
            if (
                c
                and gp.gcd(c, 6) == 1
                and ((p3 * source + c) % (mpz(1) << k + 1) == mpz(1) << k)
            ):
                if c**1000 <= mpz(1) << 951 * k:
                    hits.append(dict(K=k, C=str(c), child=str(p3 * source + c >> k)))
        result['small_integer_equal_clock'].append(
            dict(source=source, max_tested_K=300, hits=hits)
        )
    hit = next(
        (r for r in result['small_integer_equal_clock'][0]['hits'] if r['K'] == 105)
    )
    p = mpq(v(checker, 105), mpz(1) << 105)
    require(checker, 'place separation: p < 1', p < 1)
    result['zero_fibre_first_moment_transfer'] = dict(
        source=1,
        K=105,
        actual_indicator=1,
        haar_probability=float(p),
        toll=hit['C'],
        child=hit['child'],
    )
    return result
