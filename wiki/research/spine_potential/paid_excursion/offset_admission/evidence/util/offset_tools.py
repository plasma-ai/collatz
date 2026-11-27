"""Exact tests for the offset product identity and its arithmetic controls."""

import sys
from fractions import Fraction as F

sys.set_int_max_str_digits(0)


def check(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def native(m, horizon, a=3):
    xs, lambdas = ([m], [F(1)])
    for _ in range(horizon):
        e = xs[-1] % 2
        xs.append((a * xs[-1] + 1) // 2 if e else xs[-1] // 2)
        lambdas.append(lambdas[-1] * F(a if e else 1, 2))
    return (xs, lambdas)


def product_test(m, horizon, a=3):
    xs, lam = native(m, horizon, a)
    shift = F(1, a - 2)
    s = F(a, 2 * (a - 1) * (a - 2))
    delta = F(1, 2 * (a - 1))
    gamma = (xs[-1] + shift + 1) / lam[-1]
    ts = [gamma * q - x - shift for x, q in zip(xs, lam)]
    check(all((t > 0 for t in ts)), 'positive terminal tail')
    top = max(ts)
    rho = (top + s) / (top + s - delta)
    accumulated = F(1)
    for u in range(horizon):
        e = xs[u] % 2
        check(
            ts[u + 1] == (a * ts[u] / 2 if e else (ts[u] - shift) / 2),
            'native recurrence',
        )
        factor = (ts[u] + s) / (ts[u] + s - delta)
        check(
            lam[u + 1] / lam[u] * (ts[u] + s) / (ts[u + 1] + s) == factor,
            'branch independent factor',
        )
        check(factor >= rho, 'uniform growth factor')
        accumulated *= factor
    check(
        lam[-1] == (ts[-1] + s) / (ts[0] + s) * accumulated, 'complete endpoint product'
    )
    sigma = next((u for u, q in enumerate(lam) if q < 1), None)
    return {
        'm': m,
        'H': horizon,
        'multiplier': a,
        'first_dip_in_record': sigma,
        'terminal_t': str(ts[-1]),
        'max_t': str(top),
        'checks': horizon,
        'source_reset': False,
    }


def residue(word):
    r, x, p = (0, 0, 1)
    for n, e in enumerate(word):
        bit = (e - x) % 2
        r += bit << n
        x += bit * p
        x = (3 * x + 1) // 2 if e else x // 2
        p *= 3 if e else 1
    return r


def long_drop(n):
    tau = F(32, 179)
    peak_t = (1 << n) - 1 + (1 << n) * tau
    initial_t = peak_t / F(3, 2) ** (2 * n)
    minimum_after_drop = F(9, 8) ** n
    check(minimum_after_drop >= 1, 'coefficient survivor word')
    ratio = F(1, 1 << n) * F(3, 2) ** 5
    tail_evens_below = 0
    while ratio <= 2:
        tail_evens_below += 1
        ratio *= F(243, 64)
    total = n + tail_evens_below
    periods = tail_evens_below + 2
    word = [1] * (2 * n) + [0] * n + ([1] * 5 + [0]) * periods
    m = residue(word)
    xs, lam = native(m, len(word))
    check([x % 2 for x in xs[:-1]] == word, 'finite original admission')
    check(len(set(xs)) == len(xs), 'distinct finite original states')
    check(all((q >= 1 for q in lam)), 'finite live original record')
    gamma = F(m + 1) + initial_t
    finite_t = [gamma * q - x - 1 for x, q in zip(xs, lam)]
    check(finite_t[2 * n] == peak_t and finite_t[-1] == tau, 'full endpoint mass')
    return {
        'n': n,
        'peak_t': str(peak_t),
        'low_coefficient_even_count': total,
        'ratio_t_to_count': str(peak_t / total),
        'm': m,
        'horizon': len(word),
        'terminal_t': str(tau),
        'scope': 'infinite formal word; finite original admitted through horizon',
    }


def boundaries():
    xs, lam = native(62, 7)
    lo = max((F(x + 1) / q for x, q in zip(xs, lam)))
    hi = min((F(2 * x + 5, 2) / q for x, q in zip(xs, lam)))
    check(lo < hi, 'even original finite bounded-offset cylinder')
    gamma = (lo + hi) / 2
    ts = [gamma * q - x - 1 for x, q in zip(xs, lam)]
    check(all((0 < t < F(3, 2) for t in ts)), 'finite bounded offsets')
    check(lam[1] == F(1, 2), 'original dip')
    periodic_t = F(32, 179)
    preperiodic_t = F(2, 3) * periodic_t
    check(3 * preperiodic_t / 2 == periodic_t, 'preperiodic counterexample')
    check(preperiodic_t < periodic_t, 'not periodic from time zero')
    return {
        'm': 62,
        'horizon': 7,
        'gamma': str(gamma),
        't_values': list(map(str, ts)),
        'sigma': 1,
        'live_Pi': 0,
        'preperiodic_t': str(preperiodic_t),
        'preperiodic_source': str(-1 - preperiodic_t),
    }


def symbolic_tests():
    t = F(1, 4)
    critical = []
    for n in range(64):
        check(t.denominator == 2 ** (n + 2), 'critical denominator doubles')
        check(0 < t < F(3, 2) and t != 1, 'critical orbit avoids boundaries')
        critical.append(str(t))
        t = 3 * t / 2 if t < 1 else (t - 1) / 2
    full_branches = []
    for k in (5, 6, 7):
        left, right = (F(2, 3) ** k, F(2, 3) ** (k - 1))
        slope = F(3**k, 2 ** (k + 1))
        check(0 < left < right < F(1, 4), 'full branch domain')
        check(slope * left - F(1, 2) == 0, 'left endpoint')
        check(slope * right - F(1, 2) == F(1, 4), 'right endpoint')
        full_branches.append({'k': k, 'left': str(left), 'right': str(right)})
    return {'postcritical_points': critical, 'full_branches': full_branches}


def run():
    cases = [(m, h) for m in (27, 31) for h in (22, 55, 100)]
    cases += [(63728127, h) for h in (100, 375, 800)]
    cases += [(2**22 - 1, 21), (2**55 - 1, 54)]
    rows = [product_test(m, h) for m, h in cases]
    controls = [product_test(-5, 12), product_test(-17, 24), product_test(7, 40, 5)]
    return {
        'eleven_originals': rows,
        'controls': controls,
        'long_drop': [long_drop(n) for n in (4, 8, 16, 32)],
        'boundaries': boundaries(),
        'symbolic': symbolic_tests(),
    }
