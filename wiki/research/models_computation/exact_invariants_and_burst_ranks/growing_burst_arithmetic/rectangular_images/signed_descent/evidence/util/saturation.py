"""Exact finite tests of odd saturation and its native hypotheses."""

def emit(**record):
    print(json.dumps(record))
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path
from flint import ctx, fmpz_mat
from .windows import realize, kernel, need
from .descent import native, rows, kk, image
from .held import v2
ctx.threads = 1
P, Q = (243, 128)
lam = F(Q, P)

def matrix_rank2(rows):
    pivots = {}
    for row in rows:
        x = sum(((int(a) & 1) << i for i, a in enumerate(row)))
        while x:
            j = x.bit_length() - 1
            if j not in pivots:
                pivots[j] = x
                break
            x ^= pivots[j]
    return len(pivots)

def check(bits, full_image=True):
    m = len(bits) // 2
    vv = [34 + 9 * x for x in bits]
    good = int(fmpz_mat([[vv[1 + i + j] for i in range(m)] for j in range(m)]).det())
    if not good:
        return None
    ys = realize(bits)
    original = (36 * ys[0] - 251) // 115
    data = native(original, 2 * m)
    prescribed = [(k, 1) for bit in bits for k in ((2, 3) if bit else (3, 2))]
    need(data['word'][:4 * m] == prescribed, 'all native complete conductors')
    zz = [(x + 1) // 4 for x in data['endpoints'][::2]]
    need(all((4 * z == x + 1 for z, x in zip(zz, data['endpoints'][::2]))), 'integral endpoint chart')
    need(all((Q * zz[j + 1] == P * zz[j] + vv[j] for j in range(2 * m))), 'native integer endpoint recurrence')
    need(all((zz[j] % 2 == vv[j] % 2 for j in range(2 * m))), 'endpoint parity equals carry parity')
    beta = 14 * m + 2 - data['word'][0][0]
    ladder = []
    for t in range(m):
        n = 2 * m - t - 1
        mat = [[vv[n + h - i] for i in range(n + 1)] for h in range(1, t + 1)]
        aug = [r[1:] for r in mat] + [[zz[2 * m - i] for i in range(1, n + 1)]]
        rank = matrix_rank2(aug)
        if good % 2:
            need(rank == t + 1, 'odd final minor supplies source-relative full rank')
        if not full_image:
            continue
        bs = kk(mat, n + 1)
        D = P ** (n + 1)
        out = []
        for p in bs:
            rr = image(data, p, n, t, lam)
            a = int(D * rr['A'])
            e = int(D * (rr['A'] * data['V'] + rr['B']))
            need(e == F(2 ** beta, P ** t) * sum((p[i] * zz[2 * m - i] for i in range(n + 1))), 'fully cleared source evaluation')
            need(e % 2 ** beta == 0, 'uniform native bank certificate')
            out.append([a, e // 2 ** beta])
        index = math.gcd(*(abs(x[0] * y[1] - x[1] * y[0]) for j, x in enumerate(out) for y in out[:j]))
        need(index > 0, 'good final minor gives full affine rank')
        if good % 2:
            need(index % 2 == 1, 'full-image odd index in native congruence lattice')
        ladder.append({'t': t, 'relative_index': str(index), 'v2_index': v2(index), 'mod2_augmented_rank': rank})
    return {'word': ''.join(map(str, bits)), 'good_minor': str(good), 'original': str(original), 'ladder': ladder}

def run():
    counts = []
    even_witness = None
    odd = even = 0
    for m in (2, 3, 4):
        count = 0
        for bits in itertools.product((0, 1), repeat=2 * m):
            result = check(bits)
            if result is None:
                continue
            count += 1
            if int(result['good_minor']) % 2:
                odd += 1
            else:
                even += 1
                if even_witness is None and any((z['v2_index'] for z in result['ladder'])):
                    even_witness = result
        counts.append({'m': m, 'total_words': 2 ** (2 * m), 'good_words': count})
    larger_good = 0
    for bits in itertools.product((0, 1), repeat=10):
        result = check(bits, False)
        if result is not None:
            larger_good += 1
    witness = json.loads((Path(__file__).resolve().parents[1] / 'assets/native_cumulative.json').read_text())
    native = check(tuple(map(int, witness['word'])))
    need(native is not None and int(native['good_minor']) % 2, 'volume witness is in the odd-good class')
    emit(**{'status': 'pass', 'full_image_domains': counts, 'odd_good': odd, 'even_good': even, 'rank_domain_m5_good': larger_good, 'even_good_loss_witness': even_witness, 'native_volume_witness': native})
