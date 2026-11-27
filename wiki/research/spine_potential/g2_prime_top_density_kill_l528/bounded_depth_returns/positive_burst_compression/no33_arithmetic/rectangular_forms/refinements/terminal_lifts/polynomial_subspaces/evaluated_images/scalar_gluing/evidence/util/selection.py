"""Exact real-selector checks, native witnesses and finite word census."""

from fractions import Fraction as F
from pathlib import Path
import gzip
import itertools
import json
import math
import flint
from .common import ASSETS, require, word as word_bits, log2int

HERE = ASSETS
BASE = Path(__file__).resolve().parents[4]
Y = flint.fmpz_poly([0, 1])
q, z = F(8, 9), F(128, 243)
l2 = log2int


def l2f(x):
    return l2(x.numerator) - l2(x.denominator)


def setup(name, n, M=None, bits=None):
    M = M or 18 * n
    bits = word_bits(name, M + 3 * n + 10) if bits is None else bits
    C = [0]
    for b in bits:
        C.append(C[-1] + b)

    def u(h):
        return h * (h - 1) // 2 + C[M + h] - C[M]

    return (M, bits, C, u)


def kernel(u, n, cols):
    rows = []
    for i in range(1, n + 1):
        ex = [u(i - k) for k in cols]
        lo, hi = (min(ex), max(ex))
        rows.append([8 ** (v - lo) * 9 ** (hi - v) for v in ex])
    red, T = flint.fmpz_mat(rows).transpose().lll(transform=True)
    K = [list(map(int, t)) for r, t in zip(red.tolist(), T.tolist()) if not any(r)]
    K = [list(map(int, r)) for r in flint.fmpz_mat(K).lll().tolist()]
    for r in K:
        require(
            all((sum((a * b for a, b in zip(row, r))) == 0 for row in rows)),
            'Exact obligation: all((sum((a * b for a, b in zip(row, r))) == 0 for row in rows))',
        )
    require(len(K) == len(cols) - n, 'Exact obligation: len(K) == len(cols) - n')
    return (rows, K)


def certify(r, cols, n, M, C):
    q, z = (F(8, 9), F(128, 243))
    zp = q**M * z
    Rn = 9 ** (n * n + 1) * 2 ** (16 * n * n)
    H = max(map(abs, r))
    k0 = next((k for k, a in zip(cols, r) if a))
    a0 = r[cols.index(k0)]
    Q = sum((a * zp**k for k, a in zip(cols, r)), F())
    K0 = q ** (M * (M - 1) // 2 + C[M]) * z**M
    T = sum(map(abs, r)) * K0 * zp ** (n + 1) / (1 - zp)
    rad_tail = sum(
        (abs(a) * (2 * zp) ** (k - k0) for k, a in zip(cols, r) if k > k0), F()
    )
    radius_ok = abs(a0) > rad_tail
    bottom_ok = abs(a0) >= 4 * (2 * n + 1) * zp * H
    return dict(
        paid=H <= Rn,
        H_bits=l2(H),
        k0=k0,
        bottom_gap_bits=l2(H) - l2(abs(a0)),
        Q_zero=not Q,
        exact_RS=abs(Q) > 16 * T,
        coarse_RS_margin_bits=l2f(abs(Q) / (16 * T)) if Q else None,
        bottom_ok=bottom_ok,
        zero_free_radius_2z=radius_ok,
        Q_bits=l2f(Q) if Q else None,
    )


def elementary():
    q, z = (F(8, 9), F(128, 243))
    J = 24
    lo = 1 + q * z
    upper = sum((q ** (j * (j - 1) // 2) * z**j for j in range(J)), F())
    next_term = q ** (J * (J - 1) // 2) * z**J
    upper += next_term / (1 - q**J * z)
    require(
        lo > F(23, 16) and upper < F(31, 16),
        'Exact obligation: lo > F(23, 16) and upper < F(31, 16)',
    )
    for n in (3, 6, 12, 24):
        for M in (16 * n, 18 * n, 20 * n):
            zp = q**M * z
            K0 = q ** (M * (M - 1) // 2) * z**M
            require(zp < F(1, 2), 'Exact obligation: zp < F(1, 2)')
            require(zp**n > 16 * K0, 'Exact obligation: zp ** n > 16 * K0')
    return dict(
        uniform_lower=float(lo),
        uniform_upper=float(upper),
        interval_proved='(23/16,31/16)',
        bottom_comparison_checked='n=3,6,12,24, M=16n,18n,20n',
    )


def pair(r, cols, M, C):
    q, z = (F(8, 9), F(128, 243))
    zp = q**M * z
    partial = []
    acc = F()
    for j in range(M + 1):
        e = j * (j - 1) // 2 + C[j]
        acc += q**e * z**j
        partial.append(acc)
    Q = sum((rk * zp**k for k, rk in zip(cols, r)), F())
    P = sum((rk * zp**k * partial[M - k] for k, rk in zip(cols, r)), F())
    return (P, Q)


def vp(a, p):
    a = abs(a)
    if not a:
        return None
    v = 0
    while a % p == 0:
        a //= p
        v += 1
    return v


def check_polys(name, n, L, c, co, fullbits=None):
    M, bits, C, u = setup(name, n)
    cols = list(range(c, 2 * n + 1))
    R = [flint.fmpz_poly(a) for a in co]
    require(len(R) == len(cols), 'Exact obligation: len(R) == len(cols)')
    require(
        max((p.degree() for p in R)) <= L,
        'Exact obligation: max((p.degree() for p in R)) <= L',
    )
    for i in range(1, n + 1):
        require(
            sum((Y ** u(i - k) * p for k, p in zip(cols, R)), flint.fmpz_poly()) == 0,
            'Exact obligation: sum((Y ** u(i - k) * p for k, p in zip(cols, R)), flint.fmpz_poly()) == 0',
        )
    r = [
        sum((int(p[j]) * 8**j * 9 ** (L - j) for j in range(p.degree() + 1))) for p in R
    ]
    result = certify(r, cols, n, M, C)
    require(
        result['paid'] and result['exact_RS'],
        "Exact obligation: result['paid'] and result['exact_RS']",
    )
    if c:
        require(
            int(R[n][0]) % 2 and r[n] % 2,
            'Exact obligation: int(R[n][0]) % 2 and r[n] % 2',
        )
        floor = 3 * u(1 - c)
        ex = [u(n + 1 - k) for k in cols]
        hi = max(ex)
        tail = sum((a * 8**t * 9 ** (hi - t) for a, t in zip(r, ex)))
        require(vp(tail, 2) == floor, 'Exact obligation: vp(tail, 2) == floor')
        require(
            all((not a or vp(a, 2) + 3 * t >= floor for a, t in zip(r, ex))),
            'Exact obligation: all((not a or vp(a, 2) + 3 * t >= floor for a, t in zip(r, ex)))',
        )
        result.update(
            specified_odd_character=True,
            entire_clearing_retained=True,
            first_tail_floor=floor,
            first_tail_excess=0,
        )
        if name == 'p10' and n == 9 and (c == 6):
            f = [0, 6, 0, 4, 5, 7, 0, 9, 10, 9, 10, 10, 0]
            require(
                sum((a * b for a, b in zip(r, f))) % 11 == 0,
                'Exact obligation: sum((a * b for a, b in zip(r, f))) % 11 == 0',
            )
            result['mod11_derivative_restriction'] = True
    P, Q = pair(r, cols, M, C)
    require(Q and 1 < P / Q < 2, 'Exact obligation: Q and 1 < P / Q < 2')
    head = [F() for _ in range(M + 1)]
    for k, rk in zip(cols, r):
        for j in range(M - k + 1):
            head[j + k] += rk * F(8, 9) ** (k * M + j * (j - 1) // 2 + C[j])
    PP = sum((a * F(128, 243) ** j for j, a in enumerate(head)), F())
    require(P == PP, 'Exact obligation: P == PP')
    E = 328 * n * n + 106 * n
    V = 540 * n * n + 160 * n + 7
    H = max(map(abs, r))
    W = (2**V - 1) // (5 * H * 3**E) - 1
    result.update(
        word=name,
        n=n,
        M=M,
        c=c,
        L=L,
        interval_selector=True,
        source_range_bits=l2(W) if W > 0 else None,
        source_range_floor=W.bit_length() - 1 if W > 0 else None,
        pair_formula_equal=True,
        coefficient_height_bits=l2(max((abs(int(a)) for p in R for a in p))),
    )
    return result


def replays():
    results = []
    f = HERE / 'polynomial_tm_6_witness.json'
    d = json.loads(f.read_text())
    require(
        (d['word'], d['n'], d['M'], d['L']) == ('tm', 6, 108, 36),
        'Exact height-four polynomial input domain',
    )
    require(
        len(d['coefficients']) == 13 * 37 and max(map(abs, d['coefficients'])) == 4,
        'Complete coefficient vector and height four',
    )
    w = d['L'] + 1
    co = [d['coefficients'][k * w : (k + 1) * w] for k in range(13)]
    evaluated = [sum(a * 8**j * 9 ** (36 - j) for j, a in enumerate(p)) for p in co]
    require(evaluated == d['evaluation'], 'Entire recorded polynomial evaluation')
    results.append(check_polys('tm', 6, d['L'], 0, co))
    d = json.loads(
        (
            BASE / 'evaluated_images/evidence/assets/unit_tm_6_45_5_witness.json'
        ).read_text()
    )
    co = d['odd_polynomial']['coefficients']
    w = 46
    co = [co[k * w : (k + 1) * w] for k in range(8)]
    results.append(check_polys('tm', 6, 45, 5, co))
    d = json.loads(
        (
            BASE / 'evaluated_images/evidence/assets/unit_p10_9_120_6_witness.json'
        ).read_text()
    )
    co = d['odd_polynomial']['coefficients']
    w = 121
    co = [co[k * w : (k + 1) * w] for k in range(13)]
    results.append(check_polys('p10', 9, 120, 6, co))
    d = json.loads(
        gzip.decompress(
            (
                BASE
                / 'integral_graphs/degree_and_folding/evidence/assets/input_tm_12_170.json.gz'
            ).read_bytes()
        )
    )
    M, bits, C, u = setup('tm', 12)
    require(
        d['bits'] == bits[M + 1 - 24 : M + 12],
        "Exact obligation: d['bits'] == bits[M + 1 - 24:M + 12]",
    )
    require(
        d['n'] == 12 and d['L'] == 170 and (d['c'] == 7),
        "Exact obligation: d['n'] == 12 and d['L'] == 170 and (d['c'] == 7)",
    )
    results.append(check_polys('tm', 12, 170, 7, d['R']))
    return results


def controls():
    samples = [
        (3, -1, [1]),
        (3, -1, [5, 7, 10]),
        (3, -1, [17, 25, 37, 55, 82, 41, 61, 91, 136, 68, 34]),
        (5, 1, [1, 3, 8, 4, 2]),
        (5, 1, [13, 33, 83, 208, 104, 52, 26]),
    ]
    out = []
    for a, c, cycle in samples:
        for i, x in enumerate(cycle):
            y = (a * x + c) // 2 if x % 2 else x // 2
            require(
                y == cycle[(i + 1) % len(cycle)],
                'Exact obligation: y == cycle[(i + 1) % len(cycle)]',
            )
        out.append(
            dict(
                multiplier=a,
                sign=c,
                cycle=cycle,
                max_v2_x_plus_1=max((vp(x + 1, 2) for x in cycle)),
            )
        )
    require(3**200 < 2**317, 'Exact obligation: 3 ** 200 < 2 ** 317')
    return out


def block_controls():
    out = []
    pairs = [('1101110', '1110110'), ('110', '101'), ('11110111000', '11110110100')]
    for words in pairs:
        data = []
        for word in words:
            a, b, c = (1, 1, 0)
            for bit in word:
                if bit == '1':
                    a, c = (3 * a, 3 * c + b)
                b *= 2
            tape = word * 8
            aa, bb, cc = (1, 1, 0)
            for bit in tape:
                if bit == '1':
                    aa, cc = (3 * aa, 3 * cc + bb)
                bb *= 2
            x0 = -cc * pow(aa, -1, bb) % bb + bb
            x = x0
            for bit in tape:
                require(x % 2 == int(bit), 'Exact obligation: x % 2 == int(bit)')
                x = (3 * x + 1) // 2 if bit == '1' else x // 2
            require(
                bb * x == aa * x0 + cc and x > x0,
                'Exact obligation: bb * x == aa * x0 + cc and x > x0',
            )
            data.append(
                dict(
                    word=word,
                    a=a,
                    b=b,
                    kappa=c,
                    positive_finite_seed=str(x0),
                    blocks=8,
                    all_exact_parities=True,
                    elementary_margin_bits=math.log2(b) - math.log2(a),
                )
            )
        out.append(data)
    return out


def trim(v):
    while v and (not v[-1]):
        v.pop()
    return v


def pgcd(a, b, p):
    a, b = (trim(a[:]), trim(b[:]))
    while b:
        while len(a) >= len(b):
            t = a[-1] * pow(b[-1], -1, p) % p
            d = len(a) - len(b)
            for j, x in enumerate(b):
                a[d + j] = (a[d + j] - t * x) % p
            trim(a)
        a, b = (b, a)
    return a


def cancellation_checks():
    for suffix in ('', '_target_5_4'):
        d = json.loads((HERE / f'cancellation_tm_12{suffix}.json').read_text())
        n, M = (12, 216)
        bits = d['bits']
        r = d['r']
        require(
            bits == [j.bit_count() % 2 for j in range(len(bits))],
            'Exact obligation: bits == [j.bit_count() % 2 for j in range(len(bits))]',
        )
        require(len(r) == 25 and any(r), 'Exact obligation: len(r) == 25 and any(r)')
        C = [0]
        for b in bits:
            C.append(C[-1] + b)
        e = lambda j: j * (j - 1) // 2 + C[j]
        for i in range(1, n + 1):
            ex = [k * M + e(M + i - k) for k in range(25)]
            lo, hi = (min(ex), max(ex))
            require(
                sum((r[k] * 8 ** (ex[k] - lo) * 9 ** (hi - ex[k]) for k in range(25)))
                == 0,
                'Exact obligation: sum((r[k] * 8 ** (ex[k] - lo) * 9 ** (hi - ex[k]) for k in range(25))) == 0',
            )
        require(
            max(map(abs, r)) <= 9 ** (n * n + 1) * 2 ** (16 * n * n),
            'Exact obligation: max(map(abs, r)) <= 9 ** (n * n + 1) * 2 ** (16 * n * n)',
        )
        zp = q**M * z
        Q = sum((a * zp**k for k, a in enumerate(r)), F())
        pref = []
        total = F()
        for j in range(M + 1):
            total += q ** e(j) * z**j
            pref.append(total)
        P = sum((a * zp**k * pref[M - k] for k, a in enumerate(r)), F())
        require(Q, 'Exact obligation: Q')
        slope = P / Q
        require(slope.denominator != 1, 'Exact obligation: slope.denominator != 1')
        require(
            max(1 + q * z - slope, slope - F(31, 16)) > F(1, 16),
            'Exact obligation: max(1 + q * z - slope, slope - F(31, 16)) > F(1, 16)',
        )
        signs = [
            sum((a * (zp * t) ** k for k, a in enumerate(r)), F())
            for t in (F(3, 4), F(5, 4))
        ]
        require(signs[0] * signs[1] < 0, 'Exact obligation: signs[0] * signs[1] < 0')
        if suffix:
            require(1 < slope < 2, 'Exact obligation: 1 < slope < 2')
        else:
            require(slope > 2**299, 'Exact obligation: slope > 2 ** 299')
        degree = max((k for k, a in enumerate(r) if a))
        require(degree == 19, 'The retained denominator has degree 19')
        prime = None
        for p in (7, 11, 13, 17, 19):
            qm = 8 * pow(9, -1, p) % p
            qp = [a * pow(qm, k * M, p) % p for k, a in enumerate(r)]
            if not qp[degree]:
                continue
            pp = [0] * (M + 1)
            for k, a in enumerate(qp):
                for j in range(M - k + 1):
                    pp[j + k] = (pp[j + k] + a * pow(qm, e(j), p)) % p
            if len(pgcd(pp, qp, p)) == 1:
                prime = p
                break
        require(prime == 7, 'Coprime degree-preserving reduction at seven')
        print(
            json.dumps(
                dict(
                    witness=suffix or 'near_pole',
                    original_rows=True,
                    paid=True,
                    RS_failure=True,
                    interval_selector=1 < slope < 2,
                    coprime_degree_preserving_prime=prime,
                )
            ),
            flush=True,
        )


def local_census():
    for n, source_bound in [(3, 143), (4, 262), (5, 415)]:
        M = 18 * n
        width = 3 * n - 1
        a, b = 2 ** (3 * M + 7), 3 ** (2 * M + 5)
        allowance = 9 ** (n * n + 1) * 2 ** (16 * n * n)
        worst = 0
        for local in itertools.product([0, 1], repeat=width):
            bits = [0] * (M + 3 * n + 10)
            bits[M + 1 - 2 * n : M + n] = local
            _, _, C, u = setup('zero', n, bits=bits)
            _, K = kernel(u, n, list(range(2 * n + 1)))
            heights = []
            for r in K:
                H = max(map(abs, r))
                first = next(x for x in r if x)
                if H <= allowance and abs(first) * b >= 4 * (2 * n + 1) * a * H:
                    heights.append(H)
            require(heights, 'A paid bottom certificate in every local word')
            worst = max(worst, min(heights))
        E = 328 * n * n + 106 * n
        V = 540 * n * n + 160 * n + 7
        require(
            5 * (2**source_bound + 1) * worst * 3**E < 2**V,
            'Uniform finite source bound',
        )
        print(
            json.dumps(
                dict(
                    check='local_census',
                    n=n,
                    windows=2**width,
                    source_abs_le_power2=source_bound,
                )
            )
        )


def value_groups():
    out = []
    for name, n in [('tm', 6), ('p10', 9), ('tm', 12)]:
        M, bits, C, u = setup(name, n)
        cols = list(range(2 * n + 1))
        rows, K = kernel(u, n, cols)
        a = 2 ** (3 * M + 7)
        b = 3 ** (2 * M + 5)
        nums = [
            sum((rk * a**k * b ** (2 * n - k) for k, rk in zip(cols, r))) for r in K
        ]
        g = math.gcd(*nums)
        require(g > 0, 'Exact value-group obligation')
        quantum = F(g, b ** (2 * n))
        Rn = 9 ** (n * n + 1) * 2 ** (16 * n * n)
        zp = F(a, b)
        K0 = F(8, 9) ** (M * (M - 1) // 2 + C[M]) * F(128, 243) ** M
        slab = 16 * (2 * n + 1) * Rn * K0 * zp ** (n + 1) / (1 - zp)
        out.append(
            dict(
                word=name,
                n=n,
                quantum_bits=l2f(quantum),
                numerator_v2=vp(g, 2),
                numerator_v3=vp(g, 3),
                slab_bits=l2f(slab),
                deficit_bits=l2f(slab / quantum),
                rules_out_discreteness=quantum < slab,
            )
        )
    return out
