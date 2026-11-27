"""Exact author checks and bounded searches for paid residue and phase comparisons.

Search scores use floating point only to select candidates. Every returned
row is reconstructed and its integer valuations, full height and outside
product are checked independently. No beam maximum is a certified optimum.
"""

import heapq
import importlib.util
import json
import math
import random
from fractions import Fraction
from pathlib import Path


HERE = Path(__file__).resolve().parent
PHASE = HERE.parents[2]
ALPHA = math.log2(3)
EPS = (1 - 3 * ALPHA / 5) / ALPHA


def vp(x, p):
    x = abs(x)
    if not x:
        raise ValueError('zero valuation')
    if p == 2:
        return (x & -x).bit_length() - 1
    if x % p:
        return 0
    n, power = 1, p
    while x % (power * power) == 0:
        n *= 2
        power *= power
    x //= power
    result = n
    while n > 1:
        n //= 2
        power = p**n
        if x % power == 0:
            x //= power
            result += n
    return result


def out(x, q=3):
    x = abs(x)
    x >>= vp(x, 2)
    return x // q ** vp(x, q)


def lg(x):
    x = abs(x)
    b = x.bit_length()
    return math.log2(x) if b < 1000 else b - 60 + math.log2(x >> (b - 60))


def require(ok, message):
    if not ok:
        raise ValueError(message)


def residue(U, p, k, q=3):
    modulus = 1 << k
    a = (-pow(q, p, modulus) * U) % modulus
    return a if a <= modulus // 2 else a - modulus


def norm(terms, q=3):
    z = sum(terms)
    require(z != 0 and all(terms), 'nonzero row')
    g = math.gcd(*terms)
    xs = [abs(t // g) for t in terms] + [abs(z // g)]
    H = max(xs)
    W = math.prod(out(t, q) for t in xs)
    return H, W, lg(H) - lg(W)


def fr_checks():
    counts = {}
    recovered = []
    for q in (3, 5):
        n = 0
        for U in range(1, 128, 2):
            for K in range(1, 15):
                for P in range(1, 21):
                    Y = residue(U, P, K, q)
                    nu = vp(Y, q)
                    for h in range(1, P + 1):
                        Yp = residue(U, P - h, K, q)
                        diff = q**h * Yp - Y
                        require(diff % (1 << K) == 0, 'exact forward difference')
                        if h > nu:
                            require(diff != 0, 'nonliteral normalized lowering')
                            require(
                                q**h * abs(Yp) >= (1 << K) - abs(Y), 'FR sharp bound'
                            )
                            require(q**h * abs(Yp) >= 1 << (K - 1), 'FR1 bound')
                        else:
                            require(Y == q**h * Yp, 'literal minimal lowering')
                        n += 1
        counts[str(q)] = n
    # Infinite same-sign recurrence family: P=1+ord(3 mod 2^K), Q=1.
    for K in (4, 8, 12, 16):
        h = 1 << (K - 2)
        P = h + 1
        U = (-pow(3, -1, 1 << K)) % (1 << K)
        if vp(3**P * U + 1, 2) != K:
            U += 1 << K
        require(residue(U, P, K) == residue(U, 1, K) == 1, 'two equally lucky phases')
        require(
            vp(3**P * U + 1, 2) == K,
            'forward cut is exact on an integral odd-run block',
        )
        recovered.append(dict(K=K, U=U, P=P, h=h, forward=1, lowered=1))
    # A same-endpoint positive split: size and outside price differ arbitrarily.
    splits = []
    for h in (2, 4, 8, 16, 32, 64):
        original = [3 ** (h + 1), 3**h]
        changed = [3 ** (h + 1), 1, 3**h - 1]
        H0, W0, _ = norm(original)
        H1, W1, _ = norm(changed)
        # H1/W1 divided by H0/W0 = 2^(2+v2(h))/(1-3^(-h)).
        require(
            H1 * W0 * (3**h - 1) == H0 * W1 * (1 << (2 + vp(h, 2))) * 3**h,
            'exact paid phase-split norm gain',
        )
        splits.append(
            dict(
                h=h,
                correction=str(3**h - 1),
                out_correction=str(out(3**h - 1)),
                log_gain=lg(H1) + lg(W0) - lg(H0) - lg(W1),
            )
        )
    # A changed-phase correction with no outside price (same source, new endpoint).
    require(3 * 5 + 1 == 16 and 5 + 27 == 32, 'smooth correction example')
    require(out(27) == 1 and 27 > 1, 'size is not outside price')
    return dict(
        FR_checks=counts,
        recovered_phases=recovered,
        paid_splits=splits,
        smooth_correction=dict(U=5, P=1, Q=0, K=4, forward=1, lowered=27),
    )


def verify_path(path, signed=False):
    R = sum(r for r, _ in path)
    b = 0
    p = R
    terms = [3**R]
    U = 1
    product = 1
    trace = []
    for r, c in path:
        p -= r
        terms.append((3**p * c) << b)
        val = 3**r * U + c
        k = vp(val, 2)
        U = val >> k
        product *= abs(c)
        trace.append(dict(r=r, c=c, k=k, U=str(U)))
        b += k
    require(sum(terms) == U << b, 'full one-source identity')
    require(p == 0 and vp(U, 2) == vp(U, 3) == 0, 'primitive endpoint')
    require(
        all(vp(t, 3) > vp(tt, 3) for t, tt in zip(terms, terms[1:])), 'strict phases'
    )
    require(vp(terms[1], 2) == 0, 'first dyadic level')
    require(
        all(vp(t, 2) < vp(tt, 2) for t, tt in zip(terms[1:], terms[2:])),
        'strict dyadic levels',
    )
    require(math.gcd(*terms) == 1, 'full gcd one')
    H, W, Phi = norm(terms)
    require(W == abs(U) * product, 'full outside product')
    if not signed:
        require(all(t > 0 for t in terms), 'positive class')
        require(H * product == (1 << b) * W, 'positive primitive norm')
    return dict(
        N=b,
        phase=R,
        endpoint_U=str(U),
        H=str(H),
        W=str(W),
        Phi=Phi,
        logH=lg(H),
        excess=Phi - EPS * lg(H),
        per_term=(Phi - EPS * lg(H)) / len(path),
        trace=trace,
    )


def beam(m, cmax, signed, W=60, B=100):
    # State: normalized bank, total phase, dyadic clock, largest non-endpoint
    # coordinate, outside coefficient product, path. Source is exactly 1.
    states = [(1, 0, 0, 1, 1, ())]
    cs = [c for c in range(1, cmax + 1, 2) if c % 3]
    if signed:
        cs += [-c for c in cs]
    powers = [3**r for r in range(W + 1)]
    budget = 30 * m
    selected = {}
    for j in range(1, m + 1):
        heap = []
        serial = 0
        for U, R, N, M, C, path in states:
            for r in range(1, min(W, budget - R - (m - j)) + 1):
                qr = powers[r]
                for c in cs:
                    val = qr * U + c
                    k = vp(val, 2)
                    Up = val >> k
                    Cp = C * abs(c)
                    Mp = max(qr * M, abs(c) << N)
                    Hp = max(Mp, abs(Up) << (N + k))
                    score = (1 - EPS) * lg(Hp) - lg(Up) - lg(Cp)
                    state = (Up, R + r, N + k, Mp, Cp, path + ((r, c),))
                    item = (score, serial, state)
                    serial += 1
                    if len(heap) < B * 4:
                        heapq.heappush(heap, item)
                    elif score > heap[0][0]:
                        heapq.heapreplace(heap, item)
        if not heap:
            break
        ranked = sorted(heap, reverse=True)
        seen = set()
        states = []
        for _, _, state in ranked:
            key = state[:5]
            if key not in seen:
                seen.add(key)
                states.append(state)
            if len(states) == B:
                break
        if j in (8, 16, 24, 32, 48) or j == m:
            answer = verify_path(states[0][-1], signed)
            selected[j] = answer
            print(
                json.dumps(
                    dict(
                        mode='signed' if signed else 'positive',
                        cmax=cmax,
                        m=j,
                        phase=answer['phase'],
                        N=answer['N'],
                        Phi=answer['Phi'],
                        logH=answer['logH'],
                        per_term=answer['per_term'],
                    )
                ),
                flush=True,
            )
    return selected


def potential_checks():
    examples = []
    # U=1 --r odd--> (3^r+1)/4 forces the linear coefficient c <= epsilon.
    for r in (5, 21, 101, 501):
        U = (3**r + 1) // 4
        require(vp(U, 2) == vp(U, 3) == 0 and 4 * U == 3**r + 1, 'growth edge')
        examples.append(dict(kind='growth', r=r, k=2, U=str(U)))
    # (2^k-1)/3 --r=1--> 1 forces c >= 1.
    for k in (4, 16, 64, 256, 1024):
        U = ((1 << k) - 1) // 3
        require(vp(U, 2) == vp(U, 3) == 0 and 3 * U + 1 == 1 << k, 'collapse edge')
        examples.append(dict(kind='collapse', r=1, k=k, U=str(U)))
    return examples


def comparison(Y, Yp, h, K, q=3):
    """The full bank-elimination zero relation, with all three coordinates."""
    delta = q**h * Yp - Y
    require(delta % (1 << K) == 0, 'comparison is integral')
    if not delta:
        return None
    Q = delta >> K
    H, W, Phi = norm([q**h * Yp, -Y], q)
    require(
        H * out(Y, q) * out(Yp, q) >= (1 << K) * W,
        'complete primitive comparison lower bound',
    )
    g = math.gcd(q**h * Yp, Y)
    d, delta = out(g, q), vp(g, q)
    a, b = vp(Q, 2), vp(Q, q)
    M = max(q**h * abs(Yp), abs(Y), (1 << K) * abs(Q))
    require(
        H * out(Y, q) * out(Yp, q) * abs(Q)
        == W * q ** (b - delta) * (1 << a) * M * d**2,
        'exact bank-elimination norm including every gcd',
    )
    return dict(
        Q=str(Q), H=str(H), W=str(W), Phi=Phi, lower=K - lg(out(Y, q)) - lg(out(Yp, q))
    )


def bank_free_checks():
    counts = {}
    for q in (3, 5):
        checks = literal = 0
        for U in range(1, 32, 2):
            for K in range(3, 13):
                for P in range(1, 13):
                    Y = residue(U, P, K, q)
                    for h in range(1, P + 1):
                        base = residue(U, P - h, K, q)
                        for lift in (-1, 0, 1):
                            Yp = base + (lift << K)
                            result = comparison(Y, Yp, h, K, q)
                            if result is None:
                                literal += 1
                            else:
                                checks += 1
        counts[str(q)] = dict(nonliteral=checks, literal=literal)
    # The imported fixture loader has already been inspected. It regenerates
    # the complete actual orbits and toll rows, including intervening letters.
    path = PHASE / 'evidence/arithmetic.py'
    spec = importlib.util.spec_from_file_location('attack_phase_arithmetic', path)
    arithmetic = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(arithmetic)
    fixtures = {}
    for name in ('deep', 'crt'):
        all_rows = []
        for i, row in enumerate(arithmetic.fixture(name)):
            U = row['B'] // 3 ** row['depth']
            P, K, A = row['depth'] + row['o'], row['k'], row['toll']
            nu = vp(A, 3)
            if nu >= P:
                continue
            P -= nu
            A //= 3**nu
            require((3**P * U + A) % (1 << K) == 0, 'normalized actual row')
            for h in sorted({1, min(P, K), P}):
                Yp = residue(U, P - h, K)
                result = comparison(A, Yp, h, K)
                require(result is not None, 'normalized lowering is nonliteral')
                all_rows.append(
                    dict(
                        i=i,
                        K=K,
                        h=h,
                        log_A=lg(A),
                        log_out_A=lg(out(A)),
                        log_Yp=lg(Yp),
                        log_out_Yp=lg(out(Yp)),
                        logH=lg(int(result['H'])),
                        Phi=result['Phi'],
                        lower=result['lower'],
                    )
                )
        fixtures[name] = all_rows
    # Shared unit residual: distinct phases must be separated by the exact
    # order of three at the smaller dyadic cut. Negative toll has the same
    # quotient after cancelling its common sign; five has order 2^(K-2).
    shared = []
    for q in (3, 5):
        for K in range(3, 17):
            order = 1 << (K - 2)
            require(pow(q, order, 1 << K) == 1, 'order upper bound')
            require(pow(q, order // 2, 1 << K) != 1, 'order exact')
            h1 = 7
            V = pow(pow(q, h1, 1 << K), -1, 1 << K)
            require(
                (pow(q, h1 + order, 1 << K) * V - 1) % (1 << K) == 0,
                'shared correction at separated phases',
            )
            shared.append(dict(q=q, K=K, phase_gap=order))
    controls = []
    for q, sign, seed in ((3, -1, 5), (5, 1, 1), (5, 1, 7)):
        x = seed
        xs = []
        for _ in range(100):
            xs.append(x)
            x = (q * x + sign) // 2 if x & 1 else x // 2
        ys = [(q - 2) * x + sign for x in xs]
        for a, (x, y, yn) in enumerate(zip(xs, ys, ys[1:])):
            require(y % (q - 2) == sign % (q - 2), 'control source lattice')
            require(
                2 * yn == (q * y if x & 1 else y + sign), 'control chart recurrence'
            )
        anchors = [
            i for i, x in enumerate(xs) if x & 1 and (i == 0 or xs[i - 1] % 2 == 0)
        ]
        checks = 0
        for i, j in zip(anchors, anchors[1:]):
            if ys[i] <= 0 or ys[j] <= 0:
                continue
            d, dn = vp(ys[i], 2), vp(ys[j], 2)
            U, V = ys[i] >> d, ys[j] >> dn
            P = sum(x & 1 for x in xs[i:j])
            K = j + dn - i - d
            A = (V << K) - q**P * U
            require(sign * A > 0, 'control toll sign')
            for h in range(1, P + 1):
                Yp = residue(U, P - h, K, q)
                if comparison(A, Yp, h, K, q) is not None:
                    checks += 1
        controls.append(
            dict(q=q, sign=sign, seed=seed, actual_steps=99, nonliteral=checks)
        )
    # Reconstruct the actual seed-seven affine banks rather than checking an
    # isolated literal zero. The combination is the retained original-bank
    # diagnostic, not a new orbit exclusion.
    x, a, b = 7, Fraction(1), Fraction(0)
    banks = []
    for t in range(12):
        if t in (0, 4, 7, 11):
            d = vp(x + 1, 2)
            banks.append((a / (1 << d), (b + 1) / (1 << d)))
        if x & 1:
            x = (3 * x + 1) // 2
            a, b = 3 * a / 2, (3 * b + 1) / 2
        else:
            x //= 2
            a, b = a / 2, b / 2
        require(a * 7 + b == x, 'actual seed-seven affine replay')
    weights = [629, -963, 295, 195]
    scales = [9, 1, 1, 1]
    slope = sum(w * s * a for w, s, (a, b) in zip(weights, scales, banks))
    intercept = sum(w * s * b for w, s, (a, b) in zip(weights, scales, banks))
    require(
        sum(w * t for w, t in zip(weights, [1, 3, 7, 1])) == 0,
        'retained toll annihilator',
    )
    require(
        (slope, intercept) == (Fraction(9, 4096), Fraction(-63, 4096))
        and 7 * slope + intercept == 0,
        'full seed-seven affine diagnostic is preserved',
    )
    return dict(
        counts=counts,
        fixtures=fixtures,
        shared_unit=shared,
        controls=controls,
        seed_seven=dict(slope=str(slope), intercept=str(intercept)),
    )


def splitting_checks():
    rng = random.Random(5173)
    counts = {}
    for q in (3, 5):
        n = 0
        for trial in range(150):
            P = rng.choice((0, 1, 4, 16, 64))
            terms = [
                q ** (P + rng.randrange(0, 12))
                * rng.choice((1, 5, 7, 11))
                * (1 << rng.randrange(0, 8))
                for _ in range(4)
            ]
            if trial & 1:
                terms[1] *= -1
            if sum(terms) == 0:
                continue
            original = terms[:]
            P = min(vp(x, q) for x in terms)
            H0, W0, _ = norm(terms, q)
            for j in range(1, 17):
                choices = [i for i, t in enumerate(terms) if vp(t, q)]
                if not choices:
                    break
                i = rng.choice(choices)
                t = terms[i]
                h = rng.randrange(1, vp(t, q) + 1)
                old_g = math.gcd(*terms)
                old_M = max(abs(sum(terms)), *(abs(t) for t in terms))
                Ha, Wa, _ = norm(terms, q)
                first = t // q**h
                terms[i : i + 1] = [first, t - first]
                new_g = math.gcd(*terms)
                new_M = max(abs(sum(terms)), *(abs(t) for t in terms))
                Hb, Wb, _ = norm(terms, q)
                r = vp(old_g, q) - vp(new_g, q)
                d = out(old_g, q)
                c = out(t, q)
                require(
                    sum(terms) == sum(original), 'same signed endpoint after splitting'
                )
                require(
                    out(new_g, q) == d and vp(old_g, 2) == vp(new_g, 2),
                    'gcd prices retained',
                )
                require(
                    Hb * Wa * old_M * (c // d) * out(q**h - 1, q)
                    == Ha * Wb * new_M * q**r,
                    'exact one-split complete norm ratio',
                )
                require(Hb * W0 <= H0 * Wb * q**P, 'total common-phase ceiling')
                require(
                    Hb * W0 * j**j <= H0 * Wb * (1 << (3 * j)) * max(P, j) ** j,
                    'sublinear split-count ceiling',
                )
                n += 1
        counts[str(q)] = n
    return counts


def literal_checks():
    # Genuine consecutive maximal-odd-run anchors, all intervening letters.
    x = 10741
    xs = []
    for _ in range(14):
        xs.append(x)
        x = (3 * x + 1) // 2 if x & 1 else x // 2
    require(xs[0] == 10741 and xs[5] == 1007 and xs[10] == 2551, 'actual anchor replay')
    U, V, W = 5371, 63, 319
    D1, D2, K1, K2, A1, A2 = 1, 4, 8, 4, 15, 1
    require(3**D1 * U + A1 == V << K1, 'first complete row')
    require(3**D2 * V + A2 == W << K2, 'second complete row')
    X, Z = 3**D2 * A1, (1 << K1) * A2
    Y = X + Z
    modulus = 1 << (K1 + K2)
    require(
        4 * max(X, Z) > modulus and 2 * Y < modulus,
        'M below two with an already minimal literal correction',
    )
    require(
        residue(U, D1 + D2, K1 + K2) == Y, 'no modular reduction changes the correction'
    )
    return dict(
        seed=10741,
        anchors=[10741, 1007, 2551],
        Y=Y,
        K=K1 + K2,
        M=K1 + K2 - lg(max(X, Z)),
        literal_luck=K1 + K2 - lg(Y),
    )


def height_sharing_checks():
    results = []
    for q, sign in ((3, 1), (3, -1), (5, 1)):
        for K in (4, 6, 8, 10, 12):
            r = 1 << (K - 2)
            j = (r + K - 1) // K
            N = j * K
            D = K - 1
            B, S = q**D, 1 << K
            C = (B**j - S**j) // (B - S)
            modulus = 1 << (N + 1)
            m0 = ((S**j - sign * C) * pow(B**j, -1, modulus)) % modulus
            if not m0:
                m0 += modulus
            if q == 5:
                wanted = pow(1 << D, -1, 3)
                for t in range(3):
                    candidate = m0 + t * modulus
                    if candidate % 3 == wanted:
                        m0 = candidate
                        break
            m = m0
            for _ in range(j):
                y = m << D
                require((y - sign) % (q - 2) == 0, 'finite control source lattice')
                x = (y - sign) // (q - 2)
                require(x > 0 and x & 1, 'positive odd actual anchor')
                for _ in range(D):
                    require(x & 1, 'prescribed actual odd run')
                    x = (q * x + sign) // 2
                require(x % 2 == 0, 'actual even exit')
                x //= 2
                numerator = B * m + sign
                require(numerator % S == 0, 'same finite source along all rows')
                m = numerator // S
                require(
                    m > 0 and m & 1 and (q - 2) * x + sign == m << D,
                    'next exact anchor',
                )
            Y = sign
            Yp = sign * q ** (r - 1)
            comp = comparison(Y, Yp, 1, K, q)
            require(
                comp is not None and out(Y, q) == out(Yp, q) == 1,
                'all individual correction outside prices vanish',
            )
            Q = abs(int(comp['Q']))
            require(
                out(Q, q) == Q and vp(q**r - 1, 2) == K, 'large quotient price retained'
            )
            H = int(comp['H'])
            require(H == q**r, 'comparison height is exact')
            weights = [S**i * B ** (j - 1 - i) for i in range(j)]
            require(sum(weights) == C, 'all original spatial weights retained')
            original = [B**j * m0] + [sign * w for w in weights]
            grouped = [B**j * m0, q * Yp * C, -S * int(comp['Q']) * C]
            require(
                sum(original) == sum(grouped) == m << N,
                'same original source and endpoint after shared repair',
            )
            H0, W0, Phi0 = norm(original, q)
            H1, W1, Phi1 = norm(grouped, q)
            Hc, Wc, _ = norm([q * Yp * C, -sign * C], q)
            require(
                Hc == H and Wc == int(comp['W']),
                'grouping shared comparison copies cancels their common weight',
            )
            if sign == 1:
                require(q**r >= 1 << N, 'height-sharing family scale')
                require(
                    H1 * Q <= W1 * q**r,
                    'full shared-repair norm is at most the one-comparison norm',
                )
            results.append(
                dict(
                    q=q,
                    sign=sign,
                    K=K,
                    rows=j,
                    N=N,
                    r=r,
                    source=str(m0),
                    terminal=str(m),
                    max_logH=lg(H),
                    sum_logH=j * lg(H),
                    correction_outside_cost=0,
                    log_out_Q=lg(Q),
                    phi_one=comp['Phi'],
                    original_Phi=Phi0,
                    grouped_Phi=Phi1,
                    grouped_gain=Phi1 - Phi0,
                    grouped_H=str(H1),
                    grouped_W=str(W1),
                )
            )
    return results
