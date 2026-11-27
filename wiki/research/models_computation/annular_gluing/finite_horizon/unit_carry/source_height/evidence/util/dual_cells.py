"""Exact two-sided, odd-endpoint reverse residue pruning on source intervals.

The endpoint interval always comes from the same original source interval and
literal carry. Full reverse occupancy equals forward occupancy exactly.
Suffix rejection alone is sound, but no universal coverage is asserted.
"""

import json
from util.source_cells import ROOT, Word, analyse, step


def require(p, msg):
    if not p:
        raise AssertionError(msg)


def ceildiv(x, y):
    return -(-x // y)


def count(lo, hi, r, M):
    qlo, qhi = ceildiv(lo - r, M), (hi - r) // M
    return max(0, qhi - qlo + 1)


def endpoint_data(W, lo, hi):
    A, C, P = W.A[-1], W.C[-1], W.P[-1]
    low = ceildiv(P * lo + C, 1 << A)
    high = (P * hi + C) // (1 << A)
    R = (C * pow(2, -A, P)) % P
    rho = R if R % 2 else R + P
    forward_r, forward_M = W.residue()
    f = count(lo, hi, forward_r, forward_M)
    b = count(low, high, rho, 2 * P)
    require(f == b, ('dual occupancy', W.L, lo, hi, f, b))
    # The inverse affine map may yield a negative odd source before reduction.
    source0 = ((1 << A) * rho - C) // P
    require(
        ((1 << A) * rho - C) % P == 0 and source0 % 2,
        'integral odd inverse affine source',
    )
    require((source0 - forward_r) % forward_M == 0, 'same full source residue')
    return low, high, rho, 2 * P, f


def suffix_scan(W, lo, hi):
    low, high, rho, M, full = endpoint_data(W, lo, hi)
    Cs, B, P = 0, 0, 1
    first = None
    previous_odd, previous_modulus, previous_count = None, None, None
    for j in range(0, W.L + 1):
        if j:
            a = W.word[-j]
            Cs = (Cs << a) + W.add * P
            B += a
            P *= W.mult
        R = (Cs * pow(2, -B, P)) % P if j else 0
        odd = R if R % 2 else R + P
        occ = count(low, high, odd, 2 * P)
        if previous_odd is not None:
            require(
                (odd - previous_odd) % previous_modulus == 0,
                'nested reverse odd residue classes',
            )
            require(occ <= previous_count, 'reverse extension never adds a member')
        previous_odd, previous_modulus, previous_count = odd, 2 * P, occ
        if first is None and occ == 0:
            first = dict(
                j=j,
                valuation=B,
                endpoint_lo=str(low),
                endpoint_hi=str(high),
                odd_residue=str(odd),
                modulus=str(2 * P),
                raw_residue_even=not bool(R % 2),
            )
        if full:
            require(occ > 0, ('actual interval retained', j))
    return dict(
        length=W.L,
        valuation=W.A[-1],
        lo=lo,
        hi=hi,
        full_count=full,
        first_reverse_empty=first,
        endpoint_bits=max(abs(low), abs(high)).bit_length(),
    )


def actual(m, mult=3, add=1):
    d = analyse(m, mult=mult, add=add, detail=True)
    A = d['As']
    W = Word([A[s + 1] - A[s] for s in range(len(A) - 1)], mult=mult, add=add)
    return W, d


def support_tests(W, lo, hi):
    data = W.failure(lo)
    require(data is not None, 'support test needs complete original windows')
    _, T, js, mus = data
    ts = sorted({0, 1, 2, T, *[t for t in (3, 9, 27, 135, 140) if t <= T]})
    rows = []
    for t in ts:
        if t > T:
            continue
        s = max(range(t, js[t] + 1), key=lambda x: W.w[x])
        prefix = Word(W.word[:s], mult=W.mult, add=W.add)
        row = suffix_scan(prefix, lo, hi)
        first = row['first_reverse_empty']
        rows.append(
            dict(
                t=t,
                s=s,
                full_count=row['full_count'],
                reverse_j=first['j'] if first else None,
            )
        )
    return rows


def run_checks():
    out = {}
    data = json.loads(
        (
            ROOT
            / 'wiki/research/models_computation/annular_gluing/finite_horizon/unit_carry/evidence/assets/period_height_witness.json'
        ).read_text()
    )
    W = Word(list(map(int, data['closure_word'])))
    for tag, lo, hi in [
        ('L5013_annulus', 1 << 37, (1 << 38) - 1),
        ('L5013_cell', 207410787791, 207488047363),
        ('L5013_neighbors', 207450897437, 207450897439),
    ]:
        row = suffix_scan(W, lo, hi)
        require(row['full_count'] == 0, tag)
        require(
            row['first_reverse_empty']['j']
            == {'L5013_annulus': 26, 'L5013_cell': 19, 'L5013_neighbors': 3}[tag],
            ('first reverse exclusion', tag),
        )
        out[tag] = row
    # Real horizon and rank cuts are retained, not replaced by a new interval.
    cells = W.cells(207410787791, 207488047363)
    require(
        len(cells) == 1
        and cells[0]['complete']
        and cells[0]['failure'] == [207410787791, 207488047363],
        'original complete failing source cell',
    )
    out['L5013_cell']['support_tests'] = support_tests(W, 207410787791, 207488047363)
    data = json.loads(
        (
            ROOT
            / 'wiki/theory/models_computation/annular_gluing/L5722_closed_window_period_coverage/evidence/assets/late_period_witness.json'
        ).read_text()
    )
    m = data['integer_source']
    W = Word(data['word'])
    cells = W.cells(m, m + 2)
    require(
        len(cells) == 1 and cells[0]['complete'] and cells[0]['failure'] == [m, m + 2],
        'late complete failing source cell',
    )
    out['L5722_neighbors'] = suffix_scan(W, m, m + 2)
    require(out['L5722_neighbors']['full_count'] == 0, 'late source exclusion')
    require(
        out['L5722_neighbors']['first_reverse_empty']['j'] == 128,
        'late first reverse exclusion',
    )
    out['L5722_neighbors']['support_tests'] = support_tests(W, m, m + 2)
    low, high, _, _, _ = endpoint_data(Word(W.word[:340]), m, m + 2)
    require(
        (low, high) == (1200332158, 1200332157),
        'empty endpoint interval at first new support',
    )
    old, new = out['L5722_neighbors']['support_tests'][:2]
    require(
        old['s'] == 315
        and old['full_count'] == 1
        and new['s'] == 340
        and new['full_count'] == 0
        and new['reverse_j'] == 0,
        'old occupied support and first new empty support',
    )
    for m in (16408062403, 10383226991, 1224961663, 7219136416377236271195):
        W, d = actual(m)
        row = suffix_scan(W, m, m)
        require(row['full_count'] == 1, 'actual positive source retained')
        row['first_rank_drop'] = d['first_rank_drop']
        row['support_tests'] = support_tests(W, m, m)
        require(
            all(s['full_count'] == 1 for s in row['support_tests']),
            'actual source retained at each tested support',
        )
        out['actual_' + str(m)] = row
    for mult, add, m in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 27)):
        W, d = actual(m, mult, add)
        row = suffix_scan(W, m, m)
        require(
            row['full_count'] == 1 and d['first_rank_drop'] is None,
            'native occupied failing window retained',
        )
        row['support_tests'] = support_tests(W, m, m)
        require(
            all(s['full_count'] == 1 for s in row['support_tests']),
            'native failure retained at each tested support',
        )
        out['native_' + str((mult, add, m))] = row
    # A lower-endpoint rejection not detected by residue > upper height.
    W = Word([1, 4])
    low, high, rho, M, occ = endpoint_data(W, 9, 11)
    require((low, high, rho, M, occ) == (3, 3, 1, 18, 0), 'two-sided toy obstruction')
    out['lower_endpoint_example'] = dict(
        word=[1, 4], source=[9, 11], endpoint=[low, high], rho=rho, modulus=M
    )
    # Endpoint parity cannot be dropped even for a full-word congruence.
    W = Word([1])
    low, high, rho, M, occ = endpoint_data(W, 1, 1)
    raw = (W.C[-1] * pow(2, -W.A[-1], W.P[-1])) % W.P[-1]
    require(
        (low, high, raw, rho, M, occ) == (2, 2, 2, 5, 6, 0), 'odd endpoint required'
    )
    out['parity_example'] = dict(
        word=[1],
        source=[1, 1],
        endpoint=[low, high],
        raw_residue=raw,
        odd_residue=rho,
        modulus=M,
    )
    for key, row in out.items():
        if 'length' in row:
            first = row['first_reverse_empty']
            print(
                key,
                'L',
                row['length'],
                'A',
                row['valuation'],
                'count',
                row['full_count'],
                'reverse_j',
                first['j'] if first else None,
                'endpoint_bits',
                row['endpoint_bits'],
            )
            if 'support_tests' in row:
                print(' supports', json.dumps(row['support_tests']))
    print(
        'PASS: full dual occupancy, suffix pruning, original cells and native controls'
    )

    return out
