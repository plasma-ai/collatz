"""Replay exact finite binary, ceiling and quadratic certificates.

From the repository root run uv run --no-sync python <this path>.
Checks 21 moment cases, 25 cone certificates, three guarded separators,
actual affine controls, delayed-family ranks and jump predicates, and digit
index/Boolean diagnostics. Integer and Fraction arithmetic, python-flint with
one thread; allow two minutes. No floating feasibility or shortest-vector
claim. Finite checks do not prove the unbounded source estimates.
"""

from fractions import Fraction as F
from itertools import product
from math import ceil, gcd, log
from pathlib import Path
import json
import sys

from flint import ctx, fmpz_mat
from tools import Checker, evidence_parser

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'util'))
from series import bm_profile

ctx.threads = 1
checker = Checker(quiet=True)


def require(condition, label):
    if not checker.check(label, bool(condition)):
        raise ArithmeticError(label)


def read(name):
    return json.loads((HERE / 'assets' / name).read_text())


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def kernel(rows):
    A = fmpz_mat(rows)
    H, U = A.transpose().hnf(transform=True)
    B = fmpz_mat(
        [
            [int(U[i, j]) for j in range(U.ncols())]
            for i in range(H.nrows())
            if all(H[i, j] == 0 for j in range(H.ncols()))
        ]
    )
    require(B.nrows() == A.ncols() - A.rank(), 'saturated HNF kernel dimension')
    return A, B


def guard(e, p, q, y0, old=None):
    if p == 9:
        recover = lambda y: 2 * y - 5
        words = ('110', '101')
    elif p == 243:
        require(y0 % 115 == 106, 'native GE coset')
        recover = lambda y: (36 * y - 251) // 115
        words = ('1110110', '1101110')
    else:
        require(y0 % 139 == 0, 'native eleven-letter coset')
        recover = lambda y: 128 * (y // 139) - 17
        words = ('11110111000', '11110110100')
    x0 = recover(y0)
    x = x0
    y = y0
    bank = S = t = 0
    require(x0 > 0, 'positive original source')
    for bit in e:
        z = p * y + (p - q) * bit
        require(z % q == 0, 'exact normalized conductor')
        y = z // q
        for c in words[bit]:
            require(x % 2 == int(c), 'every intermediate ordinary parity')
            if x % 2:
                bank = 3 * bank + 2**t
                S += 1
                x = (3 * x + 1) // 2
            else:
                x //= 2
            t += 1
            require(
                x > 0 and 2**t * x == 3**S * x0 + bank, 'whole original affine lift'
            )
        require(x == recover(y), 'ordinary endpoint of each block')
    result = dict(
        normalized_source=str(y0),
        ordinary_source=str(x0),
        terminal_source=str(x),
        original_bank=str(bank),
        original_clock=t,
        original_odd_count=S,
    )
    if old is not None:
        require(result == old, 'retained original bank and all endpoints')
    return result


def realize(e, p, q):
    bank = 0
    qt = 1
    R = p - q
    for bit in e:
        bank = p * bank + R * bit * qt
        qt *= q
    y0 = -bank * pow(p ** len(e), -1, qt) % qt
    mod, res = (115, 106) if p == 243 else ((139, 0) if p == 2187 else (1, 0))
    y0 += qt * ((res - y0) * pow(qt, -1, mod) % mod) if mod > 1 else 0
    if y0 == 0:
        y0 = qt * mod
    guard(e, p, q, y0)
    return y0


def chart(rec):
    p, q, L, T = (rec[k] for k in ('p', 'q', 'L', 'T'))
    R = p - q
    digits = list(map(int, rec['word']))
    y = [int(rec['y0'])]
    require(len(digits) == T + L, 'complete moment input window')
    for digit in digits:
        require((p * y[-1] + digit) % q == 0, 'one unchanged normalized source')
        if rec['kind'] != 'binary':
            require(digit == (-p * y[-1]) % q, 'actual ceiling digit')
        else:
            require(digit in (0, R), 'binary chart digit')
        y.append((p * y[-1] + digit) // q)
    if rec.get('realizer') is not None:
        guard([v // R for v in digits], p, q, y[0], rec['realizer'])
    w = [v + 1 for v in y]
    d = [R - v for v in digits]
    if rec['kind'] == 'binary':
        ss = [v // R for v in d]
        streams = [ss, [a * b for a, b in zip(w, ss)]]
        price = F((p + q) * w[0] ** 2)
    else:
        streams = [[a * b for a, b in zip(w, d)], [v * v for v in d]]
        if rec['kind'] == 'ceiling':
            streams = [d] + streams
        D = max(map(abs, d))
        C = p * p - q * q + 2 * p * D + D * D
        price = C * (w[0] + F(q - 1, R)) ** 2
    rows = [
        [u[i + j] - u[i] for i in range(T + 1)] for j in range(1, L) for u in streams
    ]
    return p, q, L, T, w, d, streams, rows, price


def moment_value(a, p, q, L, T, w, d, streams, kind):
    moments = [dot(a, u[: T + 1]) for u in streams]
    if kind == 'binary':
        t, c = moments
        vals = [
            (p + q) * dot(a, [w[i + j] ** 2 for i in range(T + 1)])
            - 2 * p * c
            + (p - q) * t
            for j in range(L + 1)
        ]
    else:
        c1, c2 = moments[-2:]
        vals = [
            (p * p - q * q) * dot(a, [w[i + j] ** 2 for i in range(T + 1)])
            - 2 * p * c1
            + c2
            for j in range(L + 1)
        ]
    require(
        all(q * q * vals[j + 1] == p * p * vals[j] for j in range(L)),
        'exact quadratic homogeneous propagation',
    )
    require(vals[0] % q ** (2 * L) == 0, 'full quadratic conductor')
    return vals[0]


def moments():
    records = read('moments.json')['tests']
    require(len(records) == 21, 'declared moment cases')
    for rec in records:
        p, q, L, T, w, d, streams, rows, price = chart(rec)
        A, B = kernel(rows)
        kept = fmpz_mat([list(map(int, z['row'])) for z in rec['rows']])
        require(
            A.rank() == rec['constraint_rank'] and B.nrows() == rec['kernel_rank'],
            'actual selected ranks',
        )
        require(
            all(
                dot(list(map(int, z['row'])), rr) == 0
                for z in rec['rows']
                for rr in rows
            ),
            'all retained kernel memberships',
        )
        require(
            (kept * kept.transpose()).det() == (B * B.transpose()).det(),
            'retained kernel saturation via exact covolume',
        )
        require(price == F(rec['price_constant']), 'whole source price constant')
        values = []
        cheap = 0
        zeros = 0
        for z in rec['rows']:
            a = list(map(int, z['row']))
            value = moment_value(a, p, q, L, T, w, d, streams, rec['kind'])
            require(value == int(z['value']), 'retained quadratic source value')
            H = sum(abs(a[i]) * F(p, q) ** (2 * i) for i in range(T + 1))
            require(abs(value) <= price * H, 'full weighted source bill')
            cheap += price * H < q ** (2 * L)
            zeros += value == 0
            values.append(value)
        require(
            gcd(*values) == int(rec['value_image'])
            and zeros == rec['zero_basis']
            and cheap == rec['strictly_cheap_basis'],
            'primitive image and cheap annihilator rank witnesses',
        )
        if rec['kind'] == 'binary':
            R = p - q
            sbits = streams[0]
            u = streams[1]
            dz = [w[i + 1] ** 2 - w[i] ** 2 for i in range(len(w) - 1)]
            ds = [sbits[i + 1] - sbits[i] for i in range(len(sbits) - 1)]
            du = [u[i + 1] - u[i] for i in range(len(u) - 1)]
            a = [k % 3 - 1 for k in range(L - 1)]
            b = [(-1) ** k * (k + 1) for k in range(L - 1)]
            for i in range(T + 1):
                original = (
                    F(q * q, R) * dz[i]
                    - dot(a, ds[i : i + L - 1])
                    - dot(b, du[i : i + L - 1])
                )
                normalized = dz[i] - sum(
                    F(b[k], 2 * p * q * q) * (p * p * dz[i + k] - q * q * dz[i + k + 1])
                    for k in range(L - 1)
                )
                normalized -= sum(
                    F(2 * p * R * a[k] + R * R * b[k], 2 * p * q * q) * ds[i + k]
                    for k in range(L - 1)
                )
                require(
                    normalized == F(R, q * q) * original,
                    'normalized mixed-equality residual identity',
                )
        if 'merged_first_test' in rec:
            v = [2 * p * w[i] * d[i] - d[i] ** 2 for i in range(len(d))]
            for z in rec['merged_first_test']['rows']:
                a = list(map(int, z['row']))
                c = dot(a, v[: T + 1])
                require(
                    all(dot(a, v[j : j + T + 1]) == c for j in range(L)),
                    'merged stream constant',
                )
                vals = [
                    (p * p - q * q) * dot(a, [w[i + j] ** 2 for i in range(T + 1)]) - c
                    for j in range(L + 1)
                ]
                require(
                    all(q * q * vals[j + 1] == p * p * vals[j] for j in range(L)),
                    'merged homogeneous propagation',
                )
                value = F(vals[0], p - q) if rec['kind'] == 'binary' else F(vals[0])
                require(
                    value == int(z['value']) and value % q ** (2 * L) == 0,
                    'merged full source conductor',
                )
    for p, q in ((9, 8), (243, 128), (2187, 2048)):
        require(q**25 > p**21, 'strict two-group asymptotic budget')
    require(2**25 < 3**21, 'three-halves budget control')


def cones():
    records = read('cones.json')
    require(len(records) == 25, 'declared cone certificates')
    for rec in records:
        p, q, L, T, w, d, streams, rows, price = chart(rec)
        require(fmpz_mat(rows).rank() == rec['constraint_rank'], 'cone constraint rank')
        if rec['status'] == 'exact_positive_ray':
            a = list(map(int, rec['gamma']))
            require(
                all(x >= 0 for x in a) and any(a) and gcd(*a) == 1,
                'positive primitive integer ray',
            )
            require(
                all(dot(a, r) == 0 for r in rows),
                'ray satisfies all moment constraints',
            )
            value = moment_value(a, p, q, L, T, w, d, streams, rec['kind'])
            require(
                value > 0 and value == int(rec['value']), 'strict positive source value'
            )
        else:
            require(
                rec['status'] == 'exact_no_positive_ray',
                'no uncertified optimization status',
            )
            z = list(map(int, rec['dual']))
            require(len(z) == len(rows), 'complete dual coefficients')
            margins = [
                sum(z[j] * rows[j][i] for j in range(len(rows))) for i in range(T + 1)
            ]
            require(
                min(margins) == int(rec['minimum_margin']) and min(margins) > 0,
                'strict integer Farkas certificate in every column',
            )
        if 'pade_ranks' in rec:
            e = [int(x) // (p - q) for x in rec['word']]
            require(
                bm_profile(e)[-1] == rec['linear_complexity_full'],
                'full-word rational linear complexity',
            )
            ranks = []
            for delta in range(L + 3):
                C = fmpz_mat(
                    [
                        [e[k - j] for j in range(delta + 1)]
                        for k in range(delta + 1, delta + L + 4)
                    ]
                )
                ranks.append(C.rank())
            require(ranks == rec['pade_ranks'], 'exact weak-Pade ranks')


def word(N, L):
    return [
        int(j == L or j >= L + 2 and (j - L - 2) % 4 in (0, 1))
        for j in range(N + L + 3)
    ]


def window(e, N, L):
    return [[e[N + 1 + k - i] for i in range(N + 1)] for k in range(L)]


def families():
    Q = [1, -1, 1, -1]
    H = [1, -1, 2, -1]
    for N in (24, 48, 80, 160):
        L = 3 * N // 4
        d = N + 1 - L
        e = word(N, L)
        require(
            all(
                sum(Q[i] * e[j - i] for i in range(min(3, j) + 1))
                == (H[j - L] if 0 <= j - L < 4 else 0)
                for j in range(len(e))
            ),
            'exact binary rational generating function',
        )
        A, B = kernel(window(e, N, L))
        require(A.rank() == L, 'delayed-family full row rank')
        tails = fmpz_mat([[B[i, j] for j in range(d, N + 1)] for i in range(B.nrows())])
        require(tails.rank() == 3, 'rank-three tail lattice')
        require(
            all(
                B[i, s] - B[i, s - 1] + 2 * B[i, s - 2] - B[i, s - 3] == 0
                for i in range(B.nrows())
                for s in range(d + 3, N + 1)
            ),
            'native tail recurrence',
        )
        prof = bm_profile(e[1 : 2 * L + 6])
        require(
            min(prof[delta + L + 3] - delta for delta in range(L + 3)) == 1,
            'no weak jump for delayed family',
        )
        if N in (24, 48):
            for p, q in ((9, 8), (243, 128), (2187, 2048)):
                y0 = realize(e, p, q)
                require(
                    y0 % q**L == 0 and y0 >= q**L, 'unremoved initial-source charge'
                )
    for N in (48, 80, 160):
        L = 3 * N // 4
        for b in (1, ceil(log(N))):
            D = L + b
            require(2 * b + 2 <= N - L, 'enlarged-buffer admissible range')
            e = word(N + b, L + b - 1)[: N + L + 3]
            prof = bm_profile(e[1 : 2 * D + 3])
            require(
                min(prof[delta + D + 2] - delta for delta in range(D + 1)) > 0,
                'no enlarged jump',
            )
            A, B = kernel(window(e, N, L))
            require(A.rank() == L, 'enlarged-family row rank')
            reduced = window(word(N - b + 1, L), N - b + 1, L)
            require(
                all(
                    list(map(int, A.tolist()[k][: N - b + 2])) == reduced[k]
                    and all(x == 0 for x in A.tolist()[k][N - b + 2 :])
                    for k in range(L)
                ),
                'exact free-column extension',
            )


def bounded_word(n):
    result = []
    width = 1
    while len(result) < n:
        for v in range(2**width):
            for j in range(width - 1, -1, -1):
                result.extend([0, 1, 0] if (v >> j) & 1 else [0, 0, 1])
        width += 1
    return result[:n]


def separators():
    data = read('separators.json')
    require(len(data['tests']) == 3, 'three guarded fixed separators')
    for rec in data['tests']:
        p, q, h, L, T = (rec[k] for k in ('p', 'q', 'h', 'L', 'T'))
        e = list(map(int, rec['word']))
        r = F(p, q)
        require(
            r**h > 2 and not any(e[i] * e[i + 1] for i in range(len(e) - 1)),
            'separator ratio and binary constraint',
        )
        y0 = int(rec['realizer']['normalized_source'])
        guard(e, p, q, y0, rec['realizer'])
        ys = [y0]
        for b in e:
            ys.append((p * ys[-1] + (p - q) * b) // q)
        w = [y + 1 for y in ys]
        s = [1 - b for b in e]
        values = [
            w[i + h] * s[i + h] + w[i + h + 1] * s[i + h + 1] - 2 * w[i] * s[i]
            for i in range(T + 1)
        ]
        require(
            w[0] > F(rec['threshold'])
            and min(values) == int(rec['minimum_margin'])
            and min(values) > 0,
            'fixed small separator on full guarded prefix',
        )
        require(
            e == bounded_word(T + L) and '0000' not in ''.join(map(str, e)),
            'bounded-run encoded word',
        )
        threshold = (r**h - 1) / (r**h - 2)
        require(threshold == F(rec['threshold']), 'exact separator growth threshold')
        ee = bounded_word(256)
        ss = [1 - bit for bit in ee]
        yy = [F(rec['rational_control_source'])]
        for bit in ee:
            yy.append((p * yy[-1] + (p - q) * bit) / q)
        ww = [y + 1 for y in yy]
        require(
            all(
                ww[i + h] * ss[i + h]
                + ww[i + h + 1] * ss[i + h + 1]
                - 2 * ww[i] * ss[i]
                > 0
                for i in range(len(ee) - h - 1)
            ),
            'fixed separator on rational control through 256 steps',
        )
        first = next(j for j, y in enumerate(yy) if y.denominator > 1)
        require(
            first == rec['rational_control_first_noninteger'] == 1,
            'rational control is not an unchanged integer source',
        )
    for rec in data['controls']:
        m, c, n0 = rec['multiplier'], rec['constant'], rec['original']
        n = n0
        bank = S = t = 0
        while True:
            if n % 2:
                bank = m * bank + c * 2**t
                S += 1
                n = (m * n + c) // 2
            else:
                n //= 2
            t += 1
            require(
                n > 0 and 2**t * n == m**S * n0 + bank, 'actual affine control bank'
            )
            if n == n0:
                break
            require(t < 30, 'declared cycle length bound')
        require(
            (m**S, 2**t, bank) == (rec['p'], rec['q'], rec['bank']),
            'actual affine cycle parameters',
        )
        p, q = rec['p'], rec['q']
        require(
            (p + q) - 2 * p + (p - q) == 0,
            'quadratic zero on the normalized actual cycle',
        )
    for n0 in (27, 837799, 2**80 - 1):
        n = n0
        g = 1
        for _ in range(180):
            Y = g * n
            d = g * (n % 2)
            gn = 3 * g - 2 * d
            Yn = F(3 * Y + d, 2)
            nn = (3 * n + 1) // 2 if n % 2 else n // 2
            require(
                Yn == gn * nn and d * d == g * d,
                'native integer lift and Boolean forcing',
            )
            require(
                gn * gn == 9 * g * g - 8 * g * d
                and 4 * Yn * Yn == 9 * Y * Y + 6 * Y * d + g * d
                and 2 * Yn * gn == 9 * Y * g - 6 * Y * d + g * d,
                'both native quadratic updates',
            )
            n, g = nn, gn


def diagnostics():
    data = read('discounts.json')
    for rec in data['controls']:
        p, q = rec['p'], rec['q']
        N, L = 8, 6
        y = rec['x0']
        e = []
        for _ in range(16):
            z = (p * y + q - 1) // q
            e.append(q * z - p * y)
            y = z
        require(e == rec['word'], 'fixed ceiling control for jet discount')
        A, B = kernel(window(e, N, L))
        v = [p ** (N - i) * q**i for i in range(N + 1)]
        G = gcd(*(dot(list(map(int, row)), v) for row in B.tolist()))
        last = gcd(*(int(B[i, N]) for i in range(B.nrows())))
        require(
            G == int(rec['scalar_image']) and last == int(rec['last_image']),
            'exact all-prime scalar and final-coordinate image',
        )
        gg = G
        discount = 1
        while gg % 3 == 0:
            discount *= 3
            gg //= 3
        require(discount == int(rec['discount']), 'actual scalar-jet index discount')
    for rec in read('boolean.json'):
        N, L = rec['N'], rec['L']
        W = window(rec['word'], N, L)
        require(fmpz_mat(W).rank() == L, 'binary linear-window rank')
        P = W + [
            [x * y for x, y in zip(W[i], W[j])] for i in range(L) for j in range(i)
        ]
        require(fmpz_mat(P).rank() == N + 1, 'full quadratic Boolean saturation')
        h = rec['separating_shifts']
        require(
            len({tuple(W[j][i] for j in range(h)) for i in range(N + 1)}) == N + 1,
            'coordinate-indicator signatures',
        )
    for p, q in ((9, 8), (243, 128), (2187, 2048)):
        beta = F(q, p)
        require(beta > F(1, 2), 'full real interval overlap')
        count = 0
        for h in range(1, 13):
            for bits in product((0, 1), repeat=h):
                lo, hi = F(0), F(1)
                for e in reversed(bits):
                    lo = beta * lo + (1 - beta) * e
                    hi = beta * hi + (1 - beta) * e
                require(
                    0 <= lo < hi <= 1 and hi - lo == beta**h,
                    'nonempty exact labelled inverse interval',
                )
                count += 1
        require(count == 8190, 'full declared finite arc domain')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    try:
        moments()
        cones()
        families()
        separators()
        diagnostics()
    except Exception as exc:
        checker.check('complete finite replay', False, f'{type(exc).__name__}: {exc}')
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
