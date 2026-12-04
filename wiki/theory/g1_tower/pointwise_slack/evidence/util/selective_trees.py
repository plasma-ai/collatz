"""Selective source joins to packets of at most four leaves at sparse clock scales.
The complete integer tree is replayed; numerical selection is not optimization.
"""

import itertools
import gmpy2 as gp
from gmpy2 import mpz
from .model import load_path, log2, outside
from .packets import polynomial_controls
from .tree_prices import complete_account, join


def window(path, remaining):
    ids = sorted(remaining)
    first = ids[0]
    chosen = set(ids[:9] + ids[-1:])
    base = path.B[first - 1]
    step = path.seq[first - 1][1]
    while base + step <= path.B[ids[-1] - 1]:
        chosen.add(next((i for i in ids if path.B[i - 1] >= base + step)))
        step *= 2
    return sorted(chosen)


def selective(checker, path):
    xs = path.leaves(checker)
    source = xs[0]
    rem = set(range(1, len(xs)))
    nodes = []
    packets = []
    tested = 0
    nonlocal_count = 0
    source_out = outside(source)
    source_v2 = int(gp.bit_scan1(source))
    source_v3 = path.Etot
    powers3 = {path.Etot - e: mpz(3) ** (path.Etot - e) for e in path.E}
    while rem:
        pool = window(path, rem)
        first = pool[0]
        best = None
        for size in range(1, min(4, len(pool)) + 1):
            for extra in itertools.combinations(pool[1:], size - 1):
                ids = (first,) + extra
                branch = sum((xs[i] for i in ids), mpz(0))
                branch_v2 = path.B[first - 1]
                branch_v3 = path.Etot - path.E[ids[-1]]
                branch_out = (branch >> branch_v2) // powers3[branch_v3]
                d = gp.gcd(source_out, branch_out)
                total = source + branch
                v2 = int(gp.bit_scan1(total))
                v3 = min(source_v3, branch_v3)
                g = (d << min(source_v2, branch_v2)) * powers3[v3]
                height = total // g
                psi = (
                    v2
                    - min(source_v2, branch_v2)
                    - log2(source_out)
                    - log2(branch_out)
                    + 2 * log2(d)
                )
                surplus = psi - 0.01 * log2(height)
                tested += 1
                key = (surplus, -size, tuple((-i for i in ids)))
                if best is None or key > best[0]:
                    best = (key, ids, psi, surplus)
        _, ids, psi, surplus = best
        branch = xs[ids[0]]
        for i in ids[1:]:
            row = join(checker, branch, xs[i])
            nodes.append(row)
            branch = row['total']
            checker.check(
                'packet branches have nonpositive Psi',
                row['numerator'] <= row['denominator'],
            )
        row = join(checker, source, branch)
        nodes.append(row)
        checker.check('selective score replay', abs(row['surplus'] - surplus) < 1e-08)
        packets.append(
            dict(indices=ids, psi=psi, surplus=surplus, gcd_bits=log2(row['gcd']))
        )
        if tuple(sorted(rem)[: len(ids)]) != ids:
            nonlocal_count += 1
        source = row['total']
        source_out = row['outside']
        source_v2 = int(gp.bit_scan1(source))
        source_v3 = min(source_v3, path.Etot - path.E[ids[-1]])
        rem.difference_update(ids)
    result = complete_account(checker, path, nodes, packets)
    result.update(
        tested=tested,
        nonconsecutive_packets=nonlocal_count,
        largest_packet=max((len(p['indices']) for p in packets)),
        profitable_nontrivial_gcds=sum(
            (p['gcd_bits'] > 1e-10 and p['surplus'] > 1e-10 for p in packets)
        ),
    )
    return result


def run(checker, here, fixtures):
    result = {}
    for name in ('slow_256', 'clock_120', 'clock_160', 'source_one', 'source_113'):
        path = load_path(checker, here / 'assets' / f'{name}.json')
        result[name] = selective(checker, path)
    result['polynomial'] = []
    for path, meta in polynomial_controls(checker):
        row = selective(checker, path)
        row.update(meta)
        result['polynomial'].append(row)
    return result
