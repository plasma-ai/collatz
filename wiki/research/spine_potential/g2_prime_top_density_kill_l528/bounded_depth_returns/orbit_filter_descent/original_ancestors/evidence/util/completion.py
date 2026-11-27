"""Literal rational-shadow completions and finite original-price tests."""

from fractions import Fraction as F
from .exact import T, v2, order, psi, lift, trace, require


def update(A, C, e, f):
    if (e, f) == (1, 1):
        return (A, 3 * C / 2)
    if (e, f) == (0, 0):
        return (A, (C + 1 - A) / 2)
    if (e, f) == (1, 0):
        return (3 * A, 3 * (C - A) / 2)
    return (A / 3, (C + 1) / 2)


def run(n, horizon=400):
    h = (n - 1) // 2
    x, y, A, C = (n, h, F(2), F(0))
    source_order = order(n)
    forward_floor = True
    completions = []
    for t in range(horizon):
        if not x + 1 == A * (y + 1) + C:
            raise ValueError('Failed obligation: x + 1 == A * (y + 1) + C')
        if psi(x) < source_order:
            forward_floor = False
        if y % 2:
            D = v2(y + 1)
            xi = C - 1
            if xi < 0 and xi != -1:
                xx, rr, s, evens = (x, xi, 0, 0)
                whole_floor = forward_floor
                word = ''
                for r in range(1, D + 2):
                    e = xx % 2
                    if not rr.denominator % 2:
                        raise ValueError('Failed obligation: rr.denominator % 2')
                    if not e == rr.numerator % 2:
                        raise ValueError('Failed obligation: e == rr.numerator % 2')
                    s += e
                    evens += 1 - e
                    word += str(e)
                    xx = T(xx)
                    whole_floor = whole_floor and psi(xx) >= source_order
                    rr = (3 * rr + 1) / 2 if e else rr / 2
                    if rr == -1:
                        raw_z = (F(x) - xi) / 2**evens - 1
                        j = 0
                        denominator = xi.denominator
                        while denominator % 3 == 0:
                            denominator //= 3
                            j += 1
                        if not (denominator == 1 and j <= s):
                            raise ValueError(
                                'Failed obligation: denominator == 1 and j <= s'
                            )
                        z = F(3, 2) ** j * (F(x) - xi) / 2**evens - 1
                        if not (z.denominator == 1 and z > 0):
                            raise ValueError(
                                'Failed obligation: z.denominator == 1 and z > 0'
                            )
                        z = int(z)
                        zz = z
                        for _ in range(s - j):
                            if not zz % 2:
                                raise ValueError('Failed obligation: zz % 2')
                            zz = T(zz)
                        if not zz == xx:
                            raise ValueError('Failed obligation: zz == xx')
                        if not psi(xx)[0] == psi(y)[0] == psi(z)[0]:
                            raise ValueError(
                                'Failed obligation: psi(xx)[0] == psi(y)[0] == psi(z)[0]'
                            )
                        aa, k = (A / 2, 0)
                        while aa > 1:
                            aa /= 3
                            k += 1
                        while aa < 1:
                            aa *= 3
                            k -= 1
                        if not aa == 1:
                            raise ValueError('Failed obligation: aa == 1')
                        q = evens - k - 1
                        yy = y
                        for _ in range(r - 1):
                            if not yy % 2:
                                raise ValueError('Failed obligation: yy % 2')
                            yy = T(yy)
                        if not F(yy + 1, xx + 1) == F(3) ** q:
                            raise ValueError(
                                'Failed obligation: F(yy + 1, xx + 1) == F(3) ** q'
                            )
                        if not psi(z) == (psi(y)[0], psi(y)[1] + 1 + k - evens):
                            raise ValueError(
                                'Failed obligation: psi(z) == (psi(y)[0], psi(y)[1] + 1 + k - evens)'
                            )
                        completions.append(
                            dict(
                                n=n,
                                h=h,
                                t=t,
                                x=x,
                                y=y,
                                A=str(A),
                                C=str(C),
                                xi=str(xi),
                                D=D,
                                length=r,
                                odd=s,
                                even=evens,
                                word=word,
                                z=z,
                                denominator_exponent=j,
                                raw_z=str(raw_z),
                                endpoint=xx,
                                source_order=source_order,
                                z_order=order(z),
                                z_psi=psi(z),
                                half_psi=psi(y),
                                prefix_forward_floor=forward_floor,
                                whole_completion_floor=whole_floor,
                                q=q,
                                aligned_merger=q == 0,
                                paid=psi(z) < source_order,
                            )
                        )
                        break
        e, f = (x % 2, y % 2)
        A, C = update(A, C, e, f)
        x, y = (T(x), T(y))
        if t > 20 and x in (1, 2) and (y in (1, 2)):
            break
    return completions


def tail(n):
    x = n
    maximum = -1
    first = None
    for t in range(20000):
        maximum = max(maximum, 3 * order(x)[1] - 2 * t)
        if first is None and psi(x) < order(n):
            first = (t, x, psi(x))
        if x == 1:
            if not (T(1) == 2 and T(2) == 1):
                raise ValueError('Failed obligation: T(1) == 2 and T(2) == 1')
            return dict(steps=t, complete_D0=maximum, first_psi_violation=first)
        x = T(x)
    raise RuntimeError('No proved tail within the replay bound')


def check():
    n = 5896667131
    word = '11011011011011011010110110101010'
    require(trace(n, len(word))[1] == word, 'counterexample input word')
    hit = next(row for row in run(n, 80) if row['t'] == 29)
    require(
        (hit['x'], hit['y'], hit['A'], hit['C'], hit['xi'])
        == (12765580778, 19148371171, '2/3', '-7/3', '-10/3'),
        'actual half-source carry',
    )
    require(
        hit['word'] == '010' and hit['z'] == 4787092792, 'unpaid literal completion'
    )
    require(
        hit['whole_completion_floor'] and not hit['paid'] and hit['q'] == 2,
        'complete observed floor and nonmerger',
    )
    result = tail(n)
    require(
        result['complete_D0'] == 6 and result['first_psi_violation'][0] == 33,
        'proved periodic tail and complete initial envelope',
    )
    rational = next(row for row in run(219) if row['t'] == 16)
    require(
        rational['raw_z'] == '49/3'
        and rational['z'] == 25
        and rational['denominator_exponent'] == 1,
        'ternary correction',
    )
    merger = [row for row in run(1035) if row['q'] == 0 and not row['paid']]
    require(bool(merger), 'paid half-source merger despite expensive local source')
    for d, K, first in [(3, 1, 34), (6, 4, 56), (16, 12, 119), (32, 30, 168)]:
        tape = '1' * d + word[2:] + '0' * K
        source = lift(tape)
        hits = [
            row
            for row in run(source, len(tape))
            if row['t'] <= d + 30 and row['whole_completion_floor'] and not row['paid']
        ]
        require(bool(hits), 'padded ordinary completion')
        require(hits[0]['t'] + hits[0]['length'] == d + 30, 'padded completion time')
        result = tail(source)
        require(
            result['complete_D0'] == 3 * d
            and result['first_psi_violation'][0] == first,
            'padded complete tail',
        )
    for d, K, first in [(16, 16, 224), (32, 32, 379), (64, 64, 672)]:
        tape = '1' * d + word[2:] + '1' * K + '0'
        source = lift(tape)
        hit = next(row for row in run(source, len(tape)) if row['t'] == d + 27)
        require(
            hit['D'] == K + 2
            and hit['whole_completion_floor']
            and not hit['paid']
            and not hit['aligned_merger'],
            'deep burst completion',
        )
        result = tail(source)
        require(
            result['complete_D0'] == 3 * d
            and result['first_psi_violation'][0] == first,
            'deep burst complete tail',
        )
    require(
        trace(-202, 25)[:2] == (-1, '0110111100010110100010000'),
        'integer shadow completion word',
    )
