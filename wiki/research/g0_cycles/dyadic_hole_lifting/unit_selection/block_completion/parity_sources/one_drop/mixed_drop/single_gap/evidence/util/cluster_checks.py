from bootstrap import OUTPUT

"""Test the local two-cluster margin and its transfer to the actual gap slope."""
from itertools import combinations
from collections import Counter
from math import gcd
from pathlib import Path
import json
import sys
import gmpy2 as g
from gmpy2 import mpz
import gap_source as sgr
HERE = Path(__file__).resolve().parent

def cluster(src, T, labs):
    f, l = (min(labs), max(labs))
    Phi = sgr.esum(src, f, l) if f != l else 0
    M = sum((c * mpz(3) ** (m - f) * (mpz(1) << Phi - (sgr.esum(src, f, m) if m != f else 0)) for m, c in T.items() if m in labs))
    return (M, l - f, Phi)

def run(seed):
    word, tau = sgr.mixed_word(seed)
    src = sgr.literal(word)
    K = src['K']
    base = list(range(6)) + list(range(K - 6, K))
    pq = [(p, q) for p in (-3, -2, -1, 1, 2, 3) for q in (1, 2, 3) if gcd(p, q) == 1]
    stats = Counter()
    bad = []
    extremes = {}
    for tri_labs in combinations(base, 3):
        if all((m < K // 2 for m in tri_labs)) or all((m >= K // 2 for m in tri_labs)):
            continue
        C = sgr.canonical(src, tri_labs)
        forms = [(C, None)]
        for t in tri_labs:
            for s in src['byh'][src['h'][t]]:
                if s != t:
                    forms.extend(((sgr.bounded(C, (s, t), p, q), (s, t, p, q)) for p, q in pq))
        for T, tag in forms:
            T = {m: c for m, c in T.items() if c}
            bot = [m for m in T if m < K // 2]
            top = [m for m in T if m >= K // 2]
            if not bot or not top:
                continue
            stats['forms'] += 1
            Mb, sb, Pb = cluster(src, T, bot)
            Mt, st, Pt = cluster(src, T, top)
            if not Mb or not Mt:
                stats['vanished_cluster'] += 1
                continue
            J = max((src['h'][m] for m in T))
            maxc = max((abs(c) for c in T.values()))
            loc2, loc3 = (sgr.val(Mb, 2), sgr.val(Mt, 3))
            local = loc2 + sgr.L3 * loc3
            if not (mpz(1) << loc2) * mpz(3) ** loc3 <= maxc * (mpz(1) << 8 * (sb + st + 1)) * 3 * (J + 1) ** 2:
                raise ArithmeticError('exact obligation at source line 53')
            r = sgr.sgr(src, T, max(bot), min(top))
            if not r['A']:
                stats['zero_gap_slope'] += 1
                continue
            act2, act3 = (sgr.val(r['A'], 2), sgr.val(r['A'], 3))
            gap3 = K - max(top) + min(bot)
            gap2 = src['E'] - sgr.esum(src, min(bot), max(top))
            if gap2 > loc2:
                if not act2 == loc2:
                    raise ArithmeticError('exact obligation at source line 62')
                stats['binary_sc_applies'] += 1
            if gap3 > loc3:
                if not act3 == loc3:
                    raise ArithmeticError('exact obligation at source line 65')
                stats['ternary_sc_applies'] += 1
            if act2 != loc2 or act3 != loc3:
                stats['actual_local_mismatch'] += 1
                if len(bad) < 8:
                    bad.append(dict(labels=sorted(T), triangle=tri_labs, coefficients=[str(T[m]) for m in sorted(T)], tag=tag, local=[loc2, loc3], actual=[act2, act3], wrap_steps=gap3, wrap_bits=gap2, spans=[sb, st], J=J))
            excess = local - sgr.log2(maxc)
            key = 'worst_local_excess'
            if key not in extremes or excess > extremes[key]['excess']:
                extremes[key] = dict(excess=excess, labels=sorted(T), local=[loc2, loc3], spans=[sb, st], J=J)
            stats['local_margin_checked'] += 1
    return dict(seed=seed, stats=dict(stats), mismatch_examples=bad, extremes=extremes)
