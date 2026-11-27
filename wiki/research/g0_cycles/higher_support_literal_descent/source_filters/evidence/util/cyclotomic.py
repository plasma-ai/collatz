"""Four-phase dyadic cancellation with a complete literal closed target."""

from collections import defaultdict
from itertools import combinations, product
from pathlib import Path

from . import literal as C
from . import potentials as P

ASSETS = Path(__file__).resolve().parents[1] / 'assets'


def signed_return_search(w, m=3, offset=1):
    xs = C.cycle(w, m, offset)
    M = max(xs)
    if min(xs) <= 0:
        return dict(positive_source=False)
    S = 64 * xs[0] + 8 * xs[5 % len(w)] + xs[10 % len(w)]
    tested = 0
    for shift in range(5):
        low, high = sorted(((S - (1 << shift) * M) / offset, S / offset))
        lo = low.numerator // low.denominator + 1
        hi = (high.numerator + high.denominator - 1) // high.denominator
        for correction in range(lo, hi):
            y = (S - offset * correction) / (1 << shift)
            if y.numerator % 2 == 0 or y.denominator % 2 == 0:
                continue
            tested += 1
            ans = C.decode(y, len(w), sum(w), bound=M, m=m, b=offset)
            if ans:
                return dict(
                    positive_source=True,
                    shift=shift,
                    correction=correction,
                    tested=tested,
                    root=str(y),
                    target=ans[0],
                    target_primitive=C.period(ans[0]),
                    target_max=str(max(ans[1])),
                )
    return dict(positive_source=True, tested=tested, target=None)


def bounded_relation(xs, y, B):
    q = xs[0].denominator
    ns = [int(q * x) for x in xs]
    target = int(q * y)
    C.need(q * y == target, 'integer target numerator in source lattice')
    values = defaultdict(list)
    coeffs = tuple(range(-B, 0)) + tuple(range(1, B + 1))
    for i, j in combinations(range(len(xs)), 2):
        for a, b in product(coeffs, repeat=2):
            val = a * ns[i] + b * ns[j]
            for k, l, c, d in values.get(target - val, ()):
                if len({i, j, k, l}) == 4:
                    rel = sorted([(i, a), (j, b), (k, c), (l, d)])
                    C.need(
                        sum(coeff * xs[idx] for idx, coeff in rel) == y,
                        'four distinct source phases',
                    )
                    return rel
            values[val].append((i, j, a, b))
    return None


def main():
    w = (1,) * 12 + (2, 3, 7)
    t = (1, 1, 1, 3, 1, 1, 1, 1, 1, 2, 1, 2, 1, 2, 5)
    xs = C.cycle(w)
    ys = C.cycle(t)
    p = 186793
    C.need(p == (1 << 16) + (1 << 8) * 3**5 + 3**10, 'cyclotomic prime factor')
    S = 64 * xs[0] + 8 * xs[5] + xs[10]
    C.need(S == C.F(15539, 13), 'three-phase cancellation')
    C.need(S == C.F(p, 1 << 10) * (xs[0] + 1) - 73, 'source run identity')
    C.need(2 * xs[1] - 3 * xs[0] == 1, 'actual unit forcing')
    y = (3529 * xs[0] - 2310 * xs[1] + 8 * xs[5] + xs[10]) / 4
    C.need(
        y == (S - 1155) / 4 == ys[0] == C.F(131, 13), 'four-phase literal target seed'
    )
    decoded = C.decode(y, len(w), sum(w))
    C.need(decoded is not None and decoded[0] == t, 'all target rows and closure')
    rec = P.record(w, P.potential(w, t))
    C.need(C.period(t) == 15 and max(ys) < max(xs), 'original primitive rank descent')
    C.need(
        xs[0].denominator == 13 * p and ys[0].denominator == 13,
        'actual conductor removal',
    )
    bounded = {}
    for B in (1, 2, 4, 8, 16):
        rel = bounded_relation(xs, y, B)
        bounded[B] = rel
        print('four-phase integer coefficients', B, rel, flush=True)
        if rel:
            break
    # Source-height bounded search chooses an actual return without a target list.
    M = max(xs)
    tested = 0
    found = None
    for shift in range(5):
        lower = S - (1 << shift) * M
        lo = max(0, lower.numerator // lower.denominator + 1)
        hi = (S.numerator + S.denominator - 1) // S.denominator
        for correction in range(lo, hi):
            root = (S - correction) / (1 << shift)
            if root.numerator % 2 == 0 or root.denominator % 2 == 0:
                continue
            tested += 1
            decoded = C.decode(root, len(w), sum(w), bound=M)
            if decoded:
                target, values = decoded
                found = dict(
                    shift=shift,
                    correction=correction,
                    tests=tested,
                    relation=[
                        [0, str(C.F(64 + 3 * correction, 1 << shift))],
                        [1, str(C.F(-2 * correction, 1 << shift))],
                        [5, str(C.F(8, 1 << shift))],
                        [10, str(C.F(1, 1 << shift))],
                    ],
                    record=P.record(w, P.potential(w, target)),
                )
                C.need(
                    sum(C.F(c) * xs[i] for i, c in found['relation']) == root,
                    'source-height selected four-phase return',
                )
                break
        if found:
            break
    C.need(
        found is not None and found['correction'] == 1134 and found['shift'] == 0,
        'first source-height selected correction',
    )
    C.need(
        found['record']['target_primitive'] == 5
        and found['record']['target_max'] == '797/13',
        'strict original primitive rank',
    )
    controls = []
    search_controls = []
    for word, m, b in [
        ((1, 2), 3, -1),
        ((1, 1, 1, 2, 1, 1, 4), 3, -1),
        ((1,), 3, 1),
        ((1, 2), 3, 1),
        ((1, 1, 1, 2, 1, 1, 4), 3, 1),
        ((1, 1, 5), 5, 1),
        ((1, 3, 3), 5, 1),
        ((1, 4), 5, 1),
        ((1, 2, 1, 2, 1, 3), 3, 59),
    ]:
        vals = C.cycle(word, m, b)
        search_controls.append(
            dict(word=word, m=m, offset=b, result=signed_return_search(word, m, b))
        )
        # Native multiplier uses the same actual forcing row in place of 1.
        for correction, shift in ((1155, 2), (1134, 0)):
            z = (
                (64 + correction * m) * vals[0]
                - 2 * correction * vals[1 % len(vals)]
                + 8 * vals[5 % len(vals)]
                + vals[10 % len(vals)]
            ) / (1 << shift)
            ans = C.decode(z, len(word), sum(word), m=m, b=b) if z > 0 else None
            controls.append(
                dict(
                    word=word,
                    m=m,
                    offset=b,
                    correction=correction,
                    shift=shift,
                    seed=str(z),
                    closed_same_totals=ans is not None,
                    lower_rank=ans is not None
                    and (C.period(ans[0]), max(ans[1])) < (C.period(word), max(vals)),
                )
            )
            C.need(not controls[-1]['lower_rank'], 'ordinary control not excluded')
    out = dict(
        source=w,
        target=t,
        source_relation=[[0, '3529/4'], [1, '-1155/2'], [5, '2'], [10, '1/4']],
        record=rec,
        bounded_integer_search=bounded,
        source_height_search=found,
        signed_search_replay=signed_return_search(w),
        controls=controls,
        search_controls=search_controls,
    )
    C.need(
        out['signed_search_replay']['correction'] == 1134
        and out['signed_search_replay']['target_primitive'] == 5,
        'signed finite correction search replay',
    )
    print('literal four-phase cancellation and controls passed', flush=True)

    return out
