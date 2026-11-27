"""Screen an AP lift followed by an all-odd prefix against physical source size.

This checks the lift/prelude interface, not the whole AP theorem
and not coverage by arbitrary incoming heads.
"""
from fractions import Fraction as F
from .arithmetic import trace, affine

def ray_head(x, q):
    if x % 3 == 0:
        return None
    modulus = 3 ** q
    e = next((e for e in range(2 * 3 ** (q - 1)) if (x * 2 ** e + 1) % modulus == 0))
    y = 2 ** e * x
    m = 2 ** q * ((y + 1) // modulus) - 1
    w = '1' * q + '0' * e
    p, c, d = affine(w)
    if not (p * m + c == d * x and trace(m, len(w))[0][-1] == x):
        raise AssertionError('p * m + c == d * x and trace(m, len(w))[0][-1] == x')
    if not trace(m, len(w))[2] == w:
        raise AssertionError('trace(m, len(w))[2] == w')
    if not m >= 2 ** q - 1:
        raise AssertionError('m >= 2 ** q - 1')
    return dict(endpoint=x, q=q, even_lift=e, source=m, clock=F(p, d), word=w)

def run():
    base = []
    for q in range(1, 7):
        row = ray_head(7, q)
        if not row['clock'] <= 1:
            raise AssertionError("row['clock'] <= 1")
        base.append(row)
    xs, As, _ = trace(27, 59)
    R = 32
    gains = []
    exact_tie = None
    for t, (x, A) in enumerate(zip(xs, As)):
        q = 1
        while 2 ** q < R + 1:
            row = ray_head(x, q)
            if row and row['source'] < R:
                if row['clock'] > A:
                    gains.append(row | dict(time=t, gamma=row['clock'] / A))
                if t == 3 and q == 2:
                    if not (row['source'] == 27 and row['clock'] == A == F(9, 8)):
                        raise AssertionError("row['source'] == 27 and row['clock'] == A == F(9, 8)")
                    exact_tie = row | dict(time=t, gamma=F(1))
            q += 1
    if not exact_tie is not None:
        raise AssertionError('exact_tie is not None')
    if not (gains and min((r['time'] for r in gains)) == 59):
        raise AssertionError("gains and min((r['time'] for r in gains)) == 59")
    if not gains[0]['source'] == 15:
        raise AssertionError("gains[0]['source'] == 15")
    if not trace(27, 3, 3, -1)[2] != '110':
        raise AssertionError("trace(27, 3, 3, -1)[2] != '110'")
    if not trace(27, 3, 5, 1)[2] != '110':
        raise AssertionError("trace(27, 3, 5, 1)[2] != '110'")

    def serial(row):
        return {k: str(v) if isinstance(v, F) else v for k, v in row.items()}
    result = dict(base_seven=[serial(r) for r in base], original_27_gains=[serial(r) for r in gains], original_27_tie_at_31=serial(exact_tie))
    return result
