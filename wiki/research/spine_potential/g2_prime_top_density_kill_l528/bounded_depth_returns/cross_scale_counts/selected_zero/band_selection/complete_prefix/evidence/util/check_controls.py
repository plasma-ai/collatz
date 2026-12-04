"""Arithmetic controls for the complete-prefix factorization, without imports."""

import json

from locations import REPO as ROOT
from locations import OUTPUT as HERE

BASE = (
    ROOT
    / 'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns'
)


def need(p, s):
    if not p:
        raise RuntimeError(s)


def v2(z):
    need(z > 0, 'positive valuation')
    return (z & -z).bit_length() - 1


def future(z, target):
    a = z
    L = O = E = 0
    while L < target:
        d = v2(z)
        need(d in (2, 3), 'future depth')
        z = (3**d * z + 2**d) // 2 ** (d + 1)
        E = 3**d * E + 2 ** (L + d)
        L += d + 1
        O += d
    need(v2(z) in (2, 3), 'terminal depth')
    need(2**L * z == 3**O * a + E, 'future deposit')
    return L, O, E, z


def past(z, target):
    p = z
    J = K = C = 0
    w = []
    while K < target:
        d = 3 if (2 * z - 1) % 27 == 0 else 2
        need((2 * z - 1) % 3**d == 0, 'past congruence')
        z = 2**d * ((2 * z - 1) // 3**d)
        need(z >= 4 and v2(z) == d, 'past positive depth')
        C = 2 ** (d + 1) * C + 2**d * 3**K
        J += d + 1
        K += d
        w.append(d)
    need(3**K * z == 2**J * p - C, 'past deposit')
    return J, K, C, z, w


def target(b):
    k = 0
    while 3**k <= 2 ** (b + 1):
        k += 1
    return k


def full_edge(b, a, p, m):
    need(2**b <= a < 2 ** (b + 1) and 2**b <= p < 2 ** (b + 1), 'literal band')
    need(v2(p) in (2, 3), 'past current depth')
    L, O, E, u = future(a, b + 1)
    J, K, C, v, w = past(p, target(b))
    lhs = 2 ** (L + J) * u - 3 ** (O + K) * v - 2**J * E - 3**O * C
    need(lhs == (a - p) * 3**O * 2**J, 'complete selected four-history equation')
    if m is not None:
        need((a - p) % (4 * m) == 0, 'original selected phase')
    return dict(b=b, a=a, p=p, difference=a - p, past_word=w)


native = json.loads(
    (
        BASE
        / 'cross_scale_counts/selected_zero/band_selection/evidence/assets/native_histories.json'
    ).read_text()
)
native_checked = [
    full_edge(w['b'], w['a'], w['p'], 4 * 3**9) for w in native['witnesses']
]
collision = [
    full_edge(46, a, p, None)
    for a, p in [(86964497809404, 85224378852212), (95209853112924, 93469734155732)]
]
need(
    collision[0]['difference'] == collision[1]['difference'] == 1740118957192,
    'retained nonzero collision',
)
need(12 - 8 == 24 - 20 == 4, 'nonzero cross-band bookkeeping control')

row = json.loads((HERE / 'aggregate_60.json').read_text())
need(
    all(z % 16 in (8, 12) for z in row['F']),
    'positive full futures exclude current residue four',
)
pin_checks = 0
for ell in range(target(60) - 3):
    for p in row['P']:
        J, K, C, v, w = past(p, ell)
        need(
            K <= ell + 2 and target(60) - K >= 2,
            'unresolved prefix leaves a full past block',
        )
        need(v % 9 == 5, 'two-digit past pin')
        m9 = 3 ** (ell + 2)
        r9 = (C + 5 * 3**K) * pow(2**J, -1, m9) % m9
        need(p % m9 == r9, 'q9 exact phase')
        if K == ell:
            need(v % 27 in (14, 23), 'two legal next greedy states')
            c = v % 27
        else:
            c = 5
        m27 = 3 ** (ell + 3)
        r27 = (C + c * 3**K) * pow(2**J, -1, m27) % m27
        need(p % m27 == r27, 'q27 exact phase')
        pin_checks += 1
need(16 * 3 ** (target(60) - 3) > 2**60, 'resolved tail is literal equality')

# A nonzero persistent core can coexist with negative signed defects.
f = [2**b + 8 for b in (10, 11)]
ps = [[z + 16 * t for t in range(27)] for z in f]
e = [
    [sum((z - p) % (4 * m) == 0 for p in pp) for z, pp in zip(f, ps)]
    for m in (4, 36, 108)
]
psi = [2 * a * b for a, b in e]
need(psi == [1458, 18, 2], 'diagonal cancellation control')
need(
    [9 * psi[1] - psi[0], 27 * psi[2] - psi[0]] == [-1296, -1404],
    'nonzero diagonal with negative defect',
)


def generic_backward_sample(q, s, word):
    J = K = C = 0
    for d in word:
        C = 2 ** (d + 1) * C + s * 2**d * q**K
        J += d + 1
        K += d
    M = q**K
    r = C * pow(2**J, -1, M) % M
    for t in range(1000):
        z = r + t * M
        if z < 4 or v2(z) not in (2, 3) or (z - s) % (q - 2):
            continue
        x = z
        y = z
        ok = True
        for d in word:
            if (2 * y - s) % q**d:
                ok = False
                break
            y = 2**d * ((2 * y - s) // q**d)
            if y < 4 or v2(y) != d:
                ok = False
                break
        if ok:
            return x, y
    raise RuntimeError('bounded exact control lift')


controls = []
for q, s, allowed in [(3, 1, {14, 23}), (3, -1, {4, 13}), (5, 1, {63, 88})]:
    for d in (2, 3):
        z, old = generic_backward_sample(q, s, [d, 2])
        need(z % q**3 in allowed, 'signed/base-five third-digit support')
        controls.append(dict(q=q, sign=s, z=z, oldest=old, word=[d, 2], phase=z % q**3))
need(
    (9 * 4 - 4) // 8 == 4 and 4 * (2 * 4 + 1) // 9 == 4,
    'signed positive cycle survives',
)
need((25 * 28 + 4) // 8 == 88 and (125 * 280 + 8) // 16 == 2188, 'quinary band skip')
need(28 % 3 == 88 % 3 == 280 % 3 == 2188 % 3 == 1, 'quinary ordinary lattice')


def pd(x):
    d = v2(x + 1)
    left = (x + 1) ** 3
    right = 2 ** (3 * d)
    H = 0
    while left >= right:
        left *= 27
        right *= 32
        H += 1
    z = x
    for s in range(H):
        need(3 * v2(z + 1) - 2 * s <= 3 * d, 'complete shallow pd guard')
        z = (3 * z + 1) // 2 if z % 2 else z // 2
    return H


z = 4090
chain = [z]
for d in (1, 2, 2, 2):
    need(v2(z) == d, 'H2 control block depth')
    z = (3**d * z + 2**d) // 2 ** (d + 1)
    chain.append(z)
need(z == 4370, 'ordinary shallow-pd return')
horizons = [pd(4089), pd(4369)]
out = dict(
    native_controls=native_checked,
    collision=collision,
    prefix_pin_checks=pin_checks,
    nonzero_diagonal_control=psi,
    signed_and_quinary=controls,
    H2_chain=chain,
    H2_pd_horizons=horizons,
    standing='Author checks only; no uniform supplier or H2 transfer.',
)
(HERE / 'controls_result.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
