"""Exact first tests of the two-particle proposal; no cycle exclusion."""
from collections import Counter
from fractions import Fraction as F
from math import gcd, lcm, log2
from pathlib import Path
import json
import sys
ROOT = next((p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()))
BASE = ROOT / 'wiki/research/g0_cycles/uniform_gcd_cycle_exclusion/changing_height/sum_fold_complement/full_return'
EVENT = BASE / 'word_event_constraints/evidence/util'
WORD = BASE / 'valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/compensated_words/word_transport/evidence/util'
sys.path[:0] = [str(EVENT), str(WORD), str(BASE / 'ordinary_phase_charge/evidence/util')]
from dense_transport_completion import make, signed_dp
from residue_switches import halves
from global_block_probe import signed_num, period, literal_word, rational_source
import pair_maximum as pm
import local_paths as lp
from local_paths import need

def cycle(word, flags, H):
    _, S, W = rational_source(H, word, flags)
    B = 1 << H
    return (S, W, B, B + 1, B - 1, len(word), sum(word))

def val(n, p=2):
    n = abs(n)
    need(n, 'n')
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a

def floor_sum(n, m, a, b):
    """Sum floor((a*j+b)/m), 0<=j<n, for signed a,b, positive m."""
    result = 0
    while True:
        qa, a = divmod(a, m)
        qb, b = divmod(b, m)
        result += qa * n * (n - 1) // 2 + qb * n
        top = a * n + b
        if top < m:
            return result
        n, b, m, a = (top // m, top % m, a, m)

def count_states(nu, r3, scale, delta, B, X, Y):
    """Exact relaxed lattice count in a P dyadic bin and YP<XQ, YQ<XP.

    v2(P)=nu, v3(Q)=r3, Q odd and Q=-BP mod delta. This is a
    superset: it does not impose gcd(P,delta)=1 or future itinerary.
    """
    need(X > Y > 0 and gcd(delta, 6) == 1, 'X > Y > 0 and gcd(delta, 6) == 1')
    L, U, two = (1 << scale, 1 << scale + 1, 1 << nu)
    lo = max(0, (L - two + 2 * two - 1) // (2 * two))
    hi = (U - 1 - two) // (2 * two)
    n = max(0, hi - lo + 1)
    if not n:
        return 0
    p0, step = (two * (2 * lo + 1), 2 * two)

    def divisible(b):
        coef = -B * pow(b, -1, delta) % delta if delta > 1 else 0
        c, e, mod = (b * coef, b * delta, 2 * b * delta)
        au, bu = ((X - Y * c) * step, (X - Y * c) * p0 - Y * e - 1)
        al, bl = ((Y - X * c) * step, (Y - X * c) * p0 - X * e)
        return floor_sum(n, Y * mod, au, bu) - floor_sum(n, X * mod, al, bl)
    return divisible(3 ** r3) - divisible(3 ** (r3 + 1))

def selfcheck_counts():
    for n in range(12):
        for m in range(1, 9):
            for a in range(-8, 10):
                for b in (-12, -1, 0, 3, 15):
                    need(floor_sum(n, m, a, b) == sum(((a * j + b) // m for j in range(n))), 'floor_sum(n, m, a, b) == sum(((a * j + b) // m for j in range(n)))')
    for delta in (1, 5, 7, 17):
        for nu in (1, 2, 3):
            for r3 in (1, 2):
                for sc in (3, 4, 5):
                    for X, Y in ((3, 2), (17, 15)):
                        expected = sum((val(p) == nu and val(q, 3) == r3 and q % 2 and ((q + 8 * p) % delta == 0) and (Y * p < X * q) and (Y * q < X * p) for p in range(1 << sc, 1 << sc + 1) for q in range(1, X * (1 << sc + 1) // Y + 1)))
                        need(count_states(nu, r3, sc, delta, 8, X, Y) == expected, 'count_states(nu, r3, sc, delta, 8, X, Y) == expected')

def coords(pairs, H):
    B, C, c = (1 << H, (1 << H) + 1, (1 << H) - 1)
    ds = [F(l + B * s, C).denominator for l, s in pairs]
    dd = [F(l - B * s, c).denominator for l, s in pairs]
    delta = lcm(*(u * v for u, v in zip(ds, dd)))
    P, Q = ([], [])
    for l, s in pairs:
        T = l - s
        need(delta % F(T, B * B - 1).denominator == 0, 'delta % F(T, B * B - 1).denominator == 0')
        p = F(delta * B * T, B * B - 1)
        q = delta * s - p / B
        need(p.denominator == q.denominator == 1, 'p.denominator == q.denominator == 1')
        p, q = (int(p), int(q))
        need(q % 2 and val(p) >= H + 1 and ((q + B * p) % delta == 0), 'q % 2 and val(p) >= H + 1 and ((q + B * p) % delta == 0)')
        P.append(p)
        Q.append(q)
    return (P, Q, delta, ds, dd)

def validate(pairs, H, word, flags, f=1, closed=False):
    P, Q, delta, ds, dd = coords(pairs, H)
    k = delta * f
    rows = []
    for i, e in enumerate(word):
        j = (i + 1) % len(P)
        p, q = (P[i], Q[i])
        u, v = (val(p), val(3 * q + k))
        fl = i in flags
        need(min(u, v) == e and (v > u) == fl and (abs(u - v) >= H + 1), 'min(u, v) == e and (v > u) == fl and (abs(u - v) >= H + 1)')
        nxt = ((3 * q + k) // (1 << e), 3 * p // (1 << e)) if fl else (3 * p // (1 << e), (3 * q + k) // (1 << e))
        need(nxt == (P[j], Q[j]), 'nxt == (P[j], Q[j])')
        if fl:
            rows.append(dict(i=i, P=P[j], Q=Q[j], nu=val(P[j]), r3=val(Q[j], 3), scale=P[j].bit_length() - 1, v=v, alpha=e, O=(3 * q + k) // (1 << v), runner=q))
    if closed:
        need(len(set(ds)) == len(set(dd)) == 1 and gcd(delta, 6) == 1, 'len(set(ds)) == len(set(dd)) == 1 and gcd(delta, 6) == 1')
    return dict(H=H, delta=delta, ds=sorted(set(ds)), d=sorted(set(dd)), k=k, closed=closed, P=P, Q=Q, flips=rows, min_Q_over_k=str(F(min(Q), k)), max_Q_over_k=str(F(max(Q), k)), all_positive=all((x > 0 for x in P + Q)))

def complete(name, word, flags, H, f=None):
    S, W, B, C, c, t, a = cycle(word, flags, H)
    raw = [((s + w) / 2, (s - w) / (2 * B)) for s, w in zip(S, W)]
    if f is None:
        f = lcm(*(x.denominator for pair in raw for x in pair))
    pairs = [tuple((int(f * x) if (f * x).denominator == 1 else f * x for x in pair)) for pair in raw]
    need(all((isinstance(x, int) and x > 0 and x % 2 for pair in pairs for x in pair)), 'all((isinstance(x, int) and x > 0 and x % 2 for pair in pairs for x in pair))')
    z = validate(pairs, H, word, flags, f, True)
    X, Y = (1 << a, 3 ** t)
    need(all((Y * p < X * q and Y * q < X * p for p, q in zip(z['P'], z['Q']))), "all((Y * p < X * q and Y * q < X * p for p, q in zip(z['P'], z['Q'])))")
    pop = Counter(((r['nu'], r['r3'], r['scale']) for r in z['flips']))
    bins = []
    for (nu, r3, sc), num in pop.items():
        count = count_states(nu, r3, sc, z['delta'], B, X, Y)
        need(count >= num, 'count >= num')
        bins.append(dict(nu=nu, r3=r3, scale=sc, population=num, count=count, count_bits=count.bit_length(), ratio_log2=log2(num) - log2(count)))
    J = set()
    loud = True
    for i in range(t):
        if loud:
            J.add(i)
        if i in flags:
            loud = not loud
    need(not loud, 'not loud')
    nj = nc = 0
    prefix = 0
    for i, e in enumerate(word):
        term = 3 ** (t - 1 - i) * (1 << prefix)
        if i in J:
            nj += term
        else:
            nc += term
        prefix += e
    P, Q, k = (z['P'][0], z['Q'][0], z['k'])
    need(X * P == Y * Q + k * nj and X * Q == Y * P + k * nc, 'X * P == Y * Q + k * nj and X * Q == Y * P + k * nc')
    need(Q * (X * X - Y * Y) == k * (Y * nj + X * nc), 'Q * (X * X - Y * Y) == k * (Y * nj + X * nc)')
    for i in range(t):
        j = (i + 1) % t
        p, q, pn, qn = (z['P'][i], z['Q'][i], z['P'][j], z['Q'][j])
        energy = F(pn * qn, (pn + qn) ** 2) / F(p * q, (p + q) ** 2)
        charge = F(3 * q + k, 3 * q) / F(3 * (p + q) + k, 3 * (p + q)) ** 2
        need(energy == charge, 'energy == charge')
    fl = sorted(flags)
    for j, i in enumerate(fl):
        nex = fl[(j + 1) % len(fl)]
        mid = [(i + r) % t for r in range(1, (nex - i) % t)]
        v = val(3 * z['Q'][i] + k)
        need(v == word[i] + sum((word[r] for r in mid)) + word[nex], 'v == word[i] + sum((word[r] for r in mid)) + word[nex]')
    z.update(name=name, t=t, a=a, f=f, word=word, flags=fl, bins=bins, peak_population=max(pop.values()), best_ratio=max((x['ratio_log2'] for x in bins)))
    return z

def local_tests():
    result = []
    spec = [('H40_contract', [2, 3, 1, 2, 41], False), ('H40_positive', [2, 3, 1, 2, 41], True)]
    n = 2
    while 3 ** n < 1 << n + 40:
        n += 1
    spec.append(('H40_expanding', [1] * (n - 1) + [41], False))
    for name, word, pos in spec:
        row = pm.local_terminal(40, word, -1, positive_endpoint=pos)
        for j in (0, 1):
            pairs = [state['pairs'][j] for state in row['states']]
            flags = {len(word) - 1} if j == 1 else set()
            z = validate(pairs, 40, word, flags)
            z.update(name=f'{name}_row{j}', word=word, flags=sorted(flags))
            result.append(z)
    row = pm.local_terminal(37, [2, 3, 1, 2, 38], -1, 616318177)
    for j in (0, 1):
        pairs = [s['pairs'][j] for s in row['states']]
        z = validate(pairs, 37, [2, 3, 1, 2, 38], {4} if j else set())
        z.update(name=f'H37_row{j}')
        result.append(z)
    row = lp.adjacent_flags(40)
    z = validate(row['pairs'], 40, row['word'], set(row['flags']))
    z.update(name='H40_adjacent')
    result.append(z)
    H = 37
    B = 1 << H
    delta = 1777
    d = 616318177
    for parameter in (0, 1, 19):
        Z = 2418019545689862679737750277 + parameter * delta * 9 * (1 << 77)
        zz = [(4 * Z - delta) // 3, Z, (3 * Z + delta) // (1 << 38)]
        ww = [-25098111511272489809, -18823583633608446901, 205439395]
        pairs = [(((B + 1) // delta * u + (B - 1) // d * v) // 2, ((B + 1) // delta * u - (B - 1) // d * v) // (2 * B)) for u, v in zip(zz, ww)]
        z = validate(pairs, H, [2, 38], {1})
        z.update(name=f'L2015_parameter{parameter}')
        result.append(z)
    return result

def lifted_two_flips():
    """A whole arithmetic ray of local ordinary two-flip windows.

    Both reduced denominators, valuations and 3-adic post-flip tags stay
    fixed. The two-run harmonic mass tends to zero. There is no closure.
    """
    H = 40
    B = 1 << H
    C = B + 1
    base = lp.adjacent_flags(H)
    word = base['word']
    flags = set(base['flags'])
    states = base['pairs']
    basecheck = validate(states, H, word, flags)
    delta = basecheck['delta']
    stride = C * 3 ** 7 * (1 << 3 * H + 5)
    rows = []
    previous = None
    for parameter in (0, 1, 2, 1024, 1 << 40):
        prefix = 0
        pairs = []
        for i, (l, s) in enumerate(states):
            increment = parameter * stride * 3 ** i // (1 << prefix)
            pairs.append((l + increment // 2, s + increment // (2 * B)))
            if i < len(word):
                prefix += word[i]
        check = validate(pairs, H, word, flags)
        need(check['delta'] == delta and check['ds'] == basecheck['ds'] and (check['d'] == basecheck['d']), "check['delta'] == delta and check['ds'] == basecheck['ds'] and (check['d'] == basecheck['d'])")
        for row, old in zip(check['flips'], basecheck['flips']):
            need((row['nu'], row['r3'], row['v']) == (old['nu'], old['r3'], old['v']), "(row['nu'], row['r3'], row['v']) == (old['nu'], old['r3'], old['v'])")
        mass = sum((F(delta, 3 * q) for q in check['Q'][:-1]), F(0))
        if previous is not None:
            need(mass < previous, 'mass < previous')
        previous = mass
        band = all((p < 2 * q and q < 2 * p for p, q in zip(check['P'], check['Q'])))
        rows.append(dict(parameter=parameter, P=check['P'], Q=check['Q'], tags=[(r['nu'], r['r3'], r['v']) for r in check['flips']], harmonic_upper=str(mass), band_half_ratio=band, min_Q_over_delta=check['min_Q_over_k']))
    need(all((r['band_half_ratio'] for r in rows[1:])), "all((r['band_half_ratio'] for r in rows[1:]))")
    return dict(H=H, delta=delta, ds=basecheck['ds'], d=basecheck['d'], stride_S0=stride, word=word, flags=sorted(flags), base_pairs=states, rows=rows, scope='finite ordinary windows, no closed source or prescribed full clocks')

def auxiliary_controls():
    exchange = BASE / 'valuation_order/full_conductor/source_transport/repeated_rows/joint_clocks/exchange_families/evidence/util'
    sys.path.insert(0, str(exchange))
    from one_defect import fixed_denominator_certificate, changed_map_controls
    h49 = fixed_denominator_certificate(49, 4432676798593)
    need((h49['core_pairs'], h49['core_pairs_cut_by_size'], h49['cylinders']) == (507, 490, 1067), "(h49['core_pairs'], h49['core_pairs_cut_by_size'], h49['cylinders']) == (507, 490, 1067)")
    need(not h49['events'], "not h49['events']")
    resets = [pm.common_reset(H) for H in (5, 11, 17, 23, 29, 35)]
    need(all((r['loss'] >= 2 for r in resets)), "all((r['loss'] >= 2 for r in resets))")
    b31, t31, a31 = 1 << 31, 11545611, 23091106
    guards = (gcd(b31+1, pow(2, a31, b31+1)-pow(3, t31, b31+1)),
              gcd(b31-1, pow(2, a31, b31-1)+pow(3, t31, b31-1)))
    need(guards == (1, b31-1), 'H31 remains difference-only outside the sum guard')
    return dict(H49=h49, H31_guards=guards, native=changed_map_controls(), resets=[{k: r[k] for k in ('H', 'loss')} for r in resets])

def flag_surgery(source):
    """First test of two endpoint flag toggles on one entire ordinary word.

    This changes no exponent, forcing or unsigned numerator. It tests the
    complete signed modulus, every inverse phase and the original rank.
    """
    from itertools import combinations
    H, word, flags, f = (source['H'], source['word'], set(source['flags']), source['f'])
    B, C, c = (1 << H, (1 << H) + 1, (1 << H) - 1)
    delta = source['delta']
    t = len(word)
    X, Y = (1 << sum(word), 3 ** t)
    M = X + Y
    sums = [C * (p + q) // delta for p, q in zip(source['P'], source['Q'])]
    need(all((C * (p + q) % delta == 0 for p, q in zip(source['P'], source['Q']))), "all((C * (p + q) % delta == 0 for p, q in zip(source['P'], source['Q'])))")
    K0 = signed_num(word, flags)
    qM = M // gcd(M, f * c)
    need(K0 % qM == 0, 'K0 % qM == 0')
    weights = []
    prefix = 0
    loud = True
    for i, e in enumerate(word):
        weights.append((1 if loud else -1) * 3 ** (t - 1 - i) * (1 << prefix))
        if i in flags:
            loud = not loud
        prefix += e
    cumulative = [0]
    for w in weights:
        cumulative.append(cumulative[-1] + w)

    def rank(fs, K):
        W = f * c * K // M
        W0 = W
        pairs = []
        for i, e in enumerate(word):
            l, lr = divmod(sums[i] + W, 2)
            s, sr = divmod(sums[i] - W, 2 * B)
            need(lr == sr == 0 and l > 0 and (s > 0) and l % 2 and s % 2, 'lr == sr == 0 and l > 0 and (s > 0) and l % 2 and s % 2')
            pairs.append((l, s))
            raw = (-1 if i in fs else 1) * (3 * W - f * c)
            W, rem = divmod(raw, 1 << e)
            need(rem == 0, 'rem == 0')
        need(W == W0, 'W == W0')
        for i, pair in enumerate(pairs):
            lp.check_step(pair, pairs[(i + 1) % t], word[i], H, i in fs, f)
        per = period(literal_word(H, word, fs))
        return ((per, max((x for pair in pairs for x in pair))), min((x for pair in pairs for x in pair)))
    old, _ = rank(flags, K0)
    counts = dict(tested=0, integral=0, lower=0)
    best = None
    for i, j in combinations([i for i, e in enumerate(word) if e > H], 2):
        newflags = flags ^ {i, j}
        K = signed_num(word, newflags)
        T = cumulative[j + 1] - cumulative[i + 1]
        need(K - K0 == -2 * T, 'K - K0 == -2 * T')
        need((K % qM == 0) == (T % qM == 0), '(K % qM == 0) == (T % qM == 0)')
        counts['tested'] += 1
        if K % qM:
            continue
        rr, minimum = rank(newflags, K)
        counts['integral'] += 1
        if 1 < rr[0] and rr < old:
            counts['lower'] += 1
            if best is None or rr < tuple(best['rank']):
                best = dict(toggles=[i, j], flags=sorted(newflags), rank=rr, minimum=minimum, max_floor=rr[1] // f, min_floor=minimum // f, T=T)
    return dict(name=source['name'], counts=counts, old_rank=old, qM=qM, best=best, scope='same-clock and same-forcing complete control; no universal selector')

def run():
    selfcheck_counts()
    order = []
    for j in range(24):
        order += ['G'] + ['N'] * (3 if j % 3 == 0 else 4)
    a, b = make(order)
    _, flags = signed_dp(a + b, 4, 5, 21)
    original_flags = set(flags)
    asset = WORD.parents[2] / 'evidence/assets/complete_sources.json'
    item = next((x for x in json.loads(asset.read_text()) if x['name'] == 'active_sum_and_difference'))
    sources = []
    for mask, name in ((0, 'L2373_21_flags'), (183, 'L2379_mask183')):
        a, b, fs = halves(mask, original_flags)
        sources.append(complete(name, a + b, fs, 4, item['forcing']))
    g = [6, 6, 11, 6, 4, 2, 7, 9, 3, 5, 11]
    sources.append(complete('H8_mixed', g + g, {2, 7, 10, 18, 21}, 8))
    locals_ = local_tests()
    ray = lifted_two_flips()
    auxiliary = auxiliary_controls()
    surgery = [flag_surgery(z) for z in sources]
    out = dict(sources=sources, local=locals_, ray=ray, auxiliary=auxiliary, surgery=surgery, native_controls=lp.controls())
    return out
