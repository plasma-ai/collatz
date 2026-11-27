"""Exact checks for stopped certificates and quadratic/cubic interactions.

All guards are explicit exceptions, collected by the shared Checker driver.
No result is read from a saved success log. Integer scans are finite evidence;
the all-original horizon uses the separate reduction in L9290's proof.
"""

from fractions import Fraction as Q

from payment_checks import ann as j, fixtures, orbit, require, v2


def data(word):
    A = C = 0
    for a in word:
        require(a >= 1, 'positive word valuation')
        C = 3 * C + (1 << A)
        A += a
    return len(word), A, C


def source(word):
    T, A, C = data(word)
    modulus = 1 << (A + 1)
    p = (((1 << A) - C) * pow(3**T, -1, modulus)) % modulus
    require(p > 0 and p % 2 == 1, 'least positive odd source')
    return p


def follow(p, word):
    require(p > 0 and p % 2 == 1, 'native source')
    n, A, C = p, 0, 0
    rows = [(0, n, A, C)]
    for t, a in enumerate(word, 1):
        require(v2(3 * n + 1) == a, 'native valuation replay')
        C = 3 * C + (1 << A)
        A += a
        n = (3 * n + 1) >> a
        require((1 << A) * n == 3**t * p + C, 'affine replay')
        rows.append((t, n, A, C))
    return rows


def core_table():
    table = {}
    threshold = Q(0)
    count = 0
    for q in range(1, 64, 2):
        rows = orbit(q, cap=10000)
        require(rows[-1][1] == 1, 'finite core termination')
        lines = [(s + 8 * j(n), Q((1 << A) * (n + 1), 3**s), s)
                 for s, n, A, _ in rows]
        aT, bT, _ = lines[-1]
        dominance = Q(0)
        for a, b, s in lines:
            require(a <= 256 and b <= 3 * q, 'core affine envelope')
            if s < rows[-1][0]:
                require(b < bT, 'strictly largest terminal slope')
                dominance = max(dominance, Q(a - aT, bT - b))
            if q > 1:
                require(q * q > b, 'quadratic core slope')
                threshold = max(threshold, Q(q * (a - 8 * j(q)), q*q - b))
                require(a + Q(27, 5*q) * b <= 8*j(q) + Q(27*q, 5),
                        'quadratic core at exact minimum mass')
            count += 1
        require(dominance <= 5, 'terminal dominance threshold')
        table[q] = lines
    require(count == 403 and threshold == Q(27, 5), 'core coverage and threshold')
    return table


def compositions(total, length, prefix=()):
    if length == 1:
        yield prefix + (total,)
    else:
        for a in range(1, total - length + 2):
            yield from compositions(total-a, length-1, prefix+(a,))


def quadratic_word(word, k, p, lam=Q(1)):
    T, A, C = data(word)
    alpha, b = 3**T, 1 << A
    delta = b - alpha
    require(0 < delta <= alpha and k >= 2, 'quadratic period domain')
    if delta*p == C:
        return False
    rows = follow(p, word*k)
    q = rows[-1][1]
    R, r = Q(b, alpha)**k, Q(C, delta)
    S, P = lam*p, lam*p*p
    require(S >= 3, 'actual carried mass domain')
    require(C < b*Q(3, 2)**T < b*b, 'word carry bound')
    require((delta*p-C) % (2*b**k) == 0, 'nonfixed integer separation')
    require(delta*p-C >= 2*b**k and delta*q-C >= 2*alpha**k,
            'positive source separation')
    require(p >= 33 and r/p < Q(1, 1 << (T+1)) and r/q < Q(1, 1 << T),
            'center separation ratios')
    require(p-q >= 2*k*alpha**(k-1) >= 2*k*T, 'return duration price')
    require(P-lam*R*q*q >= S*Q(p-q, 2) >= S*k*T, 'quadratic transport')
    for s, n, B, _ in rows:
        x = Q(1 << B, 3**s)
        require(x <= Q(p, 1 << (T+1)), 'interior ratio')
        require(x*n <= (1+Q(1, 1 << T))*p, 'interior mass')
        require(n < (1 << (T+1))*p, 'interior height')
        require(s+8*(j(n)-j(p))+lam*x*(n+1) <= P, 'interior payment')
    return True


def quadratic(spec, quick):
    count = prefixes = fixed = unbalanced = 0
    for T in range(1, 9):
        A = (3**T).bit_length()
        for word in compositions(A, T):
            B = 0
            balanced = True
            for i, a in enumerate(word, 1):
                B += a
                balanced &= 3**i <= (1 << B) <= 4*3**i
            for k in (2, 3, 4):
                p = source(word*k)
                if p == 1:
                    require(((1 << A)-3**T)*p == data(word)[2], 'fixed exclusion')
                    fixed += 1
                    p += 1 << (k*A+1)
                if not quadratic_word(word, k, p):
                    fixed += 1
                    continue
                count += 1
                prefixes += k*T+1
                unbalanced += int(not balanced)
    require((count, prefixes, fixed, unbalanced) == (4335, 99789, 6, 4014),
            'complete composition grid')
    periods = [(1, 3), (4, 1, 1, 1, 1), (2, 2, 1), (1, 1, 1, 1, 4)]
    chains = 0
    for blocks in (3, 8, 21):
        pieces = [(periods[i % 4], 2+i % 3) for i in range(blocks)]
        word = tuple(a for w, k in pieces for a in w*k)
        base, A = source(word), data(word)[1]
        for lift in (0, 1):
            m = base + (1 << (A+1))*lift
            rows, t = follow(m, word), 0
            for w, k in pieces:
                _, p, B, _ = rows[t]
                require(quadratic_word(w, k, p, Q(1 << B, 3**t)),
                        'nonfixed switched block on same original')
                t += len(w)*k
            for s, n, B, _ in rows:
                H = m*m-s-8*(j(n)-j(m))
                require(H*3**s >= (1 << B)*(n+1), 'fixed original square bank')
            chains += 1
    core_table()
    return f'{count} words, {prefixes} prefixes, {chains} switched chains; exact core'


def first_descent(p):
    n, A, C, t, alpha = p, 0, 0, 0, 1
    while t < 100000:
        a = v2(3*n+1)
        C = 3*C + (1 << A)
        A += a
        n = (3*n+1) >> a
        t += 1
        alpha *= 3
        margin = p**3*alpha-(1 << A)*min(p, n)**3-p*t*alpha
        require(margin >= 0, f'CCP finite comparison: p={p}, t={t}')
        if n < p:
            return t, n, A, C, margin, alpha
    raise ArithmeticError(f'first-descent cap exhausted at {p}')


def cubic_scan(spec, quick):
    limit = 1 << 20
    count = steps = 0
    worst = None
    for p in range(3, limit, 2):
        t, q, A, C, margin, alpha = first_descent(p)
        count += 1
        steps += t
        normalized = Q(margin, alpha*p*p)
        if worst is None or normalized < worst[0]:
            worst = normalized, p, t, q
    require((count, steps) == (524287, 1825738), 'complete small-original coverage')
    require(worst == (Q(45430541175110577641, 66191734165976612361), 63, 34, 61),
            'least normalized cubic margin witness')
    return f'{count} originals and {steps} first-descent steps; CCP finite only'


def cubic_fixtures(spec, quick):
    segments = 0
    for m in fixtures(spec):
        p = m
        t0 = A0 = 0
        while p > 1:
            t, q, A, C, margin, _ = first_descent(p)
            lam = Q(1 << A0, 3**t0)
            require(lam*p >= m, 'carried original mass')
            require(4*lam*(p**3-Q(1 << A, 3**t)*q**3) >= t,
                    'cubic boundary payment')
            n, B = p, 0
            for s in range(t+1):
                b = Q((1 << B)*(n+1), 3**s)
                g = s+8*(j(n)-j(p))
                require(b <= 4*p**3, 'consumer slope for every larger scale')
                require(g+Q(3, p)*b <= 12*p*p, 'consumer at least mass three')
                H = 4*m**3-(t0+s)-8*(j(n)-j(m))
                require(H*3**(t0+s) >= (1 << (A0+B))*(n+1),
                        'one original cubic bank')
                if s < t:
                    a = v2(3*n+1)
                    n = (3*n+1) >> a
                    B += a
            p = q
            t0 += t
            A0 += A
            segments += 1
    require(segments == 1379, 'fixture record-low coverage')
    return '34 fixture entries, 1379 finite excursions; scale transported exactly'


def horizon(spec, quick):
    N, alpha, carry = 1 << 20, 1, 0
    first_crude = first_sharp = None
    for t in range(1, 2967):
        carry = 3*carry+(1 << (alpha.bit_length()-1))
        alpha *= 3
        lower = 1 << (alpha.bit_length()-1)
        upper = 2*lower
        F1 = N*N*(alpha-lower)-t*alpha
        F2 = 27*upper**2*(N**3-N*t)-alpha**2*(3*N+t)**3
        F3 = alpha*upper**2*(N**3-N*t)-(alpha*N+carry)**3
        require(F1 >= 0, f'pre-crossing majorant at {t}')
        if F2 < 0 and first_crude is None:
            first_crude = t
        if F3 < 0 and first_sharp is None:
            first_sharp = t
        if t <= 2965:
            require(F3 >= 0, f'exact-carry crossing majorant at {t}')
    require((first_crude, first_sharp) == (2301, 2966), 'majorant failure boundaries')
    require(upper == 1 << 4701, 'critical crossing exponent')
    return 'F1 and F3 for every 1<=t<=2965; F3 fails at 2966'


def critical_words(spec, quick):
    counts = []
    for t, expected_count, expected_bits, expected_defect in (
            (2301, 1346, 3637, 956), (2966, 1735, 4693, 2708)):
        levels, powers = [0], [1]
        for i in range(1, t+1):
            powers.append(3*powers[-1])
            levels.append(powers[-1].bit_length()-1)
        levels[t] += 1
        alpha, U = powers[-1], 1 << levels[t]
        modulus, inverse = 2*U, pow(alpha, -1, 2*U)
        C = 0
        for i in range(t):
            C = 3*C+(1 << levels[i])
        candidates = [(None, C)]
        for i in range(1, t):
            if levels[i]-levels[i-1] >= 2:
                candidates.append((i, C-powers[t-1-i]*(1 << (levels[i]-1))))
        minimum = None
        for defect, c in candidates:
            p = ((U-c)*inverse) % modulus
            require(p > 0 and p % 2 == 1, 'critical least odd source')
            q = (alpha*p+c)//U
            require(U*q == alpha*p+c and q % 2 == 1, 'critical odd endpoint')
            require(alpha*U*U*(p**3-p*t)-(alpha*p+c)**3 >= 0,
                    'critical cubic polynomial at least compatible source')
            if minimum is None or p < minimum[0]:
                minimum = p, defect
        pmin, defect = minimum
        require((len(candidates), pmin.bit_length(), defect)
                == (expected_count, expected_bits, expected_defect), 'critical family coverage')
        chosen = list(levels)
        if defect is not None:
            chosen[defect] -= 1
        word = tuple(chosen[i+1]-chosen[i] for i in range(t))
        for lift in (0, 1):
            p = pmin+lift*modulus
            rows = follow(p, word)
            require(rows[-1][1] < p and all(n >= p for _, n, _, _ in rows[:-1]),
                    'critical first descent replay')
            for s, n, A, _ in rows:
                require(p**3*3**s-(1 << A)*min(p, n)**3 >= p*s*3**s,
                        'critical replay CCP')
        counts.append(len(candidates))
    return f'{counts} separate original families; maximal carry and one defect only'


def interaction_controls(spec, quick):
    times = []
    for a, c, p in ((3, -1, 5), (3, -1, 17), (5, 1, 13), (5, 1, 17)):
        n, A = p, 0
        for t in range(1, 10000):
            k = v2(a*n+c)
            n = (a*n+c) >> k
            A += k
            if p**3*a**t-(1 << A)*min(p, n)**3-p*t*a**t < 0:
                times.append(t)
                break
        else:
            raise ArithmeticError('native cycle was not rejected')
    require(times == [16, 266, 3, 3], 'native cubic control failures')
    T, A = 41, 65
    levels = [(i*A+T-1)//T for i in range(T+1)]
    word = tuple(levels[i+1]-levels[i] for i in range(T))
    center = Q(data(word)[2], (1 << A)-3**T)
    n, states = center, []
    for a in word:
        states.append(n)
        n = (3*n+1)/(1 << a)
    require(n == center, 'rational cycle closes')
    ix = min(range(T), key=lambda i: states[i])
    word, p = word[ix:]+word[:ix], states[ix]
    require(p == Q(364625035073295549935, 420491770248316829), 'rational minimum')
    n, B = p, 0
    failure = None
    for t, a in enumerate(word, 1):
        require(v2((3*n+1).numerator) == a, 'native rational valuation')
        n = (3*n+1)/(1 << a)
        B += a
        require(n >= p, 'rational minimum throughout lap')
        if failure is None and p**3-Q(1 << B, 3**t)*p**3-p*t < 0:
            failure = t
    require(n == p and failure == 41, 'rational control rejects CCP')
    original = source(word*2)
    require(original == 383806801924460678295865080808115952635,
            'integer approximation witness')
    rows = follow(original, word*2)
    first = next(r for r in rows[1:] if r[1] < original)
    require(first[:2] == (41, 379432382218476561676206498009600383995),
            'integer source descends instead of closing rational cycle')
    return f'native cycle failures {times}; same-map nonintegral cycle fails at 41'


def return_failures(spec, quick):
    for p, word, endpoint_energy in ((27, (1, 2), Q(7688, 9)),
                                    (41, (2, 1), Q(17672, 9))):
        t, q, A, _ = follow(p, word)[-1]
        require(Q((1 << A)*q*q, 3**t) == endpoint_energy > p*p,
                'expanding quadratic counterexample')
    row = next(r for r in orbit(63)[1:] if r[1] < 63)
    t, q, A, C = row
    require((t, q, A) == (34, 61, 54), 'fresh return witness')
    require(Q((1 << A)*q*q, 3**t)-63**2
            == Q(839842687805850103, 16677181699666569), 'fresh quadratic increase')
    t, q, A, _, _, _ = first_descent(7)
    require((t, q, A) == (4, 5, 7), 'too-strong cubic price witness')
    require(7**3-Q((1 << A)*q**3, 3**t) == Q(11783, 81) < 7*7*t,
            'homogeneous cubic price is false')
    return '27/41 expanding returns, 63 fresh quadratic return, 7 cubic price'


def admitted_run(y, cap=200):
    q = Q(y)
    digits = []
    for _ in range(cap):
        r = q.numerator*pow(q.denominator, -1, 8) % 8
        if r not in (0, 7):
            return len(digits), digits
        e = int(r == 7)
        digits.append(e)
        q = (9*q+e)/8
    raise ArithmeticError('admitted-run cap exhausted')


def digit_failure(spec, quick):
    require(admitted_run(1927)[0] == 5
            and max(admitted_run(240)[0], admitted_run(241)[0]) == 1,
            'one-digit descent witness')
    center = -Q(8, 17)
    shape_runs = []
    for h in (1, 2, 3):
        residue = center.numerator*pow(center.denominator, -1, 8**h) % 8**h
        for d in range(-2, 3):
            image = (center-residue)/8**h+d
            run = admitted_run(image)[0]
            require(run <= 1, 'finite rational image exits')
            shape_runs.append((h, d, run))
    for k in range(2, 33):
        modulus = 8**(2*k)
        y = -8*pow(17, -1, modulus) % modulus
        require(y > 0 and y % 8 == 0, 'positive counterfamily')
        length, word = admitted_run(y)
        require(word[:2*k] == [0, 1]*k and length >= 2*k, 'long parent word')
        require(admitted_run(y//8)[0] == 1, 'one-step divided child')
        if k >= 3:
            for h, d, run in shape_runs:
                require(y//8**h+d > 0 and admitted_run(y//8**h+d)[0] == run,
                        'all fifteen positive divided children')
    transitions = 0
    for y in range(8, 1 << 16):
        count, _ = admitted_run(y)
        z, e, parent = y//8, int(y % 8 == 7), y
        for _ in range(count-1):
            require(z % 8 in (0, 7), 'carry admissibility')
            ep = int(z % 8 == 7)
            digit = 8*e-7*ep
            require((9*z+digit) % 8 == 0, 'carry quotient integrality')
            zp = (9*z+digit)//8
            parent = (9*parent+e)//8
            require(parent == 8*zp+7*ep, 'exact coupled carry recursion')
            z, e = zp, ep
            transitions += 1
    require(transitions == 5455, 'carry transition coverage')
    require((9*7-7)//8 == 7 and (9*7+8-7)//8 == 8, 'forgotten-state false cycle')
    return '31 parameter samples, 15 rational images, 5455 coupled transitions'


def exits(r):
    return [1] + [(1 << h)+1 for h in range(1, j(r)+1) if (1 << h)+1 < r]


def stopped_ok(m, row, L, tail=False, bank=None):
    t, q, A, _ = row
    H = (10*m if bank is None else bank)-t-8*(j(q)-j(m))
    N, D = (1 << A)*q*(3*q+1)**L, 3**t*(3*q)**L
    u = (3**L*(q+1)-(1 << L))//(1 << L)
    if (H-L-8*(j(u)-j(q)))*D*q < N*(q+1):
        return False
    if tail and (H-L+8*j(q)-256)*D < 3*N:
        return False
    for z in exits(q):
        if tail and z <= 63:
            continue
        if (H-L-8*(j(z)-j(q)))*D*z < N*(z+1):
            return False
    return True


def stopped(spec, quick):
    table = core_table()
    for m in range(3, 41, 2):
        for t, n, A, _ in orbit(m):
            if t > 7*m//5:
                break
            H = 10*m-t-8*(j(n)-j(m))
            require(H*3**t >= (1 << A)*(n+1), 'small stopped initial window')
            if n < m:
                break
    totals = []
    for tail in (False, True):
        certificates = 0
        for m in fixtures(spec):
            rows, pos = orbit(m), 0
            while rows[pos][1] > (63 if tail else 1):
                row = rows[pos]
                lo, hi = 0, min(512, 7*row[1]//5)+1
                while hi-lo > 1:
                    mid = (lo+hi)//2
                    if stopped_ok(m, row, mid, tail):
                        lo = mid
                    else:
                        hi = mid
                require(lo > 0, 'positive fixture certificate')
                end = min(pos+lo, len(rows)-1)
                for i in range(pos+1, end+1):
                    if rows[i][1] < row[1]:
                        end = i
                        break
                for t, n, A, _ in rows[pos:end+1]:
                    H = 10*m-t-8*(j(n)-j(m))
                    require(H*3**t >= (1 << A)*(n+1), 'stopped prefix payment')
                pos = end
                certificates += 1
            if tail:
                t, q, A, _ = rows[pos]
                need = max(a+Q(1 << A, 3**t)*b for a, b, _ in table[q])
                require(10*m-t+8*j(m) >= need, 'carried complete core tail')
        totals.append(certificates)
    require(totals == [1379, 1276], 'stopped certificate coverage')
    require(stopped_ok(3, (0, 3, 0, 0), 1, bank=14)
            and not stopped_ok(3, (1, 5, 1, 1), 1, bank=14), 'renewal failure')
    row85 = orbit(85)[1]
    require(row85[:3] == (1, 1, 8), 'old endpoint witness')
    require(Q(24311, 255) < 96 < Q(371, 3), 'censored test misses endpoint')
    require(not stopped_ok(65, (0, 65, 0, 0), 1, tail=True, bank=120),
            'tail-envelope false negative')
    count = 0
    for m in range(65, 4096, 2):
        for row in orbit(m):
            t, q, A, _ = row
            if q <= 63:
                break
            H = 10*m-t-8*(j(q)-j(m))
            require((H-257)*3**t >= (3*q+1)*(1 << A), 'finite pre-core margin')
            require(stopped_ok(m, row, 1, tail=True), 'margin supplies one-step certificate')
            count += 1
    require(count == 31629, 'pre-core margin scan coverage')
    return f'core 403 rows; MC/MCT {totals} certificates; {count} margin prefixes'


def envelope_examples(spec, quick):
    def maximum(m, terminal=True):
        rows = orbit(m)
        if not terminal:
            rows = rows[:-1]
        return max(Q(t+8*j(n))+Q((1 << A)*(n+1), 3**t)
                   for t, n, A, _ in rows)
    require(maximum(9) == Q(137, 3) and maximum(19) == Q(169, 3),
            'finite real envelope and integer ceiling examples')
    require(maximum(3) == 21, 'net-reserve minimum at three')
    require(maximum(25, False) == Q(580, 9)
            and maximum(25) == Q(146381, 2187), 'terminal singleton is necessary')
    table = core_table()
    t, q, A, _ = next(row for row in orbit(63) if row[1] < 63)
    need = max(a+Q(1 << A, 3**t)*b for a, b, _ in table[q])-8*j(q)
    require(need == Q(448456380003041482367, 4052555153018976267) < 596,
            'carried core tail at 63 to 61')
    require(maximum(65)-8*j(65) <= 120 < maximum(65)-8*j(65)+1,
            'minimal integer bank at 65')
    return 'scoped minima, terminal singleton and exact carried tail'
