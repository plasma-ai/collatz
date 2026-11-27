"""Exact ternary refinement of all positive endpoint gaps at once.

The free endpoint parameter is n=n0+M*t, t>=0; the current carry
is L-c*t. Each inverse row fixes one ternary digit of t. Native
dyadic decisions are constant on the remaining parameter cylinder.
There is no finite bound on n, the input height, or the carry.
Depth and node caps make the present search finite evidence only.
"""

from .order_grammar import BACK
from .order_debt import choices


TRANS = {}


def back_mask(mask, a, b):
    key = (mask, a, b)
    if key in TRANS:
        return TRANS[key]
    new = 0
    for p in range(4):
        for q in range(4):
            if not (mask >> (4 * p + q)) & 1:
                continue
            for pp in BACK.get((p, a), []):
                for qq in BACK.get((q, b), []):
                    new |= 1 << (4 * pp + qq)
    TRANS[key] = new
    return new


def search(depth=18, cap=2000000, paired=True):
    # A primitive positive-debt excursion ends with alpha:1, beta:2.
    mask = sum(1 << (4 * p + q) for p in (1, 2) for q in (0, 3)) if paired else 1
    stat = dict(
        depth=depth,
        cap=cap,
        paired=paired,
        nodes=0,
        boundaries=0,
        max_debt=0,
        positive_interiors=0,
        by_depth={},
    )
    witness = None
    capped = False

    def visit(t, d, L, n0, M, c, mask, wa, wb):
        nonlocal witness, capped
        stat['nodes'] += 1
        stat['max_debt'] = max(stat['max_debt'], d)
        stat['by_depth'][t] = stat['by_depth'].get(t, 0) + 1
        if d == 0 and t:
            stat['boundaries'] += 1
            if L > 0:
                aa = [1 + ((wa >> i) & 1) for i in range(t)][::-1]
                bb = [1 + ((wb >> i) & 1) for i in range(t)][::-1]
                witness = dict(
                    k=t,
                    a=sum(aa),
                    alpha=aa,
                    beta=bb,
                    input_gap=L,
                    output_gap=2 * n0,
                    contracting=(2 ** sum(aa) > 3**t),
                )
                return True
            return False
        if L > 0:
            stat['positive_interiors'] += 1
        if t >= depth:
            return False
        cand = []
        for a in (1, 2):
            for b in (1, 2):
                dd = d - a + b
                if dd < 0:
                    continue
                if t == 0 and dd == 0:
                    continue
                mm = back_mask(mask, a, b) if paired else 1
                if not mm:
                    continue
                num = 2**b * L - 1 + 2**dd
                zz = (num * pow(2**b * c, -1, 3)) % 3
                LL = (num - 2**b * c * zz) // 3
                cc = 2**b * c
                if (d, L - c * zz, a, b) not in choices(dd, LL):
                    continue
                # After the first inverse row, the unresolved parameter
                # changes the carry by a multiple of eight.
                if cc % 8:
                    raise ValueError('unresolved native residue')
                cand.append((a, b, dd, LL, n0 + M * zz, 3 * M, cc, mm))
        cand.sort()
        for a, b, dd, LL, nn, MM, cc, mm in cand:
            if stat['nodes'] >= cap:
                capped = True
                return True
            if visit(
                t + 1, dd, LL, nn, MM, cc, mm, wa | ((a - 1) << t), wb | ((b - 1) << t)
            ):
                return True
        return False

    visit(0, 0, -2, 1, 1, 2, mask, 0, 0)
    stat.update(
        capped=capped, witness=witness, complete=(not capped and witness is None)
    )
    return stat
