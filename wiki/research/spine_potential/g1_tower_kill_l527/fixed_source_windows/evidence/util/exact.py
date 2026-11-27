"""Exact finite arithmetic for complete windows and original-source forms.

Every decisive obligation raises on failure, including under Python -O.
All sources are fixed within each chain. Logarithms are diagnostic only.
The asymptotic results are proved in the accompanying mathematical pages.
"""

from fractions import Fraction
from functools import reduce
from itertools import combinations
from math import comb, gcd, isqrt, lcm, log, log1p, log2, prod
from random import Random

ALPHA = log2(3)


def need(test, message):
    if not test:
        raise AssertionError(message)

def v2(n):
    need(n != 0, "nonzero valuation input")
    n = abs(n)
    return (n & -n).bit_length() - 1

def frac_log2(x):
    if abs(x - 1) <= Fraction(1, 2):
        return log1p(float(x - 1)) / log(2)
    return log2(x.numerator) - log2(x.denominator)

def actual(q, sign, seed, row_limit=2000, terminate=False):
    """All maximal raw runs, including their complete even gaps."""
    x = seed
    time = 0
    anchors = []
    rows = []
    seen = set()
    for _ in range(row_limit + 1):
        y = (q - 2) * x + sign
        need(x & 1 and y > 0, "positive anchor chart")
        d = v2(y)
        u = y >> d
        anchors.append((time, d, u, x))
        if x in seen or (terminate and x == 1) or len(rows) == row_limit:
            break
        seen.add(x)
        xe = (pow(q, d) * u - sign) // (q - 2)
        need((q - 2) * xe + sign == pow(q, d) * u, "exit chart")
        g = v2(xe)
        xn = xe >> g
        yn = (q - 2) * xn + sign
        need(yn > 0, "control never enters zero-bank chart")
        dn = v2(yn)
        un = yn >> dn
        A = sign * ((1 << g) - 1)
        k = g + dn
        need(pow(q, d) * u + A == (1 << k) * un, "raw source identity")
        rows.append((d, A, k))
        time += d + g
        x = xn
    if terminate:
        need(x == 1, "declared terminating fixture")
    need(len(anchors) == len(rows) + 1, "raw endpoints")
    return anchors, rows

def compose(q, rows):
    D = A = k = 0
    for dd, aa, kk in rows:
        A = pow(q, dd) * A + (1 << k) * aa
        D += dd
        k += kk
    return D, A, k

def full_pd(seed):
    anchors, raw = actual(3, 1, seed, terminate=True)
    best = None
    inds = []
    for i in reversed(range(len(anchors))):
        t, d, _, _ = anchors[i]
        score = 3 * d - 2 * t
        if best is None or score >= best:
            inds.append(i)
        best = score if best is None else max(best, score)
    inds.reverse()
    selected = [anchors[i] for i in inds]
    rows = [compose(3, raw[i:j]) for i, j in zip(inds, inds[1:])]
    for (D, A, k), a, b in zip(rows, selected, selected[1:]):
        t, d, u, _ = a
        tn, dn, un, _ = b
        G = tn - t - d
        need(k == G + dn and D >= d and D - d < G, "full selected clocks")
        need(pow(3, D) * u + A == (1 << k) * un, "full selected identity")
    return selected, rows

def control_charts():
    reports = []
    for q, sign, seed, nr in [(3, -1, 17, 20), (5, 1, 7, 25)]:
        anchors, rows = actual(q, sign, seed, row_limit=nr)
        P = K = C = 0
        product = Fraction(1)
        for (D, A, k), a, z in zip(rows, anchors, anchors[1:]):
            r = Fraction(A, (1 << k) * z[2])
            need((r < 0) == (sign < 0), "signed additive factor")
            product *= 1 / (1 - r)
            C = pow(q, D) * C + (1 << K) * A
            P += D
            K += k
        need(product == 1 + Fraction(C, pow(q, P) * anchors[0][2]),
             "control original-source product")
        need(product == Fraction((1 << K) * anchors[-1][2], pow(q, P) * anchors[0][2]),
             "control endpoint retained")
        if q == 5:
            need(all(((1 << d) * u - 1) % 3 == 0 for _, d, u, _ in anchors),
                 "all five-chart source restrictions")
        else:
            need(anchors[-1][3] == 17 and product < 1, "negative cycle preserved")
        reports.append({"q": q, "sign": sign, "seed": seed, "rows": len(rows),
                        "log2_additive_factor": frac_log2(product),
                        "returned_state": anchors[-1][3] == seed,
                        "delta_q": 1 - 3 * log2(q) / 5})
    # The zero that any nonvanishing repair must continue to allow.
    banks = [(Fraction(1, 8), Fraction(1, 8)),
             (Fraction(27, 32), Fraction(35, 32)),
             (Fraction(81, 256), Fraction(201, 256)),
             (Fraction(243, 4096), Fraction(2395, 4096))]
    weights, scales = [629, -963, 295, 195], [9, 1, 1, 1]
    aa = sum(w * s * a for w, s, (a, b) in zip(weights, scales, banks))
    bb = sum(w * s * b for w, s, (a, b) in zip(weights, scales, banks))
    need((aa, bb) == (Fraction(9, 4096), Fraction(-63, 4096)) and 7 * aa + bb == 0,
         "Delta(u)=9(u-7)/4096 retained")
    return reports

def exponent(g, h):
    """3**d == 1 - 2**g + 2**(g+h) mod 2**(g+h+1).

    Lift 9**a in the group 1+8Z_2. Exactly one new exponent bit
    changes the next target bit. This is not a brute-force log search.
    """
    need(g >= 3 and h >= 1, "domain")
    m = g + h + 1
    target = 1 - (1 << g) + (1 << (g + h))
    a = 0
    for j in range(3, m):
        mod = 1 << (j + 1)
        if pow(9, a, mod) != target % mod:
            a += 1 << (j - 3)
        need(pow(9, a, mod) == target % mod, "log lift")
    d = 2 * a
    need(v2(d) == g - 2, "LTE exponent valuation")
    need(pow(3, d, 1 << m) == target % (1 << m), "power congruence")
    return d

def vq(n, q):
    n = abs(n)
    need(n > 0, 'nonzero')
    e = 0
    while n % q == 0:
        n //= q
        e += 1
    return e

def out(n, q):
    n = abs(n)
    for p in (2, q):
        while n % p == 0:
            n //= p
    return n

def flog(x):
    x = Fraction(x)
    return log2(x.numerator) - log2(x.denominator)

def norm(terms, q):
    need(sum(terms) == 0, 'signed relation')
    g = reduce(gcd, terms)
    prim = [x // g for x in terms]
    h = max(map(abs, prim))
    return Fraction(h, prod(out(x, q) for x in prim)), h, g

def chain_data(q, anchors, rows):
    P, K = [0], [0]
    for D, A, k in rows:
        P.append(P[-1] + D)
        K.append(K[-1] + k)
    u = [a[2] for a in anchors]
    lam = [k - log2(abs(A)) for D, A, k in rows]
    aq = log2(q)
    gam = [aq * p - kk for p, kk in zip(P, K)]
    return P, K, u, lam, gam

def block(q, anchors, rows, P, K, a, b):
    D, Y, k = compose(q, rows[a:b])
    X = pow(q, D) * anchors[a][2]
    Z = (1 << k) * anchors[b][2]
    need(X + Y == Z, 'block identity')
    val, h, g = norm([X, Y, -Z], q)
    terms = [pow(q, P[b] - P[i + 1]) * (1 << (K[i] - K[a])) * rows[i][1]
             for i in range(a, b)]
    need(sum(terms) == Y, 'block carry columns')
    return X, Y, Z, val, h, g, terms

def examine(name, q, anchors, rows, sign=1):
    n = len(rows)
    P, K, u, lam, gam = chain_data(q, anchors, rows)
    aq = log2(q)
    rec = {'rows': n, 'clock': K[-1], 'u0': u[0], 'uN_bits': u[-1].bit_length()}
    # original ungrouped norm
    lifted = [pow(q, P[-1] - P[i + 1]) * (1 << K[i]) * rows[i][1] for i in range(n)]
    ov, oh, og = norm([pow(q, P[-1]) * u[0], *lifted, -(1 << K[-1]) * u[-1]], q)
    phi_orig = flog(ov)
    rec['Phi_orig'] = phi_orig
    rec['sum_lambda_minus_log_u0'] = sum(lam) - log2(u[0])
    blocks = {}
    best = None
    for a in range(n):
        for b in range(a + 1, n + 1):
            X, Y, Z, val, h, g, terms = block(q, anchors, rows, P, K, a, b)
            phi = flog(val)
            if sign > 0 and Y > 0:
                # (E1) exact
                lhs = val * out(u[a], q) * Y
                rhs = (Fraction(1 << (K[b] - K[a])) * Fraction(3) ** 0
                       * Fraction(q) ** (vq(u[b], q) + vq(Y, q) - vq(g, q))
                       * out(g, q) ** 2)
                need(lhs == rhs, ('E1', name, a, b))
                tmax = max(terms)
                theta = flog(Fraction(Y, tmax))
                need(0 <= theta <= log2(b - a) + 1e-12, 'theta range')
                s = [gam[i + 1] + lam[i] for i in range(a, b)]
                e2 = (min(s) - gam[b] - log2(out(u[a], q))
                      + aq * (vq(Y, q) + vq(u[b], q) - vq(g, q))
                      + 2 * log2(out(g, q)) - theta)
                need(abs(e2 - phi) < 1e-6 * max(1, abs(phi)), ('E2', name, a, b, e2, phi))
                r1 = min(s) - gam[a] - gam[b]
            else:
                theta, r1 = None, None
            blocks[a, b] = dict(phi=phi, logH=log2(h), g=g, outg=out(g, q), r1=r1,
                                theta=theta, restart=log2(out(u[a], q)))
            if best is None or phi > best[0]:
                best = (phi, a, b)
    rec['best_block'] = {'a': best[1], 'b': best[2], 'Phi': best[0],
                         'logH': blocks[best[1], best[2]]['logH']}
    late = [(v['r1'], ab) for ab, v in blocks.items() if ab[0] >= 1 and v['r1'] is not None]
    if late:
        r, ab = max(late)
        rec['max_R1_late_block'] = {'a': ab[0], 'b': ab[1], 'R1_bits': r,
                                    'R1_per_clock': r / (K[ab[1]] - K[ab[0]])}
    gb = [(log2(v['outg']), ab) for ab, v in blocks.items() if v['outg'] > 1]
    rec['blocks_with_outside_gcd'] = len(gb)
    rec['max_outside_gcd_bits'] = max(gb)[0] if gb else 0.0
    rec['max_phi_minus_ridout64'] = max(v['phi'] - v['logH'] / 64 for v in blocks.values())
    # Exact partition prices at epsilon=1/64 via the decomposition, all m.
    # price(m) = Phi_orig - max over m-block partitions of sum(Phi_j - logH_j/64).
    NEG = float('-inf')
    dp = [[NEG] * (n + 1) for _ in range(n + 1)]
    dp[0][0] = 0.0
    for b in range(1, n + 1):
        for m in range(1, b + 1):
            dp[b][m] = max((dp[a][m - 1] + blocks[a, b]['phi'] - blocks[a, b]['logH'] / 64
                            for a in range(m - 1, b) if dp[a][m - 1] > NEG), default=NEG)
    rec['price_by_m'] = {m: phi_orig - dp[n][m] for m in range(1, n + 1)}
    # restart-free grouped original quality, best m-grouping (positive tolls only)
    if sign > 0 and q == 3:
        lam_term = []
        g2 = [[NEG] * (n + 1) for _ in range(n + 1)]
        g2[0][0] = 0.0
        for b in range(1, n + 1):
            for m in range(1, b + 1):
                cand = []
                for a in range(m - 1, b):
                    if g2[a][m - 1] > NEG:
                        s = min(gam[i + 1] + lam[i] for i in range(a, b))
                        cand.append(g2[a][m - 1] + s - gam[b])
                g2[b][m] = max(cand, default=NEG)
        rec['grouped_original_core_by_m'] = {m: g2[n][m] for m in range(1, n + 1)}
        rec['dominant_row_max'] = max(lam[i] / (K[i + 1] + max(gam[i + 1], 0) + 1) for i in range(n))
    rec['Gamma_final'] = gam[-1]
    return rec

def nonlinear(n):
    ds = [16 + i + isqrt(i) for i in range(n + 1)]
    rows = [(d, 1, dn + 1) for d, dn in zip(ds, ds[1:])]
    D, C, K = compose(3, rows)
    modulus = 1 << (K + 1)
    rho = ((1 << K) - C) * pow(pow(3, D), -1, modulus) % modulus
    aa, rr = actual(3, 1, (1 << ds[0]) * rho - 1, row_limit=n)
    need(rr == rows, 'same original integer for every epoch')
    return aa, rr

def depth(i):
    return 16 + ((i + 3).bit_length() - 1).bit_length() - 1

def slow(n):
    """K_j=floor(log2(3^P_j/(j+2)^2)), j>=1, all bits exact."""
    P, K = [0], [0]
    power = 1
    rows = []
    for i in range(n):
        d, dn = depth(i), depth(i + 1)
        power *= 3**d
        kn = (power // (i + 3)**2).bit_length() - 1
        k = kn - K[-1]
        g = k - dn
        need(g >= 1, 'positive raw gap')
        need(3*dn - 2*g >= d, 'H1 clearance')
        need(3*dn < 5*d + 2*g, 'strictly descending anchor scores')
        need((1 << kn)*(i + 3)**2 <= power < (1 << (kn + 1))*(i + 3)**2,
             'certified phase band')
        rows.append((d, (1 << g) - 1, k))
        K.append(kn)
        P.append(P[-1] + d)
    return rows, P, K

def source(rows, ds):
    P, C, K = compose(3, rows)
    rho = (((1 << K) - C)*pow(3**P, -1, 1 << (K + 1))) % (1 << (K + 1))
    need(rho > 0 and rho & 1, 'positive exact terminal-odd realizer')
    aa, rr = actual(3, 1, (1 << ds[0])*rho - 1, row_limit=len(rows))
    need(rr == rows, 'full forward replay')
    need([a[1] for a in aa] == ds, 'depths after complete runs')
    return rho, aa

def repeated_window(rows, a0, end, length):
    seen = {}
    for i in range(a0, end):
        key = tuple(rows[i:i + length])
        if len(key) < length:
            continue
        if key in seen:
            return seen[key], i
        seen[key] = i
    return None

def slow_test(n):
    horizon = 4*n + 2
    rr, P, K = slow(horizon)
    length = max(2, isqrt(isqrt(n)))
    pair = repeated_window(rr, n, 2*n, length)
    need(pair is not None, 'actual repeated-window first test')
    a, b = pair
    need(depth(a) == depth(b), 'whole-state depth equality')
    rho, aa = source(rr, [depth(i) for i in range(horizon + 1)])
    u, v = aa[a][2], aa[b][2]
    M = sum(r[2] for r in rr[a:a + length])
    need(u != v and (u - v) % (1 << M) == 0, 'nonzero repeated-window divisibility')
    # Exact source-column pullback of the bank difference.
    pa, ca, ka = compose(3, rr[:a])
    pb, cb, kb = compose(3, rr[:b])
    A = 3**pa * ((1 << (kb - ka)) - 3**(pb - pa))
    B = (1 << (kb - ka))*ca - cb
    F = A*rho + B
    need(F == (1 << kb)*(u - v), 'complete original-source value')
    common = gcd(A, B)
    need(common & 1 and F % common == 0, 'full odd primitive content')
    need((F // common) % (1 << (kb + M)) == 0, 'primitive source precision')
    # S_i<1, hence u_i<2*(rho+1)*(i+2)^2. This is checked exactly here.
    need(max(u, v) < 2*(rho + 1)*(b + 2)**2, 'polynomial bank envelope')
    need((1 << M) < 2*(rho + 1)*(b + 2)**2, 'source-height lower bound')
    # Distinct-state proof is paid by the retained continuation, not assumed.
    r = b - a
    j = (a + 2 + r - 1)//r
    c = a + j*r
    need(2*a + 2 <= c <= horizon, 'continuation within retained prefix')
    need(3**(P[c] - P[a]) > 1 << (K[c] - K[a]), 'positive multiplier to later same phase')
    # The real series tends upward, while the 2-adic sum is -rho modulo 2^K.
    D, C, clock = compose(3, rr)
    need((3**D*rho + C) % (1 << clock) == 0, 'two-adic original source')
    need(0 < C < 3**D, 'positive bounded real source sum')
    return {'N': n, 'horizon': horizon, 'repeat': [a, b], 'window_rows': length,
            'clock_precision': M, 'source_lower_log2_bits': M - 1 - 2*log2(b + 2),
            'terminal_odd_source_bits': rho.bit_length(),
            'source_form_precision': kb + M, 'primitive_content_bits': common.bit_length(),
            'source_form_nonzero': True, 'continuation_index': c}

def staircase_unit_check(K):
    """Odd-first 2/3 greedy decomposition, strict opposite valuation orders."""
    target = (1 << K) - 1
    r, shift, terms = target, 0, []
    while r:
        a = (r & -r).bit_length() - 1
        shift += a
        r >>= a
        p, b = 1, 0
        while 3*p <= r:
            p *= 3
            b += 1
        terms.append((shift, b))
        r -= p
    need(sum((1 << a)*3**b for a, b in terms) == target, 'staircase identity')
    need(all(a < aa and b > bb for (a,b),(aa,bb) in zip(terms, terms[1:])),
         'strict rising v2 and falling v3')
    return {'K': K, 'terms': len(terms), 'quality_per_term': K / len(terms),
            'K_over_nlogn': K/(len(terms)*log2(len(terms))) if len(terms)>1 else None}

def ceiling_control(n=256):
    u, C, power = 1, 0, 1
    ones = 0
    for i in range(n):
        e = u & 1
        C = 3*C + (e << i)
        power *= 3
        u = (3*u + e)//2
        ones += e
        need(power + C == (1 << (i + 1))*u, 'fixed positive ceiling source')
        need(0 < C < power, 'positive real sum below one')
    need((-C*pow(power, -1, 1 << n)) % (1 << n) == 1, 'stabilized positive residue')
    return {'steps': n, 'positive_summands': ones, 'unchanged_source': 1,
            'real_sum': float(Fraction(C, power)), 'two_adic_residue': 1,
            'scope': 'nonnative ceiling map; refutes sign-only two-place inference'}

def bounded_runs(length, ones, run_cap):
    """Exact count: put ones in the zero-separated slots, inclusion-exclusion."""
    zeros = length - ones
    if min(ones, zeros) < 0:
        return 0
    return sum((-1)**j * comb(zeros + 1, j)
               * comb(ones - j*(run_cap + 1) + zeros, zeros)
               for j in range(min(zeros + 1, ones//(run_cap + 1)) + 1))

def count_and_packing_checks():
    # Independent enumeration checks the count, not its own formula.
    count_checks = 0
    for length in range(1, 11):
        for cap in (1, 2, 3):
            counts = [0]*(length + 1)
            for bits in range(1 << length):
                run = maximum = 0
                for j in range(length):
                    run = run + 1 if (bits >> j) & 1 else 0
                    maximum = max(maximum, run)
                if maximum <= cap:
                    counts[bits.bit_count()] += 1
            need(counts == [bounded_runs(length, o, cap) for o in range(length + 1)],
                 'bounded-run count against independent enumeration')
            count_checks += 1
    packets = []
    for seed in (7, 27, 703, 21819, 77031):
        aa, rows = actual(3, 1, seed, terminate=True)
        for m in (1, 2, 4):
            if m > len(rows):
                continue
            groups = {}
            for a in range(len(rows) - m + 1):
                label = (aa[a][1], tuple(rows[a:a + m]))
                groups.setdefault(label, []).append(aa[a][2])
            U = max(aa[a][2] for a in range(len(rows) - m + 1))
            capacity = 0
            for (_, word), banks in groups.items():
                modulus = 1 << sum(k for _,_,k in word)
                need(len(banks) == len(set(banks)), 'same-depth full-state injectivity')
                need(all((u - banks[0]) % modulus == 0 for u in banks), 'future-cylinder residue')
                need(len(banks) <= (U + modulus - 1)//modulus, 'exact class capacity')
                capacity += (U + modulus - 1)//modulus
            starts = len(rows) - m + 1
            need(starts <= capacity, 'total arithmetic occupation')
            packets.append({'seed':seed, 'm':m, 'starts':starts, 'labels':len(groups)})
    return {'count_checks':count_checks, 'actual_window_packets':packets}

def shape(h):
    # D=floor(log_3(2^(floor(5h/2)-floor(sqrt(h))))), exact.
    cap = (1 << ((5*h)//2 - isqrt(h)))
    p3, D = 1, 0
    while 3*p3 <= cap:
        p3 *= 3
        D += 1
    o = D - h
    need(o > 0, 'positive shallow odd count')
    return D, o, max(1, isqrt(h)//2)

def gap_word(G, o, run_cap, rng):
    # First even and final 010 fence: terminal A is nonzero modulo 3.
    body = [1]*(o - 1) + [0]*(G - o - 3)
    need(len(body) == G - 4 and min(o - 1, G - o - 3) >= 0, 'interior counts')
    for _ in range(100000):
        rng.shuffle(body)
        current = best = 0
        for bit in body:
            current = current + 1 if bit else 0
            best = max(best, current)
        if best <= run_cap:
            return [0, *body, 0, 1, 0]
    raise AssertionError('bounded-run construction failed')

def checked_gap_word(fixture, index, length, ones, cap):
    word = [int(bit) for bit in fixture[index]]
    need(set(word) <= {0, 1}, 'binary fixture letters')
    need(len(word) == length and sum(word) == ones, 'complete fixture counts')
    need(word[0] == 0 and word[-3:] == [0, 1, 0], 'complete fixture fences')
    run = maximum = 0
    for bit in word:
        run = run + 1 if bit else 0
        maximum = max(maximum, run)
    need(maximum <= cap, 'all shallow run lengths')
    return word


def payload_test(h, word_fixture, nr=8):
    D, o, run_cap = shape(h)
    power, K, rows, words = 1, 0, [], []
    counts = []
    for i in range(nr):
        power *= 3**D
        kn = (power//(i + 3)**2).bit_length() - 1
        k = kn - K
        G = k - h
        Q = 3*h - 2*G
        need(Q >= 3*run_cap and Q > 0, 'every shallow depth below next pd cone')
        word = checked_gap_word(word_fixture, i, G, o, run_cap)
        A = 0
        for t, bit in enumerate(word):
            A = 3*A if bit else A + (1 << t)
        need(A > 0 and A & 1 and A % 3, 'positive odd ternary-free complete toll')
        need(A < 3**o*(1 << (G - o)), 'full ordered toll bound')
        need(A**5 < 3**(3*k), 'lambda > delta k, exact')
        rows.append((D, A, k))
        words.append(word)
        counts.append(bounded_runs(G - 4, o - 1, run_cap))
        K = kn
    PP, CC, KK = compose(3, rows)
    rho = (((1 << KK) - CC)*pow(3**PP, -1, 1 << (KK + 1))) % (1 << (KK + 1))
    x = (1 << h)*rho - 1
    anchors = []
    t = 0
    for row, word in zip(rows, words):
        need(x & 1 and (x + 1) % (1 << h) == 0 and ((x + 1) >> h) & 1,
             'exact native depth at selected anchor')
        u = (x + 1) >> h
        anchors.append((t, h, u, x))
        for bit in [1]*h + word:
            need((x & 1) == bit, 'every native parity guard')
            x = (3*x + 1)//2 if bit else x//2
            t += 1
        v = (x + 1) >> h
        need((x + 1) % (1 << h) == 0 and v & 1, 'complete endpoint depth')
        dd, A, k = row
        need(3**dd*u + A == (1 << k)*v, 'complete original row after shallow gap')
    anchors.append((t, h, (x + 1) >> h, x))
    # Every carry in every block is ternary-free; no exceptional valuation is hidden.
    for a in range(nr):
        for b in range(a + 1, nr + 1):
            _, Y, _ = compose(3, rows[a:b])
            need(Y % 3, 'all block carries ternary-free')
    price = examine('payload', 3, anchors, rows)
    typicalG = (3**D).bit_length() - 1 - h
    typical_count = bounded_runs(typicalG - 4, o - 1, run_cap)
    return {'h': h, 'D': D, 'o': o, 'run_cap': run_cap, 'rows': nr,
            'min_payload_log2_count': min(log2(c) for c in counts),
            'typical_clock': typicalG + h, 'typical_log2_count': log2(typical_count),
            'payload_entropy_per_clock': log2(typical_count)/(typicalG + h),
            'minimum_pd_depth_bound': min((3*h - 2*(k - h) + 4)//5 for _,_,k in rows),
            'fixed_source_bits': rho.bit_length(), 'full_forward_steps': t,
            'all_carries_ternary_free': True,
            'best_block_phi_minus_height64': price['max_phi_minus_ridout64'],
            'max_outside_gcd_bits': price['max_outside_gcd_bits'],
            'paid_price_m1': price['price_by_m'][1], 'paid_price_mN': price['price_by_m'][nr]}

def pd_density_test(n=1024):
    rows, P, K = slow(n)
    visits = time = 0
    minimum = 1 << 100
    for i, (_, A, _) in enumerate(rows):
        d, dn = depth(i), depth(i + 1)
        g = (A + 1).bit_length() - 1
        Q = 3*dn - 2*g
        last = (5*d - Q)//5
        need(0 <= last < d, 'pd segment lies inside deep run')
        visits += last + 1
        minimum = min(minimum, d - last)
        time += d + g
    need(5*visits >= 2*time + 3*depth(0) - 3*depth(n), 'complete pd density lower bound')
    return {'rows': n, 'steps': time, 'pd_visits': visits,
            'pd_density': visits/time, 'min_pd_depth': minimum,
            'real_bank_envelope_at_source_one': 4*(n + 2)**2,
            'comparison': 'quadratic bank envelope exceeds linear-in-time occupation count'}

def initial_height_test():
    rep = []
    for g in (3, 4, 5):
        d = exponent(g, g)
        aa, rr = full_pd((1 << d) - 1)
        dd, A, k = rr[0]
        need(aa[0][2] == 1 and aa[0][1] == d, 'fixed source one with full initial depth')
        price = examine('initial_height', 3, aa[:2], rr[:1])
        lam = k - log2(A)
        need(lam > 0 and A**5 < 3**(3*k), 'R1 holds with at least the H1 local coefficient')
        rep.append({'g': g, 'd0': d, 'k': k, 'lambda_and_R1': lam,
                    'R1_over_k': lam/k, 'primitive_logH': price['best_block']['logH'],
                    'Phi': price['best_block']['Phi'],
                    'Phi_minus_logH_over64': price['max_phi_minus_ridout64']})
    return rep

def repetition_cycle_controls():
    result = []
    for q, sign, seed in ((3,-1,5), (3,-1,17), (5,1,13), (5,1,17)):
        aa, rr = actual(q, sign, seed, row_limit=100)
        need(aa[-1][3] == seed, 'control period closes')
        P, C, K = compose(q, rr)
        u = aa[0][2]
        A, B = (1 << K) - q**P, -C
        need(A*u + B == 0, 'repeated-state difference must remain zero')
        if q == 5:
            need(all(((1 << a[1])*a[2]) % 3 == 1 for a in aa), 'five chart at every anchor')
        result.append({'q':q, 'sign':sign, 'seed':seed, 'rows':len(rr),
                       'source':u, 'source_form':[A,B], 'evaluated_value':0})
    return result

def vf(x):
    x = Fraction(x)
    need(x != 0, 'finite valuation')
    return v2(x.numerator) - v2(x.denominator)

def qbinom(n, q):
    row = [Fraction(1)]
    for k in range(1, n + 1):
        row = [Fraction(1), *[
            row[j - 1] + q**j * row[j] for j in range(1, k)
        ], Fraction(1)]
    return row

def pade(d, m, n):
    """Rectangular Padé identity, verified coefficient by coefficient."""
    need(d >= 5 and m >= n >= 1, 'degree and positive-source domain')
    q = Fraction(2, 3)
    z = Fraction(2**(d + 2), 3**(d + 1))
    gaussian = qbinom(n, q)
    coeff = [(-1)**j * q**(m*j) * gaussian[j] for j in range(n + 1)]
    f = [q**(k*(k - 1)//2) for k in range(m + n + 3)]
    conv = [sum((coeff[j]*f[k - j] for j in range(min(k, n) + 1)), Fraction())
            for k in range(len(f))]
    need(all(conv[k] == 0 for k in range(m + 1, m + n + 1)),
         'full canceled coefficient interval')
    L = m + n + 1
    V = m*(m + 1)//2 + m*n
    E = V + (d + 2)*L
    need(vf(conv[L]*z**L) == E, 'unique first residual precision')
    need(vf(conv[L + 1]*z**(L + 1)) > E, 'next residual strictly higher')
    Q = sum((c*z**j for j, c in enumerate(coeff)), Fraction())
    P = sum((conv[k]*z**k for k in range(m + 1)), Fraction())
    T = (m*(m - 1) + n*(n + 1))//2
    H = T + (d + 1)*m
    A = 3**(H + d)*Q
    B = 3**H*P
    need(A.denominator == B.denominator == 1, 'all coefficient denominators paid')
    A, B = int(A), int(B)
    need(Fraction(2, 3) < Q < Fraction(4, 3) and abs(P) < 2,
         'uniform real coefficient bounds')
    need(A > abs(B) and A & 1 and B & 1, 'positive-source nonzero; odd content')
    need(3**13 < 2**21, 'positive quadratic precision-height gain')
    return {'Q': Q, 'P': P, 'A': A, 'B': B, 'H': H, 'E': E, 'L': L,
            'coeff': coeff, 'q': q, 'z': z, 'm': m, 'n': n, 'd': d}

def linear_test(r, d=16):
    p = pade(d, 3*r, 2*r)
    L = p['L']
    ds = [d + i for i in range(L + 1)]
    rows = [(ds[i], 1, ds[i + 1] + 1) for i in range(L)]
    rho, anchors = source(rows, ds)
    PP, C, K = compose(3, rows)
    uN = anchors[-1][2]
    F = 3**d * Fraction(C, 3**PP)
    Ft = sum((p['q']**(i*(i - 1)//2)*p['z']**i for i in range(L)), Fraction())
    need(F == Ft, 'complete native source series, including first carry')
    need(3**PP*rho + C == 2**K*uN, 'original source and endpoint identity')
    value = p['A']*rho + p['B']
    content = gcd(p['A'], p['B'])
    need(content & 1 and value > 0, 'full primitive content and evaluated nonzero')
    need(v2(value) == p['E'] and v2(value//content) == p['E'],
         'exact precision at unchanged source after primitive refund')
    residual = p['Q']*Ft - p['P']
    endpoint = p['Q']*Fraction(3**d, 3**PP)*2**K*uN
    need(Fraction(value, 3**p['H']) == endpoint - residual,
         'endpoint and every native carry retained in pullback')
    need(vf(endpoint) >= K > p['E'] and vf(residual) == p['E'],
         'both residuals separately paid at the claimed precision')
    need(value < 2*3**(p['H'] + d)*(rho + 1), 'full evaluated archimedean price')
    need(2**p['E'] < 2*3**(p['H'] + d)*(rho + 1), 'source lower bound exact')
    need(all(3*ds[i + 1] > 2 and 3*ds[i + 1] < 5*ds[i] + 2 for i in range(L)),
         'raw anchors are complete pd anchors with positive clearance')
    return {'r': r, 'm': p['m'], 'n': p['n'], 'rows': L, 'K': K,
            'source_bits': rho.bit_length(), 'precision': p['E'],
            'denominator_exponent_H': p['H'],
            'log2_source_plus_one_lower': p['E'] - 1 - log2(3)*(p['H'] + d),
            'coefficient_height_bits': max(p['A'], abs(p['B'])).bit_length(),
            'primitive_content_bits': content.bit_length(),
            'primitive_outside_content_bits': out(content, 3).bit_length(),
            'endpoint_precision': vf(endpoint), 'carry_residual_precision': vf(residual),
            'all_native_parities_replayed': True}

def nonlinear_linear_filter(r, d=16):
    p = pade(d, 3*r, 2*r)
    L = p['L']
    ds = [d + i + isqrt(i) for i in range(L + 1)]
    rows = [(ds[i], 1, ds[i + 1] + 1) for i in range(L)]
    rho, anchors = source(rows, ds)
    PP, C, K = compose(3, rows)
    FF = 3**d * Fraction(C, 3**PP)
    value = p['A']*rho + p['B']
    residual = p['Q']*FF - p['P']
    endpoint = p['Q']*Fraction(3**d, 3**PP)*2**K*anchors[-1][2]
    need(Fraction(value, 3**p['H']) == endpoint - residual,
         'nonlinear defect charged in exact full identity')
    need(v2(value) == vf(residual) == d + 2, 'first nonlinear defect survives at its exact order')
    return {'r': r, 'rows': L, 'source_bits': rho.bit_length(),
            'linear_claimed_precision': p['E'], 'actual_precision': v2(value),
            'endpoint_precision': vf(endpoint),
            'primitive_height_bits': (max(p['A'], abs(p['B']))//gcd(p['A'], p['B'])).bit_length()}

def matched_multiplier_example():
    for seed in (147,):
        anchors, rows = full_pd(seed)
        groups = {}
        for a, (D, Y, M) in enumerate(rows):
            d = anchors[a][1]
            dn = anchors[a + 1][1]
            if 3*dn <= 2*(M - dn):
                continue
            key = d, D, M
            for b in groups.get(key, []):
                Yb = rows[b][1]
                if Y == Yb:
                    continue
                du = anchors[a][2] - anchors[b][2]
                dv = anchors[a + 1][2] - anchors[b + 1][2]
                dy = Y - Yb
                need(2**M*dv == 3**D*du + dy, 'unequal complete carry comparison')
                need(v2(du) == v2(dy) < M, 'missing binary precision is exactly the carry difference')
                val, height, common = norm([3**D*du, dy, -2**M*dv], 3)
                return {'seed': seed, 'starts': [b, a], 'd': d, 'D': D, 'M': M,
                        'banks': [anchors[b][2], anchors[a][2]], 'carries': [Yb, Y],
                        'endpoint_banks': [anchors[b + 1][2], anchors[a + 1][2]],
                        'start_difference_precision': v2(du), 'carry_difference_precision': v2(dy),
                        'primitive_content': common, 'primitive_logH': log2(height),
                        'Phi': flog(val), 'Phi_minus_logH_over64': flog(val) - log2(height)/64}
            groups.setdefault(key, []).append(a)
    raise AssertionError('retained seed147 comparison missing')

def payload_multiplier_example(h, word_fixture, nr=8):
    D, o, run_cap = shape(h)
    power, K, rows, words = 1, 0, [], []
    for i in range(nr):
        power *= 3**D
        kn = (power//(i + 3)**2).bit_length() - 1
        k = kn - K
        word = checked_gap_word(word_fixture, i, k - h, o, run_cap)
        A = 0
        for t, bit in enumerate(word):
            A = 3*A if bit else A + 2**t
        rows.append((D, A, k))
        words.append(word)
        K = kn
    PP, C, K = compose(3, rows)
    rho = ((2**K - C)*pow(3**PP, -1, 2**(K + 1))) % 2**(K + 1)
    x = 2**h*rho - 1
    banks = []
    for row, word in zip(rows, words):
        need((x + 1) % 2**h == 0 and ((x + 1)//2**h) & 1, 'payload full start depth')
        banks.append((x + 1)//2**h)
        for bit in [1]*h + word:
            need(x % 2 == bit, 'native payload letter retained')
            x = (3*x + 1)//2 if bit else x//2
    banks.append((x + 1)//2**h)
    for a in range(nr):
        for b in range(a + 1, nr):
            if rows[a][2] != rows[b][2] or rows[a][1] == rows[b][1]:
                continue
            _, Ya, M = rows[a]
            _, Yb, _ = rows[b]
            du, dv, dy = banks[a] - banks[b], banks[a + 1] - banks[b + 1], Ya - Yb
            need(3**D*du + dy == 2**M*dv, 'full payload comparison')
            first = next(i for i, (x, y) in enumerate(zip(words[a], words[b])) if x != y)
            need(v2(dy) == v2(du) == first < M, 'first mismatched parity pays lost precision')
            val, height, common = norm([3**D*du, dy, -2**M*dv], 3)
            return {'h': h, 'rows': nr, 'starts': [a, b], 'D': D, 'M': M,
                    'first_gap_mismatch': first, 'carry_difference_precision': v2(dy),
                    'source_bits': rho.bit_length(), 'equal_start_and_end_depths': True,
                    'full_content_bits': common.bit_length(), 'outside_content_bits': out(common, 3).bit_length(),
                    'primitive_logH': log2(height), 'Phi': flog(val),
                    'Phi_minus_logH_over64': flog(val) - log2(height)/64}
    raise AssertionError('payload comparison not found')

def solve_fraction(matrix, rhs):
    """Small exact rational elimination; no approximate rank decision."""
    n = len(rhs)
    a = [[Fraction(v) for v in row] + [Fraction(rhs[i])] for i, row in enumerate(matrix)]
    for j in range(n):
        pivot = next((i for i in range(j, n) if a[i][j]), None)
        need(pivot is not None, 'unique tested adaptive denominator')
        a[j], a[pivot] = a[pivot], a[j]
        s = a[j][j]
        a[j] = [v/s for v in a[j]]
        for i in range(n):
            if i != j and a[i][j]:
                s = a[i][j]
                a[i] = [v - s*w for v, w in zip(a[i], a[j])]
    return [row[-1] for row in a]

def nonlinear_adaptive(r, d=16):
    m, n = 3*r, 2*r
    L = m + n + 1
    q, z = Fraction(2, 3), Fraction(2**(d + 2), 3**(d + 1))
    defect, f = 0, []
    for i in range(L):
        defect += isqrt(i)
        f.append(q**(i*(i - 1)//2 + defect))
    matrix = [[f[k - j] for j in range(1, n + 1)] for k in range(m + 1, m + n + 1)]
    rhs = [-f[k] for k in range(m + 1, m + n + 1)]
    coeff = [Fraction(1), *solve_fraction(matrix, rhs)]
    conv = [sum((coeff[j]*f[k - j] for j in range(min(k, n) + 1)), Fraction()) for k in range(L)]
    need(all(conv[k] == 0 for k in range(m + 1, m + n + 1)), 'adaptive full cancellation')
    Q = sum((c*z**j for j, c in enumerate(coeff)), Fraction())
    P = sum((conv[k]*z**k for k in range(m + 1)), Fraction())
    scale = lcm((3**d*Q).denominator, P.denominator)
    A, B = int(scale*3**d*Q), int(scale*P)
    common = gcd(A, B)
    A, B = A//common, B//common
    ds = [d + i + isqrt(i) for i in range(L + 1)]
    rows = [(ds[i], 1, ds[i + 1] + 1) for i in range(L)]
    rho, anchors = source(rows, ds)
    PP, C, K = compose(3, rows)
    FF = 3**d*Fraction(C, 3**PP)
    need(FF == sum((f[i]*z**i for i in range(L)), Fraction()), 'nonlinear exact source series')
    value = A*rho + B
    residual = Fraction(scale, common)*(Q*FF - P)
    endpoint = Fraction(scale, common)*Q*Fraction(3**d, 3**PP)*2**K*anchors[-1][2]
    need(Fraction(value) == endpoint - residual, 'adaptive original identity with every denominator')
    need(value != 0 and vf(endpoint) > vf(residual) == v2(value), 'adaptive evaluated nonzero and exact valuation')
    height = max(abs(A), abs(B))
    return {'r': r, 'm': m, 'n': n, 'rows': L, 'source_bits': rho.bit_length(),
            'coefficient_precision': v2(value), 'primitive_coefficient_logH': log2(height),
            'precision_minus_logH': v2(value) - log2(height),
            'clearing_denominator_log2': log2(scale),
            'clearing_outside_denominator_log2': log2(out(scale, 3)),
            'full_content_log2': log2(common), 'source_coefficient_positive': A > 0,
            'constant_positive': B > 0, 'endpoint_precision': vf(endpoint),
            'carry_residual_precision': vf(residual)}

def nonlinear_local_filter(s, d=16):
    a = s*s
    r = (2*s)//5
    need(r >= 1, 'nonempty local Padé degree')
    da = d + a + s
    p = pade(da, 3*r, 2*r)
    L = p['L']
    # Last row needs the next depth, so require a+L before the next square.
    need(L <= 2*s, 'complete affine patch, including terminal depth')
    N = a + L
    ds = [d + i + isqrt(i) for i in range(N + 1)]
    rows = [(ds[i], 1, ds[i + 1] + 1) for i in range(N)]
    rho, anchors = source(rows, ds)
    Pa, Ca, Ka = compose(3, rows[:a])
    g = gcd(p['A'], p['B'])
    Al, Bl = p['A']//g, p['B']//g
    need(Al % 3 == 0 and Bl % 3 != 0, 'local primitive ternary endpoints')
    A, B = Al*3**Pa, Al*Ca + 2**Ka*Bl
    need(gcd(A, B) == 1, 'no uncharged original-source content refund')
    value = A*rho + B
    need(value == 2**Ka*(Al*anchors[a][2] + Bl), 'all incoming carry paid in source pullback')
    need(v2(value) == Ka + p['E'], 'local precision lifted to original source')
    height = max(A, abs(B))
    gamma = log2(3)*Pa - Ka
    return {'s': s, 'a': a, 'local_r': r, 'local_rows': L, 'd_a': da,
            'source_bits': rho.bit_length(), 'prefix_phase': gamma,
            'local_precision': p['E'], 'original_precision': v2(value),
            'primitive_original_logH': log2(height),
            'precision_minus_logH': v2(value) - log2(height),
            'even_zero_local_height_gain_at_most': p['E'] - gamma,
            'full_pullback_content': gcd(A, B)}

def check_groupings(anchors, rows):
    n = len(rows); P, K, u, lam, gam = chain_data(3, anchors, rows); cnt = 0
    for m in range(1, n + 1):
        for mid in combinations(range(1, n), m - 1):
            ends = (0,) + mid + (n,)
            Ys = [compose(3, rows[a:b])[1] for a, b in zip(ends, ends[1:])]
            G = [pow(3, P[-1] - P[b]) * (1 << K[a]) * Y for (a, b), Y in zip(zip(ends, ends[1:]), Ys)]
            val, h, g = norm([pow(3, P[-1]) * u[0], *G, -(1 << K[-1]) * u[-1]], 3)
            lhs = val * out(u[0], 3) * prod(Ys)
            rhs = Fraction(1 << K[-1]) * Fraction(3) ** (sum(vq(Y, 3) for Y in Ys) + vq(u[-1], 3) - vq(g, 3)) * out(g, 3) ** (m + 1)
            need(lhs == rhs, ('G exact', ends))
            core = sum(min(gam[i + 1] + lam[i] for i in range(a, b)) - gam[b] for a, b in zip(ends, ends[1:]))
            theta = sum(flog(Fraction(Y, max(pow(3, P[b] - P[i + 1]) * (1 << (K[i] - K[a])) * rows[i][1] for i in range(a, b))))
                        for (a, b), Y in zip(zip(ends, ends[1:]), Ys))
            Q = core - log2(out(u[0], 3)) + log2(3) * (sum(vq(Y, 3) for Y in Ys) + vq(u[-1], 3) - vq(g, 3)) + (m + 1) * log2(out(g, 3)) - theta
            need(abs(Q - flog(val)) < 1e-6 * max(1, abs(Q)), ('G log form', ends, Q, flog(val)))
            cnt += 1
    return cnt

def control_blocks(q, sign, seed, periods):
    aa, rr = actual(q, sign, seed, row_limit=10**6)
    per = len(rr)
    need(aa[-1][3] == seed, 'cycle closes')
    rows = rr * periods
    anchors = aa[:-1] * periods + [aa[-1]]
    P, K = [0], [0]
    for D, A, k in rows:
        P.append(P[-1] + D); K.append(K[-1] + k)
    n = len(rows); checked = 0
    for a in range(n):
        for b in range(a + 1, n + 1):
            D, Y, k = compose(q, rows[a:b])
            X = q**D * anchors[a][2]; Z = (1 << k) * anchors[b][2]
            need(X + Y == Z, 'block')
            val, h, g = norm([X, Y, -Z], q)
            if Y < 0:
                lhs = val * out(anchors[b][2], q) * (-Y)
                rhs = Fraction(q) ** (D + vq(anchors[a][2], q) + vq(Y, q) - vq(g, q)) * out(g, q)**2
            else:
                lhs = val * out(anchors[a][2], q) * Y
                rhs = Fraction(1 << k) * Fraction(q) ** (vq(anchors[b][2], q) + vq(Y, q) - vq(g, q)) * out(g, q)**2
            need(lhs == rhs, ('identity', q, sign, seed, a, b)); checked += 1
    lam = [k - log2(abs(A)) for D, A, k in rows]
    return {'period_rows': per, 'rows': n, 'blocks_checked': checked, 'K': K[-1],
            'sum_lambda': sum(lam), 'K_over_N_log2N': K[-1] / (n * log2(n + 1)),
            'min_lambda': min(lam), 'depths': sorted({a[1] for a in anchors})}
