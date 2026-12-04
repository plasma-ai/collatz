"""Full canonical clocks on the fixed binary paid guard."""
from .common import A0,DA,FIXED,need
from .native import initial,rel,source

def canonical_extra(j):
    A = A0 + DA * j
    N = 3 * (A - 2) // 2
    numerator = (pow(2, N + 36, 3 ** 70) + 17 * 2 ** 30 - 8 * 3 ** 23) % 3 ** 70
    need('numerator', numerator)
    v = 0
    while numerator % 3 == 0:
        numerator //= 3
        v += 1
    need('v >= 24', v >= 24)
    return v - 24

def normalization_lifts():
    """Separate positive originals: unbounded r within one paid binary guard."""
    N0, DN = (3 * (A0 - 2) // 2, 3 * DA // 2)
    root = 0
    rows = []
    for m in range(1, 11):
        modulus = 3 ** (24 + m)
        candidates = []
        for d in range(3):
            j = root + d * 3 ** (m - 1)
            v = (pow(2, N0 + DN * j + 36, modulus) + 17 * 2 ** 30 - 8 * 3 ** 23) % modulus
            if v == 0:
                candidates.append(j)
        need('len(candidates) == 1', len(candidates) == 1)
        root = candidates[0]
        k = (root - 68) * pow(2 ** 27, -1, 3 ** m) % 3 ** m
        j = 68 + 2 ** 27 * k
        r = canonical_extra(j)
        need('r >= m', r >= m)
        replay = fixture(j, -1, 10, 31)
        need("replay['hit'] == 31", replay['hit'] == 31)
        rows.append(dict(m=m, ternary_root=root, j=str(j), r=r, total_excess=24 + r, hit=31))
    return rows

def fixture(j, d, c, horizon):
    A, bits, ranks = source(j, horizon)
    state = initial(d, c)
    donor_odd = 0
    source_odd = 0
    source_constant = -10
    donor_constant = -c
    first = None
    for t in range(horizon + 1):
        if state == (0, 0):
            need('A + source_odd == A + d + donor_odd', A + source_odd == A + d + donor_odd)
            need('source_constant == donor_constant', source_constant == donor_constant)
            first = t
            break
        if t == horizon:
            break
        bs = bits[t]
        bd = bs ^ state[1] % 2
        if bs:
            source_odd += 1
            source_constant = 3 * source_constant + 2 ** t
        if bd:
            donor_odd += 1
            donor_constant = 3 * donor_constant + 2 ** t
        state = rel(*state, bs)
    return dict(j=str(j), d=d, c=c, horizon=horizon, hit=first, state=state, source_odd=source_odd, donor_odd=donor_odd, signed_constant=str(source_constant))
