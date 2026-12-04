from bootstrap import OUTPUT

"""Endpoint-unit tests: the two prime payers may be different gaps."""
from collections import Counter
from itertools import combinations
from math import gcd
from pathlib import Path
import json
import random
import gap_source as sgr
from cluster_checks import cluster

def run(seed):
    word, _ = sgr.mixed_word(seed)
    src = sgr.literal(word)
    rng = random.Random(seed + 901)
    stats = Counter()
    examples = []
    unpaid = []
    pq = [(p, q) for p in (-3, -2, -1, 1, 2, 3) for q in (1, 2, 3) if gcd(p, q) == 1]
    for _ in range(1000):
        labs = sorted(rng.sample(range(src['K']), 3))
        tri = sgr.canonical(src, labs)
        forms = [(tri, None)]
        t = rng.choice(labs)
        anchors = [i for i in src['byh'][src['h'][t]] if i != t]
        if anchors:
            s = rng.choice(anchors)
            p, q = rng.choice(pq)
            forms.append((sgr.bounded(tri, (s, t), p, q), (s, t, p, q)))
        for form, tag in forms:
            T = {i: c for i, c in form.items() if c}
            if len(T) < 2:
                continue
            stats['forms'] += 1
            if not sum(T.values()) == 0:
                raise ArithmeticError('exact obligation at source line 36')
            if not len([i for i, c in T.items() if c % 2]) >= 2:
                raise ArithmeticError('exact obligation at source line 37')
            support = sorted(T)
            J = max((src['h'][i] for i in support))
            gaps = []
            for i, l in enumerate(support):
                f = support[(i + 1) % len(support)]
                rr = sgr.sgr(src, T, l, f)
                if not rr['A'] % 2 == T[l] % 2:
                    raise ArithmeticError('exact obligation at source line 44')
                FW = src['E'] - rr['FG']
                if not rr['A'] % 3 == pow(2, FW, 3) * T[f] % 3:
                    raise ArithmeticError('exact obligation at source line 46')
                stats['endpoint_congruences'] += 2
                gaps.append((l, f, rr['steps'], rr['A']))
            binary = next((row for row in gaps if row[0] < row[1] and T[row[0]] % 2))
            ternary = next((row for row in gaps if T[row[1]] % 3))
            if not (binary[3] % 2 and ternary[3] % 3):
                raise ArithmeticError('exact obligation at source line 51')
            stats['two_payers_exist'] += 1
            good_binary = [row for row in gaps if T[row[0]] % 2 and 1000 * (row[2] if row[0] < row[1] else src['K'] - 1 - row[0]) >= J]
            good_ternary = [row for row in gaps if T[row[1]] % 3 and 1000 * row[2] >= J]
            if good_binary and good_ternary:
                stats['endpoint_room_presentations'] += 1
            elif len(unpaid) < 4:
                unpaid.append(dict(triangle=labs, bounded=tag, support=support, J=J, coefficient_valuations=[[sgr.val(T[i], 2), sgr.val(T[i], 3)] for i in support], binary_room=bool(good_binary), ternary_room=bool(good_ternary)))
            if all((1000 * row[2] >= J for row in gaps)):
                stats['separated_presentations'] += 1
            if not any((row[3] % 2 and row[3] % 3 for row in gaps)):
                stats['no_single_joint_unit_gap'] += 1
                if len(examples) < 2:
                    examples.append(dict(triangle=labs, bounded=tag, support=support, coefficients=[str(T[i]) for i in support], J=J, gap_endpoints=[[a, b] for a, b, _, _ in gaps], binary_gap=list(binary[:2]), ternary_gap=list(ternary[:2])))
    return dict(seed=seed, stats=dict(stats), examples=examples, unpaid=unpaid)

def pair_run(seed):
    word, _ = sgr.mixed_word(seed)
    src = sgr.literal(word)
    rng = random.Random(seed + 314)
    heights = [h for h, labs in src['byh'].items() if len(labs) >= 2]
    pq = [(p, q) for p in (-3, -2, -1, 1, 2, 3) for q in (1, 2, 3) if gcd(p, q) == 1]
    stats = Counter()
    for _ in range(400):
        hlow, htop = sorted(rng.sample(heights, 2))
        if htop - hlow < 100:
            continue
        lo = sorted(rng.sample(src['byh'][hlow], 2))
        hi = sorted(rng.sample(src['byh'][htop], 2))
        if lo[-1] >= hi[0]:
            continue
        p, q = rng.choice(pq)
        tri = sgr.canonical(src, (*lo, hi[0]))
        if not tri[hi[0]] == 0:
            raise ArithmeticError('exact obligation at source line 91')
        T = sgr.bounded(tri, (hi[1], hi[0]), p, q)
        Mb, sb, Pb = cluster(src, T, lo)
        Mt, st, Pt = cluster(src, T, hi)
        if not (Mb and Mt):
            raise ArithmeticError('exact obligation at source line 95')
        rr = sgr.sgr(src, T, lo[-1], hi[0])
        wrap2 = src['E'] - sgr.esum(src, lo[0], hi[-1])
        wrap3 = src['K'] - hi[-1] + lo[0]
        if wrap2 > sgr.val(Mb, 2) and wrap3 > sgr.val(Mt, 3):
            if not sgr.val(rr['A'], 2) == sgr.val(Mb, 2):
                raise ArithmeticError('exact obligation at source line 100')
            if not sgr.val(rr['A'], 3) == sgr.val(Mt, 3):
                raise ArithmeticError('exact obligation at source line 101')
            stats['both_actual_carriers_local'] += 1
        if not (sb <= 128 and st <= 128):
            raise ArithmeticError('exact obligation at source line 103')
        stats['original_inactive_anchor_pairs'] += 1
    return dict(seed=seed, stats=dict(stats))
