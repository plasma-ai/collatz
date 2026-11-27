"""Author checks: explicit AP lifts, all tail valuations, source-boundary guards.

This is a finite diagnostic, not a convergence test or an independent review.
The AP constructor follows the displayed primitive-root proof, not a tree search.
The r2 checks retain exact integers and replay both original literal paths.
"""

from collections import Counter
from fractions import Fraction

from util.core import N0, PERIOD, RET, T, pi, Q, rank, v2, v3, word
from util.boundaries import affine
from util.common import require


def need(condition, message):
    require(condition, message)


def shortcut(n, c, d):
    return (c * n + d) // 2 if n % 2 else n // 2


def prefix(n, alpha, c, d):
    k = 0
    for _ in range(alpha):
        k += n % 2
        n = shortcut(n, c, d)
    return n, k


def primitive_log(target, prime, precision):
    modulus = prime**precision
    period = (prime - 1) * prime ** (precision - 1)
    power = 1
    for e in range(period):
        if power == target % modulus:
            return e, period
        power = 2 * power % modulus
    raise AssertionError(('2 not primitive', prime, precision, target))


def lift(A, alpha, beta, n, c=3, d=1):
    need(n > 0 and n % c, 'unit target')
    z0, k = prefix(A, alpha, c, d)
    K = k + beta
    # Uniform lower threshold guarantees both suffix types start >= z0.
    h = max(1, (c * z0 + 1).bit_length())
    if K == 0:
        e, period, branch = h, 1, 'even'
    elif z0 % c:
        e, period = primitive_log(z0 * pow(n, -1, c**K), c, K)
        branch = 'even'
    else:
        e, period = primitive_log((c * z0 + d) * pow(n, -1, c ** (K + 1)), c, K + 1)
        branch = 'odd'
    if e < h:
        e += ((h - e + period - 1) // period) * period
    z = (2**e * n - d) // c if branch == 'odd' else 2**e * n
    if branch == 'odd':
        need((2**e * n - d) % c == 0 and z % 2 == 1, 'legal odd suffix')
    need(z >= z0 and (z - z0) % c ** (k + beta) == 0, 'prefix splice')
    y = A + 2**alpha * ((z - z0) // c**k)
    need(y >= A and (y - A) % (2**alpha * c**beta) == 0, 'AP guard')
    value = y
    for t in range(alpha + e):
        value = shortcut(value, c, d)
        if t + 1 == alpha:
            need(value == z, 'literal splice')
    need(value == n, 'literal target')
    E = h + (c - 1) * c**K - 1
    D = alpha + E
    C = A + 1 + 2 ** (alpha + E)
    need(e <= E and alpha + e <= D and y + 1 <= C * n, 'uniform cost and size')
    return (
        y,
        alpha + e,
        {
            'A': A,
            'alpha': alpha,
            'beta': beta,
            'target': n,
            'branch': branch,
            'exponent': e,
            'clock_bound': D,
            'y_bits': y.bit_length(),
        },
    )


def ap_checks():
    rows = []
    for c, d, targets in (
        (3, 1, (1, 2, 7, 31, 127)),
        (3, -1, (5, 17, 41)),
        (5, 1, (13, 17, 27)),
    ):
        for alpha in range(5):
            for beta in range(2):
                modulus = 2**alpha * c**beta
                for A in range(1, modulus + 1):
                    for n in targets:
                        y, clock, row = lift(A, alpha, beta, n, c, d)
                        row.update(c=c, d=d)
                        rows.append(row)
    # A larger target panel checks the finite-clock multiplicity bound and
    # linear height with constants fixed before the targets are chosen.
    multiplicities = []
    for A, alpha, beta in ((3, 3, 1), (7, 4, 1), (11, 4, 1)):
        counts = Counter()
        maximum = 0
        for n in range(1, 257):
            if n % 3:
                y, clock, row = lift(A, alpha, beta, n)
                counts[y] += 1
                maximum = max(maximum, row['clock_bound'])
        need(max(counts.values()) <= maximum + 1, 'bounded multiplicity')
        multiplicities.append(
            {
                'A': A,
                'alpha': alpha,
                'beta': beta,
                'multiplicity': max(counts.values()),
                'bound': maximum + 1,
            }
        )
    return {
        'literal_checks': len(rows),
        'max_clock': max(row['exponent'] + row['alpha'] for row in rows),
        'max_bits': max(row['y_bits'] for row in rows),
        'branches': dict(Counter(row['branch'] for row in rows)),
        'multiplicity_panels': multiplicities,
    }


def r2_parameters(p, q, K):
    W = word(N0, 53)[0] + RET['D']['U'] + RET['P']['U'] * p
    a, b, L = affine(W)
    modulus = 3 ** (a + 2 * q + 1)
    numerator = 3 ** (2 * q) * (5 * 2**L + b) - 2 ** (L + 3 * q + 2)
    v = numerator * pow(2, -(L + 3 * q + K), modulus) % modulus
    if not v % 2:
        v += modulus
    return a, b, L, modulus, v


def r2_rebuild(p, q, K, v, pars):
    a, b, L, modulus, _ = pars
    u, rem = divmod(1 + 2 ** (K - 2) * v, 3 ** (2 * q))
    need(rem == 0 and u % 2 and u % 3 and v % 2 and v % 3, 'r2 source units')
    z = 2 ** (3 * q + 2) * u - 5
    n, rem = divmod(2**L * z - b, 3**a)
    need(rem == 0 and n >= N0 and (n - N0) % PERIOD == 0, 'original preserved')
    need(v2(z + 5) == 3 * q + 2 and v3(z + 61) == 7 * p, 'coupled exit valuations')
    X, Y = 2**K * v - 1, 2 ** (q + 2) * 3**q * u + 1
    R = n + 1
    need(z + 5 > 6 * R and X + 1 > 6 * R, 'strong rank input')
    return n, R, X, Y, z


def r2_checks():
    rows = []
    cases = (
        (1, 1, 4),
        (1, 8, 40),
        (1, 40, 80),
        (14, 1, 15),
        (14, 20, 40),
        (14, 100, 80),
    )
    for p, q, K in cases:
        pars = r2_parameters(p, q, K)
        a, b, L, modulus, v0 = pars
        counts, minimum = Counter(), None
        for t in range(64):
            v = v0 + 2 * modulus * t
            n, R, X, Y, z = r2_rebuild(p, q, K, v, pars)
            e = v2(3**K * v - 1)
            nnext = (3**K * v - 1) >> e
            s = v3(nnext + 1)
            counts[e] += 1
            if e % 2:
                need(s == 0, 'odd e gives ternary zero')
            else:
                d = 1 + v3(e)
                if d != K:
                    need(s == min(d, K), 'nonresonant ternary tail')
                else:
                    need(s == K + v3(v + (2**e - 1) // 3**K), 'resonant ternary tail')
            need(rank(nnext) == (nnext + 1) * 2**s // 3**s, 'exact normalized rank')
            if e <= 2:
                need(rank(nnext) * 2**K > 3**K * R, 'claimed strict climb factor')
                ratio = Fraction(rank(nnext), R)
                minimum = ratio if minimum is None else min(minimum, ratio)
            if t in (0, 1, 22, 63):
                need(word(n, L + 3 * q)[3] == X, 'literal source clock')
                m = (3 * n + 11) // 4
                need(word(m, L - 2 + 2 * q)[3] == Y, 'literal companion clock')
                need(word(X, K)[3] == 3**K * v - 1, 'literal second climb')
                need(Q(*pi(X)) == pi(nnext), 'actual Q endpoint')
        rows.append(
            {
                'p': p,
                'q': q,
                'K': K,
                'tail_histogram': dict(counts),
                'minimum_bounded_rank_ratio': str(minimum),
            }
        )
    # CRT forces every prescribed even tail, including ternary resonance.
    prescribed = []
    for p, q, K, e in (
        (1, 1, 4, 8),
        (1, 1, 4, 54),
        (1, 1, 4, 108),
        (1, 2, 5, 162),
        (14, 2, 8, 2),
        (14, 2, 8, 32),
    ):
        pars = r2_parameters(p, q, K)
        a, b, L, modulus, v0 = pars
        binary = 2 ** (e + 1)
        target = (1 + 2**e) * pow(3, -K, binary) % binary
        t = ((target - v0) // 2) * pow(modulus, -1, 2**e) % 2**e
        v = v0 + 2 * modulus * t
        n, R, X, Y, z = r2_rebuild(p, q, K, v, pars)
        need(v2(3**K * v - 1) == e, 'specified tail')
        nnext = (3**K * v - 1) >> e
        s = v3(nnext + 1)
        d = 0 if e % 2 else 1 + v3(e)
        need(
            s == (min(d, K) if d != K else K + v3(v + (2**e - 1) // 3**K)),
            'specified ternary tail',
        )
        prescribed.append(
            {
                'p': p,
                'q': q,
                'K': K,
                'e': e,
                's': s,
                'source_bits': n.bit_length(),
                'rank_ratio': str(Fraction(rank(nnext), R)),
                'pays': rank(nnext) < R,
            }
        )
    return {'panels': rows, 'prescribed_tails': prescribed}


def push(vector):
    out = Counter()
    for state, mass in vector.items():
        nxt = Q(*state)
        if nxt != (1, 1):
            out[nxt] += mass
    return Counter({state: mass for state, mass in out.items() if mass})


def plus(left, right, sign=1):
    out = Counter(left)
    for state, mass in right.items():
        out[state] += sign * mass
        if not out[state]:
            del out[state]
    return out


def killed_delta(state):
    return Counter({state: Fraction(1)}) if state != (1, 1) else Counter()


def literal_occupation(n, length):
    """Q occupation over a literal prefix; count completed bursts, not stutters."""
    out = Counter()
    for _ in range(length):
        state = pi(n)
        nxt = T(n)
        if state != (1, 1) and n % 2 and not nxt % 2:
            need(Q(*state) == pi(nxt), 'literal Q transition')
            out[state] += 1
        n = nxt
    return out, pi(n)


def vector_checks():
    # Fixed AP 3 mod24 is canonical with j=2, just as every original in F0.
    A, alpha, beta = 3, 3, 1
    original, reassigned, correction = Counter(), Counter(), Counter()
    sources = 0
    for j in range(1, 7):
        for v in (1, 5, 7, 11, 13):
            R = 2**j * v
            H = R - 1
            state = (j, v)
            if state == (1, 1):
                continue
            need(pi(H) == state, 'canonical source')
            n, clock0 = (H, 0) if H % 3 else (T(H), 1)
            need(n % 3, 'unit target without dropping original')
            y, clock1, _ = lift(A, alpha, beta, n)
            need(pi(y)[0] == 2 and y % 24 == 3, 'canonical AP lift')
            mass = Fraction(1, R**2)
            original[state] += mass
            reassigned[pi(y)] += mass
            left, target0 = literal_occupation(H, clock0)
            right, target1 = literal_occupation(y, clock1)
            need(target0 == target1, 'literal merger endpoints')
            local = plus(left, right, -1)
            need(
                plus(killed_delta(state), killed_delta(pi(y)), -1)
                == plus(local, push(local), -1),
                'per-atom cochain identity',
            )
            for s, coefficient in local.items():
                correction[s] += mass * coefficient
            sources += 1
    need(
        plus(original, reassigned, -1) == plus(correction, push(correction), -1),
        'full signed identity',
    )
    w0, w1 = Counter(), Counter()
    flow0, flow1 = original, reassigned
    correction_N = correction
    bound = 2 * sum(abs(x) for x in correction.values())
    maximum_error = 0
    for N in range(1, 25):
        w0, w1 = plus(w0, flow0), plus(w1, flow1)
        flow0, flow1 = push(flow0), push(flow1)
        correction_N = push(correction_N)
        error = plus(w0, w1, -1)
        need(
            error == plus(correction, correction_N, -1),
            'unequal-time occupation identity',
        )
        norm2 = sum(x * x for x in error.values())
        need(norm2 <= bound**2, 'full-vector error bound')
        maximum_error = max(maximum_error, norm2)
    return {
        'sources': sources,
        'horizons': 24,
        'correction_l1': str(bound / 2),
        'max_error_squared': str(maximum_error),
        'retained': 'all signed coefficients, all unequal-time mergers',
    }


def payment_checks():
    rows = []
    for p, q, K, e in (
        (1, 1, 4, 1),
        (1, 1, 4, 2),
        (1, 1, 4, 8),
        (1, 8, 40, 32),
        (14, 2, 8, 2),
        (14, 2, 8, 32),
        (1, 1, 4, 54),
    ):
        pars = r2_parameters(p, q, K)
        a, b, L, modulus, v0 = pars
        binary = 2 ** (e + 1)
        target = (1 + 2**e) * pow(3, -K, binary) % binary
        t0 = ((target - v0) // 2) * pow(modulus, -1, 2**e) % 2**e
        seed = v0 + 2 * modulus * t0
        delta = 2 ** (e + 1) * modulus
        n, R, X, Y, z = r2_rebuild(p, q, K, seed, pars)
        nn = (3**K * seed - 1) >> e
        s = v3(nn + 1)
        # Stabilize the exact ternary valuation as well as the even tail.
        if s >= a + 2 * q + K + 1:
            delta *= 3 ** (s - (a + 2 * q + K + 1) + 1)
        lam = Fraction(2 ** (L + 3 * q + K), 3 ** (a + 2 * q))
        offset = (
            Fraction(
                2 ** (L + 3 * q + 2) - 3 ** (2 * q) * (5 * 2**L + b), 3 ** (a + 2 * q)
            )
            + 1
        )
        mu = Fraction(3**K * 2**s, 2**e * 3**s)
        eta = Fraction((2**e - 1) * 2**s, 2**e * 3**s)
        need(offset < 0 and lam * seed + offset == R, 'source affine form')
        theta = Fraction(8, 9)
        gap = theta * lam - mu
        cutoff = (eta - theta * offset) / gap if gap > 0 else None
        for lift_no in (0, 1, 7, 64):
            v = seed + delta * lift_no
            nn0, RR, XX, YY, zz = r2_rebuild(p, q, K, v, pars)
            odd = (3**K * v - 1) >> e
            need(
                v2(3**K * v - 1) == e and v3(odd + 1) == s,
                'whole payment cylinder valuations',
            )
            need(rank(odd) == mu * v + eta, 'target affine rank')
            need(
                (rank(odd) <= theta * RR) == (cutoff is not None and v >= cutoff),
                'payment criterion',
            )
        rows.append(
            {
                'p': p,
                'q': q,
                'K': K,
                'e': e,
                's': s,
                'leading_ratio': str(mu / lam),
                'first_source': str(n),
                'v_seed': str(seed),
                'v_step': str(delta),
                'all_nonnegative_lifts_pay': cutoff is not None and seed >= cutoff,
                'none_pay': gap <= 0,
                'cutoff': str(cutoff) if cutoff is not None else None,
            }
        )
    # The proposed logarithmic first-descent bound already fails at the known base.
    n, R = N0, N0 + 1
    state = pi(n)
    cost = 0
    while True:
        state = Q(*state)
        cost += 1
        if 2 ** state[0] * state[1] < R:
            break
    need(cost == 45 and R < 2**41, 'base own-descent counterexample')
    # ln2 < 7/10 proves .97 lnR < .97*41*.7 <28 <45 without floats.
    need(
        Fraction(97, 100) * 41 * Fraction(7, 10) < 28 < cost,
        'strict logarithmic-test failure',
    )
    return {
        'progressions': rows,
        'desc_cost_counterexample': {
            'n': N0,
            'Q_cost': cost,
            'rank_after': 2 ** state[0] * state[1],
            'bound': '0.97 ln(R) < 28',
        },
    }
