"""Exact centered-return checks; universal reductions are in centered_returns.md."""

from fractions import Fraction

from util.common import require

CHECKS = 0


def need(condition, label):
    global CHECKS
    CHECKS += 1
    require(condition, label)


def step(x, a=3, c=1):
    return (a * x + c) // 2 if x & 1 else x // 2


def word(x, length, a=3, c=1):
    out = ''
    for _ in range(length):
        out += 'O' if x & 1 else 'E'
        x = step(x, a, c)
    return out, x


def to_one(x, a=3, c=1):
    out = ''
    seen = set()
    while x != 1:
        need(x not in seen and len(out) < 10000, 'finite seed certificate')
        seen.add(x)
        out += 'O' if x & 1 else 'E'
        x = step(x, a, c)
    return out


def data(w, a=3, c=1):
    A, B, D = 1, 0, 1
    for s in w:
        if s == 'O':
            A, B = a * A, a * B + c * D
        D *= 2
    return A, B, D


def native(x, w, a=3, c=1):
    for s in w:
        need((x & 1) == (s == 'O'), 'every native letter')
        x = step(x, a, c)
    return x


def cycle(x, a, c):
    seen = []
    while x not in seen:
        need(len(seen) < 1000, 'control finite cycle')
        seen.append(x)
        x = step(x, a, c)
    return seen, seen[seen.index(x) :]


def centered_hits(r, j, stop):
    x, y = 1 + r, 1 + 3**j * r
    wx = wy = ''
    hits = []
    for L in range(1, stop + 1):
        wx += 'O' if x & 1 else 'E'
        wy += 'O' if y & 1 else 'E'
        x, y = step(x), step(y)
        A, B, D = data(wx)
        E, F, H = data(wy)
        need(D == H == 2**L, 'common clock')
        ell = j + wy.count('O') - wx.count('O')
        dx, dy = A + B - D, E + F - D
        same = dy == 3**ell * dx if ell >= 0 else dx == 3 ** (-ell) * dy
        if same:
            hits.append(dict(length=L, j=abs(ell), swapped=ell < 0, x=x, y=y))
    return hits


def source_lift(r, bits, epsilon=0):
    # h is the valuation parameter, not a top-bit head.
    h = 3940 + epsilon
    need(r % (1 << (epsilon + 1)) == 1 << epsilon, 'source parity family')
    mod = 1 << (bits - epsilon)
    alpha = (pow(3, 243 * (1 << h), 1 << (h + 2 + bits - epsilon)) - 1) >> (h + 2)
    coeff = pow(3, 2479, mod) * alpha % mod
    t = (r >> epsilon) * pow(coeff, -1, mod) % mod
    need(t > 0 and t & 1, 'ordinary positive odd t')
    Delta = 243 * (1 << h) * t
    Wmod = (pow(3, Delta, 1 << (h + 2 + bits)) - 1) >> (h + 2)
    vmod = ((1 << epsilon) * pow(3, 2479, 1 << bits) * Wmod) % (1 << bits)
    need(vmod == r % (1 << bits), 'actual exponent-source v guard')
    need((527 + Delta) % 486 == 41, 'original n_b integrality exponent class')
    need(
        527 + Delta >= 2 * (h + bits + 5),
        'source remains above original through suffix',
    )
    need(3**2479 > r, 'actual v exceeds the seed representative')
    return dict(
        h=h,
        k=0,
        epsilon=epsilon,
        t=t,
        bits=bits,
        v_residue=vmod,
        v3_v=2479,
        original='(512*2^N-1129)/729',
        paid_head='2^(N-1)-1',
        N='527+243*2^h*t',
    )


def seed_clause(r, left_length, right_length):
    wx, x = word(1 + r, left_length)
    wy, y = word(1 + 6561 * r, right_length)
    need(x == y == 1, 'seed words both end at one')
    A, B, D = data(wx)
    E, F, H = data(wy)
    need(A * (1 + r) + B == D and E * (1 + 6561 * r) + F == H, 'exact seed constants')
    ratio = Fraction(6561 * E * D, H * A)
    need(Fraction(A, D) < 1 and A > 0, 'source parameter contracts')
    K = max(left_length, right_length)
    for z in (1, 2, 3, 11):
        v = r + (1 << K) * z
        xx, yy = native(1 + v, wx), native(1 + 6561 * v, wy)
        vp = Fraction(A * (v - r), D)
        need(vp.denominator == 1 and 0 < vp < v, 'ordinary integral decrease')
        need(xx == 1 + vp and yy == 1 + ratio * vp, 'new centered relation')
    return dict(
        r=r,
        left_word=wx,
        right_word=wy,
        left_data=[A, B, D],
        right_data=[E, F, H],
        new_ratio=[ratio.numerator, ratio.denominator],
        new_v=f'{A}*(v-{r})/{D}',
        guard_bits=K,
        actual_source=source_lift(r, K, r % 2 == 0),
    )


def controls():
    out = {}
    for key, a, c, x, y in [
        ('minus', 3, -1, 3, 7),
        ('five_original', 5, 1, 3, 13),
        ('five_centered', 5, 1, 2, 26),
    ]:
        ox, cx = cycle(x, a, c)
        oy, cy = cycle(y, a, c)
        need(set(ox).isdisjoint(oy), 'control disjoint actual orbits')
        out[key] = dict(
            x=x, y=y, left_orbit=ox, right_orbit=oy, left_cycle=cx, right_cycle=cy
        )
    need(data('OOEEE', 5, 1) == (25, 7, 32), 'five canonical centered macro')
    for k in range(6):
        for w in range(1, 12):
            x = 1 + 32**k * w
            need(
                native(x, 'OOEEE' * k, 5, 1) == 1 + 25**k * w,
                'unbounded five macro calibration',
            )
    out['five_macro'] = dict(
        word='OOEEE', A=25, B=7, D=32, formula='T5^(5k)(1+32^k*w)=1+25^k*w'
    )
    return out


def calibrations():
    need(data('OOOEE') == (27, 19, 32), '32u+8 affine word')
    for u in range(32):
        m = 32 * u + 8
        t = 27 * u + 7
        need(native(3 * m - 1, 'OOOEE') == 3 * t - 1 and 0 < t < m, '32u+8 payment')
    pairs = [
        ('OOOOOOOOOOOOEOEEEEEEEO', 'EEOOOOOOOOOOEEEOOOEOEE', 6664191, 6867833),
        ('OOOOOOOOOOOEOOEEEEEEEO', 'EEOOOOOOOOOEEOOEOOEOEE', 8202239, 6886265),
    ]
    for v, w, m, B in pairs:
        f = native(m, v)
        g = native(3 * m - 1, w)
        need(g == 3 * f - 1 and f > m, 'expanding return')
        need(data(v) == (3**14, B, 2**22), 'expanding word data')
    m = 16417452044287
    f = native(m, pairs[0][0])
    g = native(f, pairs[1][0])
    need(native(3 * m - 1, pairs[0][1]) == 3 * f - 1, 'recharge first pair')
    need(native(3 * f - 1, pairs[1][1]) == 3 * g - 1, 'recharge second pair')
    a = 3**7 * 257 - 1
    b = (a + 1) // 9 - 1
    need(word(a, 37)[1] == word(b, 56)[1] == 182, '32896 unequal-clock meeting')
    need(word(a, 96)[1] == word(b, 115)[1] == 2, '32896 terminal phase')
    return dict(
        quarter_source_rank=32896,
        physical_starts=[a, b],
        meeting=[37, 56, 182],
        recharge_seed=m,
    )


def residue_isometry():
    # Toy full finite rings also test beyond the range where W(t) is linear.
    rows = []
    for h in (1, 4, 8):
        K = 10
        mod = 1 << K
        values = [
            (pow(3, 243 * (1 << h) * t, 1 << (h + 2 + K)) - 1) >> (h + 2)
            for t in range(mod)
        ]
        need(len(set(values)) == mod, 'W_h is a permutation modulo 2^K')
        need(
            all((x - t) % 2 == 0 for t, x in enumerate(values)), 'W_h preserves parity'
        )
        rows.append(dict(h=h, bits=K, residues=mod))
    return rows


def direct_census():
    # Independent per-residue computation; no trie or representative lifting.
    from collections import Counter

    result = []
    powers = [3**p for p in range(33)]
    for epsilon, start, stride, total in [(0, 1, 2, 32768), (1, 2, 4, 16384)]:
        histogram = Counter()
        for r in range(start, 1 << 16, stride):
            x, y = 1 + r, 1 + 6561 * r
            p = q = b = d = 0
            first = None
            for L in range(1, 17):
                bit = 1 << (L - 1)
                den = 2 * bit
                if x & 1:
                    x = (3 * x + 1) // 2
                    p += 1
                    b = 3 * b + bit
                else:
                    x //= 2
                if y & 1:
                    y = (3 * y + 1) // 2
                    q += 1
                    d = 3 * d + bit
                else:
                    y //= 2
                ell = 8 + q - p
                dx, dy = powers[p] + b - den, powers[q] + d - den
                if ell >= 0:
                    identity = dy == powers[ell] * dx
                    aa, cc = powers[p], dx
                else:
                    identity = dx == powers[-ell] * dy
                    aa, cc = powers[8 + q], dy
                least = r % den or den
                down = aa <= den and (aa - den) * least + cc < 0
                if identity and (abs(ell) < 8 or (abs(ell) == 8 and down)):
                    first = L
                    break
            histogram[first] += 1
        want = 32734 if epsilon == 0 else 16375
        need(histogram[None] == want, 'independent complete depth-16 census')
        need(sum(histogram.values()) == total, 'all parity-stratum classes counted')
        result.append(
            dict(
                epsilon=epsilon,
                classes=total,
                uncovered=histogram[None],
                first_return_counts={str(k): v for k, v in histogram.items()},
            )
        )
    return result


def run():
    c = controls()
    cal = calibrations()
    phase = centered_hits(3, 8, 51)
    need(not phase, 'r=3 has no centered identity before cycle phases')
    need(len(to_one(4)) == 2 and len(to_one(19684)) == 51, 'opposite terminal phases')
    growth = centered_hits(25, 8, 102)
    need(
        growth
        == [
            dict(length=100, j=12, swapped=False, x=1, y=1),
            dict(length=102, j=12, swapped=False, x=1, y=1),
        ],
        'r=25 only j=12 tail returns',
    )
    clauses = [
        seed_clause(1, 51, 51),
        seed_clause(3, 50, 51),
        seed_clause(25, 100, 100),
        seed_clause(18, 90, 90),
    ]
    r = 8001
    wx, x = word(1 + r, 13)
    wy, y = word(1 + 6561 * r, 13)
    A, B, D = data(wx)
    E, F, H = data(wy)
    need(
        A == 729
        and A + B - D == -25
        and 6561 * E == 243 * A
        and E + F - H == -25 * 243,
        'short native centered return',
    )
    need(x == 713 and y == 1 + 243 * 712, 'short-return seed values')
    need((-25 * pow(8192, -1, 3)) % 3 != 0, 'ternary shadow destroyed on actual source')
    short = dict(
        r=r,
        bits=13,
        left_word=wx,
        right_word=wy,
        new_j=5,
        new_v='(729*v-25)/8192',
        actual_source=source_lift(r, 13),
        new_v3=0,
    )
    rings = residue_isometry()
    census = direct_census()
    return dict(
        checks=CHECKS,
        controls=c,
        calibrations=cal,
        phase_witness=dict(r=3, source_stop=2, head_stop=51, hits=phase),
        j_growth_witness=dict(r=25, hits=growth),
        clauses=clauses,
        short_return=short,
        isometry_checks=rings,
        census=census,
    )
