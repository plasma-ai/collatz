"""Native finite counterexample to a positive phase/binary-residue stall charge.

The original is unchanged through every endpoint. The infinite continuation
used to specify the offset is a negative rational cycle, not an admitted
positive infinite orbit.
"""

from fractions import Fraction as F


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def run():
    k, d, a = (5, 179, 211)
    horizon = next((n for n in range(6, 400) if pow(2, n, d) == 2**k))
    original = (2**horizon - a) // d
    start = original.bit_length()
    end = start + k + 1
    need(horizon == 183 and start == 176 and (end == 182), 'witness indices')
    gamma = F(original + 1) + F(32, 179)
    x, p, c = (original, 1, 0)
    lo, hi = (F(0), F(3, 2))
    records = {}
    xs = []
    for n in range(horizon + 1):
        lam = F(p, 2**n)
        t = gamma * lam - x - 1
        need(0 < t < F(3, 2), 'complete strict offset window')
        need(lam >= 1, 'live original coefficient')
        need(p * (original + 1) + c == 2**n * (x + 1), 'original integer equation')
        need(lo < F(32, 179) < hi, 'initial offset retained')
        xs.append(x)
        if n in (start, end):
            image_lo, image_hi = ((p * lo - c) / 2**n, (p * hi - c) / 2**n)
            need(original < 2**n, 'no new source bit available')
            records[n] = {
                'time': n,
                'x': x,
                'x_mod_2': x % 2,
                't': t,
                'lambda': lam,
                'source': original,
                'image_interval': (image_lo, image_hi),
                'initial_interval': (lo, hi),
                'source_credit': F(original**2, 2**n),
            }
        if n == horizon:
            break
        e = int(n % (k + 1) < k)
        need(x % 2 == e, 'ordinary positive parity admission')
        x = (3 * x + 1) // 2 if e else x // 2
        p, c = (3 * p, 3 * c) if e else (p, c + 2**n)
        lo, hi = (max(lo, F(c, p)), min(hi, F(c + 3 * 2**n, p)))
    need(len(set(xs)) == len(xs), 'distinct native states')
    left, right = (records[start], records[end])
    for key in ('source', 't', 'x_mod_2', 'image_interval'):
        need(left[key] == right[key], f'periodic local observable {key}')
    need(right['source_credit'] == left['source_credit'] / 64, 'unpaid zero-bit stall')
    need(right['lambda'] / left['lambda'] == F(243, 64), 'full period multiplier')
    need(
        right['x'] + 1 + right['t'] == F(243, 64) * (left['x'] + 1 + left['t']),
        'current height increase',
    )
    lwidth = left['initial_interval'][1] - left['initial_interval'][0]
    rwidth = right['initial_interval'][1] - right['initial_interval'][0]
    need(rwidth == F(64, 243) * lwidth, 'original cylinder shrinkage paid')
    return {
        'original': original,
        'horizon': horizon,
        'zero_bit_start': start,
        'zero_bit_end': end,
        'gamma': gamma,
        'records': records,
        'all_states_distinct': True,
        'statement': 'finite native counterexample to the local charge, not to QS',
    }
