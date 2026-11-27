"""All 32 six-bit shallow cells, plus actual cyclic integer banks."""

from .body_bounds import c, b, lin, Q, OUT, data, certify, lg, save
import math
import time


def cell_endpoints(s=5):
    bits, blocks = b.density_blocks(30)
    block = blocks[s - 1]
    count, rem = divmod(2 * block['burst'], 6)
    start = block['odd_start']
    ans = []
    began = time.monotonic()
    for code in range(32):
        cell = [code >> 4 - i & 1 for i in range(5)] + [0]
        filler = cell * count + [1, 0] * (rem // 2)
        tape = (
            bits[: block['time_start']]
            + [1] * block['depth']
            + [0]
            + filler
            + bits[block['time_end'] :]
        )
        f, _ = c.series_from_parities(tape)
        alpha = c.alpha_mod(f, 1400)
        finish = start + block['depth'] + sum(filler)
        results = []
        raw_data = []
        for M in [start, finish]:
            L = (M + 9) // 3 if M == start else (M + 9) // 3
            d = data(f, L, M)
            results.append(certify(d, alpha, 1400))
            raw_data.append(d)
        first, last = results
        record = {
            'block': s,
            'code': code,
            'cell': cell,
            'first': first,
            'last': last,
            'increase_lower_bits': last['normalized_lower_bits']
            - first['normalized_upper_bits'],
            'increase_upper_bits': last['normalized_upper_bits']
            - first['normalized_lower_bits'],
            'data': raw_data,
        }
        ans.append(record)
        print(
            {
                'block': s,
                'code': code,
                'L': last['L'],
                'M': last['M'],
                'increase_lower': record['increase_lower_bits'],
                'increase_upper': record['increase_upper_bits'],
                'roots': first['root_barrier_pass'] and last['root_barrier_pass'],
                'seconds': round(time.monotonic() - began, 3),
            },
            flush=True,
        )
    save(f'body_cells_block{s}.json', ans)


def controls():
    ans = []
    for p, e, x0 in [
        (3, 1, 1),
        (3, 1, 2),
        (3, 1, 6),
        (3, -1, 5),
        (3, -1, 17),
        (5, 1, 1),
        (5, -1, 1),
    ]:
        x, bits = (x0, [])
        for _ in range(1400):
            bits.append(x & 1)
            x = (p * x + e) // 2 if x & 1 else x // 2
        f, _ = c.series_from_parities(bits)
        N = (p - 2) * x0 + e
        for L, M in [(6, 15), (10, 27)]:
            d = data(f, L, M, p, e)
            record = {'p': p, 'offset': e, 'seed': x0, 'N': N, **certify(d, N, 1300)}
            if d['image_rank'] == 2:
                if not not record['root_barrier_pass']:
                    raise AssertionError(
                        "Exact obligation failed: not record['root_barrier_pass']"
                    )
                nonzero = 0
                for pair, W in zip(d['image_basis'], d['weighted_basis_norms']):
                    value = pair[0] * N + pair[1]
                    if value:
                        nonzero += 1
                        gain = Q(2 ** c.v2(value) * c.odd_part(math.gcd(*pair)), W)
                        if not gain <= 4 * (N + d['F']) ** 2:
                            raise AssertionError(
                                "Exact obligation failed: gain <= 4 * (N + d['F']) ** 2"
                            )
                record['nonzero_basis_values'] = nonzero
            ans.append(record)
            print(
                {
                    k: record[k]
                    for k in ['p', 'offset', 'seed', 'N', 'L', 'M', 'image_rank']
                },
                flush=True,
            )
    if not Q(9 * (7 - 7), 4096) == 0:
        raise AssertionError('Exact obligation failed: Q(9 * (7 - 7), 4096) == 0')
    save('body_bounds_controls.json', ans)


def probe():
    cell_endpoints(5)
    controls()
