"""Exact arithmetic for canonical residues, word matrices and conductor classes."""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations
from math import gcd
from tools import Checker

CHECKER = Checker(quiet=True)

def require(condition, label):
    if not CHECKER.check(label, bool(condition)):
        raise ValueError(label)

def compositions(n, total):
    for cuts in combinations(range(1, total), n - 1):
        c = (0,) + cuts + (total,)
        yield tuple((c[i + 1] - c[i] for i in range(n)))

def rho(w, m=3):
    z = p = 0
    for i, b in enumerate(w):
        z += m ** (len(w) - 1 - i) << p
        p += b
    return z

def itinerary(w, start, d=1, m=3):
    x = start
    out = [x]
    for b in w:
        x = Q(m * x + d, 1 << b)
        if isinstance(start, int):
            require(x.denominator == 1 and x.numerator % 2, 'x.denominator == 1 and x.numerator % 2')
            x = int(x)
        out.append(x)
    return out

def canonical(w, d=1, m=3):
    n, E = (len(w), sum(w))
    A, P = (m ** n, 1 << E)
    B = rho(w, m)
    r = (P - d * B) * pow(A, -1, 2 * P) % (2 * P)
    R = (A * r + d * B) // P
    require(A * r + d * B == P * R, 'A * r + d * B == P * R')
    require(0 < r < 2 * P and r % 2 and R % 2, '0 < r < 2 * P and r % 2 and R % 2')
    require(itinerary(w, r, d, m)[-1] == R, 'itinerary(w, r, d, m)[-1] == R')
    if d == 1:
        require(0 < R < 2 * A, '0 < R < 2 * A')
        require(itinerary(w, r - 2 * P, d, m)[-1] == R - 2 * A < 0, 'itinerary(w, r - 2 * P, d, m)[-1] == R - 2 * A < 0')
    return (r, R)

def pair_split(e, f, x, y, d=1):
    e, f = (tuple(e), tuple(f))
    t, E, J = (len(e), sum(e), sum(f))
    require(t == len(f) and E >= J and ((E - J) % 2 == 0), 't == len(f) and E >= J and ((E - J) % 2 == 0)')
    a, h = ((E + J) // 2, (E - J) // 2)
    A, T, q, P, Q2 = (3 ** t, 1 << a, 1 << h, 1 << E, 1 << J)
    D, M = (T - A, T + A)
    r, R = canonical(e, d)
    s, V = canonical(f, d)
    xs, ys = (itinerary(e, x, d), itinerary(f, y, d))
    X, Y = (xs[-1], ys[-1])
    k, ell = ((x - r) // (2 * P), (y - s) // (2 * Q2))
    require(x == r + 2 * P * k and y == s + 2 * Q2 * ell, 'x == r + 2 * P * k and y == s + 2 * Q2 * ell')
    require(X == R + 2 * A * k and Y == V + 2 * A * ell, 'X == R + 2 * A * k and Y == V + 2 * A * ell')
    if d == 1:
        require(k == X // (2 * A) and ell == Y // (2 * A), 'k == X // (2 * A) and ell == Y // (2 * A)')
    S, epsilon, delta = (x + q * y, x + q * y - q * X - Y, y - X)
    closure = Q(d * (rho(e) + q * rho(f)), D)
    require(d * (rho(e) + q * rho(f)) == D * S - T * epsilon, 'd * (rho(e) + q * rho(f)) == D * S - T * epsilon')
    row = dict(t=t, a=a, h=h, d=d, x=x, y=y, X=X, Y=Y, r=r, s=s, R=R, V=V, k=k, ell=ell, endpoint_quotients=[X // (2 * A), Y // (2 * A)], gamma=[R // (2 * A), V // (2 * A)], S=S, epsilon=epsilon, delta=delta, formal_sum=str(closure), e=e, f=f)
    if epsilon == 0:
        kappa = Q(S - r - q * s, 2 * T)
        require(kappa.denominator == 1, 'kappa.denominator == 1')
        kappa = int(kappa)
        require(q * k + ell == kappa, 'q * k + ell == kappa')
        delta0 = s - R + 2 * Q2 * kappa
        require(delta == delta0 - 2 * M * k, 'delta == delta0 - 2 * M * k')
        if x > 0 and y > 0:
            require(0 <= k <= kappa // q, '0 <= k <= kappa // q')
        row.update(kappa=kappa, delta_at_k0=delta0, closing_k=str(Q(delta0, 2 * M)), legal_k_max=kappa // q)
    return row

def decode(n, total, numerator, d=1, m=3):
    """Invert the word numerator, returning the exact first failed condition."""
    if numerator % d:
        return (None, dict(reason='forcing divisibility', value=numerator))
    z, remain, out = (numerator // d, total, [])
    for j in range(n - 1):
        tail = z - m ** (n - 1 - j)
        if tail <= 0:
            return (None, dict(reason='nonpositive tail', step=j, value=tail, prefix=out, remaining_total=remain))
        b = (tail & -tail).bit_length() - 1
        if b < 1 or remain - b < n - 1 - j:
            return (None, dict(reason='illegal exponent budget', step=j, exponent=b, prefix=out, remaining_total=remain))
        out.append(b)
        remain -= b
        z = tail >> b
    if z != 1 or remain < 1:
        return (None, dict(reason='terminal residue', value=z, prefix=out, remaining_total=remain))
    out.append(remain)
    w = tuple(out)
    require(sum(w) == total and d * rho(w, m) == numerator, 'sum(w) == total and d * rho(w, m) == numerator')
    return (w, None)

def square_root(w, d=1):
    w = tuple(w)
    t, a = (len(w) // 2, sum(w) // 2)
    require(2 * t == len(w) and 2 * a == sum(w), '2 * t == len(w) and 2 * a == sum(w)')
    A, T = (3 ** t, 1 << a)
    D, M = (T - A, T + A)
    numerator = d * rho(w)
    b = Q(numerator, M)
    full_x = Q(numerator, D * M)
    require(b * M == numerator and b / D == full_x, 'b * M == numerator and b / D == full_x')
    all_cuts_integral = all((d * rho(w[i:] + w[:i]) % M == 0 for i in range(2 * t)))
    word, failure = decode(t, a, int(b), d) if b.denominator == 1 else (None, dict(reason='nonintegral square root'))
    if word is not None:
        require(w == word + word, 'w == word + word')
    return dict(t=t, a=a, d=d, word=w, root_coefficient=str(b), fixed_point=str(full_x), all_cuts_integral=all_cuts_integral, root_word=word, failure=failure)

def full_cell(t, a, d):
    A, T = (3 ** t, 1 << a)
    Delta = T * T - A * A
    rooted = zero = half = weighted = 0
    orbits = []
    for w in compositions(2 * t, 2 * a):
        x = Q(d * rho(w), Delta)
        if x.denominator != 1:
            continue
        rooted += 1
        xs = itinerary(w, int(x), d)
        require(xs[-1] == x, 'xs[-1] == x')
        ws = w + w
        rows = []
        for i in range(2 * t):
            e = ws[i:i + t]
            E = sum(e)
            r, R = canonical(e, d)
            k = (xs[i] - r) // (1 << E + 1)
            require(xs[i] == r + (1 << E + 1) * k, 'xs[i] == r + (1 << E + 1) * k')
            require(xs[(i + t) % (2 * t)] == R + 2 * A * k, 'xs[(i + t) % (2 * t)] == R + 2 * A * k')
            rows.append(dict(i=i, E=E, r=r, R=R, k=k, gamma=R // (2 * A)))
        score = sum((row['k'] ** 2 for row in rows))
        weighted += score
        zero += score == 0
        for p in [1, 2, 3, 4]:
            require(sum(((row['r'] + (1 << row['E'] + 1) * row['k']) ** p - (row['R'] + 2 * A * row['k']) ** p for row in rows)) == 0, "sum(((row['r'] + (1 << row['E'] + 1) * row['k']) ** p - (row['R'] + 2 * A * row['k']) ** p for row in rows)) == 0")
        if w == min((w[i:] + w[:i] for i in range(2 * t))):
            rt = square_root(w, d)
            require(rt['root_word'] is None, "rt['root_word'] is None")
            orbits.append(dict(w=w, x=xs[:-1], cuts=rows, square_quotient_weight=score, root=rt))
    for v in compositions(t, a):
        half += d * rho(v) % (T - A) == 0
    return dict(t=t, a=a, d=d, rooted_full=rooted, all_half_quotients_zero=zero, half_words=half, sum_square_quotient_weights=weighted, orbits=orbits)
def path(start, n, d=1, m=3):
    x = start
    xs = [x]
    word = []
    for _ in range(n):
        z = m * x + d
        require(z, 'z')
        b = (z & -z).bit_length() - 1
        require(b >= 1, 'b >= 1')
        x = z >> b
        require(x & 1, 'x & 1')
        xs.append(x)
        word.append(b)
    return (tuple(word), xs)

def witness(x, y, t):
    e, xs = path(x, t)
    f, ys = path(y, t)
    E, J = (sum(e), sum(f))
    require(E >= J and (E - J) % 2 == 0, 'E >= J and (E - J) % 2 == 0')
    h = (E - J) // 2
    a = (E + J) // 2
    q = 1 << h
    A = 3 ** t
    T = 1 << a
    D = T - A
    M = T + A
    require(A < T < 4 ** t, 'A < T < 4 ** t')
    B, C = (rho(e), q * rho(f))
    F, G = (B + C, B - C)
    S = x + q * y
    require(S > 0 and S == q * xs[-1] + ys[-1] and (D * S == F), 'S > 0 and S == q * xs[-1] + ys[-1] and (D * S == F)')
    u, v = (x - q * y, q * xs[-1] - ys[-1])
    require(T * v == A * u + G, 'T * v == A * u + G')
    phase = Q(-A * u, G)
    require(y < 0 and (phase < 0 or phase > 2), 'y < 0 and (phase < 0 or phase > 2)')
    L = 1 << E + 1
    r = ((1 << E) - B) * pow(A, -1, L) % L
    rf = ((1 << J) - rho(f)) * pow(A, -1, 1 << J + 1) % (1 << J + 1)
    require(r == x and rf == (1 << J + 1) + y, 'r == x and rf == (1 << J + 1) + y')
    require((2 * r - S + L) % (2 * L) - L == u, '(2 * r - S + L) % (2 * L) - L == u')
    kappa = Q(S - r - q * rf, 1 << a + 1)
    require(kappa == -1, 'kappa == -1')
    delta = y - xs[-1]
    require(M * u + G == -(1 << a + h + 1) * delta, 'M * u + G == -(1 << a + h + 1) * delta')
    full = e + f
    primitive = all((any((full[i] != full[i % k] for i in range(2 * t))) for k in range(1, 2 * t) if 2 * t % k == 0))
    heights = [h]
    for be, bf in zip(e, f):
        heights.append(heights[-1] + bf - be)
    require(primitive and len(set(map(abs, heights))) > 1, 'primitive and len(set(map(abs, heights))) > 1')
    full_candidate = Q(rho(full), T * T - A * A)
    require(full_candidate > 0 and full_candidate.denominator > 1, 'full_candidate > 0 and full_candidate.denominator > 1')
    return dict(x=x, y=y, X=xs[-1], Y=ys[-1], t=t, a=a, h=h, e=e, f=f, S=S, U0=u, Ut=v, G=G, D=D, M=M, phase=str(phase), kappa=str(kappa), delta=delta, full_candidate=str(full_candidate), positive_initial_path=xs, negative_initial_path=ys)

def structural_cell(t, a, d):
    n = 2 * t
    K = 2 * a
    T = 1 << a
    A = 3 ** t
    Delta = T * T - A * A
    L = 1 << K + 1
    count = zero = half = weighted = 0
    max_ratio = Q(0)
    for w in compositions(n, K):
        num = rho(w)
        r = ((1 << K) - d * num) * pow(3 ** n, -1, L) % L
        x = Q(d * num, Delta)
        require(0 < x / L < Q(d, 4) * Q(3, 4) ** t, '0 < x / L < Q(d, 4) * Q(3, 4) ** t')
        max_ratio = max(max_ratio, x / L)
        if x.denominator != 1:
            continue
        count += 1
        vals = []
        res = []
        for i in range(n):
            wi = w[i:] + w[:i]
            ni = rho(wi)
            ri = ((1 << K) - d * ni) * pow(3 ** n, -1, L) % L
            xi = Q(d * ni, Delta)
            require(xi.denominator == 1, 'xi.denominator == 1')
            vals.append(xi.numerator)
            res.append(ri)
        carries = [((1 << w[i]) * res[(i + 1) % n] - 3 * res[i] - d) // L for i in range(n)]
        require(all((((1 << w[i]) * res[(i + 1) % n] - 3 * res[i] - d) % L == 0 for i in range(n))), 'all((((1 << w[i]) * res[(i + 1) % n] - 3 * res[i] - d) % L == 0 for i in range(n)))')
        if all((x == r for x, r in zip(vals, res))):
            zero += 1
            require(not any(carries), 'not any(carries)')
        weighted += sum((k * k for k in carries))
        if d == 1 or Q(d, 4) * Q(3, 4) ** t <= 1:
            require(not any(carries), 'not any(carries)')
    for v in compositions(t, a):
        half += d * rho(v) % (T - A) == 0
    return dict(t=t, a=a, d=d, rooted_full=count, zero_lift_full=zero, half_words=half, sum_squared_carries=weighted, maximal_rational_ratio=str(max_ratio), bound=str(Q(d, 4) * Q(3, 4) ** t))
def scan_cell(t, a):
    A, T = (3 ** t, 1 << a)
    D, M = (T - A, T + A)
    classes = defaultdict(list)
    for w in compositions(t, a):
        B = rho(w)
        classes[B % (2 * M)].append((B, w))
    words = sum(map(len, classes.values()))
    require(sum((len(set((B for B, _ in rows))) for rows in classes.values())) == words, 'sum((len(set((B for B, _ in rows))) for rows in classes.values())) == words')
    collisions = hole_classes = holes = reflected_sources = 0
    first_hole = None
    for rows in classes.values():
        rows.sort()
        if len(rows) < 2:
            continue
        collisions += 1
        Bset = {B for B, _ in rows}
        count = (rows[-1][0] - rows[0][0]) // (2 * M) + 1 - len(rows)
        holes += count
        hole_classes += count > 0
        if count and first_hole is None:
            for B in range(rows[0][0], rows[-1][0] + 1, 2 * M):
                if B not in Bset:
                    got, fail = decode(t, a, B)
                    require(got is None, 'got is None')
                    first_hole = dict(lower=rows[0], upper=rows[-1], missing=B, failed_decode=fail)
                    break
        byD = defaultdict(int)
        for B, _ in rows:
            reflected_sources += byD[-B % D]
            byD[B % D] += 1
    return dict(t=t, a=a, words=words, conductor_classes=len(classes), collision_classes=collisions, classes_with_holes=hole_classes, missing_class_points=holes, distinct_reflected_pairs=reflected_sources, first_hole=first_hole)

def midpoint_fixture(w, cut, d=1):
    w = tuple(w)
    t, a = (len(w) // 2, sum(w) // 2)
    w = w[cut:] + w[:cut]
    e, f = (w[:t], w[t:])
    require(sum(e) == sum(f) == a, 'sum(e) == sum(f) == a')
    A, T = (3 ** t, 1 << a)
    D, M = (T - A, T + A)
    B, C = (rho(e), rho(f))
    reduced_M = M // gcd(d, M)
    require((B - C) % (2 * reduced_M) == 0, '(B - C) % (2 * reduced_M) == 0')
    N = Q(B + C, 2)
    require(N.denominator == 1, 'N.denominator == 1')
    got, fail = decode(t, a, int(N))
    require(got is None, 'got is None')
    x = Q(d * rho(w), D * M)
    y = Q(A * x + d * B, T)
    require(Q(d * (B + C), D) == x + y, 'Q(d * (B + C), D) == x + y')
    return dict(t=t, a=a, d=d, e=e, f=f, B=B, C=C, M=M, modulus=2 * reduced_M, midpoint=int(N), midpoint_in_same_class=(int(N) - B) % (2 * reduced_M) == 0, failed_decode=fail, x=str(x), y=str(y), midpoint_fixed_value=str(d * N / D), D_divides_scaled_midpoint=d * int(N) % D == 0)
