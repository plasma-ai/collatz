"""Exact census of all eligible anchors below 2**29, or a declared slice.

Every anchor is rejected by a complete depth-40 literal reverse tree,
the exact original-source cap, or a complete source-cell partition.
No cached output is read. The 13 nontrivial anchor checks are pinned below.
"""

from util.anchored_forward import search
from util.critical_supports import CORE, iroot
from util.deep_sources import require
from util.integer_profiles import profile
from util.source_cells import H

CERTIFICATES = {
    139692863: (660, 4, 3664140, 51952, 23919, 0),
    209539295: (667, 13, 5290360, 170396, 80360, 0),
    216136943: (667, 12, 5150915, 160694, 75731, 0),
    248342867: (674, 10, 5772705, 178001, 81045, 0),
    256162301: (674, 13, 6202855, 185042, 82147, 0),
    314308943: (658, 23, 5277754, 169519, 79973, 0),
    324205415: (658, 21, 5013546, 150985, 71042, 0),
    372514301: (665, 19, 5618753, 169298, 76715, 0),
    380975615: (739, 12, 29248933, 1588751, 769678, 6),
    430106267: (763, 6, 45212374, 2123201, 910713, 9),
    471463415: (649, 32, 5137002, 159723, 75467, 0),
    486308123: (649, 30, 4879840, 141474, 66483, 0),
    489853919: (746, 11, 33346618, 1817402, 808378, 7),
}


def tree_alive(z, gain, depth=40):
    stack = [(z, 0, 0, 0)]
    while stack:
        n, j, B, c = stack.pop()
        if j == depth:
            return True
        r = n % 3
        if r == 0:
            continue
        a = 1 if r == 2 else 2
        while True:
            c2 = c + 19 - 10 * a
            if c2 <= 0:
                break
            B2 = B + a
            x = ((n << a) - 1) // 3
            if x >= 33 and not (B2 >= 11 and c2 < gain):
                stack.append((x, j + 1, B2, c2))
            a += 2
    return False


def gain_cap(z):
    lo, hi = 4, 100
    if not tree_alive(z, 4):
        return 3
    while hi - lo > 1:
        mid = (lo + hi) // 2
        if tree_alive(z, mid):
            lo = mid
        else:
            hi = mid
    return hi - 1


def census(lo=5, hi=1 << 29, part=0, parts=1):
    require(5 <= lo < hi <= 1 << 29, 'declared anchor census interval')
    require(parts >= 1 and 0 <= part < parts, 'declared disjoint census part')
    start = lo + (5 - lo) % 6 + 6 * part
    counts = dict(total=0, no_tree=0, cap=0, certified=0)
    certificates = []
    for z in range(start, hi, 6 * parts):
        counts['total'] += 1
        G = gain_cap(z)
        if G < 4:
            counts['no_tree'] += 1
            continue
        lam = profile(z, H(z, 16))
        M = iroot(((1 << (8 * (lam + G))) - 1) // z**15, 225)
        if M < CORE:
            counts['cap'] += 1
            continue
        r = search(z, G, limit=60000000)
        require(r['complete'] and not r['exact_anchor_hits'], ('anchor exclusion', z))
        observed = (
            lam,
            G,
            M,
            r['visits'],
            r['singleton_rank_checks'],
            r['singleton_full_windows'],
        )
        require(CERTIFICATES.get(z) == observed, ('pinned anchor certificate', z))
        counts['certified'] += 1
        certificates.append(z)
        print('CERTIFIED', z, observed, flush=True)
    require(counts['total'] == len(range(start, hi, 6 * parts)), 'full census coverage')
    require(
        counts['total'] == sum(counts[k] for k in ('no_tree', 'cap', 'certified')),
        'exhaustive census partition',
    )
    expected = sorted(
        z for z in CERTIFICATES if start <= z < hi and (z - start) % (6 * parts) == 0
    )
    require(certificates == expected, 'every required nontrivial certificate replayed')
    return dict(
        lo=lo, hi=hi, part=part, parts=parts, counts=counts, certificates=certificates
    )
