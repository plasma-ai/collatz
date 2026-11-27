"""Exact arithmetic for complementary paths and finite control cells."""

from fractions import Fraction
from functools import lru_cache
from itertools import combinations, product
from math import ceil, floor, lcm

from tools import Checker

CHECKER = Checker(quiet=True)


def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)


def compositions(total, parts):
    for cuts in combinations(range(1, total), parts - 1):
        endpoints = (0, *cuts, total)
        yield tuple(b - a for a, b in zip(endpoints, endpoints[1:]))


def rho(word, multiplier=3):
    numerator, exponent = 0, 0
    for i, letter in enumerate(word):
        numerator += multiplier ** (len(word) - 1 - i) * 2**exponent
        exponent += letter
    return numerator


def valuation(value):
    require(value > 0, 'positive valuation input')
    return (value & -value).bit_length() - 1


def trajectory(start, length, forcing=1, multiplier=3):
    values, word = [start], []
    for _ in range(length):
        value = multiplier * values[-1] + forcing
        letter = valuation(value)
        word.append(letter)
        values.append(value // 2**letter)
    return tuple(values), tuple(word)


def profile(word):
    t, a = len(word) // 2, sum(word) // 2
    require(len(word) == 2 * t and sum(word) == 2 * a, 'even totals')
    doubled = word + word
    h = [sum(doubled[i : i + t]) - a for i in range(t + 1)]
    lower = [max(-v, 0) for v in h]
    upper = [max(v, 0) for v in h]
    height = [abs(v) for v in h[:-1]]
    alpha = [word[i] - lower[i + 1] + lower[i] for i in range(t)]
    require(min(alpha) > 0 and sum(alpha) == a, 'positive normalized letters')
    prefix = [sum(alpha[:i]) for i in range(t + 1)]
    coeff = [3 ** (t - 1 - i) * 2 ** prefix[i] for i in range(t)]
    return dict(t=t, a=a, D=2**a - 3**t, M=2**a + 3**t,
                h=h, lower=lower, upper=upper, H=height,
                alpha=alpha, coeff=coeff, prefix=prefix)


def numerator(prof, path):
    return sum(c * 2**q for c, q in zip(prof['coeff'], path))


def periodic_paths(prof):
    for initial in product(*(range(h + 1) for h in prof['H'])):
        path = (*initial, initial[0])
        if all(a + q1 - q0 >= 1
               for a, q0, q1 in zip(prof['alpha'], path, path[1:])):
            yield path


def decode(prof, value):
    path = []
    t = prof['t']
    for i in range(t):
        if value <= 0:
            return None
        q = valuation(value)
        if q > prof['H'][i]:
            return None
        path.append(q)
        tail = value - 3 ** (t - 1 - i) * 2**q
        if i == t - 1:
            if tail:
                return None
        elif tail <= 0 or tail % 2 ** prof['alpha'][i]:
            return None
        else:
            value = tail // 2 ** prof['alpha'][i]
    path.append(path[0])
    if any(a + y - x < 1 for a, x, y in zip(prof['alpha'], path, path[1:])):
        return None
    return tuple(path)


def residue(word, forcing=1):
    exponent = sum(word)
    modulus = 2 ** (exponent + 1)
    return (pow(3 ** len(word), -1, modulus)
            * (2**exponent - forcing * rho(word))) % modulus


@lru_cache(maxsize=None)
def prefix_residue(word, forcing=1, multiplier=3):
    if not word:
        return 1, 2, ()
    rv, lv, additions = prefix_residue(word[1:], forcing, multiplier)
    b = word[0]
    j = next(j for j in range(multiplier)
             if (2**b * (rv + lv * j) - forcing) % multiplier == 0)
    raw = (2**b * (rv + lv * j) - forcing) // multiplier
    modulus = 2**b * lv
    r = raw % modulus
    direct = (pow(multiplier ** len(word), -1, modulus)
              * (2 ** sum(word) - forcing * rho(word, multiplier))) % modulus
    require(r == direct and r % 2 == 1, 'recursive exact residue')
    if forcing in (-1, 1):
        require(0 < raw < modulus, 'unit prefix needs no added modulus')
    return r, modulus, (*additions, (r - raw) // modulus)


def lattice(word, forcing=1, check_paths=True):
    t, a = len(word) // 2, sum(word) // 2
    e, f = word[:t], word[t:]
    h = sum(e) - a
    A, D = 3**t, 2**a - 3**t
    if h < 0:
        return None
    B, C = rho(e), 2**h * rho(f)
    if forcing * (B + C) % D:
        return None
    S, G = forcing * (B + C) // D, B - C
    L, r = 2 ** (sum(e) + 1), residue(e, forcing)
    rf = residue(f, forcing)
    xe = (A * r + forcing * B) // 2 ** sum(e)
    yf = (A * rf + forcing * rho(f)) // 2 ** sum(f)
    kappa = Fraction(yf - 2**h * rf - r + 2**h * xe, 2 * D)
    require(kappa.denominator == 1, 'integer endpoint-sum defect')
    count = max(0, (S - 1 - r) // L + 1)
    require(count == max(0, int(kappa) // 2**h + 1), 'two lattice counts agree')
    require((S - r) % 2**h == 0, 'complement is integral')
    require(((S - r) // 2**h) % 2 ** (sum(f) + 1) == rf,
            'complement has the full second itinerary residue')
    endpoints = (Fraction(S, 2), Fraction(A * S - forcing * G, 2 * A))
    lo, hi = max(0, min(endpoints)), min(S, max(endpoints))
    reverse = (max(0, ceil((hi - r) / L) - floor((lo - r) / L) - 1)
               if lo < hi else 0)
    if check_paths:
        observed = 0
        for k in range(count):
            x = r + L * k
            y = (S - x) // 2**h
            xp, ew = trajectory(x, t, forcing)
            yp, fw = trajectory(y, t, forcing)
            require(ew == e and fw == f, 'direct paths realize both exact words')
            require(x + 2**h * y == 2**h * xp[-1] + yp[-1] == S,
                    'direct positive paths close the normalized sum')
            n, delta = 2 * x - S, y - xp[-1]
            require((2**a + A) * n + forcing * G == -2 ** (a + h + 1) * delta
                    and ((2**a + A) * n + forcing * G) % (2 * L) == 0,
                    'same lattice in the L2127 difference coordinate')
            observed += (x - 2**h * y) * (2**h * xp[-1] - yp[-1]) < 0
        require(observed == reverse, 'interval count matches direct trajectories')
    return dict(S=S, h=h, r=r, L=L, rf=rf, kappa=int(kappa), lo=lo, hi=hi,
                pairs=count, reversals=reverse)


def cell(t, a, forcing):
    words = ordinary = pairs = reversals = 0
    for word in compositions(2 * a, 2 * t):
        words += 1
        row = lattice(word, forcing)
        if row is not None:
            ordinary += 1
            pairs += row['pairs']
            reversals += row['reversals']
    return [words, ordinary, pairs, reversals]


def interior_weights(word, forcing):
    p = profile(word)
    t, D, M = p['t'], p['D'], p['M']
    values = [Fraction(forcing * rho(word[i:] + word[:i]), D * M)
              for i in range(2 * t)]
    require(all(x.denominator == 1 for x in values), 'ordinary full source')
    walked, ew = trajectory(int(values[0]), 2 * t, forcing)
    require(ew == word and walked[-1] == walked[0]
            and tuple(walked[:-1]) == tuple(values), 'connected full source')
    lower, upper = p['lower'], p['upper']
    P = [2 ** lower[i] * values[i] for i in range(t + 1)]
    Q = [2 ** upper[i] * values[(i + t) % (2 * t)] for i in range(t + 1)]
    U = [x - y for x, y in zip(P, Q)]
    require(U[-1] == -U[0], 'antiperiodic source seam')
    C = [3 ** (t - i) * 2 ** p['prefix'][i] for i in range(t + 1)]
    K = lcm(*(2**h - 1 for h in p['H'] if h))
    rows, targets, false_positives = [], [], []
    for q in periodic_paths(p):
        lam = [Fraction(2 ** q[i] - 2 ** lower[i],
                        2 ** upper[i] - 2 ** lower[i]) if p['H'][i] else Fraction(0)
               for i in range(t)]
        lam.append(1 - lam[0])
        baseline = P[0] - lam[0] * U[0]
        weight = sum((lam[j] - lam[j - 1]) * C[j] * U[j]
                     for j in range(1, t + 1))
        n = numerator(p, q)
        require(forcing * n == D * baseline + weight, 'interior cut identity')
        require((K * baseline).denominator == (K * weight).denominator == 1,
                'cleared cut weights are integers')
        integer_weight = int(D * K * baseline + K * weight)
        legal_target = forcing * n % D == 0
        require(legal_target == (integer_weight % (K * D) == 0),
                'full cleared conductor is equivalent to target integrality')
        row = (q, n, baseline, weight)
        rows.append(row)
        if legal_target:
            targets.append(row)
        if integer_weight % D == 0 and not legal_target:
            false_positives.append(row)
    return p, K, rows, targets, false_positives


def minimum_bound(length, forcing):
    k_min = (3**length).bit_length()

    def allowed(x):
        return (3 * x + forcing) ** length >= 2**k_min * x**length

    hi = 1
    while allowed(hi):
        hi *= 2
    lo = hi // 2
    while hi - lo > 1:
        mid = (hi + lo) // 2
        if allowed(mid):
            lo = mid
        else:
            hi = mid
    require(allowed(lo) and not allowed(lo + 1), 'exact complete minimum bound')
    return lo


def cycles_of_length(length, forcing):
    bound = minimum_bound(length, forcing)
    cycles = []
    for start in range(1, bound + 1, 2):
        values, word = trajectory(start, length, forcing)
        if (values[-1] == start and min(values[:-1]) == start
                and len(set(values[:-1])) == length):
            cycles.append((values[:-1], word))
    return bound, cycles


def jacobi(a, n):
    require(n > 0 and n % 2 == 1, 'Jacobi denominator')
    a, result = a % n, 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                result = -result
        a, n = n, a
        if a % 4 == n % 4 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def normalized_path(alpha, height, start):
    t, a = len(alpha), sum(alpha)
    coeff = [3 ** (t - 1 - j) * 2 ** sum(alpha[:j]) for j in range(t)]
    S = Fraction(sum(c * (1 + 2**h) for c, h in zip(coeff, height)),
                 2**a - 3**t)
    initial_sum = S
    values, odds = [start], []
    for i, letter in enumerate(alpha):
        r = values[-1]
        q = valuation(r)
        require(S.denominator == 1 and 0 < r < S and q <= height[i],
                'ordinary normalized state')
        odds.append(r // 2**q)
        next_r = Fraction(3 * r + 2**q, 2**letter)
        S = (3 * S + 1 + 2 ** height[i]) / 2**letter
        require(next_r.denominator == 1 and 0 < next_r < S,
                'ordinary normalized next state')
        next_q = valuation(int(next_r))
        require(next_q <= height[(i + 1) % t] and letter + next_q - q >= 1,
                'legal normalized transition')
        values.append(int(next_r))
    require(S == initial_sum, 'periodic normalized sum')
    return values, odds, int(S)
