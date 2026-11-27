from .gauge_polygon import body, root_barrier, c, b, Q, OUT, math, json, cross


def probe():
    x = 17
    bits = []
    for _ in range(400):
        bits.append(x & 1)
        x = (3 * x - 1) // 2 if x & 1 else x // 2
    f, _ = c.series_from_parities(bits)
    L = 6
    M = 15
    H, facets, base_norm, _ = body(f, L, M)
    H = [(-a, bb) for a, bb in H]
    norm = lambda z: base_norm((-z[0], z[1]))
    K = b.full_kernel(f, L, M)
    basis, _ = b.evaluate_kernel(K, f, L, M)
    basis = c.hnf([[-a, bb] for a, bb in basis])
    sat = c.odd_saturation(basis)
    g = math.gcd(*(v for row in sat for v in row))
    sat = [[v // g for v in row] for row in sat]
    if not (sat[0][0] == 1 and sat[1][0] == 0):
        raise AssertionError(
            'Exact obligation failed: sat[0][0] == 1 and sat[1][0] == 0'
        )
    nu = c.v2(sat[1][1])
    r = -sat[0][1] % (1 << nu)
    vals = [a * 16 + bb for a, bb in sat]
    common = min((c.v2(v) for v in vals if v))
    area = abs(sum((cross(x, y) for x, y in zip(H, H[1:] + H[:1])))) / 2
    barrier, rootvec = root_barrier(r, nu, norm)
    square = Q(4 * (1 << nu)) / area
    if not rootvec[1] == -16 * rootvec[0]:
        raise AssertionError('Exact obligation failed: rootvec[1] == -16 * rootvec[0]')
    if not barrier**2 < square:
        raise AssertionError('Exact obligation failed: barrier ** 2 < square')
    row = {
        'p': 3,
        'e': -1,
        'x0': 17,
        'N': 16,
        'L': L,
        'M': M,
        'common_factor': g,
        'lattice_index_v2': nu,
        'common_order': common,
        'forbidden_root_pair': rootvec,
        'root_barrier_pass': barrier**2 > square,
        'root_barrier_gap_bits': math.log2(barrier) - math.log2(square) / 2,
    }
    records = json.loads((OUT / 'gauge_polygon.json').read_text())
    for record in records:
        f = c.word(1201, record['label'])
        L = record['L']
        FL = sum((Q(f.get(i, 0) * 2**i, 3**i) for i in range(L + 1)))
        record['finite_F_L'] = str(FL)
        record['normalized_lower_gain_bits'] = record[
            'minkowski_lower_gain_bits'
        ] - 2 * math.log2(1 + FL)
    (OUT / 'gauge_polygon.json').write_text(json.dumps(records, indent=2) + '\n')
    (OUT / 'gauge_area_controls.json').write_text(json.dumps(row, indent=2) + '\n')
    print(json.dumps(row, indent=2))
    for r in records:
        print(
            r['label'],
            r['L'],
            r['M'],
            'normalized lower bits',
            r['normalized_lower_gain_bits'],
        )
