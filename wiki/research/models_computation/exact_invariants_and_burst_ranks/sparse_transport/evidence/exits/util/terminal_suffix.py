"""A literal terminal merger outside the high-center return chart."""

from fractions import Fraction as F
from collections import Counter
from math import gcd
from .common import require
from .core import T, v2, rank, pi, Q

SU = 'OOEOOOEEEEEEOEO'
SL = 'OOEEOEOOEEOOOEE'


def replay(n, w):
    out = [n]
    for c in w:
        require(c == ('O' if n & 1 else 'E'), "c == ('O' if n & 1 else 'E')")
        n = T(n)
        out.append(n)
    return out


def wx(k):
    return 'EOEEE' + 'E' + 'O' * (k - 6) + 'E' + 'EEOEOEO' + 'EOO'


def wy(k):
    return 'EEE' + 'O' * (k - 3) + 'E' + 'OEEOEEE' + 'OEE'


def build(r, k=100, j=15):
    E = max(r['ts'], r['tm']) + 1
    M = 2**E
    Zr = r['Y'] + 8
    N = 3 ** (k + j)
    target = (
        (16679 + 3**k * (pow(2, -k, 3**j) * (3 ** (j - 1) + 7) % 3**j))
        * pow(2048, -1, N)
        % N
    )
    Zout = Zr + M * ((target - Zr) * pow(M, -1, N) % N)
    Z0 = 2**k * ((2048 * Zout - 16679) // 3**k)
    require((2048 * Zout - 16679) % 3**k == 0, '(2048 * Zout - 16679) % 3 ** k == 0')
    require(
        Z0 % 3**j == 3 ** (j - 1) + 7 and v2(Z0) == k,
        'Z0 % 3 ** j == 3 ** (j - 1) + 7 and v2(Z0) == k',
    )
    v = (Z0 - 7) // 3 ** (j - 1)
    R = 2**j * v
    H = R - 1
    p = R // 2 - 1
    require(v % 6 in (1, 5), 'v % 6 in (1, 5)')
    require(
        (3 ** (k - 6) * (Z0 // 2**k) - 1025) % 2048 == 0,
        '(3 ** (k - 6) * (Z0 // 2 ** k) - 1025) % 2048 == 0',
    )
    W1 = 'O' * j + wx(k) + r['wa']
    W2 = 'O' * (j - 1) + wy(k) + r['wb']
    P1 = replay(H, W1)
    P2 = replay(p, W2)
    require(
        P1[j + k + 11] == 3 * Zout - 22 and P2[j - 1 + k + 11] == Zout - 8,
        'P1[j + k + 11] == 3 * Zout - 22 and P2[j - 1 + k + 11] == Zout - 8',
    )
    require(P1[-1] == P2[-1] and P1[-1] & 1, 'P1[-1] == P2[-1] and P1[-1] & 1')
    before = all((rank(z) >= R for z in P1))
    qp = []
    for st, w in ((pi(H), W1), (pi(p), W2)):
        q = sum((w[i] == 'E' and (i == 0 or w[i - 1] != 'E') for i in range(len(w))))
        a = [st]
        for _ in range(q):
            st = Q(*st)
            a.append(st)
        qp.append(a)
    require(qp[0][-1] == qp[1][-1], 'qp[0][-1] == qp[1][-1]')
    c = Counter(qp[0][:-1])
    c.subtract(qp[1][:-1])
    g = sum((abs(x) for x in c.values()))
    z, x = (H, p)
    d = -1
    e = F(-1, 2)
    ta = tb = 0
    deep = []
    for _ in range(1000):
        if z == x:
            break
        ga = v2(3 * z + 1)
        gb = v2(3 * x + 1)
        e = (3 * e + 1 - F(2) ** d) / 2**gb
        d += ga - gb
        z = 3 * z + 1 >> ga
        x = 3 * x + 1 >> gb
        ta += ga
        tb += gb
        if d <= -5 and e > 0:
            deep.append([ta, tb, d, str(e)])
        if z == 1 or x == 1:
            break
    require((ta, tb) == (len(W1), len(W2)), '(ta, tb) == (len(W1), len(W2))')
    return dict(
        k=k,
        j=j,
        H=H,
        p=p,
        R=R,
        Z0=Z0,
        Zout=Zout,
        clocks=[ta, tb],
        before_own_descent=before,
        min_path_rank=min((rank(z) for z in P1)),
        deep=deep,
        Q_clocks=[len(q) - 1 for q in qp],
        exact_norm=g,
        ruleA=9**g * rank(p) ** 8 <= 8**g * R**8,
        words=[W1, W2],
        suffix=r,
    )


def run(code, j=15):
    A, B, D = (1, 0, 1)
    for kind, k in code:
        if kind == 'C':
            a, b, d = (3**k, 16679 * 2**k, 2 ** (k + 11))
        else:
            a, b, d = (3**k, -7 * (3**k - 2**k), 2**k)
        A, B, D = (a * A, a * B + b * D, d * D)
    mod = 65536 * D
    z2 = (507 * D - B) * pow(A, -1, mod) % mod
    m3 = 3**j
    z3 = 3 ** (j - 1) + 7
    Z0 = z2 + mod * ((z3 - z2) * pow(mod, -1, m3) % m3)
    v = (Z0 - 7) // 3 ** (j - 1)
    R = 2**j * v
    H = R - 1
    p = R // 2 - 1
    require(v > 0 and gcd(v, 6) == 1, 'v > 0 and gcd(v, 6) == 1')
    z = Z0
    U = 'O' * j
    V = 'O' * (j - 1)
    t = h = 0
    for kind, k in code:
        x, y = (3 * z - 22, z - 8)
        if kind == 'C':
            require(
                k >= 7
                and v2(z) == k
                and ((3 ** (k - 6) * (z // 2**k) - 1025) % 2048 == 0),
                'k >= 7 and v2(z) == k and ((3 ** (k - 6) * (z // 2 ** k) - 1025) % 2048 == 0)',
            )
            zz = (3**k * z + 16679 * 2**k) // 2 ** (k + 11)
            wu, wv = (wx(k), wy(k))
            t += 1
            require(
                2048 * zz - 16679 == 3**k * (z // 2**k),
                '2048 * zz - 16679 == 3 ** k * (z // 2 ** k)',
            )
        else:
            require(
                k >= 1 and z & 1 and (v2(z - 7) == k),
                'k >= 1 and z & 1 and (v2(z - 7) == k)',
            )
            zz = 7 + 3**k * ((z - 7) // 2**k)
            wu = wv = 'O' * k
            h += 1
        require(
            replay(x, wu)[-1] == 3 * zz - 22 and replay(y, wv)[-1] == zz - 8,
            'replay(x, wu)[-1] == 3 * zz - 22 and replay(y, wv)[-1] == zz - 8',
        )
        U += wu
        V += wv
        z = zz
    require(z % 65536 == 507 and h <= t - 1, 'z % 65536 == 507 and h <= t - 1')
    U += SU
    V += SL
    P1, P2 = (replay(H, U), replay(p, V))
    require(P1[-1] == P2[-1] and P1[-1] & 1, 'P1[-1] == P2[-1] and P1[-1] & 1')
    require(
        P1[-1] == (3**8 * (z - 8) + 35629) // 2**15,
        'P1[-1] == (3 ** 8 * (z - 8) + 35629) // 2 ** 15',
    )
    qs = []
    paths = []
    for n, w in ((H, U), (p, V)):
        q = sum((w[i] == 'E' and (i == 0 or w[i - 1] != 'E') for i in range(len(w))))
        st = pi(n)
        path = [st]
        for _ in range(q):
            st = Q(*st)
            path.append(st)
        qs.append(q)
        paths.append(path)
    require(
        qs == [6 * t + 3, 4 * t + 5 + h] and paths[0][-1] == paths[1][-1],
        'qs == [6 * t + 3, 4 * t + 5 + h] and paths[0][-1] == paths[1][-1]',
    )
    g = sum(qs)
    require(g <= 11 * t + 7, 'g <= 11 * t + 7')
    c = Counter(paths[0][:-1])
    c.subtract(paths[1][:-1])
    exact = sum((abs(v) for v in c.values()))
    if t <= 3:
        require(9**g <= 2 ** (3 * g + 8), '9 ** g <= 2 ** (3 * g + 8)')
    return dict(
        code=code,
        R=R,
        Z0=Z0,
        Zfinal=z,
        Q_clocks=qs,
        bound=g,
        exact_norm=exact,
        paid_A=9**g <= 2 ** (3 * g + 8),
        before_own_descent=all((rank(x) >= R for x in P1)),
    )


def run_suite():
    codes = [[('C', k)] for k in range(7, 41)]
    codes += [[('C', 19)] * t for t in range(2, 9)]
    codes += [[('C', 19), ('O', s), ('C', 20)] for s in (1, 2, 3, 7, 11)]
    codes += [[('C', 19), ('O', 1), ('C', 20), ('O', 2), ('C', 21)]]
    rows = [run(c) for c in codes]
    controls = []
    for a, b in ((3, -1), (5, 1)):
        vals = []
        for start, w in ((1499, SU), (499, SL)):
            x = start
            failed = None
            for i, c in enumerate(w):
                if x & 1 != (c == 'O'):
                    failed = i
                    break
                x = (a * x + b) // 2 if x & 1 else x // 2
            vals.append(dict(first_bad_parity=failed, value=x))
        require(
            any((v['first_bad_parity'] is not None for v in vals))
            or vals[0]['value'] != vals[1]['value'],
            "any((v['first_bad_parity'] is not None for v in vals)) or vals[0]['value'] != vals[1]['value']",
        )
        controls.append(dict(a=a, b=b, values=vals))
    out = dict(cases=len(rows), rows=rows, controls=controls)
    suffix_data = dict(Y=499, ts=15, tm=15, wa=SU, wb=SL)
    examples = [build(suffix_data, k=k) for k in (13, 19, 100)]
    require(examples[1]['H'] == 5495309091137945599, 'original low-center witness')
    require(
        examples[1]['before_own_descent'] and examples[1]['Q_clocks'] == [9, 9],
        'low-center witness precedes own descent',
    )
    out['original_examples'] = examples
    return out
