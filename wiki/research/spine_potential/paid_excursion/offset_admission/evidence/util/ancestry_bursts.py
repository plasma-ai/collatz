"""Exact first tests for primitive return ancestry and the unbounded-offset case."""

from fractions import Fraction as F


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def valuation(n, p):
    r = 0
    while n and n % p == 0:
        n //= p
        r += 1
    return r


def ancestry():
    examples = []
    for k in (5, 6, 9):
        for a in (1, 5, 7, 11, 17):
            y = 2**k * a
            nxt = (3**k * a + 1) // 2
            need(valuation(2 * nxt - 1, 3) == k, 'primitive valuation')
            ancestors = []
            for ell in range(5, k + 1):
                prev = 2**ell * (2 * nxt - 1) // 3**ell
                need(2**ell * (2 * nxt - 1) % 3**ell == 0, 'integral inverse')
                need(
                    (3**ell * (prev // 2**ell) + 1) // 2 == nxt, 'same return endpoint'
                )
                if ell < k:
                    need(
                        prev % 3 == 0 and (2 * prev - 1) % 3 != 0,
                        'side ancestor has no earlier complete block',
                    )
                else:
                    need(prev == y and prev % 3 != 0, 'unique primitive predecessor')
                ancestors.append({'ell': ell, 'y': prev, 'primitive': prev % 3 != 0})
            examples.append(
                {'k': k, 'a': a, 'y': y, 'next_y': nxt, 'ancestors': ancestors}
            )
    return examples


def bursts(blocks=32):
    word = []
    for j in range(1, blocks + 1):
        word += [1] * (2 * j) + [0] * j
    lam = F(1)
    u, odd_count = (0, 0)
    peak_rows = []
    for j in range(1, blocks + 1):
        for i in range(3 * j):
            if i == 2 * j:
                subtotal = sum((F(2) ** r for r in range(j)), F(0))
                need(subtotal == 2**j - 1, 'unbounded offset from immediate evens')
                peak_rows.append(
                    {
                        'j': j,
                        'u': u,
                        'lambda': str(lam),
                        'canonical_t_lower_bound': 2**j - 1,
                    }
                )
            e = i < 2 * j
            lam *= F(3 if e else 1, 2)
            u += 1
            odd_count += int(e)
            need(lam**3 >= F(9, 8) ** u, 'uniform original exponential growth')
        need(lam == F(9, 8) ** (j * (j + 1) // 2), 'block endpoint')
    x = 27
    failure = None
    for n, e in enumerate(word):
        if x % 2 != e:
            failure = {'time': n, 'actual_x': x, 'requested_parity': e}
            break
        x = (3 * x + 1) // 2 if e else x // 2
    need(
        failure == {'time': 7, 'actual_x': 161, 'requested_parity': 0},
        'source 27 fails literal burst admission',
    )
    short = word[:30]
    r, state, p = (0, 0, 1)
    for n, e in enumerate(short):
        bit = (e - state) % 2
        r += bit << n
        state += bit * p
        state = (3 * state + 1) // 2 if e else state // 2
        p *= 3 if e else 1
    check_x = r
    for e in short:
        need(check_x % 2 == e, 'finite burst original admission')
        check_x = (3 * check_x + 1) // 2 if e else check_x // 2
    return {
        'blocks_checked': blocks,
        'steps': u,
        'peak_rows': peak_rows,
        'm27_failure': failure,
        'first_four_blocks_original': r,
        'first_four_blocks_endpoint': check_x,
        'scope': 'infinite formal control, with explicit finite admission only',
    }


def run():
    return {'ancestry': ancestry(), 'bursts': bursts()}
