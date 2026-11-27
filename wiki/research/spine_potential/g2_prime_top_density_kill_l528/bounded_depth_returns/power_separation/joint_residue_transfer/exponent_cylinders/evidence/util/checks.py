"""Exact finite tests of the exponent-cylinder transfer; no asymptotic claim."""

import importlib.util
import json
import math
from pathlib import Path
from tools import Checker

HERE = Path(__file__).resolve().parent
ROOT = next(
    p
    for p in HERE.parents
    if (p / 'pyproject.toml').is_file() and (p / 'wiki').is_dir()
)
BASE = ROOT / Path(
    'wiki/research/spine_potential/g2_prime_top_density_kill_l528/bounded_depth_returns'
)
checks = Checker(quiet=True)


def need(ok, why):
    if not checks.check(why, bool(ok)):
        raise ValueError(why)


def v2(x):
    need(x != 0, 'valuation nonzero')
    return (abs(x) & -abs(x)).bit_length() - 1


def data(w, p=3, sign=1):
    t = o = e = 0
    for d in w:
        e = p**d * e + sign * 2 ** (t + d)
        t, o = t + d + 1, o + d
    return t, o, e


def dlog(y, k, p=3):
    need(k >= 3, 'log precision')
    if (p == 3 and y % 8 not in (1, 3)) or (p == 5 and y % 4 != 1):
        return None
    n = 0
    for i in range(k - 2):
        m = 1 << (i + 3)
        if pow(p, n, m) != y % m:
            n += 1 << i
    return n if pow(p, n, 1 << k) == y % (1 << k) else None


def cylinder(w, p=3, sign=1):
    t, o, e = data(w, p, sign)
    return (-e * pow(p, -o, 1 << t)) % (1 << t)


def zlog(w):
    t = data(w)[0]
    m = 1 << (t + 1)
    n = dlog((22 * cylinder(w) + 7) * pow(7, -1, m) % m, t + 1)
    need(n is not None, 'Z logarithm exists')
    period = 1 << (t - 1)
    least = n + ((5 - n) * pow(period, -1, 15) % 15) * period
    need(least > 0 and least % 15 == 5, 'admissible ordinary exponent')
    return least, period, n


def zres(n, k):
    m = 1 << (k + 1)
    return (7 * (pow(3, n, m) - 1) // 2 * pow(11, -1, 1 << k)) % (1 << k)


def replay_res(z, w, precision, p=3, sign=1):
    for d in w:
        need(precision >= d + 1 and z % (1 << (d + 1)) == 1 << d, 'literal departure')
        z = (p**d * z + sign * 2**d) // 2 ** (d + 1)
        precision -= d + 1
        z %= 1 << precision
    return z, precision


def departures(z, cap=100, p=3, sign=1):
    w = []
    while z >= 4 and v2(z) in (2, 3) and len(w) < cap:
        d = v2(z)
        w.append(d)
        z = (p**d * z + sign * 2**d) // 2 ** (d + 1)
    return tuple(w), z


def run():
    out = {}
    # Independent exhaustive discrete logs, including subgroup rejection.
    for p in (3, 5):
        for k in range(3, 12):
            powers = {pow(p, n, 1 << k): n for n in range(1 << (k - 2))}
            need(len(powers) == 1 << (k - 2), 'exact power order')
            for y in range(1, 1 << k, 2):
                need(dlog(y, k, p) == powers.get(y), 'exhaustive logarithm')
    out['logarithms'] = 'bases 3 and 5, every odd residue through modulus 2^11'

    # Both initial depths; exact least-exponent lifting and guarded endpoint.
    stack = [((2,), None, 0, None), ((3,), None, 0, None)]
    best = {}
    frontier = {}
    accepted_frontier = {}
    worst_stall = (0, None)
    centre_checks = 0
    while stack:
        w, parent, stall, stall_start = stack.pop()
        t = data(w)[0]
        least, period, n = zlog(w)
        y, k = replay_res(zres(least, t + 8), w, t + 8)
        if parent is not None:
            old, dyadic_period = parent
            old_period = 15 * dyadic_period
            need(
                least >= old and (least - old) % old_period == 0,
                'nondecreasing CRT least lift',
            )
            lift = (least - old) // old_period
            need(0 <= lift < 2 ** (w[-1] + 1), 'correct digit range')
            if lift == 0:
                stall += w[-1] + 1
                if stall_start is None:
                    stall_start = len(w) - 1
            else:
                stall, stall_start = 0, None
        if stall > worst_stall[0]:
            worst_stall = (
                stall,
                dict(N=least, word=''.join(map(str, w)), T=t, stalled_from=stall_start),
            )
        if t not in best or least < best[t]['N']:
            best[t] = dict(
                T=t,
                N=least,
                word=''.join(map(str, w)),
                endpoint_v2=v2(y) if y else '>=8',
            )
        for threshold in range(t - w[-1], t + 1):
            if threshold not in frontier or least < frontier[threshold]['N']:
                frontier[threshold] = dict(
                    L=threshold, N=least, T=t, word=''.join(map(str, w))
                )
        # A switch from the last depth to the other fixed centre.
        tt, oo, ee = data(w)
        q, e = (1, 4) if w[-1] == 3 else (11, 8)
        yy = q * (-7 * 3**oo + 22 * ee) + 22 * e * 2**tt
        need(
            yy % 2 == 1 and yy % 9 == 0 and yy % 27 != 0,
            'exact target nine-factor at switch',
        )
        need(q * 3**oo <= yy // 9 <= 9 * q * 3**oo, 'full accumulated height retained')
        centre_checks += 1
        for e in (2, 3):
            wg = w + (e,)
            ng, pg, _ = zlog(wg)
            yg, _ = replay_res(zres(ng, t + e + 9), w, t + e + 9)
            need(v2(yg) == e, 'literal terminal guard via appended departure')
            need(
                ng % period == n and pg == period * 2 ** (e + 1),
                'guarded exponent modulus',
            )
            for threshold in range(t - w[-1], t + 1):
                if (
                    threshold not in accepted_frontier
                    or ng < accepted_frontier[threshold]['N']
                ):
                    accepted_frontier[threshold] = dict(
                        L=threshold, N=ng, T=t, word=''.join(map(str, w)), endpoint=e
                    )
        if t + 3 <= 42:
            stack.append((w + (2,), (least, period), stall, stall_start))
        if t + 4 <= 42:
            stack.append((w + (3,), (least, period), stall, stall_start))
    out['both_depth_census'] = list(best[k] for k in sorted(best))
    out['longest_zero_lift_in_census'] = worst_stall
    out['frontier_minima'] = [frontier[k] for k in sorted(frontier) if k <= 39]
    out['accepted_frontier_minima'] = [
        accepted_frontier[k] for k in sorted(accepted_frontier) if k <= 39
    ]
    out['centre_switch_cases'] = centre_checks

    # Fixed original roots: every literal cut retains the same ordinary exponent.
    roots = []
    for a, w in ((40806, (3, 2, 3, 2)), (1778076, (2, 2, 3, 2, 2, 3, 2))):
        N = 3 * a + 2
        T = data(w)[0]
        z = zres(N, T + 12)
        y, k = replay_res(z, w, T + 12)
        endpoint = v2(y)
        need(endpoint in (2, 3), 'accepted final anchor')
        rows = []
        for j in range(1, len(w) + 1):
            n, p, _ = zlog(w[:j])
            need((N - n) % p == 0, 'same exponent at every cut')
            rows.append(dict(T=data(w[:j])[0], least_N=n, period=p))
        roots.append(dict(a=a, N=N, accepted_T=T, endpoint=endpoint, cuts=rows))
    out['fixed_roots'] = roots

    # A negative-map cycle in an exact-power family z_N=(3^N-1)/2.
    # z_2=4 has the literal cycle 4 -> 4, i.e. 5 -> 7 -> 10 -> 5 in n.
    cycle = []
    for length in (1, 2, 5, 20):
        w = (2,) * length
        t = data(w, 3, -1)[0]
        xi = cylinder(w, 3, -1)
        n = dlog(2 * xi + 1, t + 1)
        need(n == 2, 'fixed ordinary exponent survives negative cycle')
        y, _ = replay_res(4, w, t + 8, 3, -1)
        need(y == 4, 'literal negative-map fixed point')
        cycle.append(dict(T=t, N=n))
    out['negative_cycle'] = cycle

    # Literal five-map control: z=3n+1, n=(z-1)/3.  Log_5(n) is defined.
    z = 14743768
    w = (3, 3, 2, 2, 2, 3)
    t = data(w, 5)[0]
    end, _ = replay_res(z, w, t + 100, 5)
    need(end == 214550063188 and z % 3 == end % 3 == 1, 'literal quinary prefix')
    control = []
    for k in (24, 48, 96):
        n = dlog((z - 1) // 3, k, 5)
        need(n is not None, 'five-map exponent control')
        control.append(dict(k=k, exponent_residue=n))
    out['quinary_literal'] = dict(
        source=z, word='332223', end=end, log_residues=control
    )
    qbest = (0, None)
    for N in range(1, 513):
        ww, yy = departures(3 * 5**N + 1, p=5)
        if ww and data(ww, 5)[0] > qbest[0]:
            qbest = (
                data(ww, 5)[0],
                dict(N=N, word=''.join(map(str, ww)), exit_v2=v2(yy)),
            )
    out['quinary_power_first_test'] = qbest

    # Nonpowers: log transfer still exists, but the exponent is only 2-adic.
    fake = []
    for label in ('weak_fake', 'strong_fake'):
        row = json.loads(
            (BASE / f'terminal_bank/evidence/assets/{label}.json').read_text()
        )
        U = int(row['U_hex'], 16)
        logs = [dict(k=k, nu=dlog(U, k)) for k in (32, 64, 128, 256)]
        need(
            all(row['nu'] is not None for row in logs), 'each nonpower logarithm exists'
        )
        need(U > 3 and U % 22 == 1, 'ordinary nonpower source')
        need(
            U % 3 != 0 if label == 'weak_fake' else U % 3 == 0 and U % 9 != 0,
            'nonpower three-valuation',
        )
        fake.append(dict(name=label, logs=logs))
    out['nonpower_controls'] = fake

    # Analytic inverse coding in exponent coordinates, with exact contraction.
    klog = 50
    mm = 1 << klog
    analytic = []
    for d in (2, 3):
        alpha, beta, den = (56, 81, 63) if d == 2 else (112, 99, 189)
        values = {}
        for N in range(0, 64, 2):
            target = (alpha * pow(3, N, mm) - beta) * pow(den, -1, mm) % mm
            nu = dlog(target, klog)
            need(nu is not None, 'inverse analytic branch defined')
            zz = zres(nu, klog - 1)
            gi = (
                2**d
                * (2 * zres(N, klog - 1) - 1)
                * pow(3, -d, 1 << (klog - 1))
                % (1 << (klog - 1))
            )
            need(zz == gi, 'analytic inverse equals literal inverse modulo precision')
            need(v2(nu) == d - 1, 'analytic branch has correct source depth')
            for M, nuM in values.items():
                need(v2(nu - nuM) == d + 1 + v2(N - M), 'exact exponent contraction')
            values[N] = nu
        analytic.append(
            dict(d=d, alpha=alpha, beta=beta, denominator=den, input_count=len(values))
        )
    out['analytic_inverse_first_test'] = analytic

    # Periodic endpoints: pay v2(C) and v2(o); keep each original n,C fixed.
    spec = importlib.util.spec_from_file_location(
        'period_cuts',
        BASE / 'power_separation/joint_residue_transfer/evidence/util/cuts.py',
    )
    cu = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cu)
    periods = []
    fixtures = (
        ((2, 3), 58, 68),
        ((2, 3), 59, 76),
        ((2, 2, 3), 151, 268),
        ((2, 2, 3), 149, 352),
        ((2, 2, 3), 213, 940),
        ((2, 3, 3), 33, 2512),
        ((2, 3, 3), 37, 2044),
    )
    for u, n, C in fixtures:
        got = cu.periodic_fixture(u, n, C)
        need(got is not None, 'literal periodic first-boundary guard')
        row, z = got
        w = tuple(map(int, row['future_word']))
        rows = []
        for j in range(len(w) + 1):
            pref = w[:j]
            y = z
            for d in pref:
                y = (3**d * y + 2**d) // 2 ** (d + 1)
            e = v2(y)
            wg = pref + (e,)
            T = data(wg)[0]
            s = v2(C)
            k = T - s
            if k < 2:
                rows.append(dict(T=data(pref)[0], guard=e, exponent_bits=0))
                continue
            mod = 1 << T
            value = (row['Q'] * cylinder(wg) + row['E_u']) % mod
            need(value % 2**s == 0, 'periodic coefficient divisibility')
            target = (value // 2**s * pow(C // 2**s, -1, 1 << k)) % (1 << k)
            ell = (target - 1) // 2 if k == 2 else dlog(target, k)
            need(ell is not None, 'periodic endpoint lies in power subgroup')
            h = max(1, k - 2)
            g = math.gcd(row['o'], 1 << h)
            need(ell % g == 0, 'periodic logarithm solvable')
            pp = (1 << h) // g
            residue = (ell // g * pow(row['o'] // g, -1, pp)) % pp if pp > 1 else 0
            need(
                (n - residue) % pp == 0, 'same original periodic exponent at every cut'
            )
            rows.append(
                dict(
                    T=data(pref)[0],
                    guard=e,
                    exponent_bits=pp.bit_length() - 1,
                    residue=residue,
                )
            )
        periods.append(
            dict(
                period=row['period'],
                n=n,
                C=C,
                t=row['t'],
                o=row['o'],
                accepted=row['future_word'],
                cuts=rows,
            )
        )
    out['periodic_fixtures'] = periods

    return out
