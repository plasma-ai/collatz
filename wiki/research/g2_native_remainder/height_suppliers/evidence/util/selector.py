"""Suffix-period shadows are certificates for one unchanged literal output."""

from fractions import Fraction as Q
from .obligations import require
from .native import source, step, rational_step, deposit, v3


def selector(bits, replay=False):
    N = len(bits)
    r = source(bits)
    c0 = 172 - 36 * bits[0]
    R = (13 * r - c0) // 128
    x = R
    O = 0
    T = 7 * (N - 1)
    for _ in range(T):
        O += int(x % 2 == 0)
        x = step(x)
    best = None
    best_height = None
    for L in range(1, N + 1):
        j = N - L
        w = bits[j:]
        tail = -Q(deposit(w), 243**L - 128**L)
        a = (128**j * tail - deposit(bits[:j])) / 243**j
        A = (13 * a - c0) / 128
        h = v3(A.denominator)
        core = A.denominator // 3**h
        D = core * 3 ** max(h - O, 0)
        row = dict(
            L=L,
            preperiod_bound=j,
            source_shadow=str(a),
            output_shadow=str(A),
            initial_three_exponent=h,
            core=core,
            residual_three_exponent=max(h - O, 0),
            D=D,
        )
        if best is None or D < best['D']:
            best = row
        output_shadow = Q(x) - Q(3**O, 2**T) * (R - A)
        require(output_shadow.denominator == D, 'exact mathematical obligation')
        H = max(abs(output_shadow.numerator), D)
        if best_height is None or H < best_height['H']:
            best_height = dict(row, H=H, literal_shadow_at_precision=str(output_shadow))
    if replay:
        a = Q(best['source_shadow'])
        y = a
        for s in bits:
            got = ''
            for _ in range(7):
                got += str(int(y.numerator % 2 == 0))
                y = rational_step(y)
            require(got == ('1101110', '1110110')[s], 'exact mathematical obligation')
        y = Q(best['output_shadow'])
        z = R
        cnt = 0
        quota = 0 if best['initial_three_exponent'] == 0 else None
        for t in range(T):
            require(
                (z % 2 == 0) == (y.numerator % 2 == 0), 'exact mathematical obligation'
            )
            cnt += int(z % 2 == 0)
            z = step(z)
            y = rational_step(y)
            if quota is None and cnt >= best['initial_three_exponent']:
                quota = t + 1
        require(
            y.denominator == best['D'] and cnt == O, 'exact mathematical obligation'
        )
        best['clearing_clock_within_precision'] = quota
        best['literal_shadow_at_precision'] = str(y)
    return dict(
        N=N,
        r=r,
        R=R,
        T=T,
        O=O,
        K=5 * (N - 1) - O,
        bits=''.join(map(str, bits)),
        D=best['D'],
        best=best,
        H=best_height['H'],
        best_height=best_height,
        full_height_price_pass=best_height['H'] <= r,
        source_price_pass=best['D'] <= r,
        square_root_price_pass=best['D'] ** 2 <= r,
    )
