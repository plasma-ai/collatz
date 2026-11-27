"""First tests of repairs beyond contiguous positive grouping.

Exact integer minima, least-residue realizations of retained formal prefixes,
geometric compression of homogeneous bursts, and a fixed-mask calibration.
Finite observations are not statements about infinite positive realizers.
"""

from guards import OUTPUT, require
from fractions import Fraction
import json
from positive_groups import costs, minima, stats
from bursts import bursts_from_z, core, v
from anchors import orbit_bursts_to_one, pd_anchor_flags
from slow_fixture import make_slow, de_bruijn


def least_seed(word):
    coeff = 1
    deposit = 0
    for t, bit in enumerate(word):
        if bit == '1':
            coeff *= 3
            deposit = 3 * deposit + (1 << t)
    modulus = 1 << len(word)
    n = -deposit * pow(coeff, -1, modulus) % modulus
    if not n:
        n = modulus
    x = n
    for bit in word:
        require(x % 2 == int(bit), 'comparisons: x % 2 == int(bit)')
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    return n


def slow_tests():
    rows = []
    for levels, selector in [(6, 'de_bruijn'), (10, 'de_bruijn'), (10, 'thue_morse')]:
        stages = make_slow(levels, selector)
        word = ''.join((stage[3] for stage in stages))
        n = least_seed(word)
        bb = orbit_bursts_to_one(n)
        require(bb[-1][0] == 2, 'comparisons: bb[-1][0] == 2')
        flags = pd_anchor_flags(bb, 3)
        length = 0
        end = 0
        for j, b in enumerate(bb):
            if length + b[1] + b[3] > len(word):
                break
            length += b[1] + b[3]
            end = j + 1
        require(end, 'comparisons: end')
        prefix = bb[: end + 1]
        cc = costs(prefix)
        for m in (2, 3):
            best = None
            scanned = 0
            for start in range(len(prefix) - m):
                mm = minima(cc, start, end, m)
                for finish, (cost, cuts) in mm.items():
                    if not flags[finish]:
                        continue
                    row, xx, pp = stats(prefix, start, finish, cuts)
                    scanned += 1
                    if best is None or pp < best[0]:
                        best = (pp, row)
            if best:
                pp, row = best
                result = {
                    'levels': levels,
                    'selector': selector,
                    'm': m,
                    'word_length': len(word),
                    'seed': str(n),
                    'prefix_bursts': end,
                    'windows_scanned': scanned,
                    'min_product': row,
                }
                start, finish = (row['start'], row['end'])
                result['ungrouped_at_minimum'] = stats(
                    prefix, start, finish, tuple(((j, j) for j in range(start, finish)))
                )[0]
                rows.append(result)
                print(
                    'slow',
                    levels,
                    selector,
                    m,
                    'log2P',
                    round(row['log2P'], 3),
                    'log2H',
                    round(row['log2H'], 3),
                    'windows',
                    scanned,
                    flush=True,
                )
    return rows


def enlarged_s():
    rows = []
    primes = [5, 7, 11, 13]
    for a in (6, 16, 46):
        rr = (28 * 16**a - 8) // 11
        bb = orbit_bursts_to_one(rr - 1)
        flags = pd_anchor_flags(bb, 3)
        cc = costs(bb, primes=primes)
        for m in (2, 3):
            mm = minima(cc, 0, len(bb) - 1, m)
            best = None
            for finish, (cost, cuts) in mm.items():
                if not flags[finish]:
                    continue
                row, xx, pp = stats(bb, 0, finish, cuts, primes=primes)
                if best is None or pp < best[0]:
                    best = (pp, row)
            pp, row = best
            rows.append({'a': a, 'm': m, 'primes': [2, 3, *primes], 'minimum': row})
            print(
                'larger S root',
                a,
                m,
                'log2P',
                round(row['log2P'], 3),
                'log2H',
                round(row['log2H'], 3),
                flush=True,
            )
    return rows


def periodic_compression():
    rows = []
    for a in (6, 16, 36, 46, 56, 76, 86, 96):
        zz = (28 * 16**a - 8) // 11
        bb = bursts_from_z(zz, 3, 1, a + 1)
        require(
            all(((b[1], b[3]) == (3, 1) for b in bb[:a])),
            'comparisons: all(((b[1], b[3]) == (3, 1) for b in bb[:a]))',
        )
        require(
            (bb[a][1], bb[a][3]) == (2, 1),
            'comparisons: (bb[a][1], bb[a][3]) == (2, 1)',
        )
        lhs = 11 * 16**a * bb[a][0]
        rhs = 27**a * (11 * zz + 8) - 8 * 16**a
        require(lhs == rhs, 'comparisons: lhs == rhs')
        precision = v(2, 11 * zz + 8)
        require(precision == 4 * a + 2, 'comparisons: precision == 4 * a + 2')
        rows.append(
            {
                'a': a,
                'source': str(zz),
                'precision': precision,
                'max_repetitions': precision // 4,
                'actual_repetitions': a,
            }
        )
    print(
        'periodic signed compression: exact source precision saturates at every tested Z_a root',
        flush=True,
    )
    for order in (3, 4, 5, 6, 7):
        selector = de_bruijn(order)
        kk = [2 + bit for bit in selector]
        word = ''.join(('1' * k + '0' for k in kk))
        n = least_seed(word + '1')
        bb = bursts_from_z(n + 1, 3, 1, len(kk))
        require(
            all(((b[1], b[3]) == (k, 1) for b, k in zip(bb, kk))),
            'comparisons: all(((b[1], b[3]) == (k, 1) for b, k in zip(bb, kk)))',
        )
        runs = 1 + sum((a != b for a, b in zip(kk, kk[1:])))
        segment = bb[:-1]
        cc = costs(segment)
        for m in (2, 3):
            prod, cuts = minima(cc, 0, len(segment) - 1, m)[len(segment) - 1]
            row, xx, pp = stats(segment, 0, len(segment) - 1, cuts)
            r = len(segment) - 1
            lower = (
                Fraction(core(segment[0][2], 3))
                * Fraction(9, 8) ** r
                / Fraction(18) ** m
            )
            require(pp >= lower, 'comparisons: pp >= lower')
            rows.append(
                {
                    'de_bruijn_order': order,
                    'bursts': len(kk),
                    'constant_depth_blocks': runs,
                    'source': str(n),
                    'm': m,
                    'group_minimum': row,
                }
            )
        print(
            'P5 de Bruijn',
            order,
            'bursts',
            len(kk),
            'constant blocks',
            runs,
            flush=True,
        )
    return rows


def calibration():
    rows = []
    for m in (2, 4, 8, 16, 32, 64):
        y = 8**m - 4
        n = y - 1
        bb = orbit_bursts_to_one(n)
        require(bb[-1][0] == 2, 'comparisons: bb[-1][0] == 2')
        require(
            all(((b[1], b[3]) == (2, 1) for b in bb[: m - 1])),
            'comparisons: all(((b[1], b[3]) == (2, 1) for b in bb[:m - 1]))',
        )
        zz = y
        bits = []
        for _ in range(1600):
            bits.append(zz % 2)
            zz = 3 * zz // 2 if zz % 2 == 0 else (zz + 1) // 2
        previous = {}
        basis = {}
        horizon = None
        for s in range(1500):
            word = tuple(bits[s : s + 3])
            if word in previous:
                u = previous[word]
                column = sum((bits[u + j] << j for j in range(4)))
                while column:
                    lead = column.bit_length() - 1
                    if lead not in basis:
                        basis[lead] = column
                        break
                    column ^= basis[lead]
                if len(basis) == 4:
                    horizon = s
                    break
            previous[word] = s
        require(
            horizon is not None and horizon >= 3 * m - 2,
            'comparisons: horizon is not None and horizon >= 3 * m - 2',
        )
        support = horizon
        horizon = support + 3
        started = sum(
            (bits[t] == 0 and (t == 0 or bits[t - 1] == 1) for t in range(horizon + 1))
        )
        t = 0
        chosen = []
        for b in bb:
            if t + b[1] + b[3] > horizon:
                break
            chosen.append(b)
            t += b[1] + b[3]
        segment = bb[: len(chosen) + 1]
        cc = costs(segment)
        for groups in (2, 3):
            if len(segment) <= groups:
                continue
            prod, cuts = minima(cc, 0, len(segment) - 1, groups)[len(segment) - 1]
            row, xx, pp = stats(segment, 0, len(segment) - 1, cuts)
            rows.append(
                {
                    'm': m,
                    'source_y': str(y),
                    'literal_n': str(n),
                    'source_odd_depth': bb[0][1],
                    'mask_rows': 4,
                    'mask_support': support,
                    'last_used_state': horizon,
                    'started_odd_runs': started,
                    'window_bursts': len(segment) - 1,
                    'groups': groups,
                    'horizon_convention': 'all complete bursts within the first full four-row repeated-word mask window',
                    'minimum': row,
                }
            )
        print(
            'calibration y=8^m-4',
            m,
            'mask support',
            support,
            'started runs',
            started,
            'complete bursts',
            len(segment) - 1,
            flush=True,
        )
    return rows


def main():
    report = {
        'slow': slow_tests(),
        'larger_s': enlarged_s(),
        'periodic_compression': periodic_compression(),
        'calibration': calibration(),
    }
    path = OUTPUT / 'comparisons.json'
    path.write_text(json.dumps(report, indent=2) + '\n')
    print('saved', path.name, flush=True)


if __name__ == '__main__':
    main()
