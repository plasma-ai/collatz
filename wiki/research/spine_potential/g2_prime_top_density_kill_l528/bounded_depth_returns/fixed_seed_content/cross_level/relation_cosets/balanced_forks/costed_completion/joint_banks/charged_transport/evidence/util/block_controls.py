"""Exact finite checks of the proposed block-class connection.

Enumerates all block words through length 16, not infinite integer histories.
The dimensions printed are numerical roots; rational root brackets are checked
separately by integer arithmetic below.
"""


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


from decimal import Decimal, localcontext


def root_info(base, lengths):
    with localcontext() as ctx:
        ctx.prec = 50
        lo, hi = (Decimal(0), Decimal(1))
        for _ in range(180):
            mid = (lo + hi) / 2
            if sum((mid**r for r in lengths)) > 1:
                hi = mid
            else:
                lo = mid
        x = (lo + hi) / 2
        return str(-x.ln() / Decimal(base).ln())


def roots_certified():
    require(
        8191**3 * 10000 + 8191**4 < 10000**4,
        '8191 ** 3 * 10000 + 8191 ** 4 < 10000 ** 4',
    )
    require(
        8192**3 * 10000 + 8192**4 > 10000**4,
        '8192 ** 3 * 10000 + 8192 ** 4 > 10000 ** 4',
    )
    require(
        7548**2 * 10000 + 7548**3 < 10000**3,
        '7548 ** 2 * 10000 + 7548 ** 3 < 10000 ** 3',
    )
    require(
        7549**2 * 10000 + 7549**3 > 10000**3,
        '7549 ** 2 * 10000 + 7549 ** 3 > 10000 ** 3',
    )
    return ['s2 < 1/3', 's3 < 1/3']


def run():
    summaries = []
    for sigma in (1, -1):
        rows = [(0, 1, 0, 0)]
        for m in range(1, 17):
            nxt = []
            best = None
            for L, a, E, word in rows:
                for bit, h in enumerate((2, 3)):
                    LL = L + h + 1
                    aa = 3**h * a
                    EE = 3**h * E + sigma * 2 ** (L + h)
                    ww = 2 * word + bit
                    mod = 2**LL
                    seed = -EE * pow(aa, -1, mod) % mod
                    require(seed > 0, 'seed > 0')
                    final = (aa * seed + EE) // mod
                    require(
                        aa * seed + EE == mod * final, 'aa * seed + EE == mod * final'
                    )
                    require(final % 9 == sigma * 5 % 9, 'final % 9 == sigma * 5 % 9')
                    if m >= 2:
                        require(
                            final % 27 == sigma * (23 if h == 2 else 14) % 27,
                            'final % 27 == sigma * (23 if h == 2 else 14) % 27',
                        )
                    if best is None or seed < best['seed']:
                        best = dict(seed=seed, length=LL, word=ww, final=final)
                    nxt.append((LL, aa, EE, ww))
            rows = nxt
            if sigma == -1:
                require(best['seed'] == 4, "best['seed'] == 4")
            summaries.append(dict(sigma=sigma, blocks=m, count=len(rows), best=best))
    require(-4 % 2 == 0 and -4 // 2 % 4 == 2, '-4 % 2 == 0 and -4 // 2 % 4 == 2')
    result = dict(
        dimensions=[root_info(2, (3, 4)), root_info(3, (2, 3))],
        certified_bounds=roots_certified(),
        summaries=summaries,
        binary_digit_deletion_counterexample=[-4, -2],
    )
    return result
